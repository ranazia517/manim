// Thumbnails, 1280 x 720: on the left a drawing of the lesson, whole and as large as it fits; on the right the words, on their own panel, so that
// nothing covers anything. Usage: node thumbs.mjs AM1.1 ...   then LOOK at each picture (./t thumbs makes a sheet of them).
// thumb in a module: { scene, at, view: [x, y, width], words: ["", ""], focus: [x, y, width, height] }   (from is the same as focus)
// or, with a small drawing of its own: { draw: (s) => { ... }, words } (every .in() as a small number like 0.1; the page is the first scene without its words).
// The drawing is made of the things whose middle is inside "focus" (page units, 1920 x 1080); without it, the left two thirds of "view"
// and everything that lies on what was found there. The picture is also copied to the project folder ($OUT) when the lesson is already there.
import { copyFileSync, existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const OUT = process.env.OUT || "/mnt/project-files/exam-courses";
const browser = await chromium.launch(), THEME = { OM: "#1f5fa8", OA: "#b4561d", OP: "#2f7a3b", AM: "#8f2d4f", AP: "#5a3f9a" };
for (const l of slugs(process.argv.slice(2))) {
  const o = JSON.parse(readFileSync(join(HOME, "lessons", l, "thumb.json"))), own = o.draw && `(() => { let f; Object.defineProperty(window, "SCENES", { get: () => () => f().map((z, i) => (i ? z : { k: "hook", name: " ", n: z.n, draw: ${o.draw} })), set: (g) => { f = g; } }); })()`;
  if (o.draw) Object.assign(o, { scene: 0, at: "1.end", focus: o.focus || [0, 0, 1920, 1080] });
  const [page, bad] = await open(browser, l, 1, { width: 1280, height: 720 }, own); if (bad.length) throw new Error(bad.join("; "));
  const k = await page.evaluate(async ({ scene = 0, at, view = [0, 0, 1920], words, course, name, from, focus = from, c }) => {
    const [, m, end = "", d = ""] = /^(\w+?)(\.end)?([+-][\d.]+)?$/.exec(at), base = /^\d+$/.test(m) ? `s${scene}l${m}` : (end ? MARKS[scene][m].split(":")[0] : MARKS[scene][m]); seek(L.at(base + end) + Number(d || 0));
    const art = document.getElementById("art"); art.setAttribute("viewBox", "0 0 1920 1080"); art.style.cssText = "position:fixed;left:0;top:0;width:1280px;height:720px";
    const PX = 1.5, W = 740, H = 646, F = focus || [view[0], view[1], view[2] * 0.66, 860];
    const shown = (e) => e.style.display !== "none" && e.style.visibility !== "hidden" && (e.style.opacity === "" || +e.style.opacity > 0.05);
    const join2 = (a, b) => (!a ? b : !b ? a : [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])]);
    const box = (q) => (q.width || q.height ? [q.left * PX, q.top * PX, q.right * PX, q.bottom * PX] : null);
    const ink = (e) => {
      if (!shown(e) || e.dataset?.fix) return null;
      if (e.tagName === "foreignObject") { let b = null; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode; if (!n.data.trim() || n.parentElement.closest(".katex-mathml")) continue; const q = document.createRange(); q.selectNodeContents(n); b = join2(b, box(q.getBoundingClientRect())); } return b; }
      if (e.tagName === "g") return [...e.children].reduce((b, x) => join2(b, ink(x)), null);
      if (e.tagName === "defs" || e.tagName === "clipPath") return null;
      return box(e.getBoundingClientRect());
    };
    const units = [], walk = (e) => { if (!shown(e) || e.dataset.fix) return; const b = ink(e); if (!b) return; if (b[2] - b[0] >= 1900 && e.tagName !== "g") return; if (e.tagName === "g" && b[2] - b[0] > 1250) [...e.children].forEach(walk); else units.push([e, b]); };
    const g = [...document.querySelectorAll("[data-scene]")].find((e) => e.style.display !== "none" && +e.style.opacity > 0.5); [...g.children].forEach(walk);
    let all = null; const inn = ([, b], [x0, y0, x1, y1]) => { const x = (b[0] + b[2]) / 2, y = (b[1] + b[3]) / 2; return x >= x0 && x <= x1 && y >= y0 && y <= y1; }, got = new Set();
    for (const u of units) if (inn(u, [F[0], F[1], F[0] + F[2], F[1] + F[3]])) { got.add(u); all = join2(all, u[1]); }
    if (!focus && all) for (let more = true; more; ) { more = false; const was = [...all]; for (const u of units) if (!got.has(u) && inn(u, was) && u[1][2] < was[2] + 60) { got.add(u); all = join2(all, u[1]); more = true; } }
    for (const u of units) if (!got.has(u)) u[0].style.visibility = "hidden";
    if (!all) throw new Error("nothing in the focus");
    art.querySelectorAll('[data-fix="1"]').forEach((e) => (e.style.visibility = "hidden"));
    const k = Math.min((W - 60) / (all[2] - all[0]), (H - 56) / (all[3] - all[1]), 1.5), cx = (all[0] + all[2]) / 2, cy = (all[1] + all[3]) / 2;
    art.setAttribute("viewBox", `${cx - W / 2 / k} ${cy - H / 2 / k} ${1280 / k} ${720 / k}`);
    document.body.insertAdjacentHTML("beforeend", `<div style="position:fixed;left:${W}px;right:0;top:0;height:${H}px;background:#22252b;border-left:12px solid ${c}"></div><div id="words" style="position:fixed;left:${W + 40}px;width:${1280 - W - 70}px;top:0;height:${H}px;display:flex;flex-direction:column;justify-content:center;gap:.16em;font-family:'EB Garamond';font-weight:800;line-height:1.02">${words.map((w, i) => `<div style="color:${i === words.length - 1 ? "#ffd84d" : "#fff"};text-wrap:balance">${w}</div>`).join("")}</div><div style="position:fixed;left:0;right:0;bottom:0;height:74px;background:${c};color:#fff;font:600 46px/70px 'EB Garamond';padding:0 36px">${name}<span style="float:right">Full lesson</span></div>`);
    await document.fonts.load('800 90px "EB Garamond"'); const t = document.getElementById("words");
    t.style.gap = "20px"; const Z = [...t.children].map((e) => { let z = 156; for (; z > 50; z -= 2) { e.style.fontSize = z + "px"; if (e.scrollWidth <= e.clientWidth && e.offsetHeight < z * 2.3) break; } return z; });
    const high = () => [...t.children].reduce((n, e) => n + e.offsetHeight + 20, -20); while (high() > H - 80) { const m = Math.max(...Z); Z.forEach((z, i) => { if (z === m) t.children[i].style.fontSize = (Z[i] -= 2) + "px"; }); }
    return [k, Z.join(" and ")];
  }, { ...o, c: THEME[o.course] });
  console.log(l.split("-")[0], `drawing x ${k[0].toFixed(2)}, words ${k[1]}px`, k[0] < 0.6 ? "SMALL DRAWING" : "");
  const png = join(HOME, "lessons", l, "thumbnail.png"); await page.screenshot({ path: png }); if (existsSync(join(OUT, l, `${l}.mp4`))) copyFileSync(png, join(OUT, l, "thumbnail.png")); await page.close();
}
await browser.close();
