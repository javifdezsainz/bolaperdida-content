#!/usr/bin/env python3
"""Build the data files for the Instagram dashboard (claude.ai artifact "Bola Perdida Instagram").

  python3 tools/dashboard_data.py      # → metrics/dashboard/{posts,followers,calendar,library}.json

posts.json      one row per published post, latest metrics (from tools/instagram.py report --json, live)
followers.json  one row per snapshot in metrics/*-instagram.json (date, followers)
calendar.json   one row per item in schedule/queue.json (status: published / scheduled / pending / failed)
library.json    one row per produced piece in library/library.json (ready / scheduled / published)
Each file is JSON {"rows": [...], "meta": [...]}. Upload them to the dashboard afterwards (see CLAUDE.md).
"""
import datetime, glob, json, os, subprocess, sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "metrics", "dashboard")
TZ = ZoneInfo("Europe/Madrid")
DAYS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
TYPES = {"REELS": "Reel", "CAROUSEL_ALBUM": "Carrusel", "IMAGE": "Imagen", "VIDEO": "Vídeo",
         "reel": "Reel", "carousel": "Carrusel", "story": "Story"}
STATUS = {"published": "Publicado", "approved": "Programado", "draft": "Pendiente de OK", "failed": "Error", "skipped": "No hizo falta"}


def calendar_rows():
    q = json.load(open(os.path.join(ROOT, "schedule", "queue.json")))
    cal = []
    for it in sorted(q, key=lambda x: x["when"]):
        d = datetime.datetime.strptime(it["when"], "%Y-%m-%d %H:%M")
        cal.append({"id": it["id"], "when": it["when"], "day": f"{DAYS[d.weekday()]} {d:%d/%m}", "time": f"{d:%H:%M}",
                    "type": TYPES.get(it["type"], it["type"]), "piece": it["id"].split("-", 3)[-1].replace("-", " "),
                    "status": STATUS.get(it["status"], it["status"]), "link": it.get("permalink") or ""})
    return cal


def library_rows():
    lib = json.load(open(os.path.join(ROOT, "library", "library.json")))
    LST = {"ready": "Lista", "scheduled": "Programada", "published": "Publicada", "archived": "Archivada"}
    USE = {"support": "apoyo", "weekly": "semanal", "question": "pregunta", "recycle": "re-publicación", "app": "app"}
    return [{"id": i["id"], "type": TYPES.get(i["type"], i["type"]), "title": i["title"],
             "use": USE.get(i.get("use"), "") if i["type"] == "story" else i.get("pillar", ""),
             "status": LST.get(i["status"], i["status"]), "evergreen": "Sí" if i.get("evergreen") else "",
             "next": i.get("next", ""), "notes": i.get("notes", "")} for i in lib]


def main():
    os.makedirs(OUT, exist_ok=True)
    now = datetime.datetime.now(TZ).isoformat(timespec="minutes")
    rep = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools", "instagram.py"), "report", "--json"],
                                    capture_output=True, text=True, check=True).stdout)
    # timestamps per permalink (report rows carry date only)
    posts = []
    for p in rep["posts"]:
        awt = p.get("ig_reels_avg_watch_time")
        posts.append({
            "date": p["date"], "type": TYPES.get(p["type"], p["type"]), "title": p["hook"].strip(),
            "views": p.get("views"), "reach": p.get("reach"), "likes": p.get("likes"),
            "comments": p.get("comments"), "saved": p.get("saved"), "shares": p.get("shares"),
            "avg_watch_s": round(awt / 1000, 1) if isinstance(awt, (int, float)) else None,
            "link": p.get("permalink"),
        })
    json.dump({"rows": posts, "meta": [{"label": "Fuente", "value": "Instagram Graph API (@bolaperdida.golf), tools/instagram.py"},
                                       {"label": "Actualizado", "value": now}]},
              open(os.path.join(OUT, "posts.json"), "w"), ensure_ascii=False, indent=1)

    fol = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "metrics", "*-instagram.json"))):
        d = json.load(open(f))
        fol[os.path.basename(f)[:10]] = d["account"]["followers_count"]
    fol[datetime.date.today().isoformat()] = rep["account"]["followers_count"]
    json.dump({"rows": [{"date": k, "followers": v} for k, v in sorted(fol.items())],
               "meta": [{"label": "Fuente", "value": "metrics/*-instagram.json + lectura actual"}]},
              open(os.path.join(OUT, "followers.json"), "w"), ensure_ascii=False, indent=1)

    cal = calendar_rows()
    json.dump({"rows": cal, "meta": [{"label": "Fuente", "value": "schedule/queue.json"}]},
              open(os.path.join(OUT, "calendar.json"), "w"), ensure_ascii=False, indent=1)
    librows = library_rows()
    json.dump({"rows": librows, "meta": [{"label": "Fuente", "value": "library/library.json"}]},
              open(os.path.join(OUT, "library.json"), "w"), ensure_ascii=False, indent=1)
    print(f"library {len(librows)} · posts {len(posts)} · followers {len(fol)} · calendar {len(cal)} → {OUT}")


if __name__ == "__main__":
    main()
