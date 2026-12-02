# chat-screen

Renders iPhone WhatsApp-style group-chat screens (1080×1920) so the joke reads instantly (owner request). No WhatsApp logo or name; the background pattern is our own (golf balls and flags).

```bash
node tools/chat-screen/render.js reels/<slug>/assets/chat/screens.json reels/<slug>/assets/chat
```

`screens.json`: an array of `{id, avatar, name, sub, badge?, msgs[]}`. Message types:
`{day}`, `{sys}`, `{unread:"63 MENSAJES NO LEÍDOS"}`, `{from, text, time}`, `{from, audio:"4:12"}`, `{from, poll, opts[]}`. `from: "Tú"` = outgoing (green bubble, blue ticks). `badge: "63"` adds the scroll-down button with an unread count.
Content is kept between y 470 and 1320 px (safe zones + room for captions). Too many messages are clipped at the top like a scrolled chat.
`"phone": true` renders at **1080×2338 (iPhone proportion)**, messages down to the input bar: use it for chats shown inside a phone frame (carousels), never a cropped reel screen (owner, 2026-12-02).
Example: `reels/2026-12-01-el-grupo-de-whatsapp/assets/chat/screens.json`.
