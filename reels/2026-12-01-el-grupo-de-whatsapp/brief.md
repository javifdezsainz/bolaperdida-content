# Reel: El grupo de WhatsApp

- Date: 2026-12-01
- Pillar: 1 · Humour / pain point
- Platform(s): Instagram Reels (primary)
- Target length: ~28 s
- Status: **approved, ready to post** (owner OK on v2, 2026-12-01; v2 delivered 2026-12-01: `output/el-grupo-de-whatsapp-v2.mp4`; see `feedback.md` and `timeline.json`)
- Backlog: #1

## Concept
Toda la semana en el grupo para cuadrar una partida: 63 mensajes, cero jugadores. El sábado, en el tee del 1, estás tú solo. Con Bola Perdida propones la partida una vez y se apuntan los que de verdad van a ir.

## The group: «LOS SEVERIANOS ⛳🍺»
El grupo tiene nombre y foto propios: es parte del chiste.
- **Nombre:** «LOS SEVERIANOS ⛳🍺». Alternativas si no convence: «Birdies y Cañas», «Hándicap 36 y subiendo», «Golf los sábados (o no)».
- **Descripción del grupo** (bajo el nombre, en la cabecera): «Golf los sábados ⛳ · desde 2019». El remate implícito es que la foto del grupo es de la única vez que jugaron los cuatro juntos.
- **Foto del grupo** (prompt 0B): cuatro amigos posando en un buggy con gafas de sol y pose de grupo de música de los 90, foto con flash cutre. Es el primer fotograma del reel.
- **Miembros** (nombres en las burbujas): Paco, Rubén, Toni + «Tú».

## Hook (first 1–2 s)
- Visual: la foto del grupo a pantalla completa (cara + emoción en el primer fotograma). En 1 s se encoge hasta el avatar redondo de la cabecera de chat «LOS SEVERIANOS ⛳🍺 · Golf los sábados ⛳ · desde 2019».
- Corte a la imagen 1: el protagonista en el sofá, escribiendo ilusionado. Burbuja «¿Golf el sábado? ⛳» + etiqueta «LUNES · 21:47».
- VO: «Grupo: Los Severianos. Lunes: ¿golf el sábado?»

## Script / voiceover
Voz: ElevenLabs Martin Osborne (`brand/voice.md`). ~73 palabras ≈ 27–29 s a speed 1.05.

| Time | Visual | Voiceover | On-screen text (overlay) |
|---|---|---|---|
| 0–1.2 s | **Img 0B** Foto del grupo a pantalla completa → se encoge al avatar | «Grupo: Los Severianos.» | — |
| 1.2–2.4 s | **Chat 1** (lunes): «¿Golf el sábado? ⛳ A las 9 en el de siempre 💪» | «Lunes: ¿golf el sábado?» | — |
| 2.4–3.5 s | **Img 1** Lunes, sofá, ilusionado | (sigue) | LUNES |
| 3.5–4.6 s | **Img 2** Martes, atasco, media sonrisa | «Martes: yo a las nueve no puedo.» | MARTES |
| 4.6–5.8 s | **Chat 2** (martes–miércoles): Paco «yo a las 9 no puedo» · Rubén «¿y el domingo?» · audio de Rubén 4:12 | «Miércoles: ¿y el domingo?» | — |
| 5.8–7 s | **Img 3** Miércoles, cepillo de dientes, ojos como platos | (sigue) | MIÉRCOLES |
| 7–8.2 s | **Img 4** Jueves, cama, cara azul | «Jueves: tengo una comunión.» | JUEVES |
| 8.2–9.4 s | **Chat 3** (jueves): Toni «tengo una comunión 🙏» · Paco «el domingo tengo pádel» · encuesta ¿Sábado o domingo? 0·0·0 | (sigue) | — |
| 9.4–10.6 s | **Img 5** Viernes, cena familiar, le miran | «Viernes: sesenta y tres mensajes…» | VIERNES |
| 10.6–11.8 s | **Chat 4** (viernes): «¿lo dejamos para la semana que viene?» 👍 👍 · «Toni ha cambiado la foto del grupo 🙃» · botón «63 mensajes ↓» | (sigue) | — |
| 11.8–14 s | **Img 6** Sábado, tee del 1, solo con la paloma | «…y el sábado, en el tee del uno, estás tú solo.» | SÁBADO · 9:00 |
| 14–21 s | App: Proponer partida → propuesta creada → jugadores apuntándose (sala de espera) | «Con Bola Perdida propones la partida una vez, y se apuntan los que de verdad van a ir. Sin encuestas. Sin audios de cuatro minutos.» | (solo captions; banda oscura bajo captions para no pisar la UI) |
| 21–23 s | **Img 7** Mismo protagonista en el tee del 1, feliz, con 3 compañeros nuevos | (continúa / pausa breve) | — |
| 23–28 s | End card verde | «Crea tu cuenta gratis en bolaperdida punto es. Haz de cada partida un torneo.» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |

**Texto VO v2 (eleven_v4, con etiquetas):** see `assets/vo-takes/script-v2.txt`. Order v2: grupo → lunes…sábado → app → end card «crea tu cuenta gratis» → foto celebrando «¡y haz de cada partida un torneo!». The table above is the v1 plan.

**Texto VO v1 (superseded):**
> Grupo: Los Severianos. Lunes: ¿golf el sábado? Martes: yo a las nueve no puedo. Miércoles: ¿y el domingo? Jueves: tengo una comunión. Viernes: sesenta y tres mensajes… y el sábado, en el tee del uno, estás tú solo. Con Bola Perdida propones la partida una vez, y se apuntan los que de verdad van a ir. Sin encuestas. Sin audios de cuatro minutos. Crea tu cuenta gratis en bolaperdida punto es. Haz de cada partida un torneo.

Notas de edición:
- La cabecera del grupo (avatar redondo con la foto 0B + nombre + «desde 2019») se queda fija arriba durante los días de la semana, como una app de chat real. Las burbujas llevan el nombre de quien escribe.
- Las burbujas de chat las monta Claude como overlay (fuentes y colores de marca, estilo chat genérico), zona superior-media (y ≈ 350–900 px), fuera de los safe zones. Las captions van al ~75 % como siempre: no se pisan.
- La IA **no** debe dibujar texto en la pantalla del móvil (sale ilegible): en los prompts la pantalla queda de espaldas, desenfocada o solo como brillo.
- Zoom/pan suave en cada still; corte seco en cada día (ritmo de "running gag", como reel 04).
- Dejar hueco para la música que añade el owner en CapCut.

## ChatGPT image prompts
Cómo usarlos: **una sola conversación en ChatGPT**, en orden. Primero el bloque de personaje + estilo, luego cada escena. Pedir siempre formato vertical (ChatGPT da 1024×1536; Claude recorta a 9:16). Si la cara cambia entre escenas, responder: «Mantén exactamente la misma cara, peso, pelo y ropa que en la imagen anterior».

Guardar los resultados en `assets/hook/` como `00-foto-grupo.jpg`, `01-lunes.jpg` … `07-final.jpg`.

### 0 · Personaje y estilo (pegar primero)
> Vamos a crear una serie de 7 fotografías verticales (formato 9:16) del mismo personaje, para un reel de humor sobre golf amateur. Mantén al personaje idéntico en todas.
>
> PERSONAJE: hombre español de unos 45 años, golfista amateur entusiasta, ligeramente fondón, barba corta con algunas canas, pelo castaño corto, cara simpática y expresiva. Viste un polo de golf azul marino y una gorra de golf beige sin logotipos. No debe parecerse a ningún famoso ni persona real.
>
> ESTILO: fotografía realista y cinematográfica, como un fotograma de película, objetivo 35 mm, poca profundidad de campo, color natural y cálido, grano sutil. Expresiones exageradas pero creíbles, tono de comedia. Sin texto, sin logotipos, sin marcas, sin marcas de agua en ninguna parte. Las pantallas de móvil nunca muestran texto legible: o están de espaldas a la cámara o desenfocadas, solo se ve su brillo.
>
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### 0B · La foto del grupo «Los Severianos» (justo después del bloque 0)
> Imagen 0B (vertical 9:16, con las caras en el centro porque también se usará recortada en círculo): la foto de perfil de un grupo de amigos golfistas, tomada en 2019. El personaje y tres amigos españoles de entre 40 y 55 años (uno calvo y alto, uno bajito con bigote, uno con melena canosa) posan apretados dentro y alrededor de un buggy de golf como si fueran un grupo de música de los 90: gafas de sol, brazos cruzados, miradas intensas a cámara, uno subido al asiento señalando a cámara, otro sujetando un palo como si fuera una guitarra. Llevan polos de colores chillones a juego (rosa, verde lima, naranja) y gorras. Foto con flash directo, algo sobreexpuesta, encuadre un poco torcido, como hecha con un móvil antiguo al atardecer en un campo de golf. Muy cutre y muy entrañable. Ninguno debe parecerse a personas reales. Sin texto ni logotipos.

### 1 · Lunes — la ilusión
> Imagen 1 (vertical 9:16): Lunes por la noche, salón de un piso español, luz cálida de lámpara. El personaje está sentado en el sofá, inclinado hacia delante, escribiendo con los dos pulgares en el móvil con una sonrisa enorme de ilusión. Lleva la gorra de golf puesta aunque está en casa. Al fondo, apoyada en la pared, su bolsa de palos de golf. La pantalla del móvil mira hacia él, no se ve. Plano medio, cámara ligeramente baja.

### 2 · Martes — primer "no puedo"
> Imagen 2 (vertical 9:16): Martes por la mañana, el mismo personaje (misma cara, misma ropa, sin gorra) sentado al volante de su coche en un atasco, con el móvil en la mano mirando la pantalla. Su sonrisa se está apagando: media sonrisa forzada, una ceja levantada. Luz de mañana gris entrando por el parabrisas, coches desenfocados detrás. Plano medio desde el asiento del copiloto.

### 3 · Miércoles — «¿y el domingo?»
> Imagen 3 (vertical 9:16): Miércoles por la noche, baño de casa. El mismo personaje con el cepillo de dientes en la boca y espuma, sujetando el móvil con la otra mano, mirándolo con cara de incredulidad total, ojos muy abiertos. Reflejo en el espejo. Luz fría de baño. Plano medio.

### 4 · Jueves — agotado
> Imagen 4 (vertical 9:16): Jueves, de madrugada, dormitorio a oscuras. El mismo personaje tumbado en la cama boca arriba, con el móvil sobre la cara, la cara iluminada solo por el brillo azulado de la pantalla. Expresión de agotamiento absoluto, ojeras, mirada perdida. A su lado, en la mesilla, una pelota de golf. Plano cenital ligeramente inclinado.

### 5 · Viernes — 63 mensajes
> Imagen 5 (vertical 9:16): Viernes, cena familiar en un comedor español. El móvil del personaje está boca abajo sobre la mesa, vibrando (pequeño desenfoque de movimiento). El personaje se tapa la cara con una mano, avergonzado y desesperado. A su alrededor, su pareja y dos adolescentes le miran fijamente con cara de "otra vez el grupo del golf". Plato de tortilla y pan en la mesa. Luz cálida de lámpara de techo. Plano medio-general.

### 6 · Sábado — solo en el tee del 1 (punchline)
> Imagen 6 (vertical 9:16): Sábado a las 9:00, tee del hoyo 1 de un campo de golf en España, amanecer con niebla baja y luz dorada, pinos y encinas al fondo. El mismo personaje, vestido de golf completo con la gorra beige, solo en el tee, con su bolsa de palos al hombro, mirando a un lado y a otro buscando a alguien. No hay nadie más en todo el campo. Solo una paloma a su lado. Composición amplia con mucho espacio vacío alrededor para remarcar la soledad. Tono melancólico y cómico. Sin carteles, banderas con logotipos ni nombres de club.

### 7 · Final — con Bola Perdida sí se juega
> Imagen 7 (vertical 9:16): El mismo tee del hoyo 1, misma luz dorada de mañana, pero ahora el personaje está feliz, riéndose, chocando el puño con tres compañeros de juego nuevos: una mujer de unos 35 años, un hombre joven de unos 28 y un señor de unos 60. Todos vestidos de golf, con sus bolsas, ambiente de buen rollo. Ninguno debe parecerse a personas reales. Sin logotipos. Plano medio-general.

## Assets needed
- [x] 8 imágenes ChatGPT (owner) → `assets/hook/00-foto-grupo.jpg`, `01-lunes.jpg` … `07-final.jpg`
- [ ] Grabación de pantalla de la app con datos demo: Partidas → Proponer partida → propuesta creada → sala de espera con jugadores entrando (desde `javifdezsainz/golf-league`, `scripts/landing-screenshots/`). Fallback: capturas `brand/app-screens/guia/proponer.webp`, `propuesta.webp`, `sala-de-espera.webp`, `unirme.webp` con zoom/pan.
- [x] Voiceover ElevenLabs (Claude): `tools/tts.py` → `assets/voiceover.mp3` + `.words.json`
- [x] Overlays de chat + end card (Claude)

## Music / sound
Sin música (la añade el owner en CapCut). Opcional: sonido de notificación de chat genérico (royalty-free) en cada burbuja, a confirmar.

## Caption
> Final publishing copy lives in `post.md`. This section is the draft.

Todos tenemos un grupo como Los Severianos ⛳🍺

¿Cuántos mensajes llevas en el grupo para cuadrar la partida del sábado? 📱⛳

Con Bola Perdida propones la partida una vez y se apuntan los que de verdad van a ir. Sin encuestas, sin audios de cuatro minutos.

Crea tu cuenta gratis (link en bio) 👉 bolaperdida.es
Cada partida, un torneo.

¿Cómo se llama tu grupo de golf? Te leemos 👇
Y etiqueta a ese amigo que siempre tiene una comunión.

## Hashtags
#golf #golfamateur #golfespaña #golfistas #handicap #stableford #humorgolf #golflife #bolaperdida #ligadegolf

## CTA
- Principal: «Crea tu cuenta gratis en bolaperdida.es» + end card «Haz de cada partida un torneo».
- Engagement: «¿Cómo se llama tu grupo de golf?» (los nombres de grupo dan muchos comentarios) + «Etiqueta a ese amigo que siempre tiene una comunión» (en el copy).
- Alternativa (variante B): comentario-keyword «Escribe GRUPO en los comentarios y te enviamos el enlace».
- UTM: `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=grupo-whatsapp`

## Risks / rights
- **WhatsApp es una marca registrada.** Para ir seguros: la palabra «WhatsApp» queda solo en el nombre interno del reel; en VO, captions y copy decimos «el grupo». En imagen nunca aparece su logo ni su nombre. **Owner decision (2026-12-01): the chat screens deliberately look like WhatsApp** (colours and layout) so the joke is recognised instantly. Low risk (parody/descriptive, no logo); revisit if the reel is ever used in paid ads. *(Owner: si queréis nombrarlo en el copy, decidid vosotros; es uso descriptivo y bajo riesgo, pero no lo recomiendo en pantalla.)*
- «Los Severianos» es un guiño a Seve, pero solo como nombre de pila genérico: no usamos su imagen, su cara ni su firma. Bajo riesgo; si prefieres evitar cualquier asociación, usa una de las alternativas.
- Personajes generados con IA, sin parecido a personas reales. Sin campos ni clubes identificables.

## Production notes
- 2026-12-01 · `00-foto-grupo.jpg` received (941×1672, ≈9:16). **Protagonist = pink polo, beige cap, grey-ish beard (centre front).** All later scenes must match his face. Avatar crop: square 900×900 at (20,250) so all four heads fit in the circle.
- 2026-12-01 · `01-lunes.jpg` received (941×1672). Face matches 0B. Face sits at ~y 25–45 % of frame: chat bubble goes top-left over the lamp (not over his face); caption at 75 % sits on his legs, fine.
- 2026-12-01 · `02-martes.jpg` received (941×1672). Face matches. Bubble goes top-right over the window/traffic (face is centre-left).
- 2026-12-01 · `03-miercoles.jpg` received. Face matches, great expression. Bubble top-right over the shower glass (narrow space: keep bubble compact).
- 2026-12-01 · `04-jueves.jpg` received. Face matches. Dark frame: bubble lower-left over the dark T-shirt/duvet (y ~60–70 %, above captions) or top-left over the pillow; avoid the golf ball on the nightstand (top-right).
- 2026-12-01 · `05-viernes.jpg` received. Face matches (hand over eyes, beard visible). Image already has small "vibration" arcs by the phone: keep. "63 mensajes" counter top-left over the glass cabinet (y ~15–28 %); caption at 75 % sits over the tortilla, fine.
- 2026-12-01 · `06-sabado.jpg` received. Face matches; pigeon present, no club branding. Face is small: start wide (loneliness), slow push-in ≤1.3× toward him; maybe slight pan to the pigeon on «tú solo». "SÁBADO · 9:00" top-right over the sky; caption at 75 % over the grass.
- 2026-12-01 · `07-final.jpg` received. Face matches; 3 new partners + pigeon callback, no logos. All 8 hook images done.
- 2026-12-01 · Owner wanted the group chat itself on screen → **4 full-screen chat screens** rendered by Claude (`assets/chat/chat-*.png`, source `assets/chat/screens.json`, template `tools/chat-screen/`). Generic chat UI in brand colours (no WhatsApp logo/green/wallpaper). Photos and chats now alternate (~1.2 s per shot); the photos only carry the day label, no bubbles. Chat content sits between y 470–1320 px, clear of the platform UI and of the captions at ~75 %.
- 2026-12-01 · Owner: the first chat design "no recuerda a un WhatsApp" → restyled to a **WhatsApp-like look** (teal header with video/call icons, beige background, light-green outgoing bubbles with tails and blue ticks, voice note, poll, "63 MENSAJES NO LEÍDOS" banner, green unread badge). Still no WhatsApp logo or name on screen, and the background pattern is our own (golf balls and flags), not WhatsApp's wallpaper. **Owner decision:** the WhatsApp look is used deliberately, as a parody of everyday life.
- 2026-12-01 · Owner: make it look even more like WhatsApp **on an iPhone** (owner shared a private screenshot as a style reference; not stored). Restyled: iOS status bar, frosted header with round back button, avatar, name + members and a call pill; large bubbles with iOS tails and blue double ticks; "+" / input / camera / green mic bar; sentence-case day pills. Friday screen: **group photo changed to the pigeon** (cropped from `06-sabado.jpg`, `assets/chat/avatar-paloma.jpg`): it follows from «Toni ha cambiado la foto del grupo» and sets up the pigeon on Saturday.
- 2026-12-01 · Owner cleared `brand/photos/grupo.webp` (end card). End card rebuilt inside the safe area (`tools/end-card/`).
- 2026-12-01 · **v1 built** with `tools/build_reel.py` from `timeline.json` (VO 31.6 s; video 33.6 s with 2.3 s hold on the end card). App section uses the screenshots (partidas → proponer → unirme, players 3/4) on green, so captions never sit on app UI. Day labels dropped from the photos (they repeated the captions); only «SÁBADO · 9:00» stays.
