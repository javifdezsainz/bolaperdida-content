# Feedback: Tres minutos

## Guion (2026-12-30)
- Owner: trazo sencillo en blanco y negro; los palitos «podría ser», pero prefiere humor gráfico clásico de prensa.
- Owner: «me gusta el formato de contar 3-4 situaciones sin voz en off en tipo cómic con un par de viñetas por página».
- Owner: la página 3 (encuentran nueve bolas) «no funciona». Elige «La provisional», con su frase: «Ahí la encuentro seguro».

## Imágenes (2026-12-30)
- Owner (imagen 1, señalan): «no funciona, no están señalando el vuelo de una bola». Señalar al cielo o a los pies no se lee como seguir una bola. → Nuevo prompt: todos miran a lo lejos, brazos estirados en horizontal, cada uno hacia un lado del campo (izquierda, fondo, lector, derecha). El prompt 1 del brief queda descartado.
- Imagen 1 válida: `assets/hook/v2-senalan.png` (tercera versión, el alto mira hacia donde señala).
- Owner: el bajito siempre ha tenido bigote. Forma parte del personaje: comprobarlo en todas las imágenes.

## Páginas 1 y 2, borrador (2026-12-30)
- Owner, página 1: en la primera viñeta deben verse varias bolas que no se puedan distinguir, y algún palo de golf y guantes, para que se sepa que son golfistas.
- Owner, página 2: en la viñeta de arriba se nota que la imagen está reutilizada; deben mirar al horizonte intentando seguir la bola. → No recortar una imagen ya usada para otra viñeta.
- Cambios: palos permitidos en la serie (en el suelo o apoyados, sin swings) y guante en la mano izquierda de los cuatro, también en la imagen 1 (señalan).
- Pendiente del owner: primer plano de bolas idénticas en lugar de la viñeta vacía (P1, abajo) y si se cambia el orden de las páginas 1 y 2.
- Owner: la viñeta «Por ahí» debe partir de la posición de la viñeta anterior, para dar continuidad; el alto no puede señalar igual que el bajo. Imagen final: `p1b-senalan.png` (retoque en `retoque_senalan.py`).
- El vuelo pasa a ser la página 1 y las bolas la 2 (propuesta de Claude, el owner aún no ha contestado). La pregunta de la P1 queda en «¿Dónde ha caído?» y la hace Él, que acaba de pegar.

## v1 (2026-12-30)
- Primer montaje completo, 33,8 s, sin música. A la espera de comentarios. Añadidos de Claude: golpe, paso de hoja y grillos muy bajos, y la bola parpadea en la última viñeta.
- Owner: «tiene un ruido muy raro justo al comienzo». Era el golpe de golf (efecto generado, saturado).

## v2 (2026-12-30)
- Fuera el golpe: el reel empieza en silencio hasta el primer paso de página (4,6 s). El resto, igual.
- Owner: envía su montaje de CapCut con música, sin comentarios. Revisado: sale de la v2 (sin el golpe), voz 16,8 dB sobre la música, sin fotogramas negros.
- La música en las páginas de cómic queda 3 dB por debajo de «Modo un jugador» y 6 dB por debajo de «La funda». Claude prepara `output/tres-minutos-final-musica-alta.mov` (+5 dB solo donde no hay voz) y se la ofrece al owner.
- Owner: elige la versión con la música más alta («1 alta») y aprueba el texto, el primer comentario y la fecha: martes 12 de enero, 11:00. **Aprobado.**
