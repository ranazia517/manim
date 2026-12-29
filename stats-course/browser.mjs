import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { readdirSync } from "node:fs";
export const HOME = dirname(fileURLToPath(import.meta.url));
export const { chromium } = createRequire(import.meta.url)("playwright");
export const slugs = (ids) => { const all = readdirSync(join(HOME, "lessons")); return ids.map((i) => all.find((s) => s === i || s.startsWith(i + "-")) || (() => { throw new Error(`No lesson ${i}`); })()); };
export const open = async (browser, slug, scale = 1, size = { width: 1920, height: 1080 }) => {
  const page = await browser.newPage({ viewport: size, deviceScaleFactor: scale }), bad = [];
  page.on("pageerror", (e) => bad.push(e.message));
  page.on("console", (m) => { if (m.type() === "error" && m.text().startsWith("histogram")) bad.push(m.text()); });
  await page.goto(`file://${HOME}/lessons/${slug}/index.html`);
  try { await page.evaluate(() => window.READY); } catch (e) { bad.push(e.message.split("\n")[0]); }
  return [page, bad];
};
