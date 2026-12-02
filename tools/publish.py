#!/usr/bin/env python3
"""Automatic Instagram publishing for @bolaperdida.golf from the approved queue.

Queue: schedule/queue.json (list of items). Only items with "status": "approved" are ever published.

  python3 tools/publish.py list                 # show the queue
  python3 tools/publish.py page                 # regenerate schedule/README.md (calendar view on GitHub)
  python3 tools/publish.py check <id>           # stage media + create the Instagram containers WITHOUT publishing (validation)
  python3 tools/publish.py publish <id>         # publish one item now (must be approved)
  python3 tools/publish.py due [--window 180]   # publish every approved item whose time has come (within the last N minutes)

Item fields:
  id        unique slug, e.g. "2026-12-02-c1-7-golfistas"
  when      local Spain time "YYYY-MM-DD HH:MM"
  type      "reel" | "carousel" | "story"
  files     list of repo paths (reel: 1 video; carousel: 2–10 images; story: 1 image or video)
  caption   text (reel / carousel; stories have no caption)
  cover_ms  (reel, optional) frame used as cover, in ms
  skip_if_shared  (support stories) queue id of the reel: if the owner already shared that reel to
            their story (any story posted after the reel that isn't ours), this item is skipped
  library   id of the piece in library/library.json (keeps the library's status in step)
  status    "draft" | "approved" | "published" | "failed"
  (filled by the tool: media_id, permalink, published_at, error)

How media reaches Instagram: Meta downloads it from a public URL, so the files are copied
(images → JPEG, video → H.264 MP4) to the PUBLIC repo javifdezsainz/bolaperdida-media and served from
raw.githubusercontent.com. Only final, approved files go there.

Auth: system user token injected by the environment proxy for graph.facebook.com.
"""
import datetime, json, os, shutil, subprocess, sys, time, urllib.parse, urllib.request, urllib.error
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "schedule", "queue.json")
MEDIA_REPO = os.environ.get("MEDIA_REPO", "/home/user/bolaperdida-media")
MEDIA_URL = "https://raw.githubusercontent.com/javifdezsainz/bolaperdida-media/main"
G = "https://graph.facebook.com/v21.0"
IG_ID = "17841453824369500"
TZ = ZoneInfo("Europe/Madrid")


# ---------- Graph API ----------
def api(method, path, **params):
    data = urllib.parse.urlencode(params).encode() if method == "POST" else None
    url = f"{G}/{path}" + ("" if method == "POST" else "?" + urllib.parse.urlencode(params))
    req = urllib.request.Request(url, data=data, method=method, headers={"Authorization": "Bearer proxy-injected"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        raise RuntimeError(f"Graph API {e.code} on {path}: {body[:600]}")


def wait_ready(container_id, timeout=600):
    t0 = time.time()
    while time.time() - t0 < timeout:
        st = api("GET", container_id, fields="status_code,status")
        code = st.get("status_code")
        if code == "FINISHED":
            return
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {container_id} {code}: {st.get('status')}")
        time.sleep(8)
    raise RuntimeError(f"container {container_id} not ready after {timeout}s")


# ---------- queue ----------
def load():
    return json.load(open(QUEUE)) if os.path.exists(QUEUE) else []


def save(q):
    os.makedirs(os.path.dirname(QUEUE), exist_ok=True)
    json.dump(q, open(QUEUE, "w"), ensure_ascii=False, indent=1)
    open(QUEUE, "a").write("\n")
    write_schedule_page(q)


STATUS = {"published": "✅ Publicado", "approved": "⏳ Programado", "draft": "📝 Pendiente de tu OK", "failed": "❌ Error", "skipped": "⏭️ No hizo falta (lo compartiste tú)"}
TYPE = {"reel": "🎬 Reel", "carousel": "📸 Carrusel", "story": "📱 Story"}
DAYS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]


def write_schedule_page(q):
    """schedule/README.md: the publishing calendar as GitHub shows it (regenerated on every queue change)."""
    rows = []
    for it in sorted(q, key=lambda x: x["when"]):
        d = datetime.datetime.strptime(it["when"], "%Y-%m-%d %H:%M")
        name = it["id"].split("-", 3)[-1].replace("-", " ")
        link = f"[ver]({it['permalink']})" if it.get("permalink") else ""
        err = (it.get("error") or "")[:120].replace("|", "/")
        src = os.path.dirname(it["files"][0]).replace("/output", "")
        rows.append(f"| {DAYS[d.weekday()]} {d:%d/%m %H:%M} | {TYPE.get(it['type'], it['type'])} | {name} | "
                    f"{STATUS.get(it['status'], it['status'])} {err} | {link} | [{src}](../{src}) |")
    page = ("# Calendario de publicaciones · Instagram\n\n"
            "Se actualiza solo cada vez que se aprueba o publica algo (`tools/publish.py`). Horas de España.\n\n"
            "✅ Publicado · ⏳ Programado (aprobado, se publicará solo) · 📝 Pendiente de tu OK · ❌ Error\n\n"
            "| Cuándo | Tipo | Pieza | Estado | Enlace | Archivos |\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    open(os.path.join(os.path.dirname(QUEUE), "README.md"), "w").write(page)


def find(q, item_id):
    for it in q:
        if it["id"] == item_id:
            return it
    sys.exit(f"no item {item_id!r} in the queue")


# ---------- staging to the public media repo ----------
def sh(*cmd, cwd=None):
    subprocess.run(cmd, cwd=cwd, check=True)


def stage(item):
    """Copy/convert the item's files into the public media repo, push, return public URLs."""
    if not os.path.isdir(os.path.join(MEDIA_REPO, ".git")):
        sys.exit(f"media repo not found at {MEDIA_REPO} (clone javifdezsainz/bolaperdida-media there)")
    sh("git", "pull", "-q", "--ff-only", cwd=MEDIA_REPO)
    folder = os.path.join(MEDIA_REPO, item["id"])
    os.makedirs(folder, exist_ok=True)
    rels = []
    for i, src in enumerate(item["files"], 1):
        src = os.path.join(ROOT, src)
        ext = os.path.splitext(src)[1].lower()
        if ext in (".png", ".jpg", ".jpeg", ".webp"):
            name = f"{i:02d}.jpg"
            dst = os.path.join(folder, name)
            if not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst):
                sh("convert", src, "-background", "white", "-flatten", "-quality", "93", "-strip", dst)
        else:
            name = f"{i:02d}.mp4"
            dst = os.path.join(folder, name)
            if not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst):
                sh("ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                   "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                   "-movflags", "+faststart", dst)
        rels.append(f"{item['id']}/{name}")
    sh("git", "add", "-A", cwd=MEDIA_REPO)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=MEDIA_REPO).returncode:
        sh("git", "commit", "-q", "-m", f"Media for {item['id']}", cwd=MEDIA_REPO)
        sh("git", "-c", "push.negotiate=true", "push", "-q", "origin", "main", cwd=MEDIA_REPO)
    urls = [f"{MEDIA_URL}/{r}" for r in rels]
    for u in urls:  # wait until GitHub serves them
        for _ in range(30):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30) as r:
                    if r.status == 200:
                        break
            except Exception:
                pass
            time.sleep(5)
        else:
            raise RuntimeError(f"public URL not reachable: {u}")
    return urls


# ---------- containers ----------
def is_video(url):
    return url.endswith(".mp4")


def build_container(item, urls):
    t = item["type"]
    if t == "reel":
        p = {"media_type": "REELS", "video_url": urls[0], "caption": item.get("caption", ""), "share_to_feed": "true"}
        if item.get("cover_ms") is not None:
            p["thumb_offset"] = str(item["cover_ms"])
        c = api("POST", f"{IG_ID}/media", **p)["id"]
        wait_ready(c)
        return c
    if t == "story":
        p = {"media_type": "STORIES", ("video_url" if is_video(urls[0]) else "image_url"): urls[0]}
        c = api("POST", f"{IG_ID}/media", **p)["id"]
        wait_ready(c)
        return c
    if t == "carousel":
        if not 2 <= len(urls) <= 10:
            raise RuntimeError("a carousel needs 2–10 files")
        children = []
        for u in urls:
            p = {"is_carousel_item": "true", **({"media_type": "VIDEO", "video_url": u} if is_video(u) else {"image_url": u})}
            cid = api("POST", f"{IG_ID}/media", **p)["id"]
            wait_ready(cid)
            children.append(cid)
        c = api("POST", f"{IG_ID}/media", media_type="CAROUSEL", children=",".join(children), caption=item.get("caption", ""))["id"]
        wait_ready(c)
        return c
    raise RuntimeError(f"unknown type {t}")


def owner_story_after(q, reel_id):
    """True if the account already has a live story posted after the reel (e.g. the owner shared the reel to their story)."""
    reel = next((x for x in q if x["id"] == reel_id), None)
    if not reel or reel.get("status") != "published" or not reel.get("published_at"):
        return False
    t0 = datetime.datetime.strptime(reel["published_at"][:19], "%Y-%m-%dT%H:%M:%S")
    ours = {x.get("media_id") for x in q if x.get("type") == "story"}
    for st in api("GET", f"{IG_ID}/stories", fields="id,timestamp").get("data", []):
        ts = datetime.datetime.strptime(st["timestamp"][:19], "%Y-%m-%dT%H:%M:%S")
        if ts >= t0 and st["id"] not in ours:
            return True
    return False


def publish(item, dry=False, queue=None):
    if item.get("status") != "approved":
        raise RuntimeError(f"{item['id']} is {item.get('status')!r}, not 'approved'; refusing to publish")
    if item["type"] in ("reel", "carousel") and len((item.get("caption") or "").strip()) < 20:
        raise RuntimeError(f"{item['id']}: reels and carousels must have their caption (owner's rule); refusing to publish")
    if item["type"] == "story" and (item.get("caption") or "").strip():
        raise RuntimeError(f"{item['id']}: stories don't take a caption; remove it")
    if not dry and item.get("skip_if_shared") and owner_story_after(queue or load(), item["skip_if_shared"]):
        item.update(status="skipped", error=None,
                    note="El dueño ya compartió el reel en su story: no se publica la story automática.")
        print(f"SKIPPED {item['id']}: the owner already shared the reel to their story")
        return
    urls = stage(item)
    c = build_container(item, urls)
    if dry:
        print(f"OK (not published): {item['id']} → container {c} ready")
        return
    media_id = api("POST", f"{IG_ID}/media_publish", creation_id=c)["id"]
    info = api("GET", media_id, fields="permalink,timestamp")
    item.update(status="published", media_id=media_id, permalink=info.get("permalink"),
                published_at=info.get("timestamp"), error=None)
    print(f"PUBLISHED {item['id']} → {info.get('permalink')}")


def commit_queue(msg):
    try:  # keep the content library in step with the queue
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import library
        library.save(library.sync(library.load()))
    except Exception as e:
        print(f"(library sync skipped: {e})")
    sh("git", "add", "schedule/queue.json", "schedule/README.md", "library", "ideas/backlog.md", cwd=ROOT)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode:
        sh("git", "commit", "-q", "-m", msg, cwd=ROOT)
        sh("git", "-c", "push.negotiate=true", "push", "-q", "origin", "main", cwd=ROOT)


def main():
    a = sys.argv[1:] or ["list"]
    q = load()
    if a[0] == "page":
        write_schedule_page(q); print("schedule/README.md updated")
    elif a[0] == "list":
        for it in sorted(q, key=lambda x: x["when"]):
            print(f"{it['when']}  {it['type']:8} {it['status']:9} {it['id']}  {it.get('permalink') or ''}")
    elif a[0] == "check":
        publish(find(q, a[1]), dry=True)
    elif a[0] == "publish":
        it = find(q, a[1])
        try:
            publish(it, queue=q)
        except Exception as e:
            it.update(status="failed", error=str(e)[:500]); save(q); commit_queue(f"Publish failed: {it['id']}"); raise
        save(q); commit_queue(f"Published {it['id']}")
    elif a[0] == "due":
        window = int(a[a.index("--window") + 1]) if "--window" in a else 180
        now = datetime.datetime.now(TZ)
        due = [it for it in q if it["status"] == "approved"
               and datetime.timedelta(0) <= now - datetime.datetime.strptime(it["when"], "%Y-%m-%d %H:%M").replace(tzinfo=TZ) <= datetime.timedelta(minutes=window)]
        if not due:
            print("Nothing due.")
        for it in sorted(due, key=lambda x: x["when"]):
            try:
                publish(it, queue=q)
            except Exception as e:
                it.update(status="failed", error=str(e)[:500])
                print(f"FAILED {it['id']}: {e}")
            save(q)
        commit_queue(f"Publish run {now:%Y-%m-%d %H:%M}") if due else None
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
