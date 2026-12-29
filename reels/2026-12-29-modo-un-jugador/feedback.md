# Feedback: Modo un jugador

## v1 (2026-12-29)
- Owner: «Cuando las bolas caen al lago no se entiende porque el jugador no hace swing. Lo mismo con el putt y la última imagen está poco pixelada y los personajes están demasiado detallados».

## v2 (2026-12-29)
- Lago: Nico hace el swing completo (subida, impacto, final) y la bola sale de su palo. Bola en el suelo antes de cada golpe.
- Último nivel: golpe de putt en cada intento; la bola sale al contacto.
- Todas las escenas pasan por una sola rejilla de 108x192 celdas (`assets/pixelate.py`). En la imagen 5, además, ropa plana y ojos y gafas redibujados.
- Brazos y palo se dibujan en `make_game.py` (`pose`, `SWING`): no hicieron falta imágenes nuevas.
- Vídeo y texto: sin aprobar todavía.
- Owner sobre la v2: «Has empeorado la primera imagen y está menos nítida que en la versión 1, compáralos. Último nivel, la tilde hace que quede la u demasiado pequeña».

## v3 (2026-12-29)
- La rejilla común de la v2 quitaba detalle a todas las escenas: menú, lago, green y «game over» vuelven a la imagen original. Solo la escena final sigue simplificada (feedback de la v1).
- Swing y putt se dibujan ahora con celdas de 6 px, como las de las imágenes originales.
- «ÚLTIMO»: Ú del mismo tamaño que las demás letras, con la tilde encima. Es la única mayúscula con tilde en los textos de píxel.
- Audio idéntico al de la v2. Vídeo y texto: sin aprobar todavía.
- Owner sobre la v3: pide rehacer la última imagen en ChatGPT, más pixelada, «porque la tuya no queda muy bien».

## v4 (2026-12-29)
- Escena final con la imagen nueva del owner (`05b-cuatro-pixelada.png`), tal cual. El resto del vídeo y el audio, iguales que en la v3.
- Vídeo y texto: sin aprobar todavía.
