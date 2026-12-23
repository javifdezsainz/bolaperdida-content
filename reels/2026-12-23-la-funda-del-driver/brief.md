# Reel: La funda del driver

- Date: 2026-12-23
- Pillar: 1 · Humour → core message «jugar acompañado» (+ 2 · app: partidas abiertas)
- Platform(s): Instagram Reels (primary)
- Target length: ~30 s
- Status: review · v1 enviada al owner (2026-12-23), `output/la-funda-del-driver-v1.mp4`, 36,4 s, sin música
- Backlog: R28
- Fecha: sin caducidad. Comparte tema con «Birdie sin testigos» (24 dic): dejar al menos dos semanas entre los dos (a partir del 7 ene).

## Concept
Un golfista juega siempre solo y habla con la funda de su driver, un tejón de peluche gruñón que solo está vivo para él. Hasta el tejón le pide que juegue con gente. Cuando por fin lo hace, el peluche vuelve a ser un peluche… o eso parece.

## Hook (first 1–2 s)
Página de cómic en blanco; la primera viñeta ya está dibujada en el primer fotograma y salta el bocadillo: «¿Quién sale primero?» «Tú. Como siempre.» La viñeta 2 desvela que el tejón es la funda del driver.

## Script / voiceover
**Se lee como un cómic (owner, 2026-12-23):** 4 páginas de 2 viñetas apiladas, con marco de tinta y calle blanca. Las viñetas entran una a una, en orden de lectura, y la anterior se queda a la vista. Cada bocadillo aparece cuando se oye la frase. Entre páginas, paso de hoja.

| Time | Página · viñeta | Bocadillos (y voz) |
|---|---|---|
| 0–3 s | **P1 · V1** Tee del 1, los dos de pie | Él: «¿Quién sale primero?» · Mulligan: «Tú. Como siempre.» |
| 3–6 s | **P1 · V2** La realidad vista desde fuera: él le habla a su driver, con la funda de tejón puesta; detrás, una pareja de golfistas lo mira | Golfista A: «¿Con quién habla?» · Golfista B: «Con la funda del driver.» |
| 6–9,5 s | **P2 · V3** Rough, buscando la bola | Él: «¿La ves?» · Mulligan: «Tengo la cabeza llena de algodón.» |
| 9,5–12,5 s | **P2 · V4** Junto al green, Mulligan con la tarjeta | Él: «Apunta un cinco.» · Mulligan: «He contado siete.» |
| 12,5–15 s | **P3 · V5** Primer plano, cara a cara | Él: «Eres de peluche.» · Mulligan: «Pero sé contar.» |
| 15–20 s | **P3 · V6** Loma al atardecer | Mulligan: «¿Y si juegas con gente?» · Él: «¿Gente?» · Mulligan: «Sí. De la que paga cervezas.» |
| 20–23,5 s | Paso de hoja → app: partidas abiertas (pantalla completa, estática, `spot`) | Narrador: «En Bola Perdida encuentras partidas con gente de tu nivel.» |
| 23,5–26,5 s | End card | Narrador: «Crea tu cuenta gratis en bolaperdida punto es.» |
| 26,5–28,5 s | **P4 · V7** Cuatro golfistas riendo; delante, las dos bolsas con sus fundas | (risas) |
| 28,5–31 s | **P4 · V8** Primer plano de las fundas: Mulligan mira al conejo | Mulligan, en voz baja: «¿El tuyo también habla solo?» |

**Texto VO (para TTS, una toma por frase):**
> Él: [cheerful] ¿Quién sale primero?
> Mulligan: [deadpan, grumpy] Tú. [pause] Como siempre.
> Golfista A (mujer): [whispers, puzzled] ¿Con quién habla?
> Golfista B (hombre): [whispers, deadpan] Con la funda del driver.
> Él: [hopeful] ¿La ves?
> Mulligan: [deadpan] Tengo la cabeza llena de algodón.
> Él: [casual] Apunta un cinco.
> Mulligan: [dry] He contado siete.
> Él: [annoyed] Eres de peluche.
> Mulligan: [proud] Pero sé contar.
> Mulligan: [thoughtful, warm] ¿Y si juegas con gente?
> Él: [in disbelief] ¿Gente?
> Mulligan: [matter-of-fact] Sí. De la que paga cervezas.
> Narrador: [upbeat] En Bola Perdida encuentras partidas con gente de tu nivel. [energetic] ¡Crea tu cuenta gratis en bolaperdida punto es!
> Mulligan: [whispers, conspiratorial] ¿El tuyo también habla solo?

**Voces (propuesta, ya aprobadas en otros reels):** él = **Dani** · Mulligan = **Gaspar** (ronca, gruñona) · pareja de la V2 = **Marta** y **Pepe Joker** · narrador = **Martin Osborne**.

## Estilo visual
Tira cómica clásica de prensa: tinta negra a pincel, acuarela suave, mucho blanco de papel, expresiones sencillas.
- **Maquetación (la monta Claude):** viñetas de unos 960×620 px, entre y 250 y y 1520 (zona segura); papel blanco roto alrededor. Marcos y bocadillos con trazo de tinta algo irregular.
- **Bocadillos en lugar de captions** en las páginas de cómic: letra Patrick Hand (OFL, `brand/fonts/comic/`), montada con `tools/comic_page.py`, ≥ 56 px, frases cortas, nunca sobre las caras; primero el de la izquierda/arriba. En la app, captions de marca normales. La IA no escribe texto.
- **Vivo / peluche:** vivo = grande, de pie, expresivo. Peluche = pequeño, inerte, encajado en el driver. Mismas marcas y mismo jersey verde para que se entienda que es él.

## Rigor golfístico
- Diestro: guante en la mano izquierda; en el green y al apuntar, sin guante.
- Poses estáticas, sin swings ni palos en el aire.
- La funda va sobre el driver dentro de la bolsa. Fundas de animales: habituales en golf.
- Cuatro jugadores como máximo.

## ChatGPT image prompts
Conversación nueva: bloque 0, después la **viñeta 1 como prueba de estilo**; si gusta, el resto en orden.

### 0 · Personajes y estilo
> Vamos a crear una serie de 8 viñetas de cómic horizontales (formato 3:2) sobre golf amateur. Yo las montaré después en páginas de cómic, con sus marcos y bocadillos. Mantén a los personajes idénticos en todas.
>
> ESTILO: ilustración a mano de tira cómica de prensa. Línea de tinta negra a pincel, viva y de grosor variable; color de acuarela suave con textura de papel; fondos sencillos y expresivos, con mucho espacio en blanco; gestos claros con pocos trazos. Nada de 3D, ni degradados digitales, ni acabado fotográfico.
>
> DISEÑO ORIGINAL: personajes nuevos, que no recuerden a ninguno existente de cómic, cine o televisión.
>
> PERSONAJES:
> - EL GOLFISTA: hombre adulto de unos 33 años, alto y desgarbado, pelo castaño oscuro corto, barba corta, nariz grande, visera blanca lisa, polo azul claro liso, pantalón beige, zapatos de golf blancos sin marcas. Es diestro: guante blanco solo en la mano IZQUIERDA.
> - MULLIGAN: un tejón de peluche, que es la funda del driver del golfista. Cabeza redonda blanca con dos franjas negras que cruzan los ojos, orejas pequeñas, cejas gruesas de gruñón, cuerpo gris rechoncho y un jersey de cuello alto de punto verde botella liso. Tiene dos versiones: VIVO (de pie, llega a la cintura del golfista, expresivo, ojos blancos con pupila) y PELUCHE (pequeño, inerte, con ojos de botón negros, encajado sobre la cabeza del driver dentro de la bolsa).
>
> COMPOSICIÓN: el tercio superior de cada imagen siempre despejado (cielo o papel en blanco), porque ahí irán los bocadillos. Personajes grandes, en los dos tercios inferiores, el golfista a la izquierda y Mulligan a la derecha siempre que salgan juntos. Se verán pequeñas en un móvil: pocos elementos y siluetas claras.
>
> Sin texto, sin bocadillos, sin logotipos, sin marcas, sin firma. Sin marco. Una sola escena por imagen, sin dividirla.
>
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### V1 · Tee del 1 (prueba de estilo)
> Viñeta 1 (horizontal 3:2): tee del hoyo 1 a primera hora, campo de golf español con pinos y encinas. El golfista está de pie, apoyado con las dos manos en su driver como si fuera un bastón, con la cabeza del palo en el suelo, y mira hacia abajo a Mulligan con una sonrisa amable. Mulligan, VIVO, está a su lado de brazos cruzados y le devuelve la mirada, muy serio. Se ven los dos de cuerpo entero, juntos y a la misma distancia de la cámara. Guante solo en la mano izquierda. No hay nadie más.

### V2 · La realidad
> Viñeta 2 (horizontal 3:2): el mismo tee de la viñeta 1, pero ahora vemos la realidad. A la izquierda, en primer término, el golfista sostiene su driver en vertical delante de él, con la cabeza del palo ARRIBA, a la altura de su cara, y le habla con la misma sonrisa amable. La cabeza del driver está cubierta por su funda: Mulligan en versión PELUCHE, del tamaño real de una funda (poco más grande que un puño), blando, inerte, con ojos de botón negros y el mismo jersey de punto verde, que se alarga como un calcetín y abraza la varilla. Tiene que verse clarísimo que es una funda de peluche puesta en un palo de golf: se ve la varilla entera saliendo por debajo hasta la empuñadura. A la derecha, unos pasos detrás, una pareja de golfistas espera su turno y lo mira: una mujer de unos 40 años con gorra blanca lisa y polo rosa, desconcertada, y un hombre de unos 45 con polo verde claro, inexpresivo, que se inclina hacia ella para susurrarle. Las tres caras visibles. Mulligan VIVO no aparece. Guante solo en la mano izquierda del golfista.

### V3 · La bola en el rough
> Viñeta 3 (horizontal 3:2): hierba muy alta. El golfista está agachado, apartando la hierba con las manos, y mira a Mulligan esperanzado. Mulligan, VIVO, asoma a su lado entre la hierba hasta el pecho y mira de frente a la cámara, inexpresivo, con la mirada perdida. Las dos caras juntas y a la misma altura. No se ve ninguna bola ni ningún palo.

### V4 · La tarjeta
> Viñeta 4 (horizontal 3:2): junto a un green con una bandera roja lisa. Mulligan, VIVO, está sentado sobre la bolsa de palos tumbada y sostiene una tarjeta de golf sin texto legible y un lápiz diminuto; mira al golfista con una ceja levantada, sin creerle. El golfista, de pie a su lado y sin guante, se rasca la nuca y mira hacia otro lado, disimulando. Sin palos en las manos.

### V5 · Cara a cara
> Viñeta 5 (horizontal 3:2): primer plano de los dos de perfil, cara a cara, casi nariz con nariz, sobre fondo liso de acuarela. El golfista, a la izquierda, inclinado hacia delante y ofendido. Mulligan, VIVO, a la derecha, con la barbilla alta, digno y orgulloso, con la tarjeta apretada contra el pecho.

### V6 · La loma
> Viñeta 6 (horizontal 3:2): atardecer en una loma del campo, cielo muy amplio en acuarela naranja y malva. El golfista y Mulligan, VIVO, están sentados juntos en la hierba, vistos de tres cuartos, con las caras visibles. Mulligan mira al horizonte, pensativo; el golfista gira la cabeza hacia él, sorprendido. La bolsa de palos descansa tumbada al lado. Ambiente tranquilo y algo melancólico.

### V7 · Con gente
> Viñeta 7 (horizontal 3:2): el golfista ríe a carcajadas con tres personas nuevas en el tee: una mujer de unos 35 años con coleta pelirroja y polo amarillo, un hombre de unos 30 con gafas y jersey granate, y una mujer de unos 40 con pelo corto negro y chaleco blanco. Los cuatro de cintura para arriba, en segundo término, con todas las caras visibles. En primer término, abajo, dos bolsas de palos juntas, de las que asoman dos drivers con su funda puesta: en la de la izquierda, Mulligan en versión PELUCHE, idéntico a la viñeta 2 (cabeza de tejón, ojos de botón, funda de punto verde); en la de la derecha, un conejo de peluche color crema con funda de punto roja. Las dos fundas inertes, mirando al frente.

### V8 · Remate
> Viñeta 8 (horizontal 3:2): primer plano de las dos fundas de la viñeta 7, puestas en sus drivers, que asoman de las bolsas. Siguen siendo fundas de peluche sobre un palo, pero han cobrado vida: Mulligan, a la izquierda, gira la cabeza hacia el conejo y lo mira con una ceja levantada, en plan confidencia, ahora con los ojos blancos con pupila de la viñeta 1. El conejo, a la derecha, lo mira de reojo con cara de llevar años aguantando, con el mismo tipo de ojos. Al fondo, muy pequeños y difuminados, los cuatro golfistas riendo.

## Assets needed
- [x] Imágenes V1–V8 en `assets/hook/` · [x] VO (`assets/vo-takes/`, textos en `assets/tomas.txt`) · [x] efectos: hoja y risas (`assets/sfx/`, ElevenLabs) · [x] páginas (`assets/page1–4.json`) · [x] app · [x] end card

## Music / sound
Sin música en la entrega (CapCut). Sugerencia: contrabajo y piano juguetón; silencio total antes del remate; sonido de papel al pasar la hoja.

## Caption, hashtags, CTA
Borrador en `post.md`.

## Risks / rights
- Referencia del owner: una tira clásica muy conocida. Se toma solo el lenguaje gráfico general (tinta, acuarela, amigo imaginario). **Nada de niño, tigre, camiseta de rayas, trineo o carrito**, y no se nombra la tira ni a su autor en prompts, copy ni hashtags.
- Revisar cada imagen: descartar parecidos con personajes existentes, logos y firmas inventadas.

## Production notes
- 2026-12-23 · V1 recibida. Guante en la izquierda, sin logos, personajes originales. Mulligan vivo sale con ojos blancos (no de botón) y jersey completo: se adopta, y los ojos de botón quedan solo para el peluche; por eso cambia el chiste de la V3.
- 2026-12-23 · V2 recibida: funda sobre la varilla clarísima, guante en la izquierda, sin logos. Le faltaba aire arriba para dos bocadillos: `pad_top` añade cielo en el montaje.
- 2026-12-23 · V3 a V8 recibidas y aceptadas: personajes consistentes, sin logos, guante en la izquierda y sin guante junto al green.
- Montaje: `python3 …/assets/stitch_vo.py` (une voces y efectos, escribe `marks.json`) y después `python3 …/assets/build_comic.py NOMBRE` (páginas, bocadillos y paso de hoja con `tools/comic_page.py`; app y end card con `build_reel.py`).
- La captura de la app muestra partidas del sábado 9 ENE: si el reel sale después de esa fecha, cambiarla.
- La clave de ElevenLabs no tiene permiso de transcripción: las voces no se han comprobado por esa vía; las valida el owner de oído.
