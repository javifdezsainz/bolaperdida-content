---
name: plan-semanal
description: Informe semanal de Instagram y plan de publicación de la semana de Bola Perdida (lo que hace la tarea del lunes), y lo que hay que hacer cuando el dueño lo aprueba. Úsala en la tarea del lunes, cuando el dueño responda «plan aprobado» (o con cambios), o con «simulación» para una prueba que no toca la cola ni programa nada.
argument-hint: "[simulación]"
---

# Plan semanal

Nunca publiques nada directamente, nunca respondas comentarios y nunca marques nada como aprobado sin el OK explícito del dueño.

## Modo simulación (prueba en seco)
Con «simulación»: mismos pasos 1–6 pero todo se escribe en `schedule/plans/pruebas/<AAAA-MM-DD>/` (informe, plan, hojas de contactos), sin `ideas.py add` (las 3 ideas van solo en el informe), sin registrar nada en la biblioteca, sin commit a `main`, sin dashboard, sin cola y sin tareas. Commit solo en la rama de trabajo.

## 1. Preparar
- Repos `/home/user/bolaperdida-content` y `/home/user/bolaperdida-media` con push (si falta alguno: `add_repo` y `git clone --depth 1`); `git checkout main && git pull` en los dos.
- Leer: `CLAUDE.md`, `brand/guidelines.md`, `brand/captions.md`, `brand/carousels-stories.md`, `brand/calendar.md` (entero: plan semanal y re-publicación), `learnings.md`, `ideas/README.md`, `library/library.json`, `schedule/queue.json`, `ideas/formato-b-sketch.md`.

## 2. Datos (con /metricas)
- `python3 tools/instagram.py report --json > metrics/<hoy>-instagram.json`; `metrics/stories.jsonl` (últimos 7 días); snapshot anterior de `metrics/`; `python3 tools/instagram.py comments 10`.
- Si el dueño mandó captura de TikTok Studio, inclúyela.

## 3. Informe `metrics/<hoy>-informe.md` (español)
- Seguidores (y cambio); top 3 y peores de la semana con vistas, alcance, tiempo medio de visionado, guardados, compartidos y comentarios; stories (alcance, salidas/toques); qué funcionó y por qué; **3 recomendaciones concretas**.
- **Test de franjas** (`brand/calendar.md`): alcance y vistas de reels a las 13:30 vs 20:00 (y por día) con la hora real de publicación de la cola, anotando el tipo de contenido. Tras 4 semanas de datos (~2027-01-03) o > 100 seguidores: propón franjas fijas en el informe y actualiza `brand/calendar.md`.
- Si hubo reels en **Formato B** (piloto): compáralos con los A (tiempo medio, % visto entero, compartidos, comentarios).
- **Comentarios sin responder** (con las palabras clave de CTA) con una propuesta de respuesta para cada uno.
- `learnings.md`: solo lecciones nuevas respaldadas por datos, con fecha.

## 4. Ideas (con /ideas)
`python3 tools/references.py scan --all` y repaso de lo nuevo. **3 ideas nuevas** (2 reels + 1 carrusel o stories) con `tools/ideas.py add` (`"source": "monday-report"`; si es casi-duplicado, fusiona).

## 5. Plan `schedule/plans/<hoy>.md` (desde `schedule/plans/_template.md`)
Los 7 días siguientes, todas las franjas de `brand/calendar.md`, **primero de la biblioteca** (`python3 tools/library.py list --status ready` + stories ♻️ evergreen no usadas en ~4 semanas):
- **3 piezas nuevas de feed** (2 reels + 1 carrusel; orientativo: el dueño decide) de la biblioteca `ready`, cada una en su franja con un motivo de una línea (test de franjas: alterna la hora de los reels respecto a la semana anterior; Reel B de jueves = la app para encontrar gente el finde). Si no hay suficientes: **hueco** + qué idea producir. Señala cualquier pieza con notas tipo «texto pendiente».
- Orden lógico entre piezas (p. ej. C4 después del reel 1, ver notas de la biblioteca).
- **Stories de apoyo** de cada feed (30 min después, «Nuevo reel/carrusel»); semanales (vie «¿Juegas este finde?»/«¿Plan para el sábado?» + app; sáb/dom pregunta); re-publicación (domingo «Por si te lo perdiste» con el mejor post de las últimas 2–4 semanas por vistas, guardados y compartidos; evergreen de la app cada ~4 semanas). Remix en el feed (≥ 6 semanas, top tercio, nunca el fichero idéntico): como máximo 1 por semana, nunca en franja de test, y solo desde mediados de enero 2027.
- Solo se produce lo que la biblioteca no cubre: borrador con `tools/carousel/` (story) en `posts/<hoy>-plan-semana/` y alta en la biblioteca como `ready` (/producir-stories §4).
- Hoja de contactos de todas las stories del plan. Destacadas que valga la pena añadir (las pone el dueño en la app, opcional).
- Estado del plan: **propuesto**. **No encolar ni programar nada.**

## 6. Cierre
- Commit «Weekly report + plan AAAA-MM-DD» y push de `main`; `/actualizar-dashboard` (sin tocar la página).
- Resumen en español de 8–12 líneas: cifras clave, resultado del test de franjas, el plan día a día (pieza de biblioteca / story / re-publicación / hueco), cuántas piezas listas quedan tras esta semana, las 3 ideas nuevas, enlace al dashboard (https://claude.ai/artifact/94MV7CGvSNiGa2eJHoujze), recordatorio de mandar la captura de TikTok Studio, y la pregunta: **«¿Apruebas el plan? Responde "plan aprobado" o dime qué cambiar»**.
- Tarea del lunes: además, PushNotification de una línea: «Informe y plan de la semana listos: abre la sesión Content creation bolaperdida para aprobar».

## 7. Cuando el dueño aprueba el plan (en esa misma sesión)
Su aprobación cubre todo lo del plan (piezas de feed, stories y re-publicaciones). Los huecos sin pieza no se programan.
1. Aplica los cambios que pida; marca el plan «aprobado (fecha)».
2. Renderiza lo que falte.
3. Para cada elemento, sigue `/programar` §2 pasos 2–7 (cola con `library`, caption de `library.py caption`, `skip_if_shared` en apoyos de reel, `publish.py check` de cada uno, `library.py sync`, `publish.py page`, commit + push de `main`, **una tarea de publicación por hora distinta + su tarea de aviso**, dashboard). Las ideas pasan solas a `scheduled`.
4. Resumen corto al dueño: qué sale cada día y que recibirá un aviso por cada hora.
