# Carrusel C2: Stableford explicado (por qué con hándicap 36 puedes ganar a un 6)

- Tipo: carousel (feed) · 1080×1350 · 8 slides
- Pilar: golf know-how con humor (4) + cómo funciona la app (2)
- Objetivo: **guardados y compartidos** (guía útil + «mándaselo al que dice que con hándicap no vale»)
- Estado: **v1 renderizada (2026-12-02), en revisión del owner.** Falta poner la foto de portada (`assets/cover.jpg`).

## Datos comprobados en la app (`javifdezsainz/golf-league`)
- Puntos Stableford = máx(0, 2 + par + golpes recibidos − golpes): doble bogey neto o peor 0 · bogey neto 1 · par neto 2 · birdie neto 3 · eagle neto 4 (`packages/scoring-engine/src/engine.ts`).
- Golpes recibidos: hándicap de juego (índice × Slope/113 + CR − Par) × **95 %** en Stableford, repartidos por el índice de dificultad de cada hoyo (`/modalidades`).
- **Ojo: en la liga el índice tiene un tope de 26,4.** Owner (2026-12-02): el ejemplo usa **36** (el hándicap de entrada; un 24 ya sabe cómo funciona) y la slide de la app lleva una nota honesta con el tope.
- Captura real `brand/app-screens/guia/resultado.webp` (datos demo, con fotos): pepe (hcp 22) gana con **36 puntos**; lola (hcp 12.1) queda 4.ª con 26. Prueba perfecta de la tesis.

## Slides (texto en `slides.json`)
1. **Portada**: «CON HÁNDICAP **36** PUEDES GANAR A UN HÁNDICAP 6» + caja lima «TE EXPLICAMOS CÓMO» (+ foto del owner).
2. **1/5 El Stableford en 10 segundos**: No cuentas golpes. Cuentas puntos. Gana quien suma más. Remate: «¿Un hoyo de terror? 0 puntos, recoges y al siguiente. Sin dramas.»
3. **2/5 La tabla (guárdala)**: doble bogey neto o peor 0 · bogey neto 1 · par neto 2 · birdie neto 3 · eagle neto 4. Remate: «Spoiler: con 2 puntos por hoyo ya vas fenomenal.»
4. **3/5 ¿Y qué es eso de «neto»?**: con hándicap 36, 2 golpes en cada hoyo; neto = tus golpes − los que recibes. Remate: «El hándicap no es una vergüenza. Es tu superpoder.»
5. **4/5 Hoyo 1, par 4, el más difícil**: Ana (36) hace 6, recibe 2 → neto 4 → 2 puntos. Luis (6) hace 5, recibe 1 → neto 4 → 2 puntos. Remate: «Un golpe más… y empate.»
6. **5/5 Al final de la vuelta (par 72)**: Ana 105 golpes → 39 puntos. Luis 82 → 32. Remate: «Gana Ana. Con 23 golpes más. 😏»
7. **App** (`resultado.webp`, con fotos): «En Bola Perdida, las cuentas las hace la app». Pone tus golpes de ventaja y suma los puntos hoyo a hoyo · pepe (hcp 22) gana con 36 puntos · **Índice máximo 26,4: según el campo, unos 28–30 golpes de ventaja.** Sticker GRATIS.
8. **CTA**: «Guárdalo y mándaselo al que dice que "con hándicap no vale" 👇» + comentario «@luis → toma, para que lo entiendas 😂» + logo + «Cada partida, un torneo.» + bolaperdida.es

Nota de cálculo: simplificación divulgativa (36 → 2 golpes por hoyo; sin el 95 % ni el slope, que se explican en la slide 7). Sin hoyos a 0 puntos, puntos = 36 − (neto − par): Ana 105 − 36 = 69 → 39; Luis 82 − 6 = 76 → 32. 28–30 golpes = índice 26,4 × slope 125–135 / 113 × 95 %.

## Caption (Instagram), borrador
📌 ¿CON HÁNDICAP 36 GANARLE A UN 6? SÍ. ASÍ FUNCIONA EL STABLEFORD

No es magia. Son matemáticas. 🤓
Cada hoyo da puntos, no golpes.
Tu hándicap te da ventaja.
Y el que juega mejor ese día… gana. Aunque haga 23 golpes más.

En Bola Perdida juegas partidas Stableford con golfistas de toda España, y la app calcula tus puntos hoyo a hoyo con tu hándicap.

Guárdalo para tu próxima partida y mándaselo al que dice que «con hándicap no vale». 😂

Cada partida, un torneo. Crea tu cuenta GRATIS: enlace en la bio.

#BolaPerdida #GolfAmateur #GolfEspaña #Stableford #Hándicap

## Caption (TikTok)
¿Con hándicap 36 ganarle a un 6? Así funciona el Stableford 🤓 #golf #golfamateur #golfespaña #bolaperdida

## Foto de portada
Generada por el owner en ChatGPT (2026-12-02): amateur con polo verde celebrando con la tarjeta y golfista joven de blanco mirándole al fondo; cielo limpio arriba. IA, sin personas reales. Guardar como `assets/cover.jpg` y añadir a la slide 1: `"bg": "posts/2026-12-02-stableford-explicado/assets/cover.jpg", "bgFade": "sky"`.

## Producción
- v1 (2026-12-02): 8 slides en `output/` con `node tools/carousel/render.js posts/2026-12-02-stableford-explicado/slides.json`. Portada solo gráfica hasta tener la foto.
