# Reel: Perfil de búsqueda

- Date: 2026-12-20
- Pillar: 1 · Humour → core message «jugar acompañado» (+ 2 · app: partidas abiertas / de tu nivel)
- Platform(s): Instagram Reels (primary)
- Target length: **~24 s**
- Status: brief proposed, waiting for owner OK
- Backlog: R19

## Concept
Parodia de app de citas, pero para encontrar compañero de golf: un perfil con su foto y lo que busca («hándicap 20–25, madrugador, que no haga seis swings de práctica»), descartes de candidatos que fallan en lo que todo golfista reconoce, «¡match!» y primera «cita» en el tee del 1, con la incomodidad de una primera cita. Giro: en Bola Perdida es más fácil: buscas una partida de tu nivel, te apuntas y ya tienes con quién jugar.

Humor de reconocimiento (los seis swings de práctica, el hándicap «que dice tener», madrugar), nunca de burla. Tono: narrador con voz de anuncio romántico, muy serio, sobre cosas de golfista.

**Honestidad de producto:** la app **no** hace «match» ni tiene perfiles para buscar pareja de juego. La parodia es solo la parte de humor (pantallas inventadas, genéricas, sin parecerse a ninguna app real ni a su logo, colores o gesto característico); la parte de producto enseña lo real: partidas abiertas (con filtro, p. ej. «Hándicaps altos») y apuntarse.

## Hook (first 1–2 s)
- Visual: tarjeta de perfil a pantalla completa (diseño propio, estilo app de citas genérica): foto del protagonista sonriendo en el campo, «RUBÉN, 34» y debajo «Hándicap 22 · Madrugador».
- VO (narrador, tono de anuncio romántico): «Busco a alguien especial…»

## Script / voiceover
Narrador Martin Osborne (`eleven_v4`, stability 0.3), tono de anuncio romántico exagerado; Dani para Rubén en la cita.

| Time | Visual | Voiceover | On-screen text |
|---|---|---|---|
| 0–3 s | **Perfil** de Rubén (foto IA + nombre + «Hándicap 22 · Madrugador») | «[romantic, soft] Busco a alguien especial…» | (la tarjeta) |
| 3–6 s | Se despliega su «Busco»: líneas de la bio aparecen una a una | «Hándicap entre veinte y veinticinco. Que madrugue.» | BUSCO: HÁNDICAP 20–25 · QUE MADRUGUE |
| 6–9 s | **Candidato 1** (foto IA: haciendo swings de práctica) → desliza a la izquierda, ✕ rojo | «Que no haga seis swings de práctica…» | — |
| 9–12 s | **Candidato 2** (perfil «Hándicap 9»… foto IA: en el búnker, arena por todas partes) → ✕ | «[sarcastic] …y que su hándicap sea el de verdad.» | HÁNDICAP 9 (DICE) |
| 12–14 s | Pantalla «¡ES UN MATCH!» con las dos fotos (Rubén + Álex) | «[euphoric] ¡Es un match!» | ¡ES UN MATCH! |
| 14–17 s | **Img** Primera cita: tee del 1, 8 de la mañana, Rubén y Álex se dan la mano, sonrisa incómoda, cada uno con su bolsa | Rubén (Dani): «[nervous] Hola… ¿Driver o hierro?» + medio segundo de silencio | — |
| 17–20.5 s | **App** Partidas abiertas (spot en las partidas) → Unirme: Jugadores (3/4) | «[upbeat] En Bola Perdida es más fácil: buscas una partida de tu nivel, te apuntas… y ya tienes con quién jugar.» | — |
| 20.5–23 s | End card | «Crea tu cuenta gratis en bolaperdida punto es…» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |
| 23–25 s | **Img** Rubén y Álex (y dos más) brindando en la terraza tras la vuelta, ya amigos | «¡y haz de cada partida un torneo!» | — |

**Texto VO (borrador para TTS):**
> Narrador: [romantic, soft] Busco a alguien especial… Hándicap entre veinte y veinticinco. Que madrugue. Que no haga seis swings de práctica… [sarcastic] y que su hándicap sea el de verdad. [euphoric] ¡Es un match!
> Rubén (Dani): [nervous] Hola… ¿Driver o hierro?
> Narrador: [upbeat] En Bola Perdida es más fácil: buscas una partida de tu nivel, te apuntas… y ya tienes con quién jugar. [upbeat, energetic] Crea tu cuenta gratis en bolaperdida punto es… [confident] ¡y haz de cada partida un torneo!

Notas de edición:
- Pantallas de perfil/match: diseño propio (HTML → PNG con Playwright, como `tools/chat-screen`), proporción iPhone, fuente del sistema iOS, tarjetas con esquinas redondeadas, ✕ / ♥ genéricos. Nada de logos, nombres, llama, colores ni tipografías de ninguna app de citas real.
- Deslizar = animación sencilla en el montaje (la tarjeta sale hacia la izquierda girando un poco, ✕ rojo).
- App real a pantalla completa con `spot` (learning 2026-12-02); banda oscura bajo captions.
- Safe zones: nada arriba de 250 px ni por debajo de 1520 px. Sin música (CapCut).

## Assets needed
- [ ] 5 imágenes ChatGPT (owner): perfil de Rubén, candidato 1 (swings de práctica), candidato 2 (búnker), primera cita en el tee del 1, terraza final
- [ ] Pantallas de perfil y «match» (Claude, plantilla propia)
- [ ] App: `assets/app/partidas-abiertas.png` del reel anterior + `unirme.webp`
- [ ] VO (Claude): Martin Osborne + Dani

## Caption (draft; final copy goes to `post.md`)
💚 BUSCO COMPAÑERO DE GOLF

Hándicap 20–25. Madrugador. Que no haga seis swings de práctica. Y que su hándicap sea el de verdad. 😅

En Bola Perdida no hace falta deslizar: buscas una partida de tu nivel, te apuntas y ya tienes con quién jugar. En toda España, GRATIS.

👉 Crea tu cuenta en bolaperdida.es (enlace en la bio)

¿Qué pondrías tú en tu «busco»? 👇

Cada partida, un torneo.

## Hashtags
#BolaPerdida #GolfAmateur #GolfEspaña #HumorGolf

## CTA
- Principal: «Crea tu cuenta gratis en bolaperdida.es» + «Haz de cada partida un torneo».
- Engagement: «¿Qué pondrías tú en tu "busco"?»
- UTM: `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=perfil-de-busqueda`

## Risks / rights
- Parodia de un **género** (apps de citas), no de una app concreta: pantallas propias sin marcas, sin el icono de llama, sin sus colores; no se nombra ninguna app.
- Que no parezca que Bola Perdida tiene «match»: la parte de producto dice «buscas una partida… te apuntas», que es lo real.
- Personajes IA ~30–40, sin parecido con personas reales. Nombres ficticios (Rubén, Álex).
- Rigor golf: swings de práctica antes del golpe (real); guante en la mano izquierda del diestro; en el tee del 1 cada uno con su bolsa.
