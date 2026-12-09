# Test diario · semana 1 (sáb 12 – jue 17 dic 2026)

Type: stories (formato nuevo «Test del día», decidido por el dueño el 2026-12-09)
Status: approved (dueño, 2026-12-09) · programado sáb 12 – jue 17 dic (09:00 pregunta, 19:00 respuesta)

## Formato
- **Sábado a jueves**, automático (API, sin sticker: se responde por mensaje).
- **09:00** pregunta (frame impar) · **19:00** respuesta el mismo día (frame par: misma pregunta, la correcta en lima con ✓ + explicación de una línea).
- El viernes, las 6 en el feed como carrusel: `posts/2026-12-18-test-semana-1/`.
- Temas: reglas, majors, jugadores famosos, anécdotas y curiosidades. Solo datos verificados (fuentes abajo).

## Preguntas
| Día | Tema | Pregunta | A | B | C | Correcta | Explicación |
|---|---|---|---|---|---|---|---|
| Sáb 12 | Reglas | Has perdido la bola. ¿Cuánto tiempo tienes para buscarla? | 5 minutos | 3 minutos | Hasta que el grupo de atrás empiece a gritar | B | 3 min desde que empiezas a buscar (regla 18.2a); hasta 2019 eran 5; si no aparece, golpe de penalidad y repites |
| Dom 13 | Majors | ¿Cuántos majors ganó Seve Ballesteros? | 3 | 5 | 7 | B | 3 Open (1979, 1984, 1988) + 2 Masters (1980, 1983) |
| Lun 14 | Anécdotas | ¿Se ha jugado al golf en la Luna? | Sí, en 1971 | No, es un bulo | Sí, en 1969, con Armstrong | A | Alan Shepard, Apolo 14, feb 1971, hierro 6 improvisado; las bolas siguen allí |
| Mar 15 | Reglas | Le das dos veces a la bola en un mismo swing sin querer. ¿Cuántos golpes? | Dos | Uno, sin penalidad | Uno, más uno de penalidad | B | Regla 10.1a (desde 2019): un golpe, sin penalidad, la bola se juega donde quede |
| Mié 16 | Curiosidades | ¿Por qué un campo tiene 18 hoyos? | Botella de whisky de 18 tragos | St Andrews pasó de 22 a 18 hoyos | Lo decidió un rey escocés | B | 4 oct 1764, St Andrews pasa de 22 a 18; el resto copió el modelo; lo del whisky es leyenda |
| Jue 17 | Majors | ¿Cuál fue el primer major de Jon Rahm? | Masters 2023 | US Open 2021 | Open Championship 2022 | B | US Open 2021, Torrey Pines, birdie en el 17 y el 18; primer español en ganarlo |

Nota: la correcta es la B en 5 de 6; en las próximas tandas se reparte A/B/C (`quiz.py used`).

## Fuentes
- Regla 18.2a (3 minutos): randa.org/rog/the-rules-of-golf/rule-18 · usga.org (Rules modernization, reduced search time)
- Regla 10.1a (doble golpe): randa.org/rog/the-rules-of-golf/rule-10 · usga.org (ball accidentally struck more than once)
- St Andrews 22 → 18 (1764): en.wikipedia.org/wiki/Old_Course_at_St_Andrews · golfdigest.com «why does a golf course have 18 holes»
- Seve (5 majors), Shepard (Apolo 14, 1971), Rahm (US Open 2021): datos de referencia conocidos

## Archivos
`slides.json` → `output/01.png … 12.png` (01 = pregunta sáb, 02 = respuesta sáb, …). Sin fotos ni imágenes de jugadores reales (solo texto).
