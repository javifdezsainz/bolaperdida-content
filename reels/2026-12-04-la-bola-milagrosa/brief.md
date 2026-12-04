# Reel: La bola milagrosa (formato B · sketch, piloto 1)

- Date: 2026-12-04
- Pillar: 1 · Humour / pain point
- Platform(s): Instagram Reels (primary)
- Target length: **~36 s** (formato B: 30–45 s, ver `ideas/formato-b-sketch.md`)
- Status: **discarded** (owner, 2026-12-04, after v1)
- Backlog: R8b (sustituye a R8 «La bola cambiada», descartada: cada uno juega su bola marcada, no se intercambian)

## Concept
Bola perdida en el rough, casi tres minutos buscando. Ana se da por vencida y se aleja; él, solo en el rough, mira de reojo… y saca la mano del bolsillo y deja caer la bola justo donde la buscaban del pantalón… «¡AQUÍ ESTÁ!», perfecta, como en la calle. Su compañera, impasible: «Qué suerte, ¿no?» «Mucha.» «La tuya llevaba dos puntos rojos.» «…Se habrán borrado.» Remate de la app, amable: en Stableford un hoyo de terror son 0 puntos, recoges y al siguiente. Sin milagros.

Tono: trampa reconocible por cualquier amateur (la «bola del bolsillo»), pero nos reímos **con** él: nadie le acusa, ella solo levanta una ceja. La app no «pilla» a nadie: quita la necesidad del milagro.

Realismo de golf: 3 minutos de búsqueda (regla real), bolas marcadas con rotulador para identificarlas (por eso «dos puntos rojos»), en Stableford se levanta la bola cuando ya no puntúas (mismo remate aprobado en el carrusel C2).

## Reparto: Los Severianos (recurrente del formato B)
- **Él** (~32 años): el protagonista del reel 4 «Sin cobertura» (delgado, barba corta oscura, gafas de pasta, polo azul celeste, pantalón gris, gorra blanca). Voz: casting en curso (Gaspar suena mayor).
- **Ana** (~35 años, coleta, visera; la marcadora de los reels 2–3). Voz **Marta**.
- Narrador Martin Osborne solo en el cierre (una frase + end card).

## Hook (first 1–2 s)
- Visual: los dos en el rough alto, removiendo la hierba con los palos.
- Texto en pantalla: un **cronómetro «2:51» que avanza hasta «3:00»** (esquina superior, dentro de zona segura; añade la regla de los 3 minutos, no repite la voz).
- Voz: él, desesperado: «Tiene que estar por aquí…»

## Script
Subtítulos tipo película (Barlow, pequeños, abajo dentro de zona segura, sin caja lima), solo cuando alguien habla. Silencios = música (suspense → épica → corte seco).

| Time | Visual | Voz | Texto en pantalla |
|---|---|---|---|
| 0–2.5 s | **Img 1** Rough alto, los dos buscando con los palos | Él: «Tiene que estar por aquí…» | cronómetro 2:51 → |
| 2.5–4.5 s | **Img 2** Ana se da la vuelta y se aleja hacia la calle, mirada de reojo, cara de póker | Ana: «Tres minutos.» | → 3:00 (parpadea) |
| 4.5–7.5 s | **Img 3** Él, solo en el rough, mira de reojo a Ana (de espaldas, a lo lejos); la mano entra despacio en el bolsillo | (música de suspense) | — |
| 7.5–10 s | **Img 4** Insert: la mano sale del bolsillo y deja caer la bola en la hierba (push-in lento) | (silencio, música) | — |
| 10–12.5 s | **Img 5** Él, eufórico, señala al suelo; Ana, a lo lejos, se gira | Él: «¡AQUÍ ESTÁ!» | — |
| 12.5–15 s | **Img 6** Insert épico: la bola blanquísima, posada perfecta sobre hierba cortita en mitad del rough, rayo de sol | (música épica) | — |
| 15–17.5 s | **Img 7** Ana, de vuelta, mira la bola, cara de póker absoluta | (silencio) | — |
| 17.5–19.5 s | **Img 7** push-in, ella levanta la mirada | Ana: «Qué suerte, ¿no?» | — |
| 19.5–21.5 s | **Img 8** Él, sonrisa enorme, pecho fuera | Él: «Mucha.» | — |
| 21.5–24.5 s | **Img 9** Ana, agachada, examina la bola de cerca sin tocarla | Ana: «La tuya llevaba dos puntos rojos.» | — |
| 24.5–28.5 s | **Img 10** Él, sonrisa congelada, una gota de sudor (pausa larga antes de hablar) | Él: «…Se habrán borrado.» | — |
| 28.5–32.5 s | **App** `tarjeta.webp` a pantalla completa (estática, `spot` en la puntuación del hoyo) | Narrador: «En Stableford, ¿un hoyo de terror? Cero puntos, recoges… y al siguiente. Sin milagros.» | (subtítulos) |
| 32.5–36 s | End card verde | Narrador: «Bola Perdida. ¡Cada partida, un torneo!» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |

**Líneas (eleven_v4, una por archivo con `tts.py --voice`, normalizar y unir; Gaspar +5 dB):**
- Gaspar: `[desperate, muttering] Tiene que estar por aquí…`
- Marta: `[deadpan, flat] Tres minutos.`
- Gaspar: `[euphoric, shouting] ¡AQUÍ ESTÁ!`
- Marta: `[deadpan, slowly] Qué suerte, ¿no?`
- Gaspar: `[proud, confident] Mucha.`
- Marta: `[deadpan] La tuya llevaba dos puntos rojos.`
- Gaspar: `[pause] [nervous, in disbelief] …Se habrán borrado.`
- Martin Osborne: `[playful] En Stableford, ¿un hoyo de terror? [deadpan] Cero puntos, recoges… y al siguiente. [pause] Sin milagros. [upbeat, energetic] Bola Perdida. [confident] ¡Cada partida, un torneo!`

Total ~45 palabras (formato B: hablan poco; el resto lo llevan las caras y la música).

## Assets needed
- [ ] 10 imágenes ChatGPT (owner) → `assets/hook/01-buscando.jpg` … `10-borrado.jpg` (prompts abajo)
- [ ] Voces ElevenLabs (Claude): Gaspar, Marta, Martin Osborne
- [ ] Pantalla app `brand/app-screens/guia/tarjeta.webp` + end card (Claude)
- [ ] Cronómetro 2:51→3:00 (Claude)

## Music / sound
Clave en el formato B: los silencios los llena la música. Tres tramos: **suspense** (3–10 s), **épica** (10–15 s), **corte seco a silencio** en «Qué suerte, ¿no?», ambiente de campo hasta el final. Como siempre, la música la añade el owner en CapCut (entrego VO + ambiente y una hoja con los tiempos de cada tramo); después `tools/duck_music.py check|fix`.

## Caption (draft; final en `post.md`)
Formato B: una línea irónica.
> Tres minutos buscando y aparece en mitad de la calle. Un milagro. 🙏⛳

(+ línea opcional «bolaperdida.es · enlace en la bio»; probamos sin llamada a la acción larga, ver la propuesta del formato B)

## Hashtags
#golf #golfamateur #golfespaña #humorgolf #bolaperdida #stableford

## CTA
- End card breve. UTM: `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=la-bola-milagrosa`

## Risks / rights
- Personajes IA (él del reel 4, Ana de los reels 2–3), sin parecido a personas reales. Sin campos, clubes ni marcas de bola (la bola sin logotipo).
- Tono: nadie le llama tramposo; el remate de la app es amable (aprobado en C2).

## ChatGPT image prompts
Una sola conversación. Adjuntar con el bloque 0 las referencias `reels/2026-12-02-sin-cobertura/assets/hook/01-sin-barras.jpg` (él) y `reels/2026-12-02-el-rey-de-su-grupo/assets/hook/05-tee-nuevos.jpg` (Ana).

### 0 · Personajes y estilo
> Vamos a crear una serie de 10 fotografías verticales (9:16) para un sketch de humor sobre golf amateur. Te adjunto dos imágenes de referencia: mantén a los personajes idénticos en todas.
> ÉL: el hombre de la primera imagen (unos 32 años, delgado, barba corta oscura, gafas de pasta, cara muy expresiva, polo de golf azul celeste, pantalón gris, gorra blanca). ANA: la mujer de la coleta de la segunda imagen (unos 35 años, coleta, visera). Misma cara y ropa, sin logotipos. Ninguno debe parecerse a ningún famoso ni persona real.
> ESTILO: fotograma de película de comedia, realista, objetivo 35 mm, poca profundidad de campo, color natural y cálido, grano sutil. Campo de golf en España (pinos, encinas). Caras de póker y expresiones contenidas (humor seco). Las bolas de golf, blancas y sin ningún logotipo ni texto. Sin texto, logotipos, marcas ni marcas de agua.
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### 1 · Buscando
> Imagen 1: rough muy alto y tupido junto a unos pinos. Él y Ana, inclinados, apartan la hierba con los palos buscando una bola, él con cara de desesperación, ella con desgana. Tercio superior despejado. Plano medio-largo.

### 2 · «Tres minutos»
> Imagen 2: Ana, con el palo al hombro, se ha dado por vencida: ya camina saliendo del rough hacia la calle, alejándose de él, y gira la cabeza para mirarle de reojo por encima del hombro con cara de póker total, sin sonreír, como diciendo «se acabó el tiempo». Detrás, desenfocado pero reconocible, él sigue agachado entre la hierba alta, buscando. Plano medio, tercio superior con cielo y pinos.

### 3 · La mano al bolsillo
> Imagen 3: él, solo de pie en medio del rough alto donde buscaban, mira de reojo por encima del hombro con aire sospechosamente inocente; a lo lejos, pequeña y desenfocada, Ana camina de espaldas hacia la calle. Su mano derecha entra despacio en el bolsillo del pantalón gris. Plano medio, luz lateral dorada.

### 4 · La mano (insert)
> Imagen 4: primer plano a la altura de la cadera, de lado: su mano derecha acaba de salir del bolsillo del pantalón gris y, con los dedos abriéndose disimuladamente junto al muslo, deja caer una bola de golf blanca sin logotipo hacia la hierba alta del rough. La bola en el aire, a medio camino del suelo. Se ve el polo azul celeste y el guante en la otra mano, sin cara. Muy poca profundidad de campo, luz dorada lateral, ambiente de suspense.

### 5 · «¡Aquí está!»
> Imagen 5: él, eufórico, en el rough alto señalando el suelo con todo el brazo extendido, boca abierta gritando de alegría, ojos como platos. Al fondo, pequeña y desenfocada en la calle, Ana se ha girado hacia él. Plano medio.

### 6 · La bola milagrosa (insert épico)
> Imagen 6: primer plano épico de una bola de golf blanquísima y sin logotipo, posada perfecta sobre un pequeño parche de hierba cortita, como si estuviera en la calle, rodeada de rough altísimo. Un rayo de sol la ilumina como algo sagrado, motas de luz en el aire. Cinematográfico.

### 7 · Ana mira la bola
> Imagen 7: Ana, que ha vuelto al rough, de pie mirando hacia abajo a la bola (fuera de plano), cara de póker absoluta, una ceja ligeramente levantada. Primer plano medio, cielo despejado arriba.

### 8 · «Mucha.»
> Imagen 8: él, sonrisa enorme de satisfacción, pecho fuera y barbilla alta, mirando a Ana. Primer plano medio.

### 9 · Dos puntos rojos (sin tocar la bola)
> Imagen 9: Ana agachada en cuclillas en el rough, con la cara muy cerca de la bola blanca que sigue en el suelo (no la toca), las manos apoyadas en las rodillas, examinándola con los ojos entrecerrados como un detective. La bola no tiene ninguna marca. Plano bajo a ras de hierba, primer plano de su cara con la bola en primer término.

### 10 · «Se habrán borrado»
> Imagen 10: él, sonrisa congelada y forzada, una gota de sudor en la sien, ojos desviados hacia un lado. Primer plano, mismo fondo que la imagen 8.

## Production notes
- 2026-12-04 · Owner approved the brief («ok»).
- 2026-12-04 · Voices v1: each line separately (`assets/vo-takes/`, eleven_v4), silence-trimmed and normalised to −16 LUFS (`assets/vo-takes/norm/`). Narrator's close came out at 10.4 s (planned 7.5 s) → reel ≈ 39 s, still inside the 30–45 s of format B. Listening preview with the planned gaps: `output/preview-voces.mp3`.
- 2026-12-04 · Owner: no protagonist of 50, cast around 30–40 → él = reel 4 protagonist (~32), Ana (~35) stays. Gaspar's voice sounds too old: casting of younger Spanish voices (`assets/vo-takes/casting/`: Dani, Antonio, Bernat). Gaspar takes 01/03/05/07 to be replaced.
- 2026-12-04 · Owner: it must be Ana who walks away, so he drops the ball right where they were searching (not somewhere else) → images 2, 3, 5, 7 rewritten.
- 2026-12-04 · `01-buscando.jpg` received (941×1672). Él matches reel 4 (glasses, short dark beard, light-blue polo, grey trousers, white cap), desperate grimace; Ana (visor, ponytail, **sleeveless white polo + navy skirt**: keep this outfit in the rest) with a bored «desgana» look. Pines, tall dry rough: very Spanish. Logo check (zoomed): cap, visor, polos, gloves, watch all plain. Top ~33 % sky/pines → stopwatch top-left inside the safe zone (y ≈ 270–380). Faces at y ≈ 40–45 %; film-style subtitle at y ≈ 1380–1480 sits on the grass. Edit: slow push-in toward his face.
- 2026-12-04 · `02-tres-minutos.jpg` received (941×1672). Ana matches img 1 (same face, visor, sleeveless polo, navy skirt), club on the shoulder, walking out of the rough onto the fairway, deadpan side-glance over her shoulder: exactly the beat. Él behind, out of focus, still bent over searching (same outfit). Logo check (zoomed): iron head, grip, glove, watch plain. Ana's face at y ≈ 32–37 % (clear of the top 250 px); stopwatch top-left over the pines/sky, not over her. Edit: slight push-in on her face for «Tres minutos.»
- 2026-12-04 · `03-bolsillo.jpg` received (941×1672). Él alone in the tall rough, hand deep in the trouser pocket, raised eyebrows, guilty side-glance toward camera (reads as «¿me ha visto alguien?», works for the deadpan tone even though he isn't looking at Ana). Ana far away, out of focus, seen from the back walking up the fairway (ponytail, same outfit): the beat is clear. Logo check (zoomed): cap, belt, glove, watch, club plain. His face at y ≈ 12–28 %: at 1080×1920 the cap starts around y ≈ 210 → frame it with a slight scale-down/offset so the face stays below 250 px. Edit: slow push-in toward the pocket (suspense).
- 2026-12-04 · Owner: the trouser-leg drop came out very strange in ChatGPT → image 4 is now the hand coming out of the pocket and dropping the ball into the rough.
- 2026-12-04 · `04-mano.jpg` received (941×1672). Hand just out of the pocket, fingers open, ball in mid-air over the rough; light-blue polo, grey trousers, belt, glove + watch on the other hand = continuity with img 3. Ball plain (no logo). Ball at y ≈ 62 %, inside the safe zone. Edit: very slow push-in; optional tiny downward drift (1–2 %) so the ball «falls».
- 2026-12-04 · `05-aqui-esta.jpg` received (941×1672). Euphoric shout + pointing, Ana far on the fairway (same outfit). **The ball sits at y ≈ 89 %, under the bottom platform UI** → edit: start on his face, then pan/zoom ×1.25 down toward finger + ball so the ball ends at y ≈ 70–75 %; subtitle «¡AQUÍ ESTÁ!» raised (~y 1300) or placed left so it doesn't cover the ball. No logos.
- 2026-12-04 · Owner: you can't just pick the ball up to look at it → image 9: Ana crouches and examines it up close without touching it.
- 2026-12-04 · `06-milagro.jpg` received (941×1672). Epic insert: pristine white ball, no logo or marks, on a small patch of short grass framed by tall rough, god-rays and floating specks from the top right. Ball at y ≈ 51 % (safe). Edit: slow push-in ×1.0→1.15 centred on the ball; music swell here.
- 2026-12-04 · `07-ana-mira-v1.jpg` received (941×1672). Great deadpan (looking down, hand on hip, low angle) and same outfit, but **Ana's face drifted**: she looks ~45 and different from imgs 1–2 (sharper features, other visor with dark underside), and the visor reaches y ≈ 10 % (top UI zone). Asked owner to regenerate with img 2 as face reference; v1 kept as fallback.
- 2026-12-04 · `08-mucha.jpg` received (941×1672). Él matches (glasses, beard, light-blue polo, grey trousers, white cap, glove + watch): huge proud smile, hands on hips, low angle = perfect «Mucha.». **The glove tab had a small dark oval emblem that could read as a real brand** → retouched out (original kept as `08-mucha-original.jpg`). Cap brim reaches y ≈ 8 % → in the edit scale/offset so the face (y ≈ 15–30 %) sits below the top 250 px. Edit: slow push-in toward the smile.
- 2026-12-04 · `09-puntos-rojos-v1.jpg` received (941×1672). Staging is right (crouched, hands on knees, squinting at the unmarked ball on the ground, not touching it; ball plain; glove plain). **Same face drift as 7 v1**: side-by-side with img 2 she reads ~45, other features, hoop earrings → asked owner to regenerate 7 and 9 in a fresh ChatGPT chat with img 2 as face reference. Framing note: ball at y ≈ 80 % (under the bottom UI) → in the edit zoom ×1.15 anchored top so the ball sits ≈ 72 %.
- 2026-12-04 · `10-borrado.jpg` received (941×1671). Él matches (glasses, beard, light-blue polo, white cap), frozen forced grin with side-eye = «…Se habrán borrado.» No sweat drop (not needed). Background pines/sky like img 8 (continuity). Logo check (zoomed): only illegible rivets on the glasses' hinge. Very tight close-up, cap reaches y ≈ 4 % → in the edit scale to ~0.9 on a blurred extension (or crop) so the eyes (y ≈ 27 %) sit well below the top 250 px. Edit: hold still (deadpan), tiny push-in at the end.
- 2026-12-04 · Owner: «no veo tanta diferencia, creo que vale así» → 7 and 9 v1 accepted as final (renamed `07-ana-mira.jpg`, `09-puntos-rojos.jpg`). All 10 images ready.
- 2026-12-04 · Owner: in one photo Ana wears the glove on the right hand (right-handed golfers wear it on the left) → `07-ana-mira.jpg` mirrored (glove now on her left hand; original kept as `07-ana-mira-original.jpg`). Checked the others: Ana's glove is on the left hand in 1, 2 and 9.
- 2026-12-04 · Owner chose **Dani** (`7QQzpAyzlKTVrRzQJmTE`, young Spanish male, «Hurried, Dynamic and Engaging») as his voice; Gaspar takes discarded.
- 2026-12-04 · v1 shown. Owner: «no me gusta, queda artificial, no es graciosa, sólo una persona haciendo trampas. Descartamos.» → discarded. Images kept in `assets/hook/` (cast reusable).
