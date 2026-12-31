// Thumbnails, 1280 x 720: a moment of the video, close up, with a few big words.
// Usage: node thumbs.mjs <video> ...   thumb: { scene, at, view: [x, y, width], words, col, y: where the words start, size } from its module.
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url));
const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on("pageerror", (e) => console.log("ERROR", e.message));
for (const l of process.argv.slice(2)) {
  await page.goto(`file://${here}/lessons/${l}/index.html`, { waitUntil: "networkidle" });
  await page.addStyleTag({ url: "https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,800;1,500&display=block" });
  await page.evaluate(({ scene = 0, at, view = [0, 0, 1920], words, col = "#c8381a", ink = "#fff", hide = true, bg, y = 40, size = 128 }) => {
    const [, m, end = "", d = ""] = /^(\w+?)(\.end)?([+-][\d.]+)?$/.exec(at), base = /^\d+$/.test(m) ? `s${scene}l${m}` : MARKS[scene][m];
    window.__timelines.main.time(L.at(base + end) + Number(d || 0));
    const art = document.getElementById("art"); art.setAttribute("viewBox", `${view[0]} ${view[1]} ${view[2]} ${(view[2] * 9) / 16}`); art.style.cssText = "position:fixed;left:0;top:0;width:1280px;height:720px";
    if (bg) { art.querySelectorAll("rect").forEach((e) => { if (+e.getAttribute("width") >= 1900 && e.getAttribute("fill") === bg) Object.entries({ x: -4000, y: -4000, width: 10000, height: 10000 }).forEach(([k, v]) => e.setAttribute(k, v)); }); const r = document.createElementNS("http://www.w3.org/2000/svg", "rect"); Object.entries({ x: -4000, y: -4000, width: 10000, height: 10000, fill: bg }).forEach(([k, v]) => r.setAttribute(k, v)); art.prepend(r); }
    if (hide) { art.querySelectorAll(".tx").forEach((e) => (e.style.visibility = "hidden")); art.querySelectorAll('[data-fix="1"]').forEach((e) => { if (e.querySelector("foreignObject")) e.style.visibility = "hidden"; }); }
    document.body.insertAdjacentHTML("beforeend", words.map((w, i) => `<div style="position:fixed;left:40px;top:${y + i * (size + 30)}px;background:${i ? "#fff" : col};color:${i ? "#22252b" : ink};font:800 ${size}px/${size + 12}px 'EB Garamond';padding:0 30px 8px;border-radius:14px;white-space:nowrap">${w}</div>`).join(""));
  }, JSON.parse(readFileSync(join(here, "lessons", l, "thumb.json"))));
  await page.evaluate(() => document.fonts.load('800 90px "EB Garamond"').then(() => document.fonts.ready).then(() => 1));
  await page.screenshot({ path: join(here, "lessons", l, "thumbnail.png") });
}
await browser.close();
