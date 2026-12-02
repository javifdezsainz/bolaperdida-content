// Reel «Sin cobertura»: the card in airplane mode, then back online. LOCAL ONLY.
import { readFileSync } from "node:fs";
import { chromium } from "@playwright/test";
const BASE = "http://localhost:3200", OUT = process.env.DEMO_SHOTS;
const NOW = new Date("2026-11-21T09:40:00Z");
const demo = JSON.parse(readFileSync("/tmp/landing-demo.json", "utf8"));
const b64url = (o) => Buffer.from(JSON.stringify(o)).toString("base64url");
function sessionCookie(name) {
  const sub = demo.users[name]; const exp = Math.floor(Date.now() / 1000) + 3600 * 24 * 365;
  const claims = { sub, email: `${name}@demo.example`, aud: "authenticated", role: "authenticated", exp, iat: exp - 3600, session_id: sub };
  const token = `${b64url({ alg: "HS256", typ: "JWT" })}.${b64url(claims)}.demo`;
  const session = { access_token: token, refresh_token: "demo", token_type: "bearer", expires_in: 3600, expires_at: exp, user: { id: sub, email: claims.email, aud: "authenticated", role: "authenticated", app_metadata: {}, user_metadata: {} } };
  return { name: "sb-localhost-auth-token", value: `base64-${b64url(session)}`, domain: "localhost", path: "/" };
}
const HOLE = Number(process.env.HOLE ?? 12);
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, locale: "es-ES", timezoneId: "Europe/Madrid", colorScheme: "light", serviceWorkers: "block" });
await ctx.addCookies([sessionCookie("javi")]);
// the marker (lola) has also written holes 7–11 with coverage
for (const who of ["lola", "pepe", "ana"]) {
  const c2 = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, locale: "es-ES", timezoneId: "Europe/Madrid", serviceWorkers: "block" });
  await c2.addCookies([sessionCookie(who)]);
  const p2 = await c2.newPage();
  await p2.clock.install({ time: NOW });
  await p2.goto(`${BASE}/rounds/${demo.inPlay}/card`, { waitUntil: "networkidle" });
  for (let h = 7; h < HOLE; h++) {
    await p2.locator(`button[aria-label="Ir al hoyo ${h}"]`).first().click();
    await p2.waitForTimeout(250);
    for (const r of await p2.locator('section[aria-label="Tu tarjeta"], section[aria-label^="Tarjeta de"]').all()) await r.getByRole("button", { name: "Sumar golpe" }).click();
  }
  await p2.waitForTimeout(3000);
  console.log(who, (await p2.getByTestId("sync-banner").innerText()).split("\n")[0], await p2.locator('section[aria-label]').evaluateAll(e=>e.map(x=>x.getAttribute("aria-label"))));
  await c2.close();
}
const page = await ctx.newPage();
await page.clock.install({ time: NOW });
await page.goto(`${BASE}/rounds/${demo.inPlay}/card`, { waitUntil: "networkidle" });
const cov = async (on) => { await ctx.setOffline(!on); await page.evaluate((v) => window.dispatchEvent(new Event(v ? "online" : "offline")), on); };
// holes 7–11 played with coverage (par for javi, his marked card too)
console.log("hole buttons:", await page.locator("button[aria-label^='Ir al hoyo']").count(), "regions:", await page.locator('[role=region][aria-label="Tu tarjeta"], [role=region][aria-label^="Tarjeta de"]').count(), "section:", await page.locator('section[aria-label]').evaluateAll(e=>e.map(x=>x.getAttribute("aria-label"))));
for (let h = 7; h < HOLE; h++) {
  await page.locator(`button[aria-label="Ir al hoyo ${h}"]`).first().click({ timeout: 3000 }).catch((e) => console.log("nav fail", h));
  await page.waitForTimeout(250);
  for (const r of await page.locator('section[aria-label="Tu tarjeta"], section[aria-label^="Tarjeta de"]').all()) {
    await r.getByRole("button", { name: "Sumar golpe" }).click();
  }
}
await page.waitForTimeout(3000);
console.log("before offline:", (await page.getByTestId("sync-banner").innerText()).split("\n")[0]);
await page.screenshot({ path: `${OUT}/00-online.png` });
await cov(false);
await page.waitForTimeout(500);
const go = page.getByRole("button", { name: `Ir al hoyo ${HOLE}`, exact: true });
if (await go.count()) await go.click(); else console.log("no button Ir al hoyo", HOLE);
await page.waitForTimeout(400);
const mine = page.getByRole("region", { name: "Tu tarjeta" });
await mine.getByRole("button", { name: "Sumar golpe" }).click();
await mine.getByRole("button", { name: "Restar golpe" }).click().catch(() => console.log("no Restar"));
const other = page.locator('section[aria-label^="Tarjeta de"], [role=region][aria-label^="Tarjeta de"]').first();
if (await other.count()) { await other.getByRole("button", { name: "Sumar golpe" }).click(); }
await page.waitForTimeout(800);
await page.evaluate(() => window.scrollTo(0, 0));
await page.screenshot({ path: `${OUT}/01-offline.png` });
await page.screenshot({ path: `${OUT}/01-offline-full.png`, fullPage: true });
console.log("banner offline:", await page.getByTestId("sync-banner").innerText());
await cov(true);
await page.waitForTimeout(500);
const sync = page.getByTestId("sync-banner").getByRole("button", { name: "Sincronizar" });
await page.clock.runFor(16000).catch(() => {});
await page.waitForTimeout(2500);
if (await sync.count()) { await sync.click(); await page.waitForTimeout(2500); }
await page.evaluate(() => window.scrollTo(0, 0));
await page.screenshot({ path: `${OUT}/02-online.png` });
await page.screenshot({ path: `${OUT}/02-online-full.png`, fullPage: true });
console.log("banner online:", await page.getByTestId("sync-banner").innerText());
await browser.close();
