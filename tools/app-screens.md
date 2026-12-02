# App screenshots with player photos

`brand/app-screens/guia/` and `landing/` are **real screenshots** of the app (`javifdezsainz/golf-league`) with demo data.
Since 2026-12-02 (owner, reel 2) four demo players have **profile photos** (the social side of the app shows); lola and marta keep illustrated avatars, so the screens show all three image types (photo, avatar, initials logic).

Photos: fictional AI faces cropped from reel 2's ChatGPT images (`reels/2026-12-02-el-rey-de-su-grupo/assets/avatars/`: javi = protagonist, ana, luis, pepe = his new partners). Never real people.

## Re-shoot (in a cloud session)
Follow `golf-league/scripts/landing-screenshots/README.md`, with these differences:
1. Local PostgreSQL 16: `initdb` + `pg_ctl -o '-p 54322'` as user postgres, then `psql …/template1 -f scripts/db/local-supabase-emulation.sql` and `ALTER ROLE golf_app WITH LOGIN PASSWORD 'golf_app_test'`.
2. `apt-get install faketime`, `pnpm install`, `pnpm exec prisma generate`.
3. Apply `tools/app-screens-photos.patch` to golf-league (adds `DEMO_PHOTOS=<dir>` to the seed: uploads `<name>.jpg` as each player's photo through the real image service) and seed with `DEMO_PHOTOS=<abs path to avatars dir>`.
4. Build + start as in the README, then `SET=guia DEMO_SHOTS=/tmp/shots node scripts/landing-screenshots/shoot.mjs` (and without `SET` for the landing set).
5. `convert x.png -quality 88 brand/app-screens/<set>/x.webp`.
