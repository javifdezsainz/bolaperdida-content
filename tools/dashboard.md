# Instagram dashboard (claude.ai artifact)

URL: https://claude.ai/artifact/94MV7CGvSNiGa2eJHoujze  ("Bola Perdida Instagram", Data/Dashboard type) · slug for the claude-artifacts MCP tools: `4140f6f4-d2b2-4c93-b9fc-657a419bb5b7` (upload_asset with all four files in one call → db_list `datasets` → one db_write of four `update` ops with ifVersion)

The page draws four attached JSON files (datasets in its store): `posts`, `followers`, `calendar`, `library`.
They are copies, so they must be refreshed: every Monday report, after every automatic publication, **and whenever a chat registers a piece as ready or approves/schedules something** (CLAUDE.md rule).

## Refresh (Claude, with the Artifact + ArtifactData tools; in cloud sessions: `mcp__claude-artifacts__upload_asset` + `db_get` / `db_write` on `datasets/<id>`)
1. `python3 tools/dashboard_data.py` → `metrics/dashboard/{posts,followers,calendar,library}.json`
2. Upload each file: Artifact publish with `url` = the dashboard URL, `asset: true`, `file_path` = the json (one call per file). Each upload returns a new `/_blob/<id>`.
3. For each dataset id (`posts`, `followers`, `calendar`, `library`): ArtifactData `get` collection `datasets`, doc_id = id (note its `version`), then `update` with `if_version` and
   `{"source": {"url": "/_blob/<new id>"}, "updated": {"at": "<now ISO UTC>", "by": "Claude"}}`.
   (Do it as one `batch` of four updates, each with its `if_version`.)
4. Commit the regenerated `metrics/dashboard/*.json` (they are the record of what was uploaded; `library.py check` compares them with the library and the queue).
5. Optionally delete the previous blob: Artifact `delete` with `url` and `path` = old blob id (only if no dataset still names it).
Never change `files/index.html` during a refresh. Never write `dash/certification` or `dash/settings`.

## The page itself
A copy of the page's HTML is kept in `tools/dashboard-page.html` (the live one is the store document `files/index.html`). To change the page: read `files/index.html` (note its `version`), edit, write it back with `if_version`, and update this copy.
