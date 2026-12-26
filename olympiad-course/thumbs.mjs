// Thumbnails, 1280 x 720: a moment of the lesson with a few words under it.
// Usage: node thumbs.mjs <lesson> ...   Each lesson's thumb: { scene, at, words, col, top }, from its module.
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url)), all = JSON.parse(readFileSync(join(here, "thumbs.json")));
const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on("pageerror", (e) => console.log("ERROR", e.message));
for (const l of process.argv.slice(2)) {
  await page.goto(`file://${here}/lessons/${l}/index.html`, { waitUntil: "networkidle" });
  await page.addStyleTag({ url: "https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,700;1,500&display=block" });
  await page.evaluate(({ scene = 0, at, words, col = "#1f5fa8", top = 110, id }) => {
    const [, m, end = "", d = ""] = /^(\w+?)(\.end)?([+-][\d.]+)?$/.exec(at), base = /^\d+$/.test(m) ? `s${scene}l${m}` : MARKS[scene][m];
    window.__timelines.main.time(L.at(base + end) + Number(d || 0));
    const art = document.getElementById("art"); art.setAttribute("viewBox", `0 ${top} 1920 840`); art.style.cssText = "position:fixed;left:0;top:0;width:1280px;height:560px";
    const F = "'EB Garamond'", kind = id[0] === "M" ? "Math" : "Physics";
    document.body.insertAdjacentHTML("beforeend", `<div style="position:fixed;left:0;top:556px;width:1280px;height:164px;background:${col};border-top:12px solid #fff;box-sizing:border-box;color:#fff;font:700 104px/148px ${F};padding-left:44px;white-space:nowrap"><span id="w">${words}</span></div><div style="position:fixed;right:24px;top:470px;width:212px;height:212px;border-radius:50%;background:#fff;border:12px solid #f0b429;box-sizing:border-box;text-align:center;font:700 40px/40px ${F};color:#2b2a33;padding-top:30px">${kind}<div style="font-size:70px;line-height:64px">${id}</div><div style="font-size:32px;line-height:30px">olympiad</div></div>`);
    const w = document.getElementById("w"), k = Math.min(1, 970 / w.getBoundingClientRect().width); w.parentNode.style.fontSize = `${104 * k}px`;
  }, { ...all[l], id: l.split("-")[0] });
  await page.evaluate(() => Promise.all(["500", "700"].map((w) => document.fonts.load(`${w} 90px "EB Garamond"`))).then(() => document.fonts.ready).then(() => 1));
  await page.screenshot({ path: join(here, "lessons", l, "thumbnail.png") });
}
await browser.close();
