# Carrusel C4: Organizar una partida: antes 63 mensajes, ahora 3 pasos

- Tipo: carousel (feed) · 1080×1350 · 7 slides
- Pilar: cómo funciona la app (2) con el chiste del grupo de WhatsApp (1) como gancho
- Objetivo: **compartidos** («mándaselo al que organiza siempre») + guardados
- Estado: **v2 en revisión** (2026-12-02). Enfoque «Antes vs ahora» elegido por el owner entre 3 opciones. Corrección del owner: el QR es solo para «Jugar ahora», no para una partida propuesta → el paso 3 es «el organizador abre la tarjeta para todos».
- Enlaza con el reel 1 «El grupo de WhatsApp» (mismo chat «Los Severianos», mismos 63 mensajes): mejor publicarlo después del reel.

## Slides (texto en `slides.json`)
1. **Portada**: «ORGANIZAR UNA PARTIDA: ANTES, **63 MENSAJES**» + caja lima «AHORA, 3 PASOS» + iconos (chat, bandera, jugadores, trofeo).
2. **Antes** (claro): «4 días de grupo». Lunes «¿Golf el sábado?» · martes a jueves «yo a las 9 no puedo», «¿y el domingo?», un audio de 4 minutos… · viernes «¿lo dejamos para la semana que viene?» · **Partidas jugadas: 0.** Pantalla: chat «Los Severianos» del reel 1 rehecho en proporción iPhone (`assets/chat.json` → `assets/antes-chat.png`, 1080×2338, `tools/chat-screen` con `"phone": true`; recreación propia, sin marca de WhatsApp).
3. **Paso 1: propón.** Club, día y hora. Ya está. De liga o amistosa, de 2 a 4 jugadores. (`guia/proponer.webp`)
4. **Paso 2: se apuntan solos.** Tu partida sale en Propuestas abiertas a los que suelen jugar ese día (disponibilidad) y se apuntan con un toque. ¿Prefieres a los tuyos? Invítalos y les llega un aviso. Sin encuestas. Sin «¿quién falta?». (`guia/partidas.webp` entera)
5. **Paso 3: a jugar.** En el campo, el organizador abre la tarjeta para todos. Cada uno apunta en el móvil su tarjeta y la de su marcador. ¿Sin cobertura en el 12? Se envía sola al volver la señal. (`guia/tarjeta.webp`)
6. **Y al acabar: resultado y liga** (claro). Puntos Stableford con tu hándicap y puntos para la clasificación. Sin calculadora: tú, directo al hoyo 19. Sticker GRATIS. (`guia/resultado.webp`)
7. **CTA**: «Mándaselo al que organiza siempre las partidas 👇» + comentario «@toni ¿lo dejamos para la semana que viene? 😂» + logo + «Cada partida, un torneo.» + bolaperdida.es

## Producción
- v2 (2026-12-02, owner): pantallas de móvil siempre enteras y en proporción de iPhone (v1 tenía recortes en las slides 2 y 4).
- v1 (2026-12-02): `node tools/carousel/render.js posts/2026-12-02-organiza-tu-partida/slides.json` → `output/01–07.png`. Sin fotos de ChatGPT (todo gráfico + capturas reales con datos demo).
