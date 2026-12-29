# Feedback: Modo un jugador

## v1 (2026-12-29)
- Owner: «Cuando las bolas caen al lago no se entiende porque el jugador no hace swing. Lo mismo con el putt y la última imagen está poco pixelada y los personajes están demasiado detallados».

## v2 (2026-12-29)
- Lago: Nico hace el swing completo (subida, impacto, final) y la bola sale de su palo. Bola en el suelo antes de cada golpe.
- Último nivel: golpe de putt en cada intento; la bola sale al contacto.
- Todas las escenas pasan por una sola rejilla de 108x192 celdas (`assets/pixelate.py`). En la imagen 5, además, ropa plana y ojos y gafas redibujados.
- Brazos y palo se dibujan en `make_game.py` (`pose`, `SWING`): no hicieron falta imágenes nuevas.
- Vídeo y texto: sin aprobar todavía.
