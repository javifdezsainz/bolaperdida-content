# Reel: ¿Cuántos has hecho?

- Date: 2026-12-02
- Pillar: 1 · Humour / pain point (+ 2 · how the app works)
- Platform(s): Instagram Reels (primary)
- Target length: **~20 s** (still testing shorter reels: avg watch time is 3–8 s, see `learnings.md`)
- Status: **ready** (owner approved final, 2026-12-02; for Monday plan) (`output/cuantos-has-hecho-final.mov`)
- Backlog: #3

## Concept
La memoria selectiva del amateur con la tarjeta: «¿Cuántos has hecho? —Un cuatro.» …sin contar el del búnker, que «era un swing de práctica». En Bola Perdida tu tarjeta la apunta también tu marcador, y si no coincide, sale en rojo.

Tono: nos reímos **con** él (todos hemos «olvidado» un golpe), nunca le llamamos tramposo. Termina riéndose con su marcadora: pillado, pero con buen rollo.

**Personaje recurrente:** el protagonista del reel 2 (el «rey», bigote, polo rojo, visera blanca) y su marcadora es **ana** (la chica de la coleta del reel 2). Encaja con las pantallas de la app, donde javi (tú) tiene foto y su marcadora es ana. Empieza una «serie» con el mismo personaje.

## Hook (first 1–2 s)
- Visual: en el green, ana le pregunta con el lápiz en la mano; él, muy digno, levanta cuatro dedos.
- **Texto en pantalla desde el fotograma 1**: «¿CUÁNTOS HAS HECHO?» → al responder, «UN 4.» (Barlow Condensed 800, blanco; «4» en lima; zona y ≈ 300–560 px).
- VO: «¿Cuántos has hecho? —Un cuatro.»

## Script / voiceover
Voz: ElevenLabs Martin Osborne, `eleven_v4`, stability 0.3 (`brand/voice.md`). ~48 palabras ≈ 19–21 s.

| Time | Visual | Voiceover | On-screen text |
|---|---|---|---|
| 0–2.5 s | **Img 1** Green: ana pregunta, él levanta 4 dedos muy digno (push-in) | «¿Cuántos has hecho? —Un cuatro.» | ¿CUÁNTOS HAS HECHO? → UN 4. |
| 2.5–4.5 s | **Img 2** Flashback búnker: explosión de arena, la bola sigue ahí (zoom rápido a la bola) | «Un cuatro… sin contar el del búnker.» | — |
| 4.5–7 s | **Img 3** Él rastrillando el búnker a toda prisa, silbando, mirando a otro lado | «Era un swing de práctica.» | — |
| 7–9.5 s | **App** Jugadores de la partida: «marcador: ana» (pan) | «Pero en Bola Perdida, tu tarjeta también la apunta tu marcador.» | — |
| 9.5–12 s | **App** Tarjeta en rojo: «Diferencia: tu marcador anotó 5» + hoyo con «!» (pantalla completa) | «Y si no coincide…» | — |
| 12–14 s | **Img 4** Ana le enseña el móvil con una ceja levantada; él, sonrisa de pillado | «…sale en rojo.» | EN ROJO |
| 14–16 s | **App** Resultado / clasificación con fotos | «Compite con tu hándicap. De verdad.» | (captions) |
| 16–19 s | End card verde | «Crea tu cuenta gratis en bolaperdida punto es…» | CADA PARTIDA, UN TORNEO. · bolaperdida.es |
| 19–21 s | **Img 5** Los dos se ríen chocando los cinco en el green | «¡Y haz de cada partida un torneo!» | — |

**Texto VO (eleven_v4, con etiquetas):**
> [curious] ¿Cuántos has hecho? [proud, confident] Un cuatro. [pause] [sarcastic] Un cuatro… sin contar el del búnker. [deadpan] Era un swing de práctica. [excited] Pero en Bola Perdida, tu tarjeta también la apunta tu marcador. [playful] Y si no coincide… [dramatic] ¡sale en rojo! [upbeat, energetic] Compite con tu hándicap. De verdad. Crea tu cuenta gratis en bolaperdida punto es… [confident] ¡y haz de cada partida un torneo!

Notas:
- Las cuentas cuadran con la pantalla real de la app: él apunta **4**, su marcadora anota **5** (el golpe del búnker). Pantalla `brand/app-screens/guia/diferencia.webp` (tal cual, datos demo). Ojo: en esa pantalla él «marca a luis», no a ana; no se lee en el reel si mostramos solo la parte de arriba (TU TARJETA en rojo + hoyo 3 con «!»).
- «marcador: ana» sale en `marcadores.webp` (Jugadores 4/4, con fotos).
- Ritmo: ningún plano > 3 s; el giro a la app antes de los 8 s.
- Pantallas a pantalla completa en proporción iPhone, captions sobre banda oscura. Safe zones. Sin música (CapCut, owner).

## ChatGPT image prompts
Cómo usarlos: **una sola conversación en ChatGPT**. Adjuntar primero las dos imágenes de referencia del reel 2 (`reels/2026-12-02-el-rey-de-su-grupo/assets/hook/01-trofeo.jpg` para él y `05-tee-nuevos.jpg` para ana) con el bloque 0. Si la cara cambia: «Mantén exactamente la misma cara, pelo, bigote y ropa que en las imágenes de referencia».

Guardar en `assets/hook/` como `01-un-cuatro.jpg`, `02-bunker.jpg`, `03-rastrillo.jpg`, `04-pillado.jpg`, `05-choca.jpg`.

### 0 · Personajes y estilo (pegar primero, con las 2 imágenes adjuntas)
> Vamos a crear una serie de 5 fotografías verticales (formato 9:16) para un reel de humor sobre golf amateur. Te adjunto dos imágenes de referencia: mantén a los personajes idénticos en todas.
>
> PROTAGONISTA: el hombre del polo rojo de la primera imagen (unos 50 años, bigote poblado, pelo rizado canoso, visera blanca, algo de barriga, pantalón beige). Misma cara y misma ropa, sin logotipos.
>
> ANA: la mujer de la coleta de la segunda imagen (unos 35 años, coleta, visera), su compañera de partida y marcadora. Misma cara y ropa, sin logotipos.
>
> Ninguno debe parecerse a ningún famoso ni persona real.
>
> ESTILO: fotografía realista y cinematográfica, como un fotograma de película, objetivo 35 mm, poca profundidad de campo, color natural y cálido, grano sutil. Campo de golf en España (pinos, encinas, cielo amplio). Expresiones exageradas pero creíbles, tono de comedia. Sin texto, sin logotipos, sin marcas, sin marcas de agua. Las pantallas de móvil nunca muestran texto legible.
>
> Confírmame que lo has entendido y espera a que te pida la primera imagen.

### 1 · «Un cuatro» (hook)
> Imagen 1 (vertical 9:16): junto a la bandera en un green, mañana soleada. Ana, con un móvil en una mano, le mira con cara de «¿seguro?» y una ceja levantada. El protagonista, muy digno y orgulloso, con el putter bajo el brazo, levanta la mano mostrando claramente CUATRO dedos, barbilla alta y ojos medio cerrados, como quien dice una verdad indiscutible. Deja el tercio superior de la imagen con cielo despejado. Plano medio.

### 2 · El búnker
> Imagen 2 (vertical 9:16): el protagonista dentro de un búnker de arena profundo junto al green, en pleno golpe: una gran explosión de arena le cubre la cara y la visera, con gesto de esfuerzo desesperado… y la bola de golf sigue claramente en la arena a sus pies, sin moverse. Plano medio-bajo, cámara a la altura del búnker, arena suspendida en el aire con luz de contraluz.

### 3 · Borrando pruebas
> Imagen 3 (vertical 9:16): el mismo búnker. El protagonista, con arena aún en el polo y el bigote, rastrilla la arena a toda prisa con un rastrillo de búnker, silbando con los labios fruncidos y mirando hacia otro lado con cara de inocente exagerada, como quien borra las pruebas. Al fondo, desenfocada, se ve a Ana mirándole. Plano medio.

### 4 · Pillado
> Imagen 4 (vertical 9:16): en el green, Ana le enseña la pantalla de su móvil al protagonista (la pantalla mira hacia él, no se ve), con una ceja levantada y media sonrisa. Él la mira con una sonrisa forzada de pillado, encogido de hombros, una gota de sudor, la mano en la nuca. Deja espacio libre en la parte superior. Plano medio, luz de mañana.

### 5 · Choca esos cinco (cierre)
> Imagen 5 (vertical 9:16): en el green, el protagonista y Ana se ríen a carcajadas y chocan los cinco con energía, buen rollo total, él todavía con un poco de arena en el polo. Bandera del hoyo sin logotipos. Luz dorada de tarde. Plano medio, mucha energía.

## Assets needed
- [ ] 5 imágenes ChatGPT (owner) → `assets/hook/01-un-cuatro.jpg` … `05-choca.jpg`
- [ ] Pantallas de la app (Claude): `marcadores.webp`, `diferencia.webp`, `resultado.webp` (ya existen, con fotos)
- [ ] Voiceover ElevenLabs (Claude): `tools/tts.py` → `assets/voiceover.mp3` + `.words.json`
- [ ] Textos «¿CUÁNTOS HAS HECHO?», «UN 4.», «EN ROJO» + end card (Claude)

## Music / sound
Sin música (la añade el owner en CapCut). Al recibir el export: `tools/duck_music.py check|fix` (voz ≥ 10 dB sobre la música, sobre todo en hook y CTA).

## Caption (draft; final copy goes to `post.md`)
«¿Cuántos has hecho?» «Un cuatro.» 🤥⛳

…sin contar el del búnker, claro. Ese era un swing de práctica. 😅

En Bola Perdida tu tarjeta la apunta también tu marcador. Si no coincide, sale en rojo. Compites con tu hándicap, de verdad.

Crea tu cuenta gratis 👉 bolaperdida.es (enlace en la bio)
Cada partida, un torneo.

👇 Etiqueta a ese amigo que siempre «se olvida» de un golpe.

## Hashtags
#golf #golfamateur #golfespaña #humorgolf #bolaperdida #handicap #stableford

## CTA
- Principal: «Crea tu cuenta gratis en bolaperdida.es» + «Haz de cada partida un torneo».
- Engagement: «Etiqueta a ese amigo que siempre se olvida de un golpe».
- UTM: `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=cuantos-has-hecho`

## Risks / rights
- Personajes generados con IA (reutilizados del reel 2), sin parecido a personas reales. Sin campos ni clubes identificables.
- Pantallas de la app reales con datos demo.
- Tono: «memoria selectiva», no «trampa»; nadie queda mal, acaban riéndose juntos.
- Solapa con el reel #6 (7 golfistas, «el que no cuenta los golpes») y el carrusel C1: si sale este, en #6 ese tipo puede cambiarse.

## Production notes
- 2026-12-02 · Owner chose this idea from 4 options (excusas, sin cobertura, 7 golfistas reel, this one).
- 2026-12-02 · Owner: «como no salió, no cuenta» is not something golfers say → line changed to «Era un swing de práctica.»
- 2026-12-02 · `01-un-cuatro.jpg` received (941×1672). Owner: protagonist «quite similar» to reel 2 (moustache, curly grey hair, white visor, red polo, beige trousers): accepted. Four fingers clearly shown, eyes closed, chin up; ana with phone and «¿seguro?» look. Top ~38 % clear sky → «¿CUÁNTOS HAS HECHO?» / «UN 4.» at y ≈ 300–600 px. Faces at y ≈ 35–50 %, caption at 75 % sits on his polo. Logo check (zoomed): both visors have tiny illegible marks only; yellow flag plain. Edit: slow push-in toward the hand.
- 2026-12-02 · `02-bunker.jpg` received (941×1672). Face matches (moustache, curly hair, visor, red polo); great sand explosion, grimace, ball still in the sand. **The ball sits low (y ≈ 88 %, under the platform UI zone)** → edit: start wide on the explosion, then quick zoom ×1.6 toward the ball so it ends at y ≈ 55–65 %; captions for this shot raised (~45 %) or off so they don't cover the ball. Logo check: glove tab has a generic illegible emblem; flag plain. Sand on his polo → continuity for image 3.
- 2026-12-02 · `03-rastrillo.jpg` received (941×1672). Face matches, sand on polo and moustache (continuity with img 2); whistling lips, side-eye, raking fast. Ana in the background with arms crossed watching (in focus enough to read: good, she's the witness). Faces at y ≈ 15–30 %; caption at 75 % sits on his legs/sand. Edit: slight pan right→left following the rake, or punch-in to his face on «práctica». No logos.
- 2026-12-02 · `04-pillado.jpg` received (941×1672). Both faces match img 1; sand still on his polo (continuity). Ana holds the phone toward him with a knowing half-smile; he grins forced, hand on the back of his neck. Screen not visible (we see the back). Top ~38 % clear sky → «EN ROJO» there (y ≈ 300–600 px, red/white). Faces at y ≈ 40–55 %. Edit: slow push-in toward his face on «¡sale en rojo!». No logos.
- 2026-12-02 · `05-choca.jpg` received (941×1672). Both laughing, high five, sand still on his polo, golden light. Closing shot. No logos.
