# Reel: He ganado yo (Stableford)

- Date: 2026-12-20
- Pillar: 3 · Know-how (Stableford) con humor → mensaje central «con tu hándicap compites contra cualquiera» (+ 2 · app: las cuentas las hace la app)
- Platform(s): Instagram Reels (primary)
- Target length: **~22–25 s** (diálogo corto: el formato que mejor retiene, learning 2026-12-14)
- Status: **in production** (owner approved the script 2026-12-20: «ok»; tercer reel listo para el plan, no cuenta para el del lunes 21 porque ya hay dos)
- Backlog: R25

## Concept
Dos amigos en la terraza del hoyo 19. Luis (hándicap 6) presume de su 82. Ana (hándicap 36) dice «105» sin inmutarse. Luis da la partida por ganada… hasta que Ana le gira la tarjeta: **39 puntos Stableford contra 32**. Explicación en 2 frases, la app hace las cuentas, cierre.

Versión reel del carrusel C2 «Stableford explicado» (aprobado, aún sin publicar): **mismos números** (Ana 105 → 39 pts, Luis 82 → 32 pts, par 72), así que los dos se refuerzan. Nos reímos de la cara de Luis, no de nadie: el que «pierde» es el que no conocía el Stableford.

## Hook (first 1–2 s)
- Visual: terraza del 19, Ana con media sonrisa pícara y la tarjeta doblada en la mano; Luis a su lado, sin enterarse.
- VO desde el fotograma 1 (Ana): «Hice veintitrés golpes más que él… y le gané.» Las captions son el texto del hook (learning 2026-12-02).

## Script / voiceover
Ana = **Marta** · Luis = **Dani** · Narrador = **Martin Osborne**. `eleven_v4`, stability 0.3. Cada toma por separado, igualada en LUFS y unida sample a sample (learning 2026-12-20).

| Time | Visual | Voiceover | On-screen text |
|---|---|---|---|
| 0–3.5 s | **Img 1** Terraza, Ana pícara con la tarjeta, Luis al lado sin enterarse (push-in a Ana) | Ana: «Hice veintitrés golpes más que él… y le gané.» | captions |
| 3.5–6 s | **Img 2** Luis echado hacia atrás, presumiendo con su tarjeta en alto | Luis: «Ochenta y dos. Vuelta seria.» | captions |
| 6–8.5 s | **Img 3** Ana encoge los hombros, tranquila; Luis sonríe de suficiencia (pan de Ana a Luis) | Ana: «Ciento cinco.» · Luis: «Pues ya está.» | captions |
| 8.5–12 s | **Img 4** Ana le acerca su tarjeta por la mesa y da un toquecito con el dedo; Luis inclinado, ojos como platos | Luis: «…¿Treinta y nueve puntos?» + **1 s de silencio** con su cara | tag: **ANA 39 PTS · LUIS 32 PTS** |
| 12–15.5 s | **Tabla Stableford** (tarjeta 9:16 de marca: par neto = 2, bogey neto = 1, birdie neto = 3…) | Narrador: «Stableford: no cuentas golpes, cuentas puntos. Y tu hándicap te da golpes de ventaja.» | la tabla |
| 15.5–18 s | **App** Resultado (pantalla real, demo), `spot` en los puntos del ganador | Narrador: «En Bola Perdida, las cuentas las hace la app.» | — |
| 18–20.5 s | End card verde | «Crea tu cuenta gratis en bolaperdida punto es…» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |
| 20.5–23 s | **Img 5** Ana, Luis y dos amigos brindando y riéndose en la terraza; Luis señala a Ana («revancha») | «¡Y haz de cada partida un torneo!» | — |

**Texto VO (para TTS, una toma por línea):**
> 1 Ana: [amused, smug] Hice veintitrés golpes más que él… [pause] [proud] y le gané.
> 2 Luis: [smug, confident] Ochenta y dos. [satisfied] Vuelta seria.
> 3 Ana: [casual, unbothered] Ciento cinco.
> 4 Luis: [smug] Pues ya está.
> 5 Luis: [in disbelief] …¿Treinta y nueve puntos?
> 6 Narrador: [upbeat] Stableford: no cuentas golpes, cuentas puntos. [confident] Y tu hándicap te da golpes de ventaja. [warm] En Bola Perdida, las cuentas las hace la app. [upbeat, energetic] Crea tu cuenta gratis en bolaperdida punto es… [confident] ¡y haz de cada partida un torneo!

Notas de edición:
- Ningún plano > ~3.5 s; la explicación entra antes de los 12 s y la app antes de los 16 s.
- Dar tiempo al gag (learning 2026-12-20): 1 s de silencio con la cara de Luis tras «¿Treinta y nueve puntos?» antes del narrador.
- La tabla: misma tabla que la diapositiva 2 del carrusel C2, en formato 9:16 con `tools/carousel/` (texto de lectura ≥ 48 px).
- Pantalla de la app en proporción iPhone, estática, con `spot` en los puntos (learning 2026-12-02); banda oscura bajo las captions.
- Safe zones: nada arriba de 250 px ni por debajo de 1520 px.
- Sin música (la añade el owner en CapCut).

## Rigor golfístico (learnings 2026-12-04)
- Cuentas (simplificación aprobada por el owner en C2): par 72, hándicap 36 → 36 golpes de ventaja; Ana 105 − 36 = 69 neto → 39 pts; Luis 82 − 6 = 76 neto → 32 pts. Sin el 95 %, slope ni el tope de liga de 26,4 («lía mucho el tema», owner 2026-12-02). El VO no dice cuántos golpes recibe cada uno, solo «golpes de ventaja».
- Tabla Stableford estándar: doble bogey neto o peor 0, bogey neto 1, par neto 2, birdie neto 3, eagle neto 4.
- En la terraza: ropa de golf, gorras/viseras, sin guantes puestos; tarjetas de papel normales (sin texto legible: los números van en el rótulo del edit).

## ChatGPT image prompts
Una sola conversación en ChatGPT: bloque 0 y luego cada imagen. Si cambia la cara: «Mantén exactamente la misma cara, pelo y ropa que en la imagen anterior». Guardar en `assets/hook/` como `01-hook.jpg`, `02-luis-82.jpg`, `03-ana-105.jpg`, `04-tarjeta.jpg`, `05-revancha.jpg`.

### 0 · Personajes y estilo
> Vamos a crear una serie de 5 fotografías verticales (formato 9:16) para un reel de humor sobre golf amateur. Mantén a los personajes idénticos en todas.
>
> ANA: mujer española de unos 33 años, golfista amateur que está empezando, melena castaña recogida en una coleta, visera blanca, polo de golf azul cielo, chaleco fino blanco. Mirada pícara, muy expresiva.
>
> LUIS: hombre español de unos 36 años, buen jugador y algo creído, pelo moreno corto bien peinado, barba corta arreglada, polo de golf azul marino, jersey gris anudado a los hombros, reloj deportivo. Sin guante.
>
> AMIGOS (solo imagen 5): un hombre de unos 30 con gorra verde y una mujer de unos 38 con pelo corto rubio.
>
> Ninguno debe parecerse a ningún famoso ni persona real.
>
> ESCENARIO: terraza de la casa club de un campo de golf en España a última hora de la tarde (luz dorada), mesa de madera, dos cañas de cerveza, un par de tarjetas de golf de papel y un lápiz pequeño de golf; al fondo, el green del 18 y pinos.
>
> ESTILO: fotografía realista y cinematográfica, como un fotograma de película, objetivo 35 mm, poca profundidad de campo, color natural y cálido, grano sutil. Expresiones claras pero creíbles, tono de comedia. Sin texto legible (las tarjetas sin números legibles), sin logotipos, sin marcas (tampoco en ropa ni zapatillas), sin marcas de agua.
>
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### 1 · Hook: «y le gané»
> Imagen 1 (vertical 9:16): en la terraza, Ana sentada en primer plano mira a cámara de reojo con media sonrisa pícara, de «tengo un secreto», sujetando su tarjeta de golf doblada entre dos dedos. A su lado, en el mismo plano y muy cerca, Luis mira hacia el campo, relajado y sin enterarse de nada. Plano medio de los dos. Deja el tercio superior con el fondo (campo y cielo).

### 2 · Luis: «Ochenta y dos»
> Imagen 2 (vertical 9:16): misma terraza. Luis, echado hacia atrás en la silla, levanta su tarjeta con una mano y sonrisa de suficiencia, presumiendo, como quien enseña un trofeo. Ana, a su lado en el mismo plano, le mira mientras da un sorbo a su caña, tranquila. Plano medio.

### 3 · Ana: «Ciento cinco»
> Imagen 3 (vertical 9:16): misma terraza. Ana encoge los hombros con las palmas hacia arriba, sincera y despreocupada. Luis, a su lado y en el mismo plano, sonríe de medio lado con condescendencia, convencido de que ha ganado. Plano medio de los dos.

### 4 · La tarjeta
> Imagen 4 (vertical 9:16): misma terraza, plano algo más cerrado. Ana desliza su tarjeta por la mesa hacia Luis y da un toquecito con el dedo sobre ella, con una sonrisa de triunfo contenida. Luis, inclinado sobre la mesa, mira la tarjeta con los ojos como platos y la boca entreabierta, totalmente incrédulo. Los dos en el mismo plano, muy juntos. Tarjeta sin números legibles.

### 5 · Revancha (cierre)
> Imagen 5 (vertical 9:16): misma terraza, luz dorada. Ana, Luis y dos amigos (el chico de la gorra verde y la mujer rubia de pelo corto) brindan con las cañas, riéndose a carcajadas. Luis señala a Ana con el dedo, riéndose, en plan «el sábado, revancha». Ambiente de buen rollo. Plano medio-general.

## Assets needed
- [ ] 5 imágenes ChatGPT (owner) → `assets/hook/01-hook.jpg` … `05-revancha.jpg`
- [ ] Tabla Stableford 9:16 (Claude, `tools/carousel/`)
- [ ] Pantalla real de Resultado (Claude): `brand/app-screens/guia/resultado.webp`, `spot` en los puntos del ganador
- [ ] VO (Claude): Marta + Dani + Martin Osborne → `assets/voiceover.mp3`
- [ ] End card (Claude)

## Caption (draft; final copy goes to `post.md`)
🏌️‍♀️ HIZO 23 GOLPES MÁS… Y GANÓ.

Luis: 82. Ana: 105. Y la tarjeta dice 39 puntos contra 32. 😏

Es el Stableford: no cuentas golpes, cuentas puntos. Tu hándicap te da golpes de ventaja, así que compites de tú a tú con cualquiera.

En Bola Perdida las cuentas las hace la app: tú solo juega.

👉 Crea tu cuenta gratis en bolaperdida.es (enlace en la bio)

¿Quién de tu grupo dice todavía que «con hándicap no vale»? Etiquétalo 👇

Cada partida, un torneo.

## Hashtags
#BolaPerdida #GolfAmateur #GolfEspaña #Stableford #Hándicap

## CTA
- Principal: «Crea tu cuenta gratis en bolaperdida.es» + «Haz de cada partida un torneo».
- Engagement de un toque: etiquetar a un amigo (learning 2026-12-07).
- UTM: `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=he-ganado-yo`

## Risks / rights
- Personajes IA sin parecido a personas reales; sin campos, marcas ni logotipos identificables (revisar zapatillas, learning 2026-12-20).
- Solapa con el carrusel C2 (mismo ejemplo): es intencionado; conviene publicarlos en semanas cercanas, reel primero.
