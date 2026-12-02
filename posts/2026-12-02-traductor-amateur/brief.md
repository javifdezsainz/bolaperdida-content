# Carrusel C5: Traductor del golfista amateur («lo que dice… y lo que significa»)

- Tipo: carousel (feed) · 1080×1350 · 10 slides
- Pilar: humor amateur (1) + app como remate (2)
- Objetivo: **compartidos y etiquetas** («etiqueta al que dice la n.º 1»)
- Estado: **aprobado por el owner (v4, 2026-12-02), ready para el plan del lunes.** Elegido por el owner entre 4 opciones, con sus frases (¿Está dada?, rapidito/5 swings, entrenar el putt).

## Slides (texto en `slides.json`)
1. **Portada**: «LO QUE DICE EL **AMATEUR**…» + caja lima «…Y LO QUE SIGNIFICA» + foto del owner (v4: título a 2 líneas para no tapar caras).
2. 1/7 «Hoy solo vengo a disfrutar» → voy a apuntar cada golpe. *Y a sufrir cada uno.*
3. 2/7 «¿Está dada?» → dámela. *Por favor. Te lo suplico.*
4. 3/7 «Voy a tirar una provisional» → voy a perder dos bolas. *En el mismo sitio.*
5. 4/7 «Vamos rapidito, que nos cogen los de atrás» → acelera tú… *…que yo sigo con mis 5 swings de práctica.*
6. 5/7 «Voy a entrenar el putt toda la semana» → no lo toco hasta el finde siguiente. *Y otra vez tres putts en el 1.*
7. 6/7 «En el hoyo 19, una caña y me voy» → que no me esperen a comer. *Ni a cenar.*
8. 7/7 «¿Cuántos has hecho?» → no me fío de ti. Ni de tu tarjeta. *Y con razón.*
9. **App** (`brand/app-screens/guia/diferencia.webp`, datos demo): «En Bola Perdida, cuentas claras y amistades largas». La apuntáis los dos: tú y tu marcador. Si algo no cuadra, la app te avisa. Sticker GRATIS. (v3, owner: «la tarjeta no se traduce» no se entendía y «no hace falta preguntar ¿cuántos?» sonaba agresivo.)
10. **CTA**: «Etiqueta al que dice la n.º 1 cada sábado 👇» + comentario «@pepe → «solo vengo a disfrutar»… y discute cada golpe 😂» + logo + «Cada partida, un torneo.» + bolaperdida.es

Nota: la frase 5 del owner decía «no lo tocas»; puesta en 1.ª persona («no lo toco») para que todas las traducciones hablen igual.

## Foto de portada (ChatGPT)
Generada por el owner (2026-12-02): `assets/cover-original.jpg` (1122×1402, IA, personas ficticias). Para que el titular no tape las caras, `assets/cover.jpg` la amplía 160 px de cielo arriba y 128 px a la derecha (espejo de los árboles): `convert cover-original.jpg -virtual-pixel mirror -set option:distort:viewport 1250x1562+0-160 -distort SRT 0 +repage cover.jpg`.

Prompt usado:
```
Foto vertical 4:5, fotorrealista, campo de golf en España a última hora de la tarde (luz dorada). Golfista amateur de unos 45 años, polo y gorra, en el green, señalando con el putter una bola a metro y medio del hoyo y mirando a su compañero con cara de inocente, como pidiendo que se la den. El compañero, de espaldas a cámara en primer término, con los brazos cruzados. El tercio superior de la imagen es cielo limpio sin nada (para el titular). Sin texto, sin logos, sin marcas en la ropa ni en los palos, personas ficticias no reconocibles.
```

## Producción
- v4 (2026-12-02): portada con la foto del owner.
- v3 (2026-12-02): título de la slide 9 más amable, elegido por el owner.
- v1 (2026-12-02): `node tools/carousel/render.js posts/2026-12-02-traductor-amateur/slides.json` → `output/01–10.png`.
