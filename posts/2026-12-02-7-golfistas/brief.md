# Carrusel C1: Los 7 golfistas que te encuentras en cualquier partida

- Tipo: carousel (feed) · 1080×1350 · 10 slides
- Pilar: humor amateur
- Estado: **aprobado por el owner (v3, 2026-12-02)**, listo para publicar. Publica el owner: subir `output/01.png … 10.png` en orden (no la contact sheet) con el caption de abajo.

## Slides
1. **Portada**: «LOS 7 GOLFISTAS QUE TE ENCUENTRAS EN CUALQUIER PARTIDA» + caja lima «¿CUÁL ERES TÚ?»
2. **1 · EL CONTABLE CREATIVO**: «¿Un 7? No, no, un 5. El del agua no cuenta, que había viento.»
3. **2 · EL DEL SWING DE PRÁCTICA INFINITO**: Cinco swings de prueba, perfectos. El de verdad… otra historia. Y el grupo de detrás, esperando.
4. **3 · EL BUSCADOR PROFESIONAL**: «Dadme dos minutos, que la he visto caer aquí.» Diez minutos después sigue entre las zarzas.
5. **4 · EL QUE TIENE UNA EXCUSA PARA CADA HOYO**: El viento, el green recién pinchado, las zapatillas nuevas… y el pájaro que cantó en su backswing.
6. **5 · EL DE «ESTA LA DEJO»**: Bola a metro y medio: «Esta me la das, ¿no?». Y la recoge antes de que contestes.
7. **6 · EL COMENTARISTA DE LA TELE**: Narra cada golpe del grupo como si fuera el Open. Incluidos los tuyos. Sobre todo los malos.
8. **7 · EL QUE JUEGA SIEMPRE SOLO**: Golpes espectaculares que nadie ve. Partidas que no cuentan para nada.
9. **Remate**: «En Bola Perdida juegas con todos ellos… y la tarjeta la apuntáis los dos: tú y tu marcador.» Encuentra partida y compite con tu hándicap. GRATIS. (captura real de la tarjeta)
10. **CTA**: «ETIQUETA A TU AMIGO Y DINOS QUÉ TIPO ES 👇» + ejemplo «@pepe → el 3. Sin ninguna duda.» + logo + «Cada partida, un torneo.» + bolaperdida.es

## Caption (Instagram)
⛳ LOS 7 GOLFISTAS QUE TE ENCUENTRAS EN CUALQUIER PARTIDA

Todos tenemos uno en el grupo. Algunos, los siete. 😅

¿El contable creativo? ¿El buscador profesional? ¿El de «esta me la das»?

En Bola Perdida juegas con golfistas de toda España, compites con tu hándicap… y la tarjeta la apunta también tu marcador. 😏

👇 Etiqueta a tu amigo y dinos qué tipo es.

Cada partida, un torneo. Crea tu cuenta GRATIS: enlace en la bio.

#BolaPerdida #GolfAmateur #GolfEspaña #HumorGolf

## Caption (TikTok)
Los 7 golfistas que te encuentras en cualquier partida 😅 ¿Cuál es tu amigo? #golf #golfamateur #golfespaña #bolaperdida

## Producción
- v1 (2026-12-02): 10 slides 1080×1350 en `output/01.png … 10.png` (+ `contact-sheet.jpg` solo para revisar). Fondos gráficos verde/lima, sin fotos. Slide 9 con la captura real `brand/app-screens/guia/tarjeta.webp` (datos demo).
- v2 (2026-12-02): portada y slide 8 con fotos generadas por el owner en ChatGPT (`assets/cover.jpg`, `assets/solo.jpg`, IA, sin personas reales). Portada sin la fila de iconos ni la bandera; slide 8 con la tarjeta pegada al título (`"stack": "top"`) para que se vea el golfista solo.
- v3 (2026-12-02): logo corregido según la guía (owner): en todas las slides, logotipo completo en una línea (bola + «BOLA PERDIDA»), versión invertida en la slide 9; fuera el logo apilado de la slide 10, el marco del icono y «Liga de Golf Amateur» pegado al logo.
- Fuente: `slides.json` → `node tools/carousel/render.js posts/2026-12-02-7-golfistas/slides.json`.
- Texto: el aprobado; solo se ha partido en tarjeta + remate (caja lima) para dar ritmo, sin cambiar palabras.

## Fotos (opcional, v2): prompts para ChatGPT
Guardar como `assets/cover.jpg` y `assets/solo.jpg`; luego añadir `"bg"` a las slides 1 y 8 en `slides.json` (ver `tools/carousel/README.md`).

**Portada (slide 1)**, vertical 4:5 (1080×1350 o mayor):
> Fotografía realista y cinematográfica, formato vertical 4:5. Un golfista amateur de unos 45 años, polo verde oscuro y gorra blanca, en un tee de un campo de golf en España a la hora dorada, en plena pose exagerada de swing de práctica, con cara de concentración total. El golfista ocupa solo el TERCIO INFERIOR derecho de la imagen; los dos tercios superiores son cielo limpio y suave, sin nubes marcadas, para poner texto encima. Profundidad de campo corta, luz cálida lateral. Sin texto, sin logotipos, sin marcas, sin personas reconocibles.

**El que juega siempre solo (slide 8)**, vertical 4:5:
> Fotografía realista, formato vertical 4:5. Un golfista amateur solo, visto de espaldas y pequeño en el encuadre, caminando con su bolsa por una calle de golf completamente vacía al atardecer en España, sombra alargada. Mitad superior de la imagen: cielo limpio, sin elementos. Ambiente algo melancólico pero bonito. Sin texto, sin logotipos, sin marcas, sin personas reconocibles.
