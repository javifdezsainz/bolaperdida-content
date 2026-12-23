# Reel: Propósitos 2027

- Date: 2026-12-23
- Pillar: 1 · Humour (topical) → core message «jugar acompañado» (+ 2 · app: partidas abiertas)
- Platform(s): Instagram Reels (primary)
- Target length: ~30 s (locución v1: 30,5 s)
- Status: **in production** · estilo, voces y habla de la marioneta OK (owner: «queda bien», 2026-12-23) · faltan imágenes
- Backlog: R23
- Ventana: 29 dic – 6 ene (caduca). Huecos posibles: mar 29 a las 11:00 o jue 31 a las 13:30.

## Concept
Tres propósitos de golfista que se rompen enseguida, y uno que sí se cumple: jugar más con gente. El chiste se cierra solo: el **triple bogey** del hoyo 1, a solas, es un drama; el mismo **triple bogey** con el grupo nuevo se celebra como un Mundial. No cambia el golf, cambia con quién lo juegas.

## Hook (first 1–2 s)
- Visual: él en el búnker, solo, arena por los aires y la bola todavía a sus pies.
- VO desde el fotograma 1: «Propósito uno: bajar hándicap.»
- En pantalla: rótulo «1 · BAJAR HÁNDICAP», que recibe una ✗ con «triple bogey».

## Script / voiceover
Narrador **Martin Osborne** · Protagonista = **Pepe Joker** · Nuria = **Maite**. `eleven_v4`, stability 0.3, una toma por línea.

| Time | Visual | Voiceover | On-screen text |
|---|---|---|---|
| 0–4 s | **Img 1a** La bola, clavada en el talud a la altura de su cara → corte en «Hoyo uno…» a **Img 1b** Tumbado en la arena junto a la bola, derrotado | Narrador: «Propósito uno: bajar hándicap. Hoyo uno… triple bogey.» | 1 · BAJAR HÁNDICAP → ✗ |
| 4–7.5 s | **Img 2** En el green, cara a cara con su putter | Narrador: «Dos: no enfadarme.» · Él, al putter: «Tú y yo tenemos que hablar.» | 2 · NO ENFADARME → ✗ |
| 7.5–11 s | **Img 3** En el tee, abrazado a un driver nuevo con lazo | Narrador: «Tres: no comprar más palos.» · Él: «Este no cuenta… es de Navidad.» | 3 · NO COMPRAR MÁS PALOS → ✗ |
| 11–13 s | **Img 4** Tee del 1, se presenta a tres desconocidos | Narrador: «Cuatro: jugar más con gente.» | 4 · JUGAR MÁS CON GENTE |
| 13–16 s | **App** Partidas abiertas (`spot`) → Unirme | Narrador: «En Bola Perdida buscas una partida… y te apuntas.» | — |
| 16–20 s | **Img 5** Green, el grupo celebra como si fuera un Mundial | Compañera: «¡Triple bogey!» + ~1 s para ver la celebración · Narrador: «Este sí lo cumples.» | 4 · JUGAR MÁS CON GENTE → ✓ |
| 20–22.5 s | End card | Narrador: «Crea tu cuenta gratis en bolaperdida punto es…» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |
| 22.5–25 s | **Img 6** Brindis: solo las cuatro manos de fieltro chocando los vasos | Narrador: «¡y haz de cada partida un torneo!» | — |

**Voces (elegidas por el owner, 2026-12-23):** protagonista = **Pepe Joker** `VS8EG6AwAt596OVil44L` · Nuria = **Maite** `xIAbv0BYZ5cojoDC3CXk` · narrador = **Martin Osborne**, serio, como contraste (propuesta de Claude). Montaje: `assets/stitch_vo.py`.

**Texto VO (para TTS):**
> 1 Narrador: [upbeat, confident] Propósito uno: bajar hándicap. [pause] [deadpan] Hoyo uno… triple bogey.
> 2 Narrador: [confident] Dos: no enfadarme.
> 3 Pepe Joker: [frustrated, whispers] Tú y yo tenemos que hablar.
> 4 Narrador: [confident] Tres: no comprar más palos.
> 5 Pepe Joker: [nervous] Este no cuenta… [proud] es de Navidad.
> 6 Narrador: [warm] Cuatro: jugar más con gente. [upbeat] En Bola Perdida buscas una partida… y te apuntas.
> 7 Maite: [euphoric, shouting] ¡TRIPLE BOGEY!
> 8 Narrador: [warm, amused] Este sí lo cumples. [upbeat, energetic] Crea tu cuenta gratis en bolaperdida punto es… [confident] ¡y haz de cada partida un torneo!

Notas de edición:
- Las ✗ caen después del remate, nunca antes; dejar aire tras cada frase de él (learning 2026-12-20).
- Rótulos encima de las captions, sin tapar caras. App estática, a pantalla completa y con `spot`.
- Safe zones: nada arriba de 250 px ni por debajo de 1520 px. Sin música (CapCut).

## Rigor golfístico
- Diestro: guante en la mano izquierda en el búnker y el tee; sin guante en el green.
- Partida de 4 como máximo: él + 3.
- Se enfada con el putter hablándole; ni lo tira ni lo rompe.
- Un triple bogey no hunde la tarjeta en Stableford (0 puntos y al siguiente): celebrarlo es verosímil, en broma.

## Estilo visual (v2, 2026-12-23)
El owner ve las fotos realistas demasiado parecidas a los demás anuncios hechos con IA. **Elegido por el owner (2026-12-23): marionetas de fieltro originales** en un campo real. Pendiente: imagen 2 como prueba. Personajes propios, nunca los de una serie existente; no se nombra ninguna serie ni estudio en prompts ni copy.

## ChatGPT image prompts (marionetas, v2)
Conversación nueva: bloque 0, después la **imagen 2 como prueba de estilo**, y si gusta, el resto. Si cambia un personaje: «Mantén exactamente la misma marioneta que en la imagen anterior».

### 0 · Personajes y estilo
> Vamos a crear una serie de 6 imágenes verticales (formato 9:16) para un reel de humor sobre golf amateur, protagonizado por marionetas de fieltro. Mantén a los personajes idénticos en todas.
>
> ESTILO: fotografía de marionetas de mano artesanales en un campo de golf real en España (pinos, encinas, luz baja de invierno). Tienen que parecer objetos físicos hechos a mano: fieltro con pelusa, costuras visibles, pelo de lana gruesa, ropa de punto en miniatura, boca grande de tela, brazos blandos. Palos y bolas de golf de verdad, un poco grandes para ellas. Encuadre de cintura para arriba siempre que se pueda. Luz natural, poca profundidad de campo. La gracia: están en situaciones muy dramáticas, tratadas con total seriedad, como en una película.
>
> DISEÑO ORIGINAL: que no se parezcan a ninguna marioneta ni personaje existente de televisión o cine. Ojos de botón oscuros con cejas gruesas de lana, muy expresivas, y nariz triangular de fieltro.
>
> PERSONAJES:
> - PROTAGONISTA: fieltro turquesa, rizos de lana marrón, barba corta de lana, gorra blanca lisa, jersey verde botella sobre polo blanco. Es diestro: guante en la mano IZQUIERDA; en el green no lleva guante.
> - NURIA: fieltro lavanda, coleta de lana naranja, chaleco acolchado rojo.
> - SAMUEL: fieltro terracota, gafas redondas, pelo corto de lana negra, jersey mostaza.
> - PACO: fieltro gris claro, pelo y gran bigote de lana blanca, jersey azul de rombos.
>
> Sin texto, sin logotipos, sin marcas, sin marcas de agua. No se ven manos ni personas manejando las marionetas.
>
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### 1 · Bajar hándicap (v3: bola enterrada en el talud)
> Imagen 1 (vertical 9:16), nueva desde cero, sin partir de las anteriores: un búnker muy profundo, con una pared de arena casi vertical a la derecha de la imagen, rematada arriba por un borde de hierba. La bola de golf está clavada en esa pared de arena, medio enterrada, A LA ALTURA DE LA CARA de la marioneta. La marioneta protagonista está de pie justo al lado, pegada a la pared, y se ve de cintura para arriba: cara y bola muy juntas, a menos de un palmo, a la misma distancia de la cámara y las dos perfectamente enfocadas. Mira la bola de reojo con las cejas hundidas y la boca cerrada, resignada, con las dos manos en las mejillas (guante blanco solo en la mano izquierda). Arena en la gorra y en los hombros. Sin ningún palo en la imagen. Arriba, sobre el borde de hierba, asoma la bandera lisa del hoyo, muy cerca. Cámara a la altura de los ojos de la marioneta. No hay ninguna otra bola. Cielo en el tercio superior.

**Alternativa (tumbado):**
> Imagen 1 (vertical 9:16), nueva desde cero: la marioneta protagonista está tumbada boca abajo en la arena de un búnker, de frente a la cámara, con la barbilla apoyada en los brazos cruzados. La bola está en la arena, justo al lado de su cara, a la misma distancia de la cámara y las dos perfectamente enfocadas. Mira la bola de reojo, derrotada, boca cerrada. Guante blanco solo en la mano izquierda. Arena en la gorra. Cámara a ras de arena. Detrás, desenfocados, el borde de hierba y la bandera lisa. Sin ningún palo. Cielo en el tercio superior.

### 2 · No enfadarme (prueba de estilo)
> Imagen 2 (vertical 9:16): en el green, la marioneta protagonista sostiene su putter en vertical frente a ella, con la cabeza del palo a la altura de su cara, y lo mira nariz con nariz, muy seria, con las cejas fruncidas, como si le echara una bronca. Al fondo, desenfocada, la bola se ha quedado a un palmo del hoyo. Sin guante. Plano medio.

### 3 · No comprar más palos
> Imagen 3 (vertical 9:16): en el tee, la marioneta protagonista abraza contra el pecho un driver nuevo y reluciente, casi tan grande como ella, con un gran lazo rojo de regalo. Mira de reojo a cámara con sonrisa culpable, como si la hubieran pillado. A su lado, su bolsa ya repleta de palos. Guante en la mano izquierda. Plano medio.

### 4 · Jugar más con gente
> Imagen 4 (vertical 9:16): tee del hoyo 1 por la mañana, cuatro marionetas que se acaban de conocer. La protagonista (la misma de las imágenes anteriores, sin driver ni lazo), con sonrisa tímida, le da la mano a NURIA: fieltro lavanda, coleta de lana naranja, chaleco acolchado rojo. Detrás, sonrientes y saludando con la mano, SAMUEL: fieltro terracota, gafas redondas, pelo corto de lana negra, jersey mostaza; y PACO: fieltro gris claro, pelo y gran bigote de lana blanca, jersey azul de rombos. Las cuatro con los ojos del mismo tipo que la protagonista, con parte blanca, y nariz triangular de fieltro. Diseños originales, que no recuerden a ningún personaje conocido. De cintura para arriba, muy juntas y a la misma distancia de la cámara, con todas las caras visibles y enfocadas. Bolsas de palos a los lados, sin marcas. No se ve ninguna bola. Cielo en el tercio superior.

### 5 · ¡Triple bogey!
> Imagen 5 (vertical 9:16): green del hoyo 18, luz dorada de última hora. Las mismas cuatro marionetas de la imagen anterior, idénticas, celebran como si hubieran ganado un Mundial. En el centro y más arriba, la protagonista, a hombros de Samuel y Paco, ríe con los brazos en alto. Delante, en primer término y con la cara totalmente despejada, Nuria grita de alegría con la boca muy abierta y los puños en alto. Las cuatro caras visibles y enfocadas, muy juntas. Detrás asoma la bandera roja, lisa. Nadie lleva guante. De cintura para arriba; no se ve el hoyo ni ninguna bola ni palos. Cielo en el tercio superior.

### 6 · Brindis (cierre)
> (v2, solo manos) Imagen 6 (vertical 9:16): primer plano de un brindis en la terraza de la casa club al atardecer, luz dorada. Solo se ven cuatro manos de fieltro y sus mangas de punto, que entran desde los lados y chocan cuatro vasos de cerveza en el centro: mano turquesa con manga verde botella, mano lavanda con manga color crema, mano terracota con manga mostaza y mano gris con manga azul de rombos. No aparece ninguna cara ni cuerpo. Espuma y gotas salpicando. Debajo, una mesa de madera con una bola de golf, un lápiz pequeño y una tarjeta de golf sin texto legible. Al fondo, desenfocados, el green y una bandera roja lisa. Texturas artesanales: fieltro con pelusa y costuras visibles. Sin texto, sin logotipos ni marcas. Cielo en el tercio superior.

## Assets needed
- [ ] 6 imágenes ChatGPT (owner; recibidas: 01a, 01b, 02, 02b, 03, 03b, 04, 05 y 05b) → `assets/hook/01-bunker.jpg`, `02-putter.jpg`, `03-driver.jpg`, `04-presentacion.jpg`, `05-triple-bogey.jpg`, `06-brindis.jpg`
- [x] VO v1 (Claude, pendiente de OK) · [ ] pantallas app (reutilizar `../2026-12-20-birdie-sin-testigos/assets/app/`) · [ ] rótulos ✗/✓ · [ ] end card

## Caption, hashtags, CTA
En `post.md`.

## Risks / rights
- Marionetas originales: revisar cada imagen y descartar cualquier parecido con personajes existentes.
- Personajes IA; sin marcas ni campos identificables. Revisar logos en zapatillas (pasó en «Birdie sin testigos»).
- Pieza de temporada: si no sale antes del 6 de enero, guardar para 2028 o rehacer el gancho.

## Production notes
- 2026-12-23 · `02-putter.jpg` recibida (prueba de estilo). **Referencia del protagonista**: fieltro turquesa, rizos y barba de lana marrón, nariz triangular naranja, ojos de botón, gorra blanca, jersey verde botella, polo blanco. Ceño fruncido, nariz pegada al putter, bola a un palmo del hoyo al fondo. Sin guante, sin logos; no recuerda a ningún personaje concreto. Captions (~75 %) sobre el jersey y la mano: OK; rótulo arriba, sobre el cielo y la gorra, sin tapar la cara. Montaje: empezar cerca de la cara y abrir/desplazar hacia la bola fallada.
- Idea (pendiente de OK): segunda versión idéntica con la boca cerrada, `02b-putter-boca-cerrada.jpg`, para alternarlas y que la marioneta «hable» en «Tú y yo… tenemos que hablar». Igual en la 3 y la 5 (Nuria).
- 2026-12-23 · `02b-putter-boca-cerrada.jpg` recibida: encuadre idéntico, solo cambia la boca. Prueba de habla: `output/prueba-putter-habla.mp4` con `tools/puppet_talk.py` (caja `30,585,505,1010`; pendiente de OK del owner). Pedir también boca cerrada para la 3 (protagonista) y la 5 (Nuria).
- 2026-12-23 · Imagen 1 v1 **descartada por el owner** («un desastre, no es una imagen golfística»; `assets/hook/descartadas/01-bunker-v1.jpg`): palo empuñado como un bate, manos cambiadas (el guante debería ir arriba, junto al extremo de la empuñadura), varilla demasiado corta y postura imposible para una salida de búnker. v2: pose estática, sin swing.
- 2026-12-23 · Imagen 1 v2 **descartada por el owner**: el jugador y la bola no están en el mismo plano, y las marionetas no tienen pies (`assets/hook/descartadas/01-bunker-v2.jpg`). v3: la bola se lleva a la altura de la cara (enterrada en el talud, situación real de golf). La 4 y la 5 se reescriben de cintura para arriba y sin bola en el suelo.
- 2026-12-23 · `01a-talud.jpg` y `01b-tumbado.jpg` recibidas y aceptadas; propuesta: usar las dos. **1a** en «Propósito uno: bajar hándicap», **1b** en «Hoyo uno… triple bogey» (corte ≈ 2,5 s). Bola y cara en el mismo plano, guante en la izquierda en ambas, bandera roja lisa, sin logos. En 1b la bola cae en la zona de captions (~75 %): bajarlas con `cap_y` o reencuadrar. Rótulo arriba, sobre el cielo. Detalle: aquí los ojos tienen blanco y en la 2 son botones negros; pedir la 3 con los ojos de estas.
- 2026-12-23 · `03-driver.jpg` (boca abierta) y `03b-driver-boca-cerrada.jpg` recibidas y aceptadas. Sonrisa culpable, guante en la izquierda, driver con lazo, bolsa llena, sin logos; mismo encuadre en las dos. Prueba de habla: `output/prueba-driver-habla.mp4` (caja `205,570,640,890`). Captions sobre el jersey: OK.
- 2026-12-23 · `04-presentacion.jpg` recibida y aceptada. **Referencia del grupo**: Nuria (lavanda, coleta naranja, chaleco rojo, pendientes de perla), Samuel (terracota, gafas redondas, jersey mostaza), Paco (gris, pelo y bigote blancos, jersey azul de rombos). Todas las caras visibles, sin logos ni bola. Captions sobre el apretón de manos (~75 %): OK, sin tapar caras; rótulo arriba, en el cielo, por encima de y ≈ 200/1670 (Paco empieza ahí): ajustar tamaño o bajar un poco el encuadre.
- 2026-12-23 · `05-triple-bogey.jpg` (boca abierta) y `05b-nuria-boca-cerrada.jpg` recibidas y aceptadas: los cuatro idénticos a la 4, a hombros, bandera roja lisa, sin guantes, bola ni logos. Prueba: `output/prueba-nuria-habla.mp4` (caja `340,1115,660,1365`). La cara de Nuria ocupa y ≈ 1000–1330/1670: **bajar las captions al chaleco** o encuadrar más abajo en esta escena.
- 2026-12-23 · Imagen 6 v1 **bloqueada por ChatGPT** («may violate our guardrails concerning similarity to third-party content»). Lectura de Claude: los diseños no copian a un personaje concreto, pero desde la 1 los ojos pasaron de botón negro a blancos con párpado y el conjunto se acerca más al aspecto de las marionetas de TV conocidas. v2: brindis solo con las manos, sin caras. **Decidir con el owner** si basta o si se retocan los diseños para próximos reels (volver a los ojos de botón).
