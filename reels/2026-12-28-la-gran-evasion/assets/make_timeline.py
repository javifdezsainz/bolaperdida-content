"""Genera timeline.json a partir de los tiempos reales de la voz (voiceover.words.json)."""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); R = "reels/2026-12-28-la-gran-evasion"; I = f"{R}/assets/hook/"
w = json.load(open(f"{A}/voiceover.words.json"))
def at(word, nth=0): return [x for x in w if x["word"].startswith(word)][nth]
s = lambda x: x["start"]; e = lambda x: x["end"]
raul1, ines1, tunel, wedge = s(at("Hay")), s(at("¿Y")), s(at("Toda")), s(at("Con"))
ines2, raul2, falta, app = s(at("¿Estamos")), s(at("Falta")), e(at("uno.")), s(at("¿Os"))
prop, alguien, fin_app = s(at("Proponed")), s(at("¡y")), e(at("alguien!"))
cta, fin_cta, cierre, salvo, postre = s(at("¡Crea")), e(at("es!")), s(at("Los")), s(at("salvo")), e(at("postre."))
r = lambda v: round(v, 3)
flan = falta + .5; lola = fin_app + .2; card = cta - .1; amigos = cierre - .15; plato = salvo - .15; bunker = ines2 - .45
APP = "reels/2026-12-23-propositos-2027/assets/app/partidas-abiertas-enero.png"
CARD, BTN = [32, 749, 748, 963], [306, 253, 636, 341]
def app_shot(a, b, rect, first=False):
    return {"src": APP, "start": a, "end": b, "screen": {"crop_y": [40, 40]}, "band": True, "cap_y": 1450,
            "spot": {"rect": rect, "from": a + (.25 if first else 0), "ramp": .25, "zoom": 1.0}}
def talk(open_, box, a, b): return {"src": I + open_, "box": box, "from": r(a - .03), "to": r(b)}
M, MO = I + "01c-mesa-boca-cerrada-montaje.png", "01-mesa.png"
B, BO = I + "04c-bunker-boca-cerrada-montaje.png", "04-bunker.png"
shots = [
 {"src": M, "start": 0, "end": raul1 - .12, "z": [1.0, 1.14], "focus": [.47, .5]},
 {"src": M, "talk": talk(MO, [380, 790, 585, 960], raul1, ines1 - .45), "start": raul1 - .12, "end": ines1 - .2,
  "z": [1.42, 1.5], "pan": [[.47, .47], [.47, .47]]},
 {"src": I + "02-servilleta.png", "crop": [.107, .2153, .8916, 1], "start": ines1 - .2, "end": tunel - .15,
  "z": [1.15, 1.15], "pan": [[.5, .435], [.5, .56]]},
 {"src": I + "03-tunel.png", "start": tunel - .15, "end": wedge - .1, "z": [1.4, 1.35], "pan": [[.36, .5], [.38, .5]]},
 {"src": I + "03-tunel.png", "start": wedge - .1, "end": wedge + .75, "z": [1.35, 1.35], "pan": [[.38, .5], [.63, .42]]},
 {"src": I + "03-tunel.png", "start": wedge + .75, "end": bunker, "z": [1.35, 1.4], "pan": [[.63, .42], [.64, .41]]},
 {"src": B, "talk": talk(BO, [212, 1058, 306, 1146], ines2, raul2 - .6), "start": bunker, "end": raul2 - .3, "z": [1.0, 1.04], "focus": [.5, .6]},
 {"src": B, "talk": talk(BO, [435, 1070, 575, 1178], raul2, falta), "start": raul2 - .3, "end": flan, "z": [1.4, 1.46], "pan": [[.52, .62], [.52, .62]]},
 {"src": I + "05-flan.png", "start": flan, "end": app - .1, "z": [1.0, 1.08], "focus": [.48, .6]},
 app_shot(app - .1, prop - .08, CARD, True), app_shot(prop - .08, alguien - .05, BTN), app_shot(alguien - .05, lola, CARD),
 {"src": I + "06-cuarta-jugadora.png", "start": lola, "end": card, "z": [1.0, 1.04], "focus": [.6, .55]},
 {"src": "brand/end-card/end-card.png", "start": card, "end": amigos, "z": [1.0, 1.0]},
 {"src": I + "06-cuarta-jugadora.png", "start": amigos, "end": plato, "z": [1.45, 1.52], "pan": [[.58, .655], [.58, .657]], "cap_y": 1505},
 {"src": I + "05b-plato-vacio.png", "start": plato, "end": r(postre + 1.9), "z": [1.0, 1.04], "focus": [.45, .6], "cap_y": 1170,
  "title": {"lines": ["¿QUIÉN SE QUEDA", "EN *TU* *GRUPO?*"], "y": 270, "size": 118, "from": r(postre + .2)}},
]
for x in shots: x["start"], x["end"] = r(x["start"]), r(x["end"])
tl = {"out": f"{R}/output/la-gran-evasion-v1.mp4", "voiceover": f"{R}/assets/voiceover.mp3", "words": f"{R}/assets/voiceover.words.json",
      "duration": shots[-1]["end"], "no_captions": [[r(card), r(amigos)]], "shots": shots}
json.dump(tl, open(f"{R}/timeline.json", "w"), ensure_ascii=False, indent=1)
for x in shots: print(x["start"], x["end"], x["src"].split("/")[-1])
