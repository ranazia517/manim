// Thumbnails, 1280 x 720: a moment of the lesson with its name under it.
// Usage: node age-course/thumbs.mjs [3.1-one-two-three ...]   (all in thumbs.json when none is named)
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url)), all = JSON.parse(readFileSync(join(here, "thumbs.json"))); // lesson: [moment, words, top of the picture's cut, colour]
const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(all), browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on("pageerror", (e) => console.log("ERROR", e.message));
for (const l of names) {
  const [moment, words, top, col] = all[l];
  await page.goto(`file://${here}/lessons/${l}/index.html`, { waitUntil: "networkidle" });
  await page.addStyleTag({ url: "https://fonts.googleapis.com/css2?family=EB+Garamond:wght@500;700&display=block" });
  await page.evaluate(({ moment, words, top, col, age }) => {
    const F = +age >= 9 ? "'EB Garamond'" : "'Baloo 2'"; // the paper look has a book's letters
    window.__timelines.main.time(L.at(moment));
    const art = document.getElementById("art"); art.setAttribute("viewBox", `0 ${top} 1920 840`); art.style.cssText = "position:fixed;left:0;top:0;width:1280px;height:560px";
    document.body.insertAdjacentHTML("beforeend", `<div style="position:fixed;left:0;top:556px;width:1280px;height:164px;background:${col};border-top:12px solid #fff;box-sizing:border-box;color:#fff;font:700 104px/152px ${F};padding-left:50px;white-space:nowrap"><span id="w">${words}</span></div><div style="position:fixed;right:26px;top:478px;width:200px;height:200px;border-radius:50%;background:#fff;border:12px solid #f0b429;box-sizing:border-box;text-align:center;font:700 50px/50px ${F};color:#2b2a33;padding-top:28px">Age<div style="font-size:${+age > 9 ? 104 : 120}px;line-height:92px">${age}</div></div>`);
    const w = document.getElementById("w"), k = Math.min(1, 960 / w.getBoundingClientRect().width); w.parentNode.style.fontSize = `${104 * k}px`;
  }, { moment, words, top, col, age: l.split(".")[0] });
  await page.evaluate(() => Promise.all(["500", "700"].map((w) => document.fonts.load(`${w} 90px "EB Garamond"`))).then(() => document.fonts.ready).then(() => 1));
  await page.screenshot({ path: join(here, "lessons", l, "thumbnail.png") });
}
await browser.close();
