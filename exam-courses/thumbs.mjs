// Thumbnails, 1280 x 720: a moment of the lesson close up, big words, and the course's colour. Usage: node thumbs.mjs AM1.1 ...
// thumb in a module, better way: { scene, at, from: [x, y, width, height], words: ["", ""], side: true } cuts this piece out of the picture and sets it
// ABOVE the words (side: LEFT of the words), so words never cover the drawing; writing that would be cut at the edge is left out and named here.
// Older way: { scene, at, view: [x, y, width], words, size, y }: the words lie on the picture.
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const browser = await chromium.launch(), THEME = { OM: "#1f5fa8", OA: "#b4561d", OP: "#2f7a3b", AM: "#8f2d4f", AP: "#5a3f9a" };
for (const l of slugs(process.argv.slice(2))) {
  const [page, bad] = await open(browser, l, 1, { width: 1280, height: 720 }); if (bad.length) throw new Error(bad.join("; "));
  const o = JSON.parse(readFileSync(join(HOME, "lessons", l, "thumb.json")));
  const cut = await page.evaluate(({ scene = 0, at, view = [0, 0, 1920], words, course, name, y = 470, size = 118, c, from, side }) => {
    const [, m, end = "", d = ""] = /^(\w+?)(\.end)?([+-][\d.]+)?$/.exec(at), base = /^\d+$/.test(m) ? `s${scene}l${m}` : (end ? MARKS[scene][m].split(":")[0] : MARKS[scene][m]); seek(L.at(base + end) + Number(d || 0));
    const art = document.getElementById("art");
    if (from) {
      const [X, Y, W, H] = side ? [28, 24, 650, 598] : [40, 22, 1200, 336], put = (sz) => { document.getElementById("tw")?.remove(); document.body.insertAdjacentHTML("beforeend", `<div id="tw" style="position:fixed;${side ? "right:28px;top:0;height:646px;justify-content:center;align-items:flex-end" : "left:0;right:0;top:366px;height:272px;justify-content:center;align-items:center"};display:flex;flex-direction:column;gap:14px">` + words.map((w, i) => `<div style="background:${i === words.length - 1 ? c : "#22252b"};color:#fff;font:800 ${sz}px/${sz + 6}px 'EB Garamond';padding:0 30px 8px;border-radius:14px;white-space:nowrap">${w}</div>`).join("") + "</div>"); return Math.max(...[...document.getElementById("tw").children].map((e) => e.offsetWidth)); };
      let sz = side ? 124 : 116; while (put(sz) > (side ? 540 : 1220) && sz > 60) sz -= 4;
      art.firstElementChild.style.visibility = "hidden"; document.body.style.background = "linear-gradient(#e6dfcc 2px,transparent 2px) 0 40px/100px 100px,linear-gradient(90deg,#e6dfcc 2px,transparent 2px) 40px 0/100px 100px,#f4efe4"; document.documentElement.style.background = "#f4efe4";
      const ink = (e) => { const B = [...e.querySelectorAll(".katex-html .base")].map((n) => n.getBoundingClientRect()), T = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); while (T.nextNode()) if (!T.currentNode.parentElement.closest(".katex")) { const r = document.createRange(); r.selectNodeContents(T.currentNode); B.push(...r.getClientRects()); } const q = B.filter((r) => r.width > 0.5); if (!q.length) return e.tagName === "text" ? e.getBoundingClientRect() : { width: 0 }; const left = Math.min(...q.map((r) => r.left)), right = Math.max(...q.map((r) => r.right)); return { left, right, top: Math.min(...q.map((r) => r.top)), bottom: Math.max(...q.map((r) => r.bottom)), width: right - left }; };
      art.setAttribute("viewBox", from.join(" ")); art.setAttribute("preserveAspectRatio", "xMidYMid meet"); art.querySelectorAll('[data-fix="1"]').forEach((e) => (e.style.visibility = "hidden"));
      const k = Math.min(W / from[2], H / from[3]), w = from[2] * k, h = from[3] * k, x = X + (W - w) / 2, y0 = Y + (H - h) / 2; art.style.cssText = `position:fixed;left:${x}px;top:${y0}px;width:${w}px;height:${h}px;overflow:hidden`;
      const R = art.getBoundingClientRect(), cut = []; [...art.querySelectorAll("text, foreignObject > *")].forEach((e) => { if (e.closest('[data-fix="1"]') || getComputedStyle(e).display === "none") return; let o = 1; for (let n = e; n !== art; n = n.parentElement) o *= +getComputedStyle(n).opacity; const q = ink(e); if (!q.width || o < 0.05) return; const out = q.left < R.left - 2 || q.right > R.right + 2 || q.top < R.top - 14 || q.bottom > R.bottom + 14, gone = q.right < R.left || q.left > R.right || q.bottom < R.top || q.top > R.bottom; if (out) { e.style.visibility = "hidden"; e.querySelectorAll("*").forEach((n) => (n.style.visibility = "hidden")); if (!gone) cut.push((e.querySelector("annotation") || e).textContent.slice(0, 40)); } });
      document.body.insertAdjacentHTML("beforeend", `<div style="position:fixed;left:0;right:0;bottom:0;height:74px;background:${c};color:#fff;font:600 46px/70px 'EB Garamond';padding:0 36px">${name}<span style="float:right">Full lesson</span></div>`);
      return cut;
    }
    art.setAttribute("viewBox", `${view[0]} ${view[1]} ${view[2]} ${(view[2] * 9) / 16}`); art.style.cssText = "position:fixed;left:0;top:0;width:1280px;height:720px"; art.querySelectorAll('[data-fix="1"]').forEach((e) => (e.style.visibility = "hidden"));
    document.body.insertAdjacentHTML("beforeend", words.map((w, i) => `<div style="position:fixed;right:36px;top:${y + (i - words.length + 1) * (size + 26)}px;background:${i === words.length - 1 ? c : "#22252b"};color:#fff;font:800 ${size}px/${size + 8}px 'EB Garamond';padding:0 30px 8px;border-radius:14px;white-space:nowrap">${w}</div>`).join("") + `<div style="position:fixed;left:0;right:0;bottom:0;height:74px;background:${c};color:#fff;font:600 46px/70px 'EB Garamond';padding:0 36px">${name}<span style="float:right">Full lesson</span></div>`);
  }, { ...o, c: THEME[o.course] });
  if (cut?.length) console.log(l.split("-")[0], "left out:", cut.join(" | "));
  await page.evaluate(() => document.fonts.load('800 90px "EB Garamond"').then(() => 1)); await page.screenshot({ path: join(HOME, "lessons", l, "thumbnail.png") }); await page.close();
}
await browser.close();
