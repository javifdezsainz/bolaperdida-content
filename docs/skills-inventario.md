# Migración a skills · Paso 1: inventario de reglas y cobertura

Estado: **revisado por el dueño (2026-12-03)**; skills escritas en la rama `herramientas/skills` (`.claude/skills/<nombre>/SKILL.md`). Nada en `main` ni en las tareas programadas hasta que el dueño lo apruebe (no antes del lunes 7).

Fuentes leídas: `CLAUDE.md`, `schedule/MONDAY.md`, `tools/dashboard.md`, `brand/*.md` (guidelines, voice, captions, calendar, carousels-stories, colors, references), `learnings.md`, los README de `tools/` (carousel, app-screens, docstrings de los scripts) y los **prompts de las 10 tareas programadas** (fuente de `/publicar` y `/metricas`).

## Destinos
| Código | Destino |
|---|---|
| **CL** | `CLAUDE.md` corto (reglas generales, mapa del repo, qué skill usar) |
| **REF** | Se queda en su documento de referencia (`brand/*`, `learnings.md`); las skills indicadas lo leen |
| `reel` `carrusel` `stories` `ideas` `plan` `programar` `publicar` `metricas` `dashboard` | La skill `/…` correspondiente |
| **común** | Skill `/cerrar-pieza`: los pasos finales iguales para cualquier pieza terminada (comprobar que está completa, preguntar «¿listo para el lunes o lo programamos ya?», merge, biblioteca, dashboard, check). Las tres skills de producción la llaman al final, en vez de repetir el bloque |

⚠️ = conflicto o regla desfasada entre fuentes → ver «Decisiones para el dueño» al final.

---

## 1. CLAUDE.md
| # | Regla | Destino |
|---|---|---|
| C1 | Antes de cualquier tarea leer guidelines, learnings, backlog y la carpeta de la pieza | CL (general) + cada skill lista sus lecturas concretas |
| C2 | Las reglas de marca mandan sobre las buenas prácticas generales | CL |
| C3 | Estructura del repo y de cada carpeta de reel (brief, assets, output, post.md, feedback.md) | CL (mapa) + reel |
| C4 | Actualizar `learnings.md` cuando un feedback del dueño generaliza | CL + reel, carrusel, stories |
| C5 | Una pieza (o lote) por conversación; guardar y hacer push antes de terminar | CL |
| C6 | Rama legible `<tipo>/<YYYY-MM-DD>-<slug>`, una por pieza; no se pueden borrar ramas desde la sesión | CL + común |
| C7 | Pieza final → preguntar «¿Lo dejo listo para el plan del lunes o lo programamos ya?» | común |
| C8 | Por defecto «listo para el lunes»: merge a main, push, `library.py add` (ready, con ficheros finales y post.md), idea en `ready`; sin cola | común |
| C9 | «Programar ya»: proponer 2–3 franjas de `calendar.md`, evitando las ocupadas en la cola y alternando el test; recomendada primero con su motivo; pregunta de opción múltiple; la elección es la aprobación | programar |
| C10 | Merge a main conservando ambos lados (backlog, learnings, queue son compartidos); las tareas solo leen main; el dueño nunca toca ramas | CL + programar |
| C11 | Se publica automáticamente **solo** lo aprobado (`status: approved` + hora del calendario) | CL + programar |
| C12 | `publish.py` copia la media final al repo público `bolaperdida-media` | publicar |
| C13 | Al aprobar: añadir a la cola, `publish.py check <id>`, tarea única a su hora que ejecuta `publish.py due --window 30` | programar |
| C14 | Tareas de publicación **ligadas a la sesión central** `session_01FK2U37XYVC4FNBDJmnJQim` (las de sesión nueva no tienen push) | programar |
| C15 | Para lo que el dueño debe ver: tarea extra de **solo lectura en sesión nueva** unos minutos después, con push | programar |
| C16 | Nunca poner nada en approved sin el OK explícito del dueño | CL + programar + plan |
| C17 | Tras editar la cola a mano: `publish.py page` | programar + plan |
| C18 | Reels: el dueño los comparte a su story; la story de apoyo lleva `skip_if_shared` (opción C) | programar + plan + publicar |
| C19 | Stickers y música en tendencia no van por API: las stories dicen «Enlace en la bio»; la música va mezclada en el MP4 ⚠️ | stories + reel |
| C20 | Plan del lunes: todas las franjas; 3 piezas nuevas (2 reels + 1 carrusel) de la biblioteca `ready`, hueco si no hay; stories y re-publicaciones también de la biblioteca primero | plan |
| C21 | Al aprobar el plan: renderizar, encolar como approved (también las piezas de feed), `check`, una tarea por hora, merge a main, dashboard | plan (usa los pasos de programar) |
| C22 | Objetivo del dueño: producir piezas listas durante la semana y el lunes solo aprobar | CL |
| C23 | Cierre de turno: `library.py check` y arreglar todo lo que liste | CL + todas |
| C24 | El mismo check corre como Stop hook (`.claude/settings.json`) | CL (el hook no cambia) |
| C25 | Cuando el dueño aprueba algo, actualizar en el mismo turno **todos** los sitios (post.md Status, notas de la biblioteca, backlog) | CL + común |
| C26 | Confirmar el brief (hook + guion) antes de producir, salvo modo autónomo | reel, carrusel, stories |
| C27 | Actualizar el estado de la idea según avanza | ideas (nuevo `ideas.json`) + común |
| C28 | Dashboard al día cada vez que cambian biblioteca o cola, antes de terminar el turno | dashboard (+ lo invocan común, programar, plan, publicar) |
| C29 | Toda pieza (stories incluidas) se registra en la biblioteca en cuanto es final; banco de stories en su propio chat | común + stories |
| C30 | Ítems de la cola con `"library": "<id>"`; textos con `library.py caption <id>` | programar + plan |
| C31 | Reels y carruseles siempre con texto; stories nunca; el texto se aprueba con la pieza | CL + reel, carrusel, stories, programar |
| C32 | Cada reel lleva su `post.md`; al publicar: fecha, enlace y cambios; métricas a las 48 h y 7 días | reel (crearlo) + metricas (rellenarlo) |
| C33 | Nada de material, música, logos o caras sin derechos confirmados; señalar lo arriesgado | CL + reel, carrusel, stories |
| C34 | Ficheros < ~50 MB en git; bruto pesado por sesión o LFS (pendiente) | CL |
| C35 | Secretos nunca en el repo (están en el entorno) | CL |
| C36 | Formato técnico: 1080×1920, 9:16, 30 fps, H.264 + AAC, 22–30 s (máx 45) ⚠️ | reel |
| C37 | Zonas seguras: sin texto en los 250 px de arriba ni los ~400 de abajo ⚠️ | reel (stories: 340) |
| C38 | Subtítulos quemados, grandes, alto contraste; hook visible en 1–2 s | reel |
| C39 | Voz con ElevenLabs según `brand/voice.md` | reel |
| C40 | Métricas y comentarios con `instagram.py report` / `comments`; snapshots en `metrics/` | metricas |
| C41 | URL del dashboard; refrescar tras publicar y en el informe del lunes | dashboard |
| C42 | Herramientas del contenedor: ffmpeg, ImageMagick, Python, Node | reel, carrusel |
| C43 | Dónde está cada recurso (logo, fuentes, colores, capturas demo, fotos landing con derechos pendientes, referencias, captions, calendario) | CL (mapa) |
| C44 | TikTok manual; el dueño manda captura/export de TikTok Studio para el informe | plan + metricas |
| C45 | Carruseles y stories en `posts/YYYY-MM-DD-slug/`, render con `tools/carousel/` | carrusel, stories |
| C46 | El código de la app (`golf-league`) para grabaciones nuevas con datos demo | reel, carrusel (vía `tools/app-screens.md`) |

## 2. schedule/MONDAY.md
| # | Regla | Destino |
|---|---|---|
| M1 | Repos content y media presentes con push (si faltan: `add_repo` + clone); `git pull` de ambos | plan + publicar |
| M2 | Lista de lecturas del lunes (CLAUDE, guidelines, captions, carousels-stories, calendar, learnings, backlog, library, queue) | plan |
| M3 | `instagram.py report --json > metrics/<hoy>-instagram.json`; leer `stories.jsonl` (7 días) y el snapshot anterior | plan (con los comandos de metricas) |
| M4 | Informe `metrics/<hoy>-informe.md` en español: seguidores (y cambio), top 3 y peores con vistas/alcance/retención/guardados/compartidos/comentarios, stories (alcance, salidas/toques), qué funcionó y por qué, 3 recomendaciones | plan |
| M5 | Test de franjas 13:30 vs 20:00 (y día) con la hora real de la cola, anotando el tipo de contenido; a las 4 semanas o > 100 seguidores proponer franjas fijas y actualizar `calendar.md` | plan |
| M6 | `learnings.md`: solo lecciones nuevas respaldadas por datos, con fecha | plan |
| M7 | 3 ideas nuevas (2 reels + 1 carrusel o stories) en estado idea | plan → ideas |
| M8 | Plan `schedule/plans/<hoy>.md` desde la plantilla, 7 días, biblioteca primero (`library.py list --status ready` + stories ♻️ no usadas en ~4 semanas) | plan |
| M9 | Cada pieza nueva asignada a franja con un motivo de una línea; hueco + idea sugerida si falta; señalar piezas con notas tipo «texto pendiente» | plan |
| M10 | Stories de apoyo, semanales (vie «¿Juegas este finde?» + app; sáb/dom pregunta) y re-publicaciones elegidas con datos | plan |
| M11 | Solo se produce lo que la biblioteca no cubre: borrador en `posts/<hoy>-plan-semana/` y alta en la biblioteca como ready | plan (+ pasos de stories) |
| M12 | Hoja de contactos de todas las stories del plan; plan «propuesto»; **no encolar ni programar** | plan |
| M13 | Commit «Weekly report + plan YYYY-MM-DD» y push a main | plan |
| M14 | Refrescar el dashboard sin tocar `files/index.html` | plan → dashboard |
| M15 | Resumen en español de 8–12 líneas (cifras, test de franjas, plan día a día, piezas listas restantes, 3 ideas, enlace al dashboard), pregunta «¿Apruebas el plan?…» y recordatorio de la captura de TikTok | plan |
| M16 | Al aprobar el plan: aplicar cambios, marcar aprobado (fecha), encolar approved con hora y `library`, `skip_if_shared` en apoyos de reel, captions de `library.py caption`, `check` de cada uno, `library.py sync`, `publish.py page`, ideas a scheduled, commit + push main | plan (+ programar) |
| M17 | Una tarea por hora distinta, ligada a la sesión central; su prompt: pull de ambos repos, `due --window 30`, dashboard, resumen de 1–3 líneas, sin campo notifications | programar (plantilla) → publicar |
| M18 | Por cada reel: tarea de solo lectura en sesión nueva a la hora + 6 min, con push, que comprueba la API y recuerda compartir | programar |
| M19 | Si se publica un reel, el resumen termina con «Compártelo en tu story… antes de HH:MM; si no, sale la story automática» | publicar |
| M20 | Los huecos sin pieza no se programan | plan |
| M21 | Nunca publicar directamente, nunca responder comentarios, nunca aprobar sin OK ⚠️ | CL + plan + publicar |

## 3. tools/dashboard.md
| # | Regla | Destino |
|---|---|---|
| D1 | El dashboard dibuja 4 datasets: posts, followers, calendar, library | dashboard |
| D2 | Cuándo refrescar: lunes, tras cada publicación, al registrar algo ready o aprobar/programar | dashboard (+ quien la invoca) |
| D3 | Pasos: `dashboard_data.py` → subir cada JSON (`upload_asset`) → `db_get`/`db_write` de `datasets/<id>` con `if_version` y `updated` (lote de 4) | dashboard |
| D4 | Commit de `metrics/dashboard/*.json` (`library.py check` los compara) | dashboard |
| D5 | Borrar el blob anterior (opcional, solo si nadie lo usa) | dashboard |
| D6 | Nunca tocar `files/index.html` al refrescar; nunca escribir `dash/certification` ni `dash/settings` | dashboard |
| D7 | Cambiar la página: leer `files/index.html`, editar, escribir con `if_version` y actualizar `tools/dashboard-page.html` | dashboard (sección aparte) |
| D8 | Colores de estado del dashboard (opción B, `colors.md`) | dashboard + REF |

## 4. brand/calendar.md
| # | Regla | Destino |
|---|---|---|
| K1 | Horas en Europe/Madrid | REF + programar, plan |
| K2 | Nada de feed sáb/dom 8–14 h | REF + programar, plan |
| K3 | Jue–vie se planifica el finde → mensaje de la app (Reel B) | REF + plan |
| K4 | Picos: 13:30–15:00 y 19:00–21:00 (máx 20:00) | REF |
| K5 | Separar publicaciones de feed ≥ 1 día | programar + plan |
| K6 | Tabla semanal de franjas (mar 13:30 reel A, 14:00 apoyo; mié 20:00 carrusel; jue 20:00 reel B; vie 14:00 stories; sáb 18:00; dom 20:30) | REF (la leen programar y plan) |
| K7 | Test de franjas: los reels alternan 13:30/20:00 cada semana hasta ~2027-01-03 | programar + plan |
| K8 | Responder comentarios en la primera hora ⚠️ | metricas (aviso al dueño) |
| K9 | Fechas señaladas (Ryder, majors, Navidad): contenido de actualidad, planificarlas en las ideas | ideas |
| K10 | Tipos del plan y quién decide (feed de la biblioteca, apoyos, semanales, re-publicación) | plan |
| K11 | Story de apoyo 30 min después de cada feed, desde su portada | plan + stories |
| K12 | Stories semanales con copy distinto cada semana | plan + stories |
| K13 | Re-share: mejor post de las últimas 2–4 semanas como story del domingo «Por si te lo perdiste» | plan |
| K14 | Remix, no repost: top tercio puede volver al feed a las ≥ 6 semanas solo como remix; nunca el fichero idéntico; desde mediados de enero 2027 | plan + ideas |
| K15 | Contenido evergreen de la app como story cada ~4 semanas | plan |
| K16 | Destacadas no van por API: el plan lista cuáles añadir (opcional, el dueño) | plan |
| K17 | Máx 1 re-publicación de feed por semana, nunca en una franja de test | plan |
| K18 | Días sin contenido nuevo se cubren con stories de contenido existente | plan |
| K19 | La aprobación del plan en la sesión del informe lo cubre todo | plan |

## 5. brand/captions.md
| # | Regla | Destino |
|---|---|---|
| T1 | Estructura: gancho (emoji + MAYÚSCULAS ≤ 60–80), 2–5 líneas que siguen el chiste, línea de valor con palabras de búsqueda, UN CTA principal (palabra clave > pregunta > enlace en la bio; «bolaperdida.es» como texto), CTA secundario de reenviar, firma «Cada partida, un torneo.», 3–5 hashtags en español (fijos `#BolaPerdida #GolfAmateur #GolfEspaña`), sin hashtags genéricos en inglés | REF + reel, carrusel (checklist del texto) |
| T2 | 60–150 palabras; 2–5 emojis como señales | REF + reel, carrusel |
| T3 | TikTok: gancho + 1–2 líneas + CTA + 3–4 hashtags, ≤ 300 caracteres | REF + reel |
| T4 | El texto añade al reel, no lo repite | REF + reel, carrusel |
| T5 | Decir siempre que es GRATIS | REF + reel, carrusel |
| T6 | Nunca solo Madrid | CL |
| T7 | Los CTA de palabra clave necesitan que alguien responda con el enlace | metricas (lista de comentarios pendientes) |
| T8 | Entregar los textos en `brief.md` ⚠️ | reel → en `post.md` |
| T9 | Ejemplos del dueño (CUÑADO el mejor; evitar el tono anuncio) | REF |

## 6. brand/carousels-stories.md
| # | Regla | Destino |
|---|---|---|
| S1 | Carrusel 1080×1350, 5–10 slides | carrusel |
| S2 | Objetivo guardados/compartidos; la slide 2 también engancha | carrusel |
| S3 | Estructura: portada (chiste, Barlow 800, palabra en lima, funciona sola), slides de una idea ≤ 25 palabras numeradas, final con CTA + logo + firma + web | carrusel |
| S4 | Visual: verde/claro, toques lima, tarjetas redondeadas, logo pequeño en cada slide | carrusel (lo aplica `render.js`) |
| S5 | Texto según `captions.md` | carrusel |
| S6 | Stories 1080×1920, 3–6 frames, libres los 250 px de arriba y 340 de abajo | stories |
| S7 | Stories con link sticker + UTM ⚠️ | stories |
| S8 | Stickers interactivos y secuencias típicas (encuesta, teaser, quiz, partidas del finde) | stories |
| S9 | Stickers/enlace los pone el dueño en la app; Claude entrega nota de qué va dónde ⚠️ | stories |
| S10 | Destacadas por temas (Cómo funciona, Liga, Modalidades, FAQ) | plan + stories |
| S11 | Carpeta `posts/…` con `brief.md` y `output/` | carrusel, stories |
| S12 | Cadencia: reels 2, carruseles 1–2, stories 3–5 días ⚠️ | REF (manda calendar.md) |
| S13 | Look de la casa (cursiva condensada, caja lima inclinada con brochazo, logo oficial arriba a la izquierda, fotos golden hour, listas de iconos, esquinas diagonales) | REF + carrusel, stories |
| S14 | Corregir lo de ChatGPT: capturas reales en marco de móvil, siempre `brand/logo`, tamaños exactos a resolución completa, humor en vez de anuncio | carrusel, stories |
| S15 | Método híbrido: ChatGPT solo la foto (sin texto ni logos, con cielo libre); Claude compone; slides sin foto 100 % Claude | carrusel, stories |
| S16 | Plantilla `tools/carousel/` (layouts, `! slide N` = acortar texto, `contact-sheet.jpg` no se publica, fotos verticales ≥ 1080) | carrusel, stories |

## 7. brand/guidelines.md, colors.md, voice.md, references.md
| # | Regla | Destino |
|---|---|---|
| G1 | Qué es Bola Perdida (liga gratis, app, formatos, rankings, offline, web, @bolaperdida.golf) | CL (2–3 líneas) + REF |
| G2 | Toda España, nunca solo Madrid | CL |
| G3 | Objetivo: registros; UTM por pieza | reel, carrusel, stories (en `post.md`) |
| G4 | Audiencia y pain points | REF + ideas |
| G5 | Español de España, tú/vosotros, términos de golf | REF + reel, carrusel, stories |
| G6 | Voz: humor clave, reír **con** el amateur, cercano, atrevimiento 2/5; evitar elitismo, jerga, venta agresiva, política, personas/marcas reales | REF + reel, carrusel, stories, ideas |
| G7 | Pilares de contenido | REF + ideas |
| G8 | Logo: solo emblema + nombre en una línea, dos versiones, nunca apilado ni con marcos ni lockups nuevos; `icon.svg` solo en contexto app | CL (una línea) + REF + reel, carrusel, stories |
| G9 | Nombre en Barlow Condensed 800 +4 %; tagline aparte | REF |
| G10 | Paleta; nunca texto lima sobre blanco | REF + reel, carrusel, stories |
| G11 | Subtítulos: caja lima `#C8F25A` + texto verde `#0B3D2E`, mayúsculas condensadas, 2–4 palabras, ~75 % de alto | reel |
| G12 | End card `tools/end-card/` dentro de la zona segura | reel |
| G13 | Formato de reel en 5 bloques (hook IA → historia → giro «con Bola Perdida» → app → CTA + end card) | reel |
| G14 | Música: la pone el dueño en CapCut; Claude entrega solo VO | reel |
| G15 | Variantes de CTA | reel |
| G16 | Plataformas (TikTok y Shorts por confirmar) | REF |
| G17 | Frecuencia ≥ 2 reels/semana | plan |
| G18 | Claude hace solo ideas, guiones, storyboards, prompts, borradores; el dueño aprueba finales y todo lo que tenga personas/clubes/marcas reales o temas sensibles | CL |
| G19 | «Publicar: solo el dueño (por ahora)» ⚠️ desfasada | CL (reescrita) |
| G20 | Caras IA nunca parecidas a personas reales; campos reales sin logos ni nombres; capturas con datos demo, nombres reales solo con consentimiento | CL + reel, carrusel, stories |
| G21 | Música con licencia; fotos landing: solo `grupo.webp` aprobada | reel, carrusel |
| V1 | Voz Martin Osborne `D7dkYvH17OKLgp4SLulf`, `eleven_v4`, estabilidad 0.3 / similitud 0.8 | reel (REF voice.md) |
| V2 | Diálogos: voces propias (Marta, Gaspar +~5 dB), narrador Martin; cada línea por separado, normalizar y unir | reel |
| V3 | Etiquetas de audio en inglés siempre, una por golpe; MAYÚSCULAS y «…» para énfasis | reel |
| V4 | Guion: sin dos puntos tras un nombre, «¡…!» en remates y CTA; pausas con `vo_pauses` | reel |
| V5 | Pronunciación: «bolaperdida punto es», «bánker» (restaurar «búnker» en los subtítulos) | reel |
| V6 | Comando `tts.py`; alternativa `eleven_v3` | reel |
| R1 | Patrones de los reels del dueño (persona + emoción en el primer frame, verdad de golfista, giro a 10–12 s, cierre con web + «Haz de cada partida un torneo») | REF + reel |
| R2 | Mejoras pendientes: subtítulos no sobre texto de la app, end card nítida ≥ 2 s, probar 15–20 s y texto de hook que funcione sin sonido, UTM | reel |
| R3 | Referencias externas (tabla TODO) | ideas (pasa a `ideas/referencias.json`) |

## 8. learnings.md (cada entrada)
| # | Lección | Destino |
|---|---|---|
| L1 | «O» junto a un número parece un cero (usar «3+»); hooks que dudan del compañero → dudar de uno mismo | REF + reel, carrusel, stories |
| L2 | Pantallas de la app: resaltar el elemento (`spot`) y plano estático | reel |
| L3 | Texto del hook con sentido propio, sin repetir la VO; en reacciones encuadrar a quien habla desde el primer frame | reel |
| L4 | Reparto variado y más joven | reel, carrusel, stories (prompts de imagen) |
| L5 | Móvil en proporción real, pantalla entera, nunca recorte (`chat-screen` con `"phone": true`) | carrusel, stories |
| L6 | El remate de la app, amable y llano (nada acusador ni juegos de palabras) | REF + reel, carrusel, stories, ideas |
| L7 | Humor reconociblemente golfista | REF + ideas + reel, carrusel, stories |
| L8 | Diálogos con voces distintas | reel |
| L9 | Antes de una pieza, proponer 3–4 opciones (gancho + esquema, recomendada primero) en pregunta de opción múltiple | reel, carrusel, stories (lista: ideas) |
| L10 | Imágenes del chat que no llegan a disco: sacarlas del transcript | común |
| L11 | Mostrar fotos de jugadores en pantallas de la app | reel, carrusel, stories |
| L12 | Prompts de ChatGPT pegados en el chat, un bloque por imagen | común |
| L13 | En frames con foto, el titular no tapa caras | carrusel, stories |
| L14 | Capturas a sangre en proporción iPhone en reels; subtítulos sobre banda oscura | reel |
| L15 | Voz con energía y CTA claro (v4 + etiquetas) | reel |
| L16 | Orden del final: problema → app → end card con CTA → imagen de celebración con «¡Y haz de cada partida un torneo!»; CTA corto | reel |
| L17 | Parodias de chat reconocibles (WhatsApp en iPhone) sin logo ni nombre | reel, carrusel |
| L18 | Voz actuada, nunca plana | reel |
| L19 | Nunca modificar el logo | CL + reel, carrusel, stories |
| L20 | Hook = secuencia de imágenes fijas IA, mismo personaje en 3–5 | reel |
| L21 | Resumen 2026-12-01 (caja lima, Martin, música CapCut, ≥ 2 reels) | reel |
| L22 | El humor es clave | REF |
| L23 | Toda España | CL |
| L24 | Formato de la casa (22–30 s) | reel |
| L25 | Sin cabos sueltos al aprobar | CL + común |
| L26 | @standregolf habla poco: probar pocas frases y silencios con música | reel + ideas |
| L27 | @standregolf: diálogo entre personajes recurrentes, cortes cada ~3 s, reacciones; probar diálogo y reparto fijo | reel + ideas |
| L28 | Humor arriba, promoción abajo; hipótesis: textos muy cortos | ideas + reel, carrusel |
| L29 | Primeras métricas: humor primero; retención 3–8 s → probar 15–20 s y llegar antes a la app; reels largos se distribuyen menos; carrusel se desliza; 0 comentarios → CTAs más fáciles | REF + reel, carrusel, ideas, plan |
| L30 | Reel 1 aprobado en v2 (histórico) | REF |
| L31 | Silencio dentro de una palabra = corte; revisar tras editar la VO | reel |
| L32 | Música de CapCut muy alta: `duck_music.py fix --music-db -8`; consejo 20–30 % | reel |
| L33 | `duck_music.py check|fix` en cada export de música | reel |
| L34 | Voz ≥ 10 dB sobre la música; sin negros al final | reel |
| L35 | End card fuera de zonas de la interfaz | reel |
| L36 | Subtítulos sobre texto de la app = ilegible | reel |

## 9. Prompts de las tareas programadas
| # | Regla | Destino |
|---|---|---|
| P1 | Publicación: pull de ambos repos (clonar si falta), `due --window 30`, dashboard si se publicó/saltó/falló, nunca publicar lo no aprobado, push solo si falla ⚠️ | publicar |
| P2 | Captura de stories 09:35 y 21:35: pull, `instagram.py stories`, commit + push si hay | metricas |
| P3 | Aviso del lunes (solo lectura, sesión nueva, push): ¿existe el plan? resumen o aviso de error | plan (plantilla) |
| P4 | Aviso de reel publicado (solo lectura, `curl` a la API, recordatorio de compartir antes de la story de apoyo) | programar (plantilla) |
| P5 | Tarea del lunes: «sigue MONDAY.md» + PushNotification | plan (en la activación: «usa /plan-semanal») |

## 10. Nuevo (del plan de migración, sin fuente actual)
| # | Regla | Destino |
|---|---|---|
| N1 | Ideas en `ideas/ideas.json` + `ideas/README.md` generado (como la biblioteca); dedupe; aprobar/descartar con motivo; priorizar | ideas (+ script nuevo, en esta rama) |
| N2 | Escaneo semanal de cuentas de referencia (`references.py scan --all`) | ideas |
| N3 | `library.py` reescribe hoy la columna Status de `backlog.md`: con `ideas.json` hay que redirigir esa sincronización y el check | hecho en esta rama (OK del dueño): `library.py` sincroniza `ideas.json`; `publish.py` añade `ideas/` al commit |

## 11. ideas/formato-b-sketch.md (piloto, se me pasó en la primera versión)
| # | Regla | Destino |
|---|---|---|
| FB1 | Formato B «sketch» (diálogo, silencios con música, reparto recurrente, subtítulos tipo película, texto de una línea, 30–45 s) solo como piloto; el A sigue siendo el de la casa | reel |
| FB2 | Candidatos R8 y R10; alternar con reels A | ideas + plan |
| FB3 | El informe del lunes compara B con A (tiempo medio, % visto entero, compartidos, comentarios); tras 2–3 semanas decide el dueño | plan |

## 12. Decisiones del dueño (2026-12-03) y nuevas reglas
| # | Regla | Destino |
|---|---|---|
| O1 | Stories: «Enlace en la bio», sin stickers (corregidos `calendar.md` y `carousels-stories.md`) | stories |
| O2 | Comentarios: responde el dueño; Claude prepara una propuesta de respuesta para cada uno (en `/metricas` y en el informe del lunes) | metricas + plan |
| O3 | Publicación automática solo de lo aprobado (corregido `guidelines.md` §8) | CL |
| O4 | El texto que se publica está en `post.md` (corregido `captions.md`) | reel, carrusel |
| O5 | Zonas seguras: reels 400 px abajo, stories 340 px | reel, stories |
| O6 | Duración del reel sin cifra fija: la pide la idea, lo más corto que permita el chiste, máx ~45 s (corregidos `guidelines.md` §7 y `CLAUDE.md`) | reel |
| O7 | 1 carrusel por semana orientativo; el dueño decide lo que se publica | plan, carrusel |
| O8 | **Cualquier fallo de publicación tiene que llegar al dueño al instante**: cada hora con publicación lleva una tarea de aviso (solo lectura, sesión nueva, push) a +8 min que lee la cola en `main` y avisa de `failed` o no ejecutado; además la tarea de publicación intenta PushNotification al fallar. Antes solo los reels tenían aviso | programar + publicar (+ `MONDAY.md`) |
| O9 | Escaneo semanal de referencias dentro del informe del lunes | plan + ideas |

**Total: 205 reglas, todas con destino.**

---

## Validación (estado 2026-12-03)
| Prueba del plan | Resultado |
|---|---|
| `/ideas` migra el backlog sin perder ideas | ✅ 27 de 27, mismos ids y estados (18 idea, 7 ready, 1 scheduled, 1 posted); `ideas.py migrate` lo comprueba fila a fila. `ideas/backlog.md` queda como aviso de dónde están ahora; la tabla vieja, en el historial de git |
| `library.py check` y el hook | ✅ «check OK: biblioteca, ideas, cola, dashboard y git en orden»; probado también que detecta una idea desincronizada y una idea «posted» sin pieza |
| `/producir-carrusel` re-renderiza «Los 7 golfistas» | ⚠️ 9 de 10 slides idénticas píxel a píxel. La 9 cambia: el móvil sale con la pantalla entera en proporción iPhone, por el cambio que pediste en C4 (2026-12-02) después de publicar C1. No es de la skill; lo publicado no se ha tocado |
| `/actualizar-dashboard` | ✅ Los 4 ficheros (posts, followers, calendar, library) idénticos a los subidos, salvo la hora de «Actualizado». En seco: no se ha subido nada |
| `/programar` y `/publicar` en modo comprobación | Pendiente: `publish.py check` sube la media al repo público `bolaperdida-media`, que no está en esta sesión. Se hará sobre una pieza ya aprobada de la cola |
| `/plan-semanal` en simulación | Pendiente: lo útil es correrla el lunes 7 después del plan real y comparar las dos (paso 4 del plan de migración) |

## Pendiente para la activación (no antes del lunes 14)
- `CLAUDE.md` corto (borrador antes de activar) y `docs/workflow.html` con los comandos nuevos (p. ej. «/producir-reel 3» en vez de «Reel #3 del backlog»).
- Prompts de las tareas: lunes → «usa /plan-semanal»; publicación → «sigue /publicar»; captura de stories → «/metricas stories».
- `MONDAY.md` se queda hasta entonces (ya actualizado a `ideas.json`, comentarios con propuesta, escaneo de referencias, Formato B y avisos en cada hora).
