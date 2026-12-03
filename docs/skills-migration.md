# Plan: migrar el sistema a skills (en curso en la rama `herramientas/skills`; estado en `docs/skills-inventario.md`)

Trabajar en la rama `herramientas/skills`. **No tocar `main` ni los scripts** (`tools/*.py`) hasta pasar la validación. Las tareas programadas leen `main`, así que no se ven afectadas.

## Skills (en `.claude/skills/<nombre>/SKILL.md`)
| Skill | Para qué | Fuentes actuales a trasladar | Scripts |
|---|---|---|---|
| `/producir-reel` | Idea → reel listo en la biblioteca | CLAUDE.md, brand/guidelines.md §7, voice.md, captions.md, learnings | tts.py, build_reel.py, duck_music.py, chat-screen/, end-card/ |
| `/producir-carrusel` | Idea → carrusel listo | carousels-stories.md, captions.md | tools/carousel/ |
| `/producir-stories` | Banco de stories reutilizables | carousels-stories.md | tools/carousel/ (story) |
| `/ideas` | Generar, apuntar, deduplicar, aprobar/descartar (con motivo) y priorizar ideas; escaneo semanal de referencias | backlog.md, ideas/referencias*, learnings | **nuevo almacenaje** `ideas/ideas.json` + `ideas/README.md` generado (igual que la biblioteca), `tools/references.py` |
| `/plan-semanal` | Informe + plan del lunes y qué hacer al aprobarlo | schedule/MONDAY.md, calendar.md | instagram.py, library.py, references.py |
| `/programar` | Llevar algo aprobado al calendario (franjas, main, cola, check, tarea en la sesión central + aviso de solo lectura) | CLAUDE.md (Publishing, How to schedule) | publish.py |
| `/publicar` | Lo que ejecutan las tareas a su hora (incl. skip_if_shared) | prompts de las tareas | publish.py |
| `/metricas` | Informe de publicaciones, comentarios, captura de stories | CLAUDE.md | instagram.py |
| `/actualizar-dashboard` | Refrescar datos del dashboard | tools/dashboard.md | dashboard_data.py |

`CLAUDE.md` queda corto: qué es Bola Perdida, dónde está cada cosa, reglas generales (nada se publica sin OK, texto obligatorio en reels/carruseles y nunca en stories, rama legible por pieza, cierre sin cosas a medias con `library.py check`, derechos, secretos) y qué skill usar. La marca (`brand/*`) y `learnings.md` siguen como documentos de referencia que leen las skills.

## Validación (antes de mezclar en main)
1. **Inventario de reglas**: lista de todas las reglas de CLAUDE.md, MONDAY.md, dashboard.md, brand/*.md y learnings.md → tabla de cobertura regla → skill. Ninguna regla sin sitio. El dueño revisa la tabla.
2. **Pruebas en seco**:
   - `/producir-carrusel` re-renderiza «Los 7 golfistas» → imágenes idénticas a las publicadas.
   - `/programar` y `/publicar` en modo comprobación sobre una pieza lista → `publish.py check` OK, sin publicar.
   - `/plan-semanal` en simulación → plan en carpeta de pruebas, sin tocar cola ni programar.
   - `/actualizar-dashboard` → mismos datos que el dashboard actual.
   - `/ideas` → migra el backlog a `ideas.json` sin perder ninguna idea (mismo número, mismos estados) y genera el README.
   - `library.py check` y el hook siguen funcionando.
3. **Convivencia una semana**: se mantienen CLAUDE.md completo y MONDAY.md; las skills se usan en chats de producción nuevos.
4. **Activación**: si el plan simulado con `/plan-semanal` coincide en estructura con el real, la tarea del lunes pasa a usar la skill (como pronto el lunes 14 de diciembre) y se adelgaza CLAUDE.md.
5. **Vuelta atrás**: todo entra con un único merge; revertirlo deja el sistema como hoy.

Para empezar, el dueño abre un chat nuevo: «Migración a skills: sigue docs/skills-migration.md».
