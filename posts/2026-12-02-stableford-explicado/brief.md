# Carrusel C2: Stableford explicado (por qué con hándicap 24 puedes ganar a un 6)

- Tipo: carousel (feed) · 1080×1350 · 8 slides
- Pilar: golf know-how con humor (4) + cómo funciona la app (2)
- Objetivo: **guardados y compartidos** (guía útil + «mándaselo al que dice que con hándicap no vale»)
- Estado: **borrador v0 (2026-12-02), pendiente de OK del owner al texto**

## Datos comprobados en la app (`javifdezsainz/golf-league`)
- Puntos Stableford = máx(0, 2 + par + golpes recibidos − golpes): doble bogey neto o peor 0 · bogey neto 1 · par neto 2 · birdie neto 3 · eagle neto 4 (`packages/scoring-engine/src/engine.ts`).
- Golpes recibidos: hándicap de juego (índice × Slope/113 + CR − Par) × **95 %** en Stableford, repartidos por el índice de dificultad de cada hoyo (`/modalidades`).
- **Ojo: en la liga el índice tiene un tope de 26,4.** Por eso el ejemplo NO usa «hándicap 28» (la idea original del backlog): un 28 juega como 26,4. Usamos **24 vs 6**.
- Captura real `brand/app-screens/guia/resultado.webp` (datos demo, con fotos): pepe (hcp 22) gana con **36 puntos**; lola (hcp 12.1) queda 4.ª con 26. Prueba perfecta de la tesis.

## Slides
1. **Portada**: «CON HÁNDICAP 24 PUEDES GANAR A UN HÁNDICAP 6» + caja lima «[[TE EXPLICAMOS CÓMO]]». (Foto opcional, ver abajo.)
2. **El Stableford en 10 segundos**: «No cuentas golpes. Cuentas **puntos**. Gana quien suma más.» Remate: «¿Un hoyo de terror? 0 puntos, recoges y al siguiente. Sin dramas.»
3. **La tabla** (guárdala): Doble bogey neto o peor → 0 · Bogey neto → 1 · Par neto → 2 · Birdie neto → 3 · Eagle neto → 4. Remate: «Spoiler: con 2 puntos por hoyo ya vas fenomenal.»
4. **¿Y qué es eso de «neto»?**: «Tu hándicap te da golpes de ventaja. Con hándicap de juego 24: 1 golpe en cada hoyo y 2 en los 6 más difíciles. Neto = tus golpes − los que recibes.» Remate: «El hándicap no es una vergüenza. Es tu superpoder.»
5. **Ejemplo: hoyo 1, par 4, el más difícil**: «Ana (juego 24) hace 6. Recibe 2 → neto 4 → **2 puntos**. Luis (juego 6) hace 5. Recibe 1 → neto 4 → **2 puntos**.» Remate: «Un golpe más… y empate.»
6. **Al final de la vuelta (par 72)**: «Ana: 95 golpes → **37 puntos**. Luis: 82 golpes → **32 puntos**.» Remate: «Gana Ana. Con 13 golpes más. 😏»
7. **App**: «EN BOLA PERDIDA, LAS CUENTAS LAS HACE LA APP» · Pone tus golpes de ventaja hoyo a hoyo y suma los puntos mientras apuntáis la tarjeta tú y tu marcador. Aquí, pepe (hcp 22) gana la partida con 36 puntos. Sticker «GRATIS». Captura `resultado.webp`.
8. **CTA**: «GUÁRDALO PARA TU PRÓXIMA PARTIDA 📌… Y MÁNDASELO AL QUE DICE QUE "CON HÁNDICAP NO VALE"» + ejemplo de comentario «@luis → toma, para que lo entiendas 😂» + logo + «Cada partida, un torneo.» + bolaperdida.es

Nota de cálculo (slide 6): sin hoyos a 0 puntos, puntos = 36 − (neto − par). Ana 95 − 24 = 71 neto → 37. Luis 82 − 6 = 76 neto → 32.

## Caption (Instagram), borrador
📌 ¿CON HÁNDICAP 24 GANARLE A UN 6? SÍ. ASÍ FUNCIONA EL STABLEFORD

No es magia. Son matemáticas. 🤓
Cada hoyo da puntos, no golpes.
Tu hándicap te da ventaja.
Y el que juega mejor ese día… gana. Aunque haga 13 golpes más.

En Bola Perdida juegas partidas Stableford con golfistas de toda España, y la app calcula tus puntos hoyo a hoyo con tu hándicap.

Guárdalo para tu próxima partida y mándaselo al que dice que «con hándicap no vale». 😂

Cada partida, un torneo. Crea tu cuenta GRATIS: enlace en la bio.

#BolaPerdida #GolfAmateur #GolfEspaña #Stableford #Hándicap

## Caption (TikTok)
¿Con hándicap 24 ganarle a un 6? Así funciona el Stableford 🤓 #golf #golfamateur #golfespaña #bolaperdida
