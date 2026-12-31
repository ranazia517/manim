// Thumbnails, 1280 x 720: a moment of the lesson without its small words, and a few big words. Usage: node thumbs.mjs <lesson> ...
// thumb: { scene, at, words, c, view: [x, y, width], at: "end" for the end of the scene, keep: true to keep the words of the scene }
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const all = JSON.parse(readFileSync(join(HOME, "thumbs.json"))), browser = await chromium.launch();
for (const slug of slugs(process.argv.slice(2))) {
  const [page, bad] = await open(browser, slug); if (bad.length) { console.log(slug, "ERROR", bad.join("; ")); continue; }
  await page.evaluate(({ scene, at, words, c = "r", view: [x, y, w] = [0, 100, 1920], keep, id }) => {
    const C = { r: "#d63a2b", b: "#1f6fc4", g: "#a86a00", e: "#1f8a55", p: "#7d4fc4", o: "#c2560c" };
    seek(at === "end" ? Math.max(...Object.entries(window.CUES).filter(([q]) => q.startsWith(`s${scene}l`)).map(([, v]) => v[1])) - 0.05 : whenIs(scene, at)); const root = document.getElementById("root"); [...root.children].forEach((d) => { if (d.dataset?.scene !== String(scene)) d.remove(); });
    if (!keep) root.querySelectorAll(".words").forEach((d) => d.remove());
    const k = 1280 / w; root.style.cssText = `position:absolute;left:0;top:0;width:1920px;height:1080px;inset:auto;transform-origin:0 0;transform:scale(${k}) translate(${-x}px,${-y}px)`;
    document.body.insertAdjacentHTML("beforeend", `<div style="position:absolute;left:0;top:530px;width:1280px;height:190px;background:${C[c]}"></div><div id="tw" style="position:absolute;left:44px;top:530px;color:#fff;font:700 120px/184px 'EB Garamond';white-space:nowrap">${words}</div><div style="position:absolute;left:1114px;top:556px;width:138px;height:138px;border-radius:50%;background:#fff;color:#0b1526;font:700 56px/138px 'EB Garamond';text-align:center">${id}</div>`);
    const t = document.getElementById("tw"), m = Math.min(1, 1030 / t.getBoundingClientRect().width); t.style.fontSize = `${120 * m}px`;
  }, { ...all[slug], id: slug.split("-")[0] });
  await page.waitForTimeout(60); await page.screenshot({ path: join(HOME, "lessons", slug, "thumbnail.png"), clip: { x: 0, y: 0, width: 1280, height: 720 } }); await page.close(); console.log(slug, "thumbnail");
}
await browser.close();
