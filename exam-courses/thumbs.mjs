// Thumbnails, 1280 x 720: a moment of the lesson close up, big words, and the course's colour. Usage: node thumbs.mjs AM1.1 ...
// thumb in a module: { scene, at, view: [x, y, width], words: ["", ""], size, y }
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const browser = await chromium.launch(), THEME = { OM: "#1f5fa8", OA: "#b4561d", OP: "#2f7a3b", AM: "#8f2d4f", AP: "#5a3f9a" };
for (const l of slugs(process.argv.slice(2))) {
  const [page, bad] = await open(browser, l, 1, { width: 1280, height: 720 }); if (bad.length) throw new Error(bad.join("; "));
  const o = JSON.parse(readFileSync(join(HOME, "lessons", l, "thumb.json")));
  await page.evaluate(({ scene = 0, at, view = [0, 0, 1920], words, course, name, y = 470, size = 118, c, words2 }) => {
    const [, m, end = "", d = ""] = /^(\w+?)(\.end)?([+-][\d.]+)?$/.exec(at), base = /^\d+$/.test(m) ? `s${scene}l${m}` : (end ? MARKS[scene][m].split(":")[0] : MARKS[scene][m]); seek(L.at(base + end) + Number(d || 0));
    const art = document.getElementById("art"); art.setAttribute("viewBox", `${view[0]} ${view[1]} ${view[2]} ${(view[2] * 9) / 16}`); art.style.cssText = "position:fixed;left:0;top:0;width:1280px;height:720px"; art.querySelectorAll('[data-fix="1"]').forEach((e) => (e.style.visibility = "hidden"));
    document.body.insertAdjacentHTML("beforeend", words.map((w, i) => `<div style="position:fixed;right:36px;top:${y + (i - words.length + 1) * (size + 26)}px;background:${i === words.length - 1 ? c : "#22252b"};color:#fff;font:800 ${size}px/${size + 8}px 'EB Garamond';padding:0 30px 8px;border-radius:14px;white-space:nowrap">${w}</div>`).join("") + `<div style="position:fixed;left:0;right:0;bottom:0;height:74px;background:${c};color:#fff;font:600 46px/70px 'EB Garamond';padding:0 36px">${name}<span style="float:right">Full lesson</span></div>`);
  }, { ...o, c: THEME[o.course] });
  await page.evaluate(() => document.fonts.load('800 90px "EB Garamond"').then(() => 1)); await page.screenshot({ path: join(HOME, "lessons", l, "thumbnail.png") }); await page.close();
}
await browser.close();
