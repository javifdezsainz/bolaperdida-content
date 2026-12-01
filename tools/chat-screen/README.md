# chat-screen

Renders generic group-chat screens (1080×1920) in Bola Perdida colours. No WhatsApp branding (no logo, no #25D366 green, no doodle wallpaper).

```bash
node tools/chat-screen/render.js reels/<slug>/assets/chat/screens.json reels/<slug>/assets/chat
```

`screens.json`: an array of `{id, avatar, name, sub, badge?, msgs[]}`. Message types:
`{day}`, `{sys}`, `{from, text, time}`, `{from, audio:"4:12"}`, `{from, poll, opts[]}`. `from: "Tú"` = outgoing (lime bubble).
Content is kept between y 470 and 1320 px (safe zones + room for captions). Too many messages are clipped at the top like a scrolled chat.
Example: `reels/2026-12-01-el-grupo-de-whatsapp/assets/chat/screens.json`.
