# Reel: Perfil de búsqueda

- Date: 2026-12-20
- Pillar: 1 · Humour → core message «jugar acompañado» (+ 2 · app: partidas abiertas / de tu nivel)
- Platform(s): Instagram Reels (primary)
- Target length: **~27 s** (VO 27.2 s)
- Status: **ready** (owner approved final video + caption, 2026-12-20; for Monday's plan) · `output/perfil-de-busqueda-final.mov`
- **Visual style test:** first reel in **3D family-animation style** instead of photo-real stills (owner, 2026-12-20). Studios/franchises are never named in prompts or copy; only the style is described. Compare its retention with the photo-real reels (5.5–7 s avg watch).
- Backlog: R19

## Concept
Parodia de app de citas, pero para encontrar compañero de golf: un perfil con su foto y lo que busca («hándicap 20–25, madrugador, que no haga seis swings de práctica»), descartes de candidatos que fallan en lo que todo golfista reconoce, «¡match!» y primera «cita» en el tee del 1, con la incomodidad de una primera cita. Giro: en Bola Perdida es más fácil: buscas una partida de tu nivel, te apuntas y ya tienes con quién jugar.

Humor de reconocimiento (los seis swings de práctica, el hándicap «que dice tener», madrugar), nunca de burla. Tono: narrador con voz de anuncio romántico, muy serio, sobre cosas de golfista.

**Honestidad de producto:** la app **no** hace «match» ni tiene perfiles para buscar pareja de juego. La parodia es solo la parte de humor (pantallas inventadas, genéricas, sin parecerse a ninguna app real ni a su logo, colores o gesto característico); la parte de producto enseña lo real: partidas abiertas (con filtro, p. ej. «Hándicaps altos») y apuntarse.

## Hook (first 1–2 s)
- Visual: tarjeta de perfil a pantalla completa (diseño propio, estilo app de citas genérica): foto del protagonista sonriendo en el campo, «RUBÉN, 34» y debajo «Hándicap 22 · Madrugador».
- VO (narrador, tono de anuncio romántico): «Busco a alguien especial…»

## Script / voiceover
Narrador Martin Osborne (`eleven_v4`, stability 0.3), tono de anuncio romántico exagerado; Dani para Rubén en la cita.

| Time | Visual | Voiceover | On-screen text |
|---|---|---|---|
| 0–3 s | **Perfil** de Rubén (foto IA + nombre + «Hándicap 22 · Madrugador») | «[romantic, soft] Busco a alguien especial…» | (la tarjeta) |
| 3–6 s | Se despliega su «Busco»: líneas de la bio aparecen una a una | «Hándicap entre veinte y veinticinco. Que madrugue.» | BUSCO: HÁNDICAP 20–25 · QUE MADRUGUE |
| 6–9 s | **Candidata 1, Lucía** (haciendo swings de práctica) → desliza a la izquierda, ✕ rojo | «Que no haga seis swings de práctica…» | — |
| 9–12 s | **Candidato 2, Toni**: perfil «Hándicap 9» con su foto de pro (gafas de sol, pose de campeón) → pasa a su 2.ª foto: metido en el lago hasta las rodillas pescando bolas con el recogebolas → ✕ | «[sarcastic] …y que su hándicap sea el de verdad.» | HÁNDICAP 9 (DICE) |
| 12–14 s | Pantalla «¡ES UN MATCH!» con las dos fotos (Rubén + Irene) | «[euphoric] ¡Es un match!» | ¡ES UN MATCH! |
| 14–17 s | **Img** Primera cita: tee del 1, 8 de la mañana, Rubén e Irene se dan la mano, sonrisa incómoda, cada uno con su bolsa | Rubén (Dani): «[nervous] Hola… ¿Driver o hierro?» + medio segundo de silencio | — |
| 17–20.5 s | **App** Partidas abiertas (spot en las partidas) → Unirme: Jugadores (3/4) | «[upbeat] En Bola Perdida es más fácil: buscas una partida de tu nivel, te apuntas… y ya tienes con quién jugar.» | — |
| 20.5–23 s | End card | «Crea tu cuenta gratis en bolaperdida punto es…» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |
| 23–25 s | **Img** Rubén e Irene (y dos más) brindando en la terraza tras la vuelta, ya amigos | «¡y haz de cada partida un torneo!» | — |

**Texto VO (borrador para TTS):**
> Narrador: [romantic, soft] Busco a alguien especial… Hándicap entre veinte y veinticinco. Que madrugue. Que no haga seis swings de práctica… [sarcastic] y que su hándicap sea el de verdad. [euphoric] ¡Es un match!
> Rubén (Dani): [nervous] Hola… ¿Driver o hierro?
> Narrador: [upbeat] En Bola Perdida es más fácil: buscas una partida de tu nivel, te apuntas… y ya tienes con quién jugar. [upbeat, energetic] Crea tu cuenta gratis en bolaperdida punto es… [confident] ¡y haz de cada partida un torneo!

Notas de edición:
- Pantallas de perfil/match: diseño propio (HTML → PNG con Playwright, como `tools/chat-screen`), proporción iPhone, fuente del sistema iOS, tarjetas con esquinas redondeadas, ✕ / ♥ genéricos. Nada de logos, nombres, llama, colores ni tipografías de ninguna app de citas real.
- Deslizar = animación sencilla en el montaje (la tarjeta sale hacia la izquierda girando un poco, ✕ rojo).
- App real a pantalla completa con `spot` (learning 2026-12-02); banda oscura bajo captions.
- Safe zones: nada arriba de 250 px ni por debajo de 1520 px. Sin música (CapCut).

## ChatGPT image prompts (estilo animación 3D, v2: de cero, 2026-12-20)
Conversación **nueva** en ChatGPT: bloque 0 y luego cada imagen en orden. Si un personaje cambia: «Mantén exactamente el mismo personaje, cara, pelo y ropa que en la imagen anterior». Guardar en `assets/hook/` como `01-ruben.jpg`, `02-lucia.jpg`, `03a-toni-pro.jpg`, `03b-toni-lago.jpg`, `04-irene.jpg`, `05-primer-tee.jpg`, `06-terraza.jpg`. (Primera tanda, descartada: `assets/hook/descartadas-v1/`.)

### 0 · Estilo y personajes
> Vamos a crear una serie de 7 imágenes verticales (formato 9:16) para un reel de humor sobre golf amateur, todas en el mismo estilo y con los mismos personajes.
>
> ESTILO: animación 3D de película familiar moderna. Personajes estilizados, con la cabeza algo grande, ojos grandes y muy expresivos, gestos exagerados de comedia. Texturas suaves, iluminación cálida y cinematográfica, profundidad de campo, render de alta calidad. Personajes y diseño originales: que no se parezcan a ningún personaje de ninguna película ni serie existente, ni a personas reales. Campo de golf en España (pinos, encinas, lomas, cielo amplio). Sin texto, sin logotipos, sin marcas.
>
> PERSONAJES (siempre idénticos):
> - RUBÉN (protagonista): hombre de unos 34 años, pelo oscuro ondulado, barba corta poblada, sonrisa pícara enorme, gorra blanca, polo verde menta, pantalón gris, cinturón trenzado.
> - LUCÍA: mujer de unos 30 años, coleta pelirroja alta y voluminosa, pecas, visera blanca, polo amarillo, pantalón gris oscuro.
> - TONI: hombre de unos 38 años, cabeza afeitada, barba negra muy poblada, cejas gruesas, gorra beige, polo naranja.
> - IRENE: mujer de unos 31 años, pelo castaño rizado recogido en un moño despeinado, gafas de sol subidas en la cabeza, pecas, pendientes de aro pequeños, jersey crema con media cremallera sobre polo azul marino, pantalón oscuro.
>
> REGLAS DE GOLF: todos son diestros: llevan **un solo guante, en la mano izquierda**. En el green, nadie lleva guante.
>
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### 1 · Perfil de Rubén
> Imagen 1 (vertical 9:16): foto de perfil de Rubén, como la que se pondría en una app: plano medio de cintura para arriba, de pie en la calle de un campo de golf al amanecer, sonriendo a cámara con un hierro apoyado en el hombro (sujeto con la mano izquierda enguantada) y señalando a cámara con la otra mano, gesto de «soy buen partido». Luz dorada. Rubén en la mitad superior de la imagen; la mitad inferior, césped y fondo desenfocado.

### 2 · Lucía: los seis swings
> Imagen 2 (vertical 9:16): foto de perfil de Lucía en el tee de salida, de cuerpo entero con los pies bien apoyados en el mismo césped del tee. Su bola está en el tee en el suelo, a un paso delante de ella: Lucía hace un swing de práctica a un lado de la bola, sin pegarle. Cara de concentración seria y creíble (ceño un poco fruncido, labios apretados), nada de muecas ni lengua fuera. Estelas de movimiento suaves alrededor del palo, como si llevara muchísimos swings seguidos. Detrás, en el mismo tee, tres desconocidos esperando (no son Rubén, Toni ni Irene): una señora con sombrero de paja mirando el reloj, un chico con gorra hacia atrás bostezando y un señor con bigote y jersey de pico sentado en el carro con cara de resignación. Cámara a la altura de la cintura, plano general corto. Lucía en la mitad superior de la imagen.

### 3a · Toni: la foto del perfil
> Imagen 3a (vertical 9:16): foto de perfil de Toni posando como un jugador profesional: gafas de sol, mirada al horizonte, el driver apoyado en el hombro, pose de campeón muy estudiada, ropa impecable, en un tee con el campo perfecto detrás. Toni en la mitad superior de la imagen.

### 3b · Toni: la realidad
> Imagen 3b (vertical 9:16): el mismo Toni, misma ropa, metido en un lago del campo con el agua por las rodillas, el pantalón empapado, sacando bolas con un recogebolas de palo largo y un cubo lleno de bolas al lado; mira a cámara con una sonrisa forzada de «me has pillado». Toni en la mitad superior de la imagen.

### 4 · Perfil de Irene
> Imagen 4 (vertical 9:16): foto de perfil de Irene a primera hora de la mañana junto a la casa club (edificio de piedra con tejado de teja), con un café para llevar en una mano y la correa de su bolsa de palos al hombro, sonrisa simpática y algo tímida mirando a un lado, cielo rosado del amanecer. Irene en la mitad superior de la imagen.

### 5 · Primera cita en el tee del 1
> Imagen 5 (vertical 9:16): tee de salida del hoyo 1 a las 8 de la mañana. Rubén e Irene se dan la mano por primera vez, cada uno con su bolsa de palos al lado, con sonrisas nerviosas y forzadas, demasiado formales, como en una primera cita incómoda. Los dos en el mismo plano, muy juntos, plano medio. Niebla ligera en la calle detrás.

### 6 · Terraza (cierre)
> Imagen 6 (vertical 9:16): terraza de la casa club al final de la mañana, luz dorada. Rubén e Irene, ya como amigos de toda la vida, brindan con cañas de cerveza riéndose a carcajadas junto a dos compañeros nuevos: una mujer de unos 35 con melena corta y polo blanco, y un hombre de unos 45 con bigote y polo rojo. En la mesa, tarjetas de juego y gorras. Ambiente de buen rollo. Plano medio.

## Assets needed
- [ ] 7 imágenes ChatGPT (owner, estilo animación 3D, tanda v2): Rubén, Lucía, Toni pro, Toni lago, Irene, primera cita, terraza
- [ ] Pantallas de perfil y «match» (Claude, plantilla propia)
- [ ] App: `assets/app/partidas-abiertas.png` del reel anterior + `unirme.webp`
- [x] VO (Claude): Martin Osborne + Dani (Rubén) → `assets/voiceover.mp3` (27.2 s; takes in `assets/vo-takes/`, gain-matched to −16 LUFS, sample-exact stitch)

## Caption (draft; final copy goes to `post.md`)
💚 BUSCO COMPAÑERO DE GOLF

Hándicap 20–25. Madrugador. Que no haga seis swings de práctica. Y que su hándicap sea el de verdad. 😅

En Bola Perdida no hace falta deslizar: buscas una partida de tu nivel, te apuntas y ya tienes con quién jugar. En toda España, GRATIS.

👉 Crea tu cuenta en bolaperdida.es (enlace en la bio)

¿Qué pondrías tú en tu «busco»? 👇

Cada partida, un torneo.

## Hashtags
#BolaPerdida #GolfAmateur #GolfEspaña #HumorGolf

## CTA
- Principal: «Crea tu cuenta gratis en bolaperdida.es» + «Haz de cada partida un torneo».
- Engagement: «¿Qué pondrías tú en tu "busco"?»
- UTM: `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=perfil-de-busqueda`

## Risks / rights
- Parodia de un **género** (apps de citas), no de una app concreta: pantallas propias sin marcas, sin el icono de llama, sin sus colores; no se nombra ninguna app.
- Que no parezca que Bola Perdida tiene «match»: la parte de producto dice «buscas una partida… te apuntas», que es lo real.
- Personajes IA ~30–40, sin parecido con personas reales. Nombres ficticios (Rubén, Irene). El match es una chica (owner, 2026-12-20): el remate sigue siendo «compañera de juego» (terraza con el grupo, como amigos), sin giro romántico.
- Rigor golf: swings de práctica antes del golpe (real); guante en la mano izquierda del diestro; en el tee del 1 cada uno con su bolsa.

## Production notes
- 2026-12-20 · `01-ruben.jpg` received (941×1672). **Rubén reference (3D style)**: big-eyed stylised face, dark wavy hair under a white cap, full short beard, wide cheeky grin, mint polo, grey trousers, woven belt; glove on the **left** hand (holding the iron on his shoulder), pointing at camera with the right («soy buen partido»). Original design, no resemblance to a known character. Odd detail: his body ends at the grass line below the belt (as if standing in a dip): it falls under the profile card's name/bio panel, so it won't show. Face at y ≈ 10–30 %: the card crops the photo to the upper ~65 %.
- 2026-12-20 · `02-lucia-v1.jpg` received: Lucía is great (tongue out, frown, motion arcs = many practice swings; tee marker in front). **Two problems → asked the owner to regenerate**: (1) the three people waiting behind are our own cast (Álex with his glasses and gilet checking his watch, Toni yawning, Rubén sitting in the cart): it breaks the story, since Álex and Toni are other «candidates» and strangers; (2) she wears a glove on **both** hands (right-handed: only the left).
- 2026-12-20 · **Owner: the match is a woman** → Álex becomes **Irene** (~31, curly brown hair in a messy bun, round glasses, navy polo, grey gilet). Prompts 0, 4, 5, 6 updated; image 2 to be regenerated with strangers in the background (not Rubén, Irene or Toni) and one glove only.
- 2026-12-20 · `03-toni-v1-descartada.jpg` (Toni in an exploding bunker, thumbs up): **owner: «esta no se entiende»** — a bunker shot doesn't say «he lies about his handicap». New idea: the dating-app «photo vs reality» trope with two photos on his profile: 3a posing like a tour pro (claims «Hándicap 9»), 3b knee-deep in the lake fishing balls out with a ball retriever. The card flips from 3a to 3b on «el de verdad».
- 2026-12-20 · `04-irene.jpg` received (941×1672). **Irene reference (3D style)** differs a bit from the prompt and becomes the reference: curly brown hair in a messy bun, **sunglasses on her head (no round glasses)**, freckles, small hoop earrings, **cream quarter-zip jumper over a navy polo** (no gilet), dark trousers, black watch; takeaway coffee in her left hand, bag strap on her right shoulder; warm, slightly shy smile looking off to the side. Pink dawn sky, generic stone clubhouse with a clock. Logo check (zoomed): irons with faint pseudo-engraving, headcover with stripes only: nothing readable. Images 5 and 6 must keep this look.
- 2026-12-20 · `02-lucia.jpg` (regenerated) received: Lucía identical to v1; background now strangers (older woman in a straw hat checking her watch, young man in a backwards cap yawning, moustached man in a V-neck sitting in the cart): none of our cast. One glove only, on the hand at the butt of the grip = left hand: correct for a right-hander. Lucía at y ≈ 10–70 %: fits the card photo area; the waiting trio sits at y 40–70 %, visible above the name panel.
- 2026-12-20 · **Owner: start image generation from scratch** (same 3D style). First batch moved to `assets/hook/descartadas-v1/`. New prompt set v2 in a new ChatGPT conversation, with the four characters pinned down as they turned out (Irene with sunglasses on her head and cream jumper; Toni bald with a thick black beard) and the glove rule stated once in block 0.
- 2026-12-20 · v2 `01-ruben.jpg` received (941×1672). Same Rubén design as v1 (white cap, dark wavy hair, full short beard, huge cheeky grin, mint polo, grey trousers, woven belt), now full body down to the trousers (no more «sunk in the grass»). Iron on his left shoulder held with the **gloved left hand**, right hand pointing at camera. Stone pines at sunset: reads Spain. No logos (cap and glove plain). Face at y ≈ 5–30 %.
- 2026-12-20 · v2 `02-lucia` rejected by the owner (`descartadas-v1/02-lucia-v2-descartada.jpg`): **«los pies no están en la misma superficie de la bola»** (low camera: she seemed to stand on a raised step behind the teed ball) and **«muy ridículo con la lengua fuera»**. Prompt rewritten: full body, feet on the same tee grass, practice swing *beside* the ball (one step away), serious believable concentration, no grimace.
- 2026-12-20 · v2 `03a-toni-pro.jpg` and `03b-toni-lago.jpg` received (941×1672). Toni consistent across both (beige cap, sunglasses, thick black beard, orange polo, woven belt, beige trousers), glove on the left hand in both. 3a: smug champion pose, driver on the shoulder, hand on hip, lake far behind. 3b: knee-deep in the lake, soaked muddy trousers, ball retriever full of balls, bucket of balls on the bank, caught-out grin: the contrast reads at once. **3b glove tab carried a Nike-like swoosh** (and a faint mark on the cap) → removed in `03b-toni-lago-edit.jpg` (use this one). Note: 3b shows some dark hair under the cap (Toni is shaved in 3a); hardly visible.
- 2026-12-20 · v2 `02-lucia.jpg` (third try) received: full body, both feet on the tee grass, ball teed up a step in front of her (practice swing beside the ball), serious concentrated face, no grimace; strangers behind (straw-hat lady checking her watch, yawning young man in a backwards cap, moustached man in the cart). One glove, on the hand at the butt of the grip (left). Shoes and glove cuff: faint pseudo-marks, nothing readable.
- 2026-12-20 · v2 `04-irene.jpg` received (941×1672). Same Irene as the first batch (curly bun, sunglasses on her head, freckles, hoops, cream quarter-zip over navy polo, dark trousers); coffee in her right hand, bag strap held with the **gloved left hand**; side glance with a shy smile; stone clubhouse with tiled roof and stone pines at a pink dawn. Logo check (zoomed): iron face and glove tab carry AI pseudo-marks (no real brand, unreadable at reel size); bag with plain trims and a towel. Face at y ≈ 10–30 %.
- 2026-12-20 · v2 `05-primer-tee.jpg` received (941×1672). Rubén and Irene consistent with their profiles; right-hand handshake (bare hands), each wearing **one glove on the left hand**, bags beside them; both with wide forced smiles and side glances: awkward first date. Misty dawn, a wooden tee sign «1» and a tee marker: reads «tee del 1». Logo check (zoomed): Irene's glove tab has an AI scribble (no real brand); cap, polos and bags plain. Faces at y ≈ 10–35 %.
- 2026-12-20 · v2 `06-terraza.jpg` received: Rubén and Irene laughing and toasting with the two new partners (short-haired woman in white polo, moustached man in red polo), scorecards with pencils, caps and nuts on the table, stone clubhouse. No logos. Used as the closing shot.
