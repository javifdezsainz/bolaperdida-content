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
  python3 tools/library.py check                  # audit: library ⇄ backlog ⇄ queue ⇄ dashboard ⇄ git (run before ending a turn)

Every save() also rewrites the Status cell of the piece's row in ideas/backlog.md (matched by folder), so the
backlog can't drift: ready → **ready**, scheduled → scheduled <when>, published → posted <date> (link).
The same audit runs as a Stop hook (.claude/settings.json → `check --hook`): a turn can't end with loose ends.

Item fields:
  id          unique slug: reel-<slug> | carousel-<slug> | story-<slug>
  type        reel | carousel | story
  title       human title
  pillar      humour | app | league | know-how | community
  status      ready | scheduled | published | archived
  folder      repo folder of the piece (reels/… or posts/…)
  files       final files to publish (repo paths), in order
  post        path to post.md with the caption (reels/carousels; stories have none)
  use         stories only: support | weekly | question | recycle | app | quiz (tools/quiz.py)
  evergreen   true if it can be used again (stories: re-usable every ~4 weeks; feed: remix after ≥6 weeks)
  for         stories of kind "support": id of the feed piece they announce
  queue       ids in schedule/queue.json where it was scheduled (filled by sync)
  published   list of {date, link} (filled by sync)
  notes       free text (e.g. "copy pending owner review")
"""
import datetime, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "library", "library.json")
QUEUE = os.path.join(ROOT, "schedule", "queue.json")
BACKLOG = os.path.join(ROOT, "ideas", "backlog.md")
DRAFT = re.compile(r"borrador|pendiente|pending|draft|revisar|to review|todo\b|tbd", re.I)
TYPE = {"reel": "🎬 Reel", "carousel": "📸 Carrusel", "story": "📱 Story"}
STATUS = {"ready": "🟢 Lista", "scheduled": "⏳ Programada", "published": "✅ Publicada", "archived": "📦 Archivada"}
USE = {"support": "apoyo", "weekly": "semanal", "question": "pregunta", "recycle": "re-publicación", "app": "app", "quiz": "test del día"}


def load():
    return json.load(open(LIB)) if os.path.exists(LIB) else []


def save(items):
    os.makedirs(os.path.dirname(LIB), exist_ok=True)
    json.dump(items, open(LIB, "w"), ensure_ascii=False, indent=1)
    open(LIB, "a").write("\n")
    page(items)
    sync_backlog(items)


def backlog_rows(lines):
    """Yield (line index, cells, status col, folder col) for every backlog table row that has a folder."""
    st = fo = None
    for n, ln in enumerate(lines):
        if not ln.startswith("|"):
            if ln.strip():  # a blank line inside a table must not hide the rows below it
                st = fo = None
            continue
        cells = ln.split("|")
        heads = [c.strip().lower() for c in cells]
        if "status" in heads:
            st = heads.index("status")
            fo = next((k for k, h in enumerate(heads) if "folder" in h), None)
            continue
        if st is None or fo is None or set(ln) <= set("|-: "):
            continue
        folder = cells[fo].strip().strip("`").strip().rstrip("/")
        if folder:
            yield n, cells, st, fo, folder


def backlog_status(it):
    if it["status"] == "ready":
        return "**ready** (final aprobado; para el plan del lunes)"
    if it["status"] == "scheduled":
        return f"scheduled {it.get('next', '')}".strip()
    if it["status"] == "published":
        p = (it.get("published") or [{}])[-1]
        return f"posted {str(p.get('date', ''))[:10]}" + (f" ([ver]({p['link']}))" if p.get("link") else "")
    return it["status"]


def keyword(cell):
    m = re.match(r"\W*(\w+)", cell.lower())
    return m.group(1) if m else ""


def sync_backlog(items, write=True):
    """Set the backlog Status of every produced piece from the library. Returns the changes made."""
    if not os.path.exists(BACKLOG):
        return []
    by_folder = {it["folder"].rstrip("/"): it for it in items if it["type"] != "story"}
    lines = open(BACKLOG).read().split("\n")
    changes = []
    for n, cells, st, fo, folder in list(backlog_rows(lines)):
        it = by_folder.get(folder)
        if not it:
            continue
        want, cur = backlog_status(it), cells[st].strip()
        same = keyword(cur) == keyword(want) and (it["status"] != "scheduled" or it.get("next", "") in cur) \
            and (it["status"] != "published" or str((it.get("published") or [{}])[-1].get("date", ""))[:10] in cur)
        if not same:
            cells[st] = f" {want} "
            lines[n] = "|".join(cells)
            changes.append(f"backlog «{folder}»: «{cur}» → «{want}»")
    if changes and write:
        open(BACKLOG, "w").write("\n".join(lines))
    return changes


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def check(items):
    """Loose ends that must be fixed before a turn ends. Returns a list of problems (empty = all good)."""
    probs = []
    q = json.load(open(QUEUE)) if os.path.exists(QUEUE) else []
    for it in items:
        tag = f"{it['id']}:"
        for f in it.get("files", []):
            if not os.path.exists(os.path.join(ROOT, f)):
                probs.append(f"{tag} falta el fichero {f}")
        if it["type"] in ("reel", "carousel") and len(caption(it).strip()) < 20:
            probs.append(f"{tag} sin caption en {it.get('post')}")
        if it["status"] in ("ready", "scheduled") and DRAFT.search(it.get("notes", "")):
            probs.append(f"{tag} nota de borrador en una pieza final: «{it['notes']}» (resuélvela o bórrala: "
                         f"library.py set {it['id']} notes=)")
        if it.get("post") and it["status"] in ("ready", "scheduled") and os.path.exists(os.path.join(ROOT, it["post"])):
            stl = re.search(r"^- Status:(.*)$", open(os.path.join(ROOT, it["post"])).read(), re.M)
            if stl and DRAFT.search(stl.group(1)) and not re.search(r"slot tbd|monday", stl.group(1), re.I):
                probs.append(f"{tag} su {it['post']} sigue diciendo «Status:{stl.group(1).strip()[:90]}»")
    for ch in sync_backlog(items, write=False):
        probs.append(ch + " (python3 tools/library.py sync lo arregla)")
    lib_folders = {it["folder"].rstrip("/") for it in items}
    for n, cells, st, fo, folder in backlog_rows(open(BACKLOG).read().split("\n")) if os.path.exists(BACKLOG) else []:
        k = keyword(cells[st])
        if folder not in lib_folders and k in ("ready", "scheduled", "posted", "published"):
            probs.append(f"backlog «{folder}» está «{cells[st].strip()}» pero no está en la biblioteca (library.py add)")
    ids = {it["id"] for it in items}
    for qi in q:
        if qi["status"] in ("approved", "published") and qi.get("library") not in ids:
            probs.append(f"cola {qi['id']}: sin pieza de biblioteca («library»: <id>)")
    try:  # dashboard copies of library/calendar must match the repo (the uploaded data = these files)
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import dashboard_data as dd
        for name, rows in (("library", dd.library_rows()), ("calendar", dd.calendar_rows())):
            f = os.path.join(dd.OUT, name + ".json")
            if not os.path.exists(f) or json.load(open(f)).get("rows") != rows:
                probs.append(f"dashboard: {name} desactualizado → refrescar según tools/dashboard.md")
    except Exception as e:
        probs.append(f"dashboard: no se pudo comprobar ({e})")
    main_lib = git("show", "origin/main:library/library.json")
    if main_lib and git("rev-parse", "--abbrev-ref", "HEAD") != "main":
        on_main = {x["id"] for x in json.loads(main_lib)}
        for it in items:
            if it["status"] == "ready" and it["id"] not in on_main:
                probs.append(f"{it['id']}: lista pero sin merge a main (el plan del lunes solo lee main): "
                             f"merge de la rama en main y push")
    dirty = git("status", "--porcelain")
    if dirty:
        probs.append("git: cambios sin commit:\n    " + dirty.replace("\n", "\n    "))
    ahead = git("log", "--oneline", "@{u}..") if git("rev-parse", "--abbrev-ref", "@{u}") else "(rama sin upstream)"
    if ahead:
        probs.append("git: commits sin push: " + ahead.replace("\n", " · "))
    return probs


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
            if v == "":
                it.pop(k, None); continue
            it[k] = json.loads(v) if v[:1] in "[{" or v in ("true", "false") else v
        save(items); print("updated", it["id"])
    elif a[0] == "caption":
        print(caption(get(items, a[1])))
    elif a[0] == "sync":
        save(sync(items)); print("synced")
    elif a[0] == "check":
        hook = "--hook" in a
        if hook:
            try:
                if json.load(sys.stdin).get("stop_hook_active"):
                    sys.exit(0)  # already reminded once this turn: don't loop
            except Exception:
                pass
        probs = check(items)
        if not probs:
            print("check OK: biblioteca, backlog, cola, dashboard y git en orden")
            return
        msg = "Cabos sueltos (CLAUDE.md, «Cierre de turno»):\n- " + "\n- ".join(probs)
        print(msg, file=sys.stderr)
        sys.exit(2 if hook else 1)
    elif a[0] == "page":
        page(items); print("library/README.md updated")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
