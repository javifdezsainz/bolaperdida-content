---
name: metricas
description: Métricas de Instagram de Bola Perdida: informe de publicaciones, comentarios pendientes con propuesta de respuesta para el dueño, captura de stories (tarea de las 09:35 y 21:35), métricas a 48 h y 7 días en post.md, y TikTok a mano. Úsala para «¿cómo va…?», «comentarios», «métricas del reel X» y en la tarea de captura de stories.
argument-hint: "[informe | comentarios | stories | <pieza>]"
---

# Métricas

Token de sistema inyectado por el proxy para graph.facebook.com (no caduca; nunca se guarda nada secreto).

## Informe
`python3 tools/instagram.py report` (tabla) o `--json > metrics/<AAAA-MM-DD>-instagram.json` (snapshot; guárdalo si sirve de comparación). Por post: vistas, alcance, tiempo medio de visionado, likes, comentarios, guardados, compartidos. Compara con el snapshot anterior en `metrics/`. Interpreta con `learnings.md` (qué funciona) y apunta en `learnings.md` solo lecciones nuevas respaldadas por datos, con fecha.

## Comentarios (el dueño responde; Claude nunca)
`python3 tools/instagram.py comments 10`. Lista los comentarios sin respuesta del dueño, sobre todo palabras clave de CTA (CUÑADO…), cada uno con **una propuesta de respuesta** lista para pegar: voz de la marca (cercana, con humor, tú), corta, y si es la palabra clave, con el enlace `bolaperdida.es` y que es gratis. Recuerda que conviene responder en la primera hora tras publicar.

## Captura de stories (tarea 09:35 y 21:35, sesión central)
En `/home/user/bolaperdida-content`: `git pull`, `python3 tools/instagram.py stories` (solo devuelve stories vivas: por eso cada ~12 h). Si hay stories activas: commit «Stories snapshot AAAA-MM-DD HH:MM» y push a `main`; si no, nada. Respuesta de una línea, sin notificación.

## Métricas de una pieza
A las 48 h y a los 7 días de publicar: rellena la tabla «After posting» de su `post.md` (vistas, tiempo medio, % visto entero, likes, comentarios, guardados, compartidos, registros por UTM si los hay) y la fecha/enlace/cambios de texto si no estaban.

## TikTok
Se publica a mano. El dueño manda una captura o export de TikTok Studio: se añade al informe de la semana (`metrics/<fecha>-tiktok.md`).

## Al terminar
Commit y push de lo guardado; `/actualizar-dashboard` si cambió algo que muestre; `python3 tools/library.py check`.
