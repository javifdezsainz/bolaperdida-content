# Reel: Tres minutos

- Date: 2026-12-30
- Pillar: 1 · Humour → core message «jugar acompañado» (+ 2 · app: partidas abiertas)
- Platform(s): Instagram Reels (primary)
- Target length: ~30 s
- Status: v1 montada (2026-12-30), a la espera del OK del owner al vídeo y al texto · `output/tres-minutos-v1.mp4`
- Backlog: R35
- Fecha: sin decidir, sin caducidad.

## Concept
Cuatro amigos buscan una bola blanca entre muchas iguales. Cuatro situaciones de la búsqueda, dos viñetas por página, cada página con su remate. La bola no aparece; el grupo, sí.

## Hook (first 1–2 s)
Primera viñeta ya dibujada en el primer fotograma: Él acaba de pegar, los cuatro siguen la bola. «¿Dónde ha caído?»

## Script
Sin voz en las páginas de cómic (owner, 2026-12-30: «3-4 situaciones sin voz en off en tipo cómic con un par de viñetas por página»). El narrador solo habla en la app y la tarjeta final (lectura de Claude, por confirmar).

| Time | Página | Viñeta de arriba | Viñeta de abajo (remate) |
|---|---|---|---|
| 0–5 s | **P1** El vuelo | Él, tras el golpe: «¿Dónde ha caído?» | Los cuatro señalan, cada uno a un lado: «¡Por ahí!» |
| 5–10 s | **P2** La bola | El alto: «¿De qué color era?» · Él: «Blanca.» (siete bolas iguales en el suelo) | Primer plano de doce bolas idénticas, sin texto |
| 10–16 s | **P3** | El alto: «¿Tiraste una provisional?» · Él: «¿Para qué? Ahí la encuentro seguro.» (frase del owner) | Los otros tres miran al lector en silencio, sin bocadillo |
| 16–22 s | **P4** | El de la barba, mirando el reloj: «Tres minutos. Se acabó.» · Él: «Era nueva.» | Los cuatro cabizbajos, gorras en el pecho, ante la brizna: «Un minuto de silencio.» |
| 22–29 s | App → end card | Narrador (Martin Osborne): «En Bola Perdida vas a perder bolas. Pero no las buscarás solo. ¡Crea tu cuenta gratis en bolaperdida punto es!» | |
| 29–32 s | **P5** Remate, una viñeta | Los cuatro se alejan de espaldas; en primer término la bola asoma tras la brizna: «¿Ya se han ido?» | |

## Estilo visual
Humor gráfico de prensa: plumilla fina y suelta, blanco y negro puro, fondo casi vacío, caras expresivas. Papel blanco (no crema). El único color es el lima, al llegar a la app. No nombrar autores ni obras en prompts ni textos. Personajes: los de `assets/hook/v1-buscando.png` (Él, el alto, ella, el de la barba).
Páginas con `tools/comic_page.py`, bocadillos en Patrick Hand.

## Rigor golfístico
- Tres minutos de búsqueda: es el máximo de las reglas (18.2a).
- Cuatro jugadores. Guante en la mano izquierda. Palos apoyados o en el suelo, sin swings.

## Assets needed
- [x] P1 y P2: 4 imágenes en `assets/hook/`, páginas en `assets/page1.json` y `page2.json`
- [x] P3: 2 imágenes, `assets/page3.json`
- [x] P4: 2 imágenes, `assets/page4.json`
- [x] Última viñeta (`assets/page5.json`)
- [x] VO (toma b), captura de la app (sábado 16 de enero), efectos: golpe, paso de hoja y grillos. Montaje: `assets/build.py`

## Music / sound
Sin música en la entrega (CapCut).

## ChatGPT image prompts
**Sustituidos (2026-12-30)** por los que se pasaron al owner en el chat del proyecto: vestuario fijo, un guante por persona, palos y bolsa, los cuatro en todas las viñetas y la de abajo como continuación de la de arriba. Orden en P3 y P4, de izquierda a derecha: el de la barba, ella, el alto, Él. En P3 abajo, los tres miran a Él, que sigue sonriendo. Los de abajo quedan como referencia.

**Imagen 1 · Señalan** (página 2, abajo) · DESCARTADO por el owner, ver feedback.md
```
Usa la imagen de los cuatro amigos como referencia de estilo y personajes para toda la serie: los mismos cuatro, idénticos en cara, pelo, ropa y proporciones, y la misma línea de plumilla negra, fina y suelta. Solo blanco y negro, sin grises, sobre papel blanco liso. Fondo casi vacío: el suelo es una sola línea con alguna brizna de hierba. Personajes en los dos tercios inferiores y tercio superior en blanco. Formato horizontal 3:2. Sin texto, sin bocadillos, sin marco, sin logotipos, sin firma. Sin palos de golf.

ESCENA: los cuatro de pie, de cuerpo entero, muy juntos, señalando a la vez con el brazo estirado, cada uno en una dirección distinta y totalmente convencido. El bajito de la visera señala a la izquierda. El alto de las gafas señala hacia arriba. La chica de los rizos señala a la derecha. El de la barba señala al suelo, delante de él. Nadie mira a los demás. Cada personaje tiene exactamente dos brazos y los brazos no se tapan entre sí.
```

**Imagen 2 · La provisional** (página 3, arriba)
```
Mismo estilo, mismos personajes y mismas normas. Horizontal 3:2, tercio superior en blanco.

ESCENA: solo dos personajes, de cuerpo entero. A la izquierda, el alto de las gafas, inclinado hacia el bajito, con una ceja levantada y la palma de la mano hacia arriba, preguntándole algo. A la derecha, el bajito de la visera, con el pecho hinchado, los ojos cerrados, una gran sonrisa de confianza y una mano quitándole importancia. No hay ninguna bola.
```

**Imagen 3 · El silencio** (página 3, abajo)
```
Mismo estilo, mismos personajes y mismas normas, pero aquí SIN espacio en blanco arriba: los personajes llenan la viñeta. Horizontal 3:2.

ESCENA: plano medio, de cintura para arriba, de tres personajes hombro con hombro, de frente: el alto de las gafas, la chica de los rizos y el de la barba. Los tres miran fijamente al lector, en silencio, completamente inexpresivos: ojos muy abiertos con pupilas pequeñas, párpados algo caídos, boca en una línea recta. Los brazos, caídos. El bajito de la visera no aparece. El humor está en que los tres tienen exactamente la misma cara.
```

**Imagen 4 · El reloj** (página 4, arriba)
```
Mismo estilo, mismos personajes y mismas normas. Horizontal 3:2, tercio superior en blanco.

ESCENA: solo dos personajes, de cuerpo entero. A la izquierda, el de la barba, muy serio, con el antebrazo levantado, mirando su reloj de pulsera como un árbitro. A la derecha, el bajito de la visera, hundido, con los hombros caídos y las manos colgando, mirando al suelo con ojos de pena y el labio temblando.
```

**Imagen 5 · Minuto de silencio** (página 4, abajo)
```
Mismo estilo, mismos personajes y mismas normas. Horizontal 3:2, tercio superior en blanco.

ESCENA: los cuatro de pie, de cuerpo entero, en semicírculo alrededor de una única brizna de hierba en el centro, como en una ceremonia muy solemne. Todos con la cabeza agachada y los ojos cerrados. El bajito sostiene su visera contra el pecho y le cae una lágrima. El de la barba sostiene su gorra contra el pecho; está calvo. El alto y la chica de los rizos tienen las manos juntas delante. No hay ninguna bola.
```

**Imagen 6 · Se van** (la última viñeta)
```
Mismo estilo, mismos personajes y mismas normas. Horizontal 3:2, tercio superior en blanco.

ESCENA: al fondo, pequeños, a la izquierda, los cuatro amigos se alejan caminando de espaldas, juntos; el de la barba lleva el brazo por encima de los hombros del bajito. En primer término, grande, a la derecha, una mata de hierba, y detrás de ella asoma una bola de golf blanca con hoyuelos. La bola tiene solo dos ojos pequeños, sin boca, brazos ni piernas, y mira de reojo hacia los que se van, con cautela, como quien está escondido.
```
