# Banco de stories reutilizables (SB)

- Type: stories (1080×1920, una story por frame, ♻️ reutilizables cada ~4 semanas)
- Idea: backlog **SB** (aprobado por el dueño 2026-12-02)
- Spec: `slides.json` → `node tools/carousel/render.js posts/2026-12-03-banco-stories/slides.json`
- Sin caption (las stories nunca llevan). Stickers y enlace no van por API: las stories dicen «Enlace en la bio»; si el dueño las sube a mano, puede añadir el sticker indicado.

| # | Story | Uso | Fondo | Sticker (opcional, a mano) | Cuándo |
|---|---|---|---|---|---|
| 01 | **Q1** «¿Cuántas bolas has perdido hoy?» Respóndenos con el número | question | foto `assets/q1.jpg` (ChatGPT), con el cielo alargado por arriba (`q1-ext.jpg`) para que la cara quede bajo el texto | Pregunta «¿Cuántas?» | sábado 18:00 (después de jugar) |
| 02 | **Q4** «Confiesa: ¿cuántos swings de práctica haces?» 1 · 2 · 3+ | question | foto `assets/q4.jpg` (ChatGPT) | Encuesta 1 / 2 / 3+ | sábado o domingo |
| 03 | **Q5** «¿Qué tal la vuelta del finde?» Del 1 al 10 | question | foto `assets/q5.jpg` (ChatGPT) | Slider ⛳ o pregunta | lunes |
| 04 | **A1** «¿Hoyo 12 sin cobertura?» → se guarda en el móvil y se envía sola | app | pantalla real de la tarjeta sin conexión (reel 4) | enlace | cualquier día; buen apoyo del reel «Sin cobertura» |
| 05 | **A2** «¿Un 5… o eran 6?» → cuentas claras y amistades largas | app | `guia/diferencia` (diferencia en rojo) | enlace | apoyo del reel «¿Cuántos has hecho?» / C5 |
| 06 | **A3** «¿Ya estás en el tee? Jugar ahora» → QR | app | `guia/sala-de-espera` (QR) | enlace | fin de semana por la mañana |
| 07 | **A4** «¿Cuánto cuesta? Nada.» → gratis, solo tu licencia | app | `landing/liga` | enlace | cualquier día |
| 08 | **F1** «¿Plan para el sábado? Propón tu partida hoy» | weekly | `guia/partidas` (propuestas abiertas) | enlace | viernes 14:00 (alterna con «¿Juegas este finde?») |
| 09 | **R1** «Por si te lo perdiste 👀» + portada del post | recycle | portada del post recuperado | — | domingo 20:30 |

## Notas de copy (cambios aprobados por el dueño 2026-12-03)
- **A2**: el gancho aprobado «¿Un 5? ¿Seguro?» se suavizó a «¿Un 5… o eran 6?» (te dudas a ti mismo, no al compañero) y «tu marcador también apunta» → «cuentas claras y amistades largas», por el aprendizaje de C5 (el remate nunca acusador).
- **Q4**: «1 · 2 · 3 o más» → «1 · 2 · 3+» (en mayúsculas «3 O MÁS» se leía «30 más»).

## R1: plantilla
Cada uso: duplicar el slide R1 en un `slides.json` del plan cambiando `"post"` por el `output/01.png` (portada) del post recuperado, o por un fotograma del reel. El render guardado usa C1 «Los 7 golfistas» (el post más visto hasta ahora).

## Prompts de foto (ChatGPT) para Q1, Q4, Q5
Comunes: vertical 9:16 (1024×1536), fotorrealista, sin texto ni logos, sin personas reales reconocibles, golfistas de 25–38 años, la mitad superior despejada (cielo/árboles desenfocados) para el titular, las caras en la mitad inferior.

**Q1 (bolas perdidas)**
```
Photorealistic vertical photo 9:16 (1024x1536). A Spanish amateur golfer, man around 30, sporty polo and cap, crouched at the edge of thick rough and bushes on a sunny golf course, parting the tall grass with his golf club, searching for his lost ball with a comically desperate, resigned expression. Two golf balls that are clearly not his lie half hidden in the grass near him. Golden hour light, warm tones, shallow depth of field. The whole upper half of the image is clean: soft blurred sky and tree tops, no objects, leaving space for a headline. The golfer and his face are in the lower half of the frame. No text, no logos, no brand names, no watermarks.
```

**Q4 (swings de práctica)**
```
Photorealistic vertical photo 9:16 (1024x1536). On a sunny golf course tee box in Spain, a young amateur golfer (woman around 28, sporty outfit, visor) takes yet another very serious practice swing next to her ball, fully concentrated. Behind her, slightly out of focus, her three playing partners (men and a woman aged 25-38) wait impatiently: one looks at his watch, one leans on his driver rolling his eyes, one sits on the golf bag with a bored face. Funny, relatable amateur golf moment. Bright afternoon light. The upper half of the image is clean blue sky with a few soft clouds, leaving space for a headline; all people and faces are in the lower half. No text, no logos, no brand names, no watermarks.
```

**Q5 (vuelta del finde, lunes)**
```
Photorealistic vertical photo 9:16 (1024x1536). Four amateur golf friends aged 25-38 (mixed men and women, casual golf clothes) on the 18th green of a Spanish golf course at the end of a weekend round, reacting to their scores: one celebrates with arms raised and a big smile, one laughs holding a scorecard, one covers his face with his hand in mock despair, one shakes hands. Warm golden hour light, joyful atmosphere. The upper half of the image is clean warm sky and soft blurred trees, leaving space for a headline; all faces in the lower half. No text, no logos, no brand names, no watermarks.
```
