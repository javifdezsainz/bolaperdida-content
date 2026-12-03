"""Idea pipeline: every idea (not yet produced, or produced and tracked) in ideas/ideas.json.

The owner's view ideas/README.md is generated from it (like the content library). Produced pieces live in
library/library.json; tools/library.py keeps the status of an idea with a folder in step with its piece.

  python3 tools/ideas.py list [--status idea] [--type reel]
  python3 tools/ideas.py add '<json item>'          # new idea (refuses near-duplicates unless "force": true)
  python3 tools/ideas.py similar "<text>"           # ideas that look like this text (dedupe before adding)
  python3 tools/ideas.py set <id> key=value ...     # change fields (status=approved, priority=1, folder=…)
  python3 tools/ideas.py discard <id> "<motivo>"    # discarded, with the reason (kept, never deleted)
  python3 tools/ideas.py page                       # regenerate ideas/README.md
  python3 tools/ideas.py migrate                    # one-off: ideas/backlog.md → ideas/ideas.json (+ verification)

Statuses: idea → approved → in production → review → ready → scheduled → posted | discarded
(ready / scheduled / posted are written by tools/library.py from the library, never by hand).

Item fields:
  id        short code: 1, 2… (reels), R1… (from references), C1… (carousels), S1… (stories); new ones: next free
  type      reel | carousel | stories
  title     the idea in one line (bold part of the old backlog)
  detail    the rest of the description
  pillar    humour | app | league | know-how | community (free text kept from the backlog)
  hook      hook / cover line
  feature   app feature shown (reels)
  status    see above
  note      text in brackets that came with the status, or any short note
  folder    reels/… or posts/… once in production (links the idea to its library piece)
  when      (scheduled) local time · link (posted) Instagram link · date (posted)
  priority  1 (next) … 3 (some day); empty = not prioritised
  source    owner | claude | reference:<account> | monday-report
  reason    why it was discarded (required for discarded)
  added     YYYY-MM-DD
"""
import datetime, difflib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDEAS = os.path.join(ROOT, "ideas", "ideas.json")
README = os.path.join(ROOT, "ideas", "README.md")
BACKLOG = os.path.join(ROOT, "ideas", "backlog.md")
ORDER = ["approved", "in production", "review", "idea", "ready", "scheduled", "posted", "discarded"]
LABEL = {"idea": "💡 Idea", "approved": "👍 Aprobada", "in production": "🛠️ En producción", "review": "👀 En revisión",
         "ready": "🟢 Lista", "scheduled": "⏳ Programada", "posted": "✅ Publicada", "discarded": "🗑️ Descartada"}
TYPES = (("reel", "Reels"), ("carousel", "Carruseles"), ("stories", "Stories"))


def load():
    return json.load(open(IDEAS)) if os.path.exists(IDEAS) else []


def save(items):
    json.dump(items, open(IDEAS, "w"), ensure_ascii=False, indent=1)
    open(IDEAS, "a").write("\n")
    page(items)


def get(items, i):
    for it in items:
        if str(it["id"]).lower() == str(i).lower():
            return it
    sys.exit(f"no idea {i!r}")


def norm(s):
    s = re.sub(r"[*«»\"'¿?¡!.,:;()…]", " ", (s or "").lower())
    return " ".join(s.split())


def similar(items, text, cutoff=0.55):
    """Ideas whose title/hook looks like text (difflib ratio or shared distinctive words)."""
    t = norm(text)
    tw = {w for w in t.split() if len(w) > 4}
    out = []
    for it in items:
        best = 0.0
        for f in (it.get("title"), it.get("hook")):
            n = norm(f)
            if not n:
                continue
            r = difflib.SequenceMatcher(None, t, n).ratio()
            nw = {w for w in n.split() if len(w) > 4}
            if tw and nw:
                r = max(r, len(tw & nw) / min(len(tw), len(nw)))
            best = max(best, r)
        if best >= cutoff:
            out.append((round(best, 2), it))
    return sorted(out, key=lambda x: -x[0])


def next_id(items, typ):
    pre = {"reel": "", "carousel": "C", "stories": "S"}[typ]
    nums = [int(m.group(1)) for it in items for m in [re.fullmatch(re.escape(pre) + r"(\d+)", str(it["id"]))] if m]
    return f"{pre}{max(nums, default=0) + 1}"


def page(items):
    def row(it):
        st = LABEL.get(it["status"], it["status"])
        if it["status"] == "scheduled" and it.get("when"):
            st += f" {it['when']}"
        if it["status"] == "posted":
            st += f" {it.get('date', '')}" + (f" ([ver]({it['link']}))" if it.get("link") else "")
        extra = it.get("reason") if it["status"] == "discarded" else it.get("note", "")
        folder = f"[{it['folder']}](../{it['folder']})" if it.get("folder") else ""
        desc = f"**{it['title']}**" + (f": {it['detail']}" if it.get("detail") else "")
        return (f"| {it['id']} | {it.get('priority', '')} | {desc} | {it.get('pillar', '')} | {it.get('hook', '')} | "
                f"{st} | {extra or ''} | {folder} |")
    head = ("| # | Prio | Idea | Pilar | Gancho / portada | Estado | Nota / motivo | Carpeta |\n"
            "|---|---|---|---|---|---|---|---|\n")
    secs = []
    for t, name in TYPES:
        sel = sorted((i for i in items if i["type"] == t),
                     key=lambda x: (ORDER.index(x["status"]) if x["status"] in ORDER else 9,
                                    x.get("priority") or 9, str(x["id"])))
        n_open = sum(1 for i in sel if i["status"] in ("idea", "approved", "in production", "review"))
        secs.append(f"## {name} · {n_open} abiertas\n\n" + (head + "\n".join(row(i) for i in sel) if sel else "_Nada._") + "\n")
    txt = ("# Ideas\n\nTodas las ideas, de la primera a la publicada o descartada (con su motivo). Lo **producido** está en la "
           "[biblioteca](../library/README.md). Se genera solo desde `ideas/ideas.json` (`tools/ideas.py`): no editar a mano.\n\n"
           "Estados: 💡 idea → 👍 aprobada → 🛠️ en producción → 👀 en revisión → 🟢 lista → ⏳ programada → ✅ publicada · 🗑️ descartada. "
           "Prio: 1 = la siguiente, 3 = algún día.\n\n" + "\n".join(secs))
    open(README, "w").write(txt)


# ---- one-off migration from the old markdown backlog --------------------------------------------------------------

def parse_backlog(path=BACKLOG):
    rows, head = [], None
    for ln in open(path).read().split("\n"):
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if set(ln) <= set("|-: "):
            continue
        if cells[0] == "#":
            head = [c.lower() for c in cells]
            continue
        rows.append(dict(zip(head, cells)))
    return rows


def status_of(raw):
    s = raw.replace("*", "").strip()
    m = re.match(r"(in production|idea|approved|review|ready|scheduled|posted|discarded)\b\s*(.*)", s, re.I)
    if not m:
        return "idea", s
    return m.group(1).lower(), m.group(2).strip()


def migrate():
    rows = parse_backlog()
    if not rows:
        sys.exit("ideas/backlog.md has no idea table (already migrated: the original is in git history)")
    items = []
    for r in rows:
        desc = r["idea"]
        m = re.match(r"\*\*(.+?)\*\*\s*:?\s*(.*)", desc, re.S)
        title, detail = (m.group(1), m.group(2)) if m else (desc, "")
        st, rest = status_of(r["status"])
        it = {"id": r["#"], "type": {"carousel": "carousel", "stories": "stories"}.get(r.get("type", "").lower(), "reel"),
              "title": title.strip(), "detail": detail.strip(), "pillar": r.get("pillar", ""),
              "hook": r.get("hook") or r.get("hook / cover", ""), "feature": r.get("app feature shown", ""),
              "status": st, "folder": (r.get("reel folder") or r.get("folder") or "").strip("` /"),
              "source": "reference:standregolf" if r["#"].startswith("R") else "owner", "added": "2026-12-03",
              "status_was": r["status"]}
        if st == "scheduled":
            it["when"] = rest
        elif st == "posted":
            d = re.match(r"(\d{4}-\d{2}-\d{2})", rest)
            l = re.search(r"\((https?://[^)]+)\)", rest)
            it["date"], it["link"] = (d.group(1) if d else ""), (l.group(1) if l else "")
        elif rest:
            it["note"] = rest.strip("() ")
        items.append({k: v for k, v in it.items() if v not in ("", None)})
    # verification: same number of ideas, same status keyword, same ids
    assert len(items) == len(rows), (len(items), len(rows))
    for r, it in zip(rows, items):
        assert it["id"] == r["#"] and status_of(r["status"])[0] == it["status"], (r, it)
    return rows, items


def main():
    a = sys.argv[1:] or ["list"]
    items = load()
    if a[0] == "list":
        st = a[a.index("--status") + 1] if "--status" in a else None
        ty = a[a.index("--type") + 1] if "--type" in a else None
        for it in items:
            if (not st or it["status"] == st) and (not ty or it["type"] == ty):
                print(f"{str(it['id']):4} {it['type']:8} {it['status']:13} {str(it.get('priority', '')):2} {it['title']}")
    elif a[0] == "add":
        it = json.loads(a[1])
        it.setdefault("type", "reel")
        it.setdefault("id", next_id(items, it["type"]))
        it.setdefault("status", "idea")
        it.setdefault("added", datetime.date.today().isoformat())
        if any(str(x["id"]).lower() == str(it["id"]).lower() for x in items):
            sys.exit(f"{it['id']} already exists")
        dup = [(r, x) for r, x in similar(items, it["title"] + " " + it.get("hook", "")) if r >= 0.6]
        if dup and not it.pop("force", False):
            sys.exit("posible duplicado: " + "; ".join(f"{x['id']} «{x['title']}» ({r})" for r, x in dup[:3])
                     + '\n→ fusiónala con esa idea (set … detail=…) o añade "force": true si es distinta')
        it.pop("force", None)
        items.append(it); save(items); print("added", it["id"])
    elif a[0] == "similar":
        for r, x in similar(items, " ".join(a[1:]), 0.4)[:8]:
            print(f"{r:4} {x['id']:4} {x['status']:10} {x['title']}")
    elif a[0] == "set":
        it = get(items, a[1])
        for kv in a[2:]:
            k, v = kv.split("=", 1)
            if k == "status" and v in ("ready", "scheduled", "posted"):
                sys.exit("ready/scheduled/posted los pone tools/library.py desde la biblioteca")
            if k == "status" and v == "discarded":
                sys.exit("usa: ideas.py discard <id> \"<motivo>\"")
            if v == "":
                it.pop(k, None); continue
            it[k] = int(v) if k == "priority" else v
        save(items); print("updated", it["id"])
    elif a[0] == "discard":
        if len(a) < 3 or not a[2].strip():
            sys.exit("falta el motivo: ideas.py discard <id> \"<motivo>\"")
        it = get(items, a[1])
        it.update(status="discarded", reason=a[2], discarded=datetime.date.today().isoformat())
        it.pop("priority", None)
        save(items); print("discarded", it["id"])
    elif a[0] == "page":
        page(items); print("ideas/README.md updated")
    elif a[0] == "migrate":
        if items and "--force" not in a:
            sys.exit("ideas/ideas.json already exists (--force to redo)")
        rows, new = migrate()
        save(new)
        from collections import Counter
        print(f"migrated {len(new)} ideas from {len(rows)} backlog rows")
        print("statuses:", dict(Counter(i["status"] for i in new)))
        print("types:", dict(Counter(i["type"] for i in new)))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
