#!/usr/bin/env python3
"""«Test del día»: daily A/B/C quiz stories (Sat–Thu) + Friday feed carousel with the week's 6.

Format and rules: brand/carousels-stories.md («Test del día»), slots: brand/calendar.md.
One batch = one week = posts/<Saturday>-test-diario/quiz.json:

  {"week": 2, "start": "2026-12-19",                      # Saturday the batch starts
   "carousel": "posts/2026-12-25-test-semana-2",           # Friday carousel folder (brief.md holds the caption)
   "cta_comment": "4 de 6. …",                             # optional: example comment on the carousel CTA slide
   "questions": [                                          # exactly 6, Sat → Thu
     {"slug": "tiempo-busqueda", "theme": "Reglas", "icon": "flag",
      "title": "… **palabra en lima** …", "options": ["A", "B", "C"], "answer": 1,
      "note": "explicación de 1–2 líneas", "source": "regla 18.2a, randa.org"}, …]}

  python3 tools/quiz.py used                    # every question already used (avoid repeats) + A/B/C balance
  python3 tools/quiz.py build <quiz.json>       # writes both slides.json and renders stories + carousel
  python3 tools/quiz.py register <quiz.json>    # adds the 12 stories + the carousel to the library (status ready)
  python3 tools/quiz.py queue <quiz.json>       # ONLY after the owner's OK: queues all 13 as approved, syncs library + calendar
"""
import datetime
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import library  # noqa: E402

Q_TIME, A_TIME, CAROUSEL_TIME = "09:00", "19:00", "09:00"
ICONS = {"Reglas": "flag", "Majors": "trophy", "Anécdotas": "star", "Curiosidades": "search", "Jugadores": "user-round"}


def load(path):
    q = json.load(open(path))
    qs = q["questions"]
    start = datetime.date.fromisoformat(q["start"])
    errs = []
    if start.weekday() != 5:
        errs.append(f"start {start} no es sábado")
    if len(qs) != 6:
        errs.append(f"hay {len(qs)} preguntas (deben ser 6)")
    for i, x in enumerate(qs, 1):
        if len(x.get("options", [])) != 3 or x.get("answer") not in (0, 1, 2):
            errs.append(f"pregunta {i}: 3 opciones y answer 0-2")
        for k in ("slug", "theme", "title", "note", "source"):
            if not x.get(k):
                errs.append(f"pregunta {i}: falta {k}")
    if errs:
        sys.exit("quiz.json: " + "; ".join(errs))
    q["_dir"] = os.path.relpath(os.path.dirname(os.path.abspath(path)), ROOT)
    q["_start"] = start
    return q


def days(q):
    return [q["_start"] + datetime.timedelta(days=i) for i in range(6)]


def friday(q):
    return q["_start"] + datetime.timedelta(days=6)


def frame(x, answered):
    d = {"layout": "quiz", "tag": f"Test del día · {x['theme']}", "tagIcon": x.get("icon") or ICONS.get(x["theme"], "flag"),
         "title": x["title"], "options": x["options"], "counter": False}
    if answered:
        d.update(answer=x["answer"], note=x["note"])
    return d


def build(q):
    st = []
    for i, x in enumerate(q["questions"]):
        a = frame(x, False)
        a.update(note=f"La respuesta, hoy a las **{A_TIME}**.", kicker="Respóndenos A, B o C")
        b = frame(x, True)
        b["kicker"] = f"Mañana, otra a las {Q_TIME.lstrip('0')}" if i < 5 else "Mañana, las 6 en el perfil"
        st += [a, b]
    sp = os.path.join(ROOT, q["_dir"], "slides.json")
    json.dump({"format": "story", "theme": "dark", "slides": st}, open(sp, "w"), ensure_ascii=False, indent=1)
    fd = [{"layout": "cover", "title": "Test de la semana: **¿cuántas aciertas?**", "kicker": "[[6 preguntas]]",
           "sub": "Reglas, majors y anécdotas. Apunta tus respuestas: las soluciones, al final."}]
    # Instagram API: max 10 images per carousel → cover + 6 questions + solutions + CTA = 9
    for i, x in enumerate(q["questions"], 1):
        a = frame(x, False)
        a.pop("counter")
        a.update(tag=f"Pregunta {i}/6", kicker="Apunta tu respuesta y desliza")
        fd.append(a)
    fd.append({"layout": "answers", "title": "**Soluciones**", "kicker": "¿Cuántas has acertado?",
               "rows": [{"n": i, "letter": "ABC"[x["answer"]], "text": x.get("short") or x["options"][x["answer"]]}
                        for i, x in enumerate(q["questions"], 1)]})
    fd.append({"layout": "cta", "title": "¿Cuántas has acertado? **Dilo en comentarios**",
               "comment": {"user": "@tu_compi_de_partida", "text": q.get("cta_comment", "4 de 6. Esta semana me ha pillado 😅")},
               "slogan": "Cada partida, **un torneo.**"})
    cdir = os.path.join(ROOT, q["carousel"])
    os.makedirs(cdir, exist_ok=True)
    cp = os.path.join(cdir, "slides.json")
    json.dump({"format": "feed", "theme": "dark", "slides": fd}, open(cp, "w"), ensure_ascii=False, indent=1)
    for p in (sp, cp):
        out = subprocess.run(["node", "tools/carousel/render.js", os.path.relpath(p, ROOT)], cwd=ROOT,
                             capture_output=True, text=True)
        print(out.stdout.strip().split("\n")[-1] if out.returncode == 0 else out.stderr)
        if "!" in out.stdout:
            print("⚠️ texto que no cabe:", [l for l in out.stdout.split("\n") if "!" in l])


def story_files(q):
    return [f"{q['_dir']}/output/{n:02d}.png" for n in range(1, 13)]


def ids(q):
    """[(library id, queue id, when, files)] for the 13 pieces of the batch, in publication order."""
    out, files = [], story_files(q)
    for i, (x, d) in enumerate(zip(q["questions"], days(q))):
        for k, (kind, t) in enumerate((("pregunta", Q_TIME), ("respuesta", A_TIME))):
            out.append((f"story-test-{x['slug']}-{kind}", f"{d}-test-{x['slug']}-{kind}", f"{d} {t}", [files[2 * i + k]]))
    n = len(sorted(glob.glob(os.path.join(ROOT, q["carousel"], "output", "[0-9][0-9].png"))))
    cfiles = [f"{q['carousel']}/output/{k:02d}.png" for k in range(1, n + 1)]
    out.append((f"carousel-test-semana-{q['week']}", f"{friday(q)}-carousel-test-semana-{q['week']}",
                 f"{friday(q)} {CAROUSEL_TIME}", cfiles))
    return out


def register(q):
    items = library.load()
    have = {it["id"] for it in items}
    today = datetime.date.today().isoformat()
    qs = q["questions"]
    for n, (lid, _, when, files) in enumerate(ids(q)):
        if lid in have:
            continue
        if lid.startswith("carousel-"):
            it = {"id": lid, "type": "carousel", "title": f"Test de la semana {q['week']}: ¿cuántas aciertas? (6 preguntas)",
                  "pillar": "know-how", "status": "ready", "folder": q["carousel"], "files": files,
                  "post": f"{q['carousel']}/brief.md", "evergreen": False, "added": today}
            if len(library.caption(it).strip()) < 20:
                sys.exit(f"{q['carousel']}/brief.md no tiene «## Caption (Instagram)»")
        else:
            x = qs[n // 2]
            kind = "Pregunta" if n % 2 == 0 else "Respuesta"
            title = library.re.sub(r"\*\*|\[\[|\]\]", "", x["title"])
            it = {"id": lid, "type": "story", "title": f"Test del día · {kind}: «{title}»", "use": "quiz",
                  "status": "ready", "folder": q["_dir"], "files": files, "evergreen": False, "added": today}
        items.append(it)
        print("+", lid)
    library.save(items)


def queue(q):
    qpath = library.QUEUE
    qu = json.load(open(qpath))
    have = {x["id"] for x in qu}
    items = {it["id"]: it for it in library.load()}
    added = []
    for lid, qid, when, files in ids(q):
        if lid not in items:
            sys.exit(f"{lid} no está en la biblioteca: ejecuta antes `quiz.py register`")
        if qid in have:
            continue
        it = {"id": qid, "when": when, "type": items[lid]["type"], "library": lid, "files": files, "status": "approved"}
        if it["type"] == "carousel":
            it["caption"] = library.caption(items[lid]).strip()
        qu.append(it)
        added.append(qid)
    qu.sort(key=lambda x: x["when"])
    json.dump(qu, open(qpath, "w"), ensure_ascii=False, indent=1)
    open(qpath, "a").write("\n")
    library.save(library.sync(library.load()))
    subprocess.run([sys.executable, "tools/publish.py", "page"], cwd=ROOT, check=True)
    for qid in added:
        r = subprocess.run([sys.executable, "tools/publish.py", "check", qid], cwd=ROOT, capture_output=True, text=True)
        print(("OK  " if r.returncode == 0 else "ERR ") + qid + ("" if r.returncode == 0 else "\n" + r.stdout + r.stderr))


def used():
    letters = {0: 0, 1: 0, 2: 0}
    for p in sorted(glob.glob(os.path.join(ROOT, "posts", "*-test-diario", "quiz.json"))):
        q = json.load(open(p))
        print(f"\n# Semana {q['week']} ({q['start']})")
        for x in q["questions"]:
            letters[x["answer"]] += 1
            print(f"- [{x['theme']}] {x['slug']}: {library.re.sub(r'[*]', '', x['title'])} → {'ABC'[x['answer']]}")
    print(f"\nCorrectas: A {letters[0]} · B {letters[1]} · C {letters[2]} (repartir en la próxima tanda)")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("used", "build", "register", "queue"):
        sys.exit(__doc__)
    if sys.argv[1] == "used":
        used()
    else:
        {"build": build, "register": register, "queue": queue}[sys.argv[1]](load(sys.argv[2]))
