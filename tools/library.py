#!/usr/bin/env python3
"""Content library: every PRODUCED piece (reels, carousels, stories) and its status.

Ideas live in ideas/backlog.md. As soon as a piece is final it is registered here, and the
Monday plan only picks from this library.

  python3 tools/library.py list [--status ready] [--type story]
  python3 tools/library.py add '<json item>'      # register a piece (see fields below)
  python3 tools/library.py set <id> key=value ...  # change fields (e.g. status=ready)
  python3 tools/library.py caption <id>           # print the Instagram caption + hashtags from its post.md
  python3 tools/library.py sync                   # pull status/date/link from schedule/queue.json
  python3 tools/library.py page                   # regenerate library/README.md (owner's view on GitHub)

Item fields:
  id          unique slug: reel-<slug> | carousel-<slug> | story-<slug>
  type        reel | carousel | story
  title       human title
  pillar      humour | app | league | know-how | community
  status      ready | scheduled | published | archived
  folder      repo folder of the piece (reels/… or posts/…)
  files       final files to publish (repo paths), in order
  post        path to post.md with the caption (reels/carousels; stories have none)
  use         stories only: support | weekly | question | recycle | app
  evergreen   true if it can be used again (stories: re-usable every ~4 weeks; feed: remix after ≥6 weeks)
  for         stories of kind "support": id of the feed piece they announce
  queue       ids in schedule/queue.json where it was scheduled (filled by sync)
  published   list of {date, link} (filled by sync)
  notes       free text (e.g. "copy pending owner review")
"""
import datetime, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "library", "library.json")
QUEUE = os.path.join(ROOT, "schedule", "queue.json")
TYPE = {"reel": "🎬 Reel", "carousel": "📸 Carrusel", "story": "📱 Story"}
STATUS = {"ready": "🟢 Lista", "scheduled": "⏳ Programada", "published": "✅ Publicada", "archived": "📦 Archivada"}
USE = {"support": "apoyo", "weekly": "semanal", "question": "pregunta", "recycle": "re-publicación", "app": "app"}


def load():
    return json.load(open(LIB)) if os.path.exists(LIB) else []


def save(items):
    os.makedirs(os.path.dirname(LIB), exist_ok=True)
    json.dump(items, open(LIB, "w"), ensure_ascii=False, indent=1)
    open(LIB, "a").write("\n")
    page(items)


def get(items, i):
    for it in items:
        if it["id"] == i:
            return it
    sys.exit(f"no item {i!r}")


def caption(item):
    if not item.get("post"):
        return ""
    t = open(os.path.join(ROOT, item["post"])).read()
    cap = re.search(r"### Caption\s*\n```\n(.*?)```", t, re.S)
    tags = re.search(r"### Hashtags\s*\n```\n(.*?)```", t, re.S)
    if not cap:  # carousel briefs: "## Caption (Instagram)" section in plain text
        sec = re.search(r"## Caption \(Instagram\)\s*\n(.*?)(?:\n## |\Z)", t, re.S)
        return sec.group(1).strip() if sec else ""
    out = cap.group(1).strip()
    if tags and tags.group(1).strip() and tags.group(1).strip() not in out:
        out += "\n\n" + tags.group(1).strip()
    return out


def sync(items):
    """Pull status from the queue: any queue item with "library": <id> (or the same files) updates the piece."""
    q = json.load(open(QUEUE)) if os.path.exists(QUEUE) else []
    by_id = {it["id"]: it for it in items}
    for qi in q:
        lid = qi.get("library")
        if not lid:
            lid = next((it["id"] for it in items if it.get("files") and it["files"] == qi.get("files")), None)
        if not lid or lid not in by_id:
            continue
        it = by_id[lid]
        it.setdefault("queue", [])
        if qi["id"] not in it["queue"]:
            it["queue"].append(qi["id"])
        if qi["status"] == "published":
            pubs = it.setdefault("published", [])
            if not any(p.get("link") == qi.get("permalink") for p in pubs):
                pubs.append({"date": qi.get("published_at") or qi["when"], "link": qi.get("permalink")})
            if it["status"] in ("ready", "scheduled"):
                it["status"] = "published"
        elif qi["status"] == "approved" and it["status"] == "ready":
            it["status"] = "scheduled"
        elif qi["status"] == "skipped" and it["status"] == "scheduled":
            it["status"] = "ready"  # not used (owner shared the reel himself): back to the library
        if qi["status"] == "approved":
            it["next"] = qi["when"]
        elif it.get("next") == qi["when"]:
            it.pop("next", None)
    return items


def page(items):
    def row(it):
        thumb = it["folder"]
        when = it.get("next") or (it.get("published") or [{}])[-1].get("date", "")
        link = (it.get("published") or [{}])[-1].get("link") or ""
        kind = USE.get(it.get("use"), "") if it["type"] == "story" else it.get("pillar", "")
        ev = "♻️" if it.get("evergreen") else ""
        return (f"| {TYPE.get(it['type'], it['type'])} | {it['title']} {ev} | {kind} | {STATUS.get(it['status'], it['status'])} | "
                f"{str(when)[:16]} | {'[ver](' + link + ')' if link else ''} | [{thumb}](../{thumb}) | {it.get('notes', '')} |")
    head = "| Tipo | Pieza | Uso / pilar | Estado | Fecha | Enlace | Carpeta | Notas |\n|---|---|---|---|---|---|---|---|\n"
    order = {"ready": 0, "scheduled": 1, "published": 2, "archived": 3}
    secs = []
    for t, name in (("reel", "Reels"), ("carousel", "Carruseles"), ("story", "Stories")):
        rows = [row(i) for i in sorted(items, key=lambda x: (order.get(x["status"], 9), x["id"])) if i["type"] == t]
        ready = sum(1 for i in items if i["type"] == t and i["status"] == "ready")
        secs.append(f"## {name} · {ready} listos\n\n" + (head + "\n".join(rows) if rows else "_Nada todavía._") + "\n")
    txt = ("# Biblioteca de contenido\n\nTodo lo **producido**: lo que está listo para el plan del lunes, lo programado y lo publicado. "
           "Las ideas sin producir están en [`ideas/backlog.md`](../ideas/backlog.md). Se actualiza sola (`tools/library.py`).\n\n"
           "🟢 Lista (esperando plan) · ⏳ Programada · ✅ Publicada · ♻️ Reutilizable\n\n" + "\n".join(secs))
    open(os.path.join(os.path.dirname(LIB), "README.md"), "w").write(txt)


def main():
    a = sys.argv[1:] or ["list"]
    items = load()
    if a[0] == "list":
        st = a[a.index("--status") + 1] if "--status" in a else None
        ty = a[a.index("--type") + 1] if "--type" in a else None
        for it in items:
            if (not st or it["status"] == st) and (not ty or it["type"] == ty):
                print(f"{it['status']:9} {it['type']:8} {it['id']:40} {it['title']}")
    elif a[0] == "add":
        it = json.loads(a[1])
        if any(x["id"] == it["id"] for x in items):
            sys.exit(f"{it['id']} already exists")
        it.setdefault("status", "ready")
        it.setdefault("added", datetime.date.today().isoformat())
        if it["type"] in ("reel", "carousel") and len(caption(it).strip()) < 20:
            sys.exit(f"{it['id']}: a {it['type']} needs its caption in its post.md («### Caption» block) before it can be registered")
        items.append(it); save(items); print("added", it["id"])
    elif a[0] == "set":
        it = get(items, a[1])
        for kv in a[2:]:
            k, v = kv.split("=", 1)
            it[k] = json.loads(v) if v[:1] in "[{" or v in ("true", "false") else v
        save(items); print("updated", it["id"])
    elif a[0] == "caption":
        print(caption(get(items, a[1])))
    elif a[0] == "sync":
        save(sync(items)); print("synced")
    elif a[0] == "page":
        page(items); print("library/README.md updated")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
