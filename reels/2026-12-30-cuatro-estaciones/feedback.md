# Feedback: Cuatro estaciones

## v1 (owner, 2026-12-30, 21:53)
1. «También» suena raro: debe sonar natural → «Yo también.» (Antonio, toma nueva).
2. Hoyo 7: solo «Voy a ser padre»; fuera «Eres el primero que lo sabe». Tomás debería mirarlo y ponerle el brazo en el hombro → imagen nueva `03b-mano.png`, pedida al owner; `montar.py` la usa en cuanto exista.
3. «¿El sábado que viene?» suena muy juvenil → voz de «Pues jugamos callados» (Rodrigo). Es la de Julián, así que ahora pregunta Julián y contesta Tomás (Luis); Tomás conserva a Luis en «¿Vienes sola?».
4. La voz de Alba, más juvenil → tres opciones enviadas (`assets/casting/casting-alba.mp4`): Lía `anxpogu2yu4T91ajAsSp` (puesta por ahora), Alba `5gLTD5SjO7q6dFtEZlUY`, Raquel `1eHrpOW5l98cxiSRjbzJ`.
5. «Tu cuento empieza…» no gusta (cursi) → cuatro opciones en una tarjeta; en el audio va «El sábado que viene, no juegues solo». Las tomas de las otras son `c2`, `c3` y `c4`.

## Voces de la v2 (owner, 21:56)
- Alba = **Lía**, elegida. El «Sí» en susurro parecía un gemido: fuera etiquetas `[shy, soft]` y monosílabos sueltos; ahora «Sí, vengo sola.» (`lsb`, stability 0.6). Alternativa enviada: «Sí. ¿Puedo jugar con vosotros?» (`lpb`).
- Cierre aprobado: «El sábado que viene, no juegues solo. Bolaperdida punto es.»
- Alba dice «Sí, vengo sola.» (opción 1, elegida por el owner, 21:57).

## v2 (enviada 2026-12-30, 22:03): 44,8 s
Hoyo 7: tras «Voy a ser padre», corte a `03b-mano.png` en un plano algo más cerrado (en la imagen nueva cambian el color de las bolsas y el fondo).

## v3 (owner, 22:04)
- La transición entre las dos imágenes del hoyo 7 quedaba rara: se queda solo `03b-mano.png`, entera. `03-verano.png` ya no se usa. El resto es idéntico a la v2.

## v4 (owner, 22:10)
- «Hay partidas que duran toda la vida…» no convencía → «A los amigos de toda la vida también hubo que conocerlos un día.» (elegida en tarjeta; toma `mxa`). Dura 42,7 s. El titular del texto cambia igual.

## v5 (owner, 22:14)
- Los de mediana edad y los mayores deben tener la misma voz; gustan las del apretón de manos → Julián, Rodrigo de los 40 en adelante (ya era así); Tomás, Luis también en «Hoy no tengo ganas de hablar.» (toma `lt1`, antes Alejandro). Nada más cambia; misma duración.

## v6 (owner, 22:17)
- Tras «Voy a ser padre» faltaba una enhorabuena → Tomás: «Enhorabuena, amigo.» (Luis, toma `en2`; «amigo» para no dejar una palabra suelta). Dura 44 s.

## Exportación de CapCut con música (owner, 22:25)
- Es la v6, a 720×1280. La voz queda 4,1 dB por encima de la música (mínimo de la marca: 10 dB), peor desde el hoyo 7.
- `musica-javi`: su audio sin tocar + imagen v6 a 1080×1920. `musica-ajustada`: igual, pero la música baja solo mientras alguien habla (`duck_music.py swap … --hook-end 0`): 12,7 dB.
- Elegida (owner, 23:20): «Más baja cuando hablan» → `cuatro-estaciones-final.mp4`.
