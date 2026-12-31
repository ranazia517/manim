// Looks for words that cover other words or leave the page. Usage: node check.mjs <lesson> ...
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url)), browser = await chromium.launch();
const only = process.argv.includes("--empty"); // only the search for empty pages
for (const slug of process.argv.slice(2).filter((a) => a[0] !== "-")) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } }), said = new Set();
  page.on("pageerror", (e) => console.log(slug, "ERROR", e.message));
  await page.goto(`file://${here}/lessons/${slug}/index.html`); await page.evaluate(() => window.READY);
  const times = await page.evaluate(() => Object.entries(CUES).flatMap(([k, [a, b]]) => [[k, a + (b - a) * 0.5], [k, b + 0.3]]));
  for (const [k, t] of only ? [] : times) {
    const bad = await page.evaluate((t) => {
      window.__timelines.main.time(t);
      const list = [];
      for (const d of document.querySelectorAll(".tx > div")) {
        let o = 1, e = d; while (e && e.id !== "art") { o *= e.style?.display === "none" ? 0 : e.style?.opacity === "" || !e.style ? 1 : +e.style.opacity; e = e.parentNode; }
        if (o < 0.5 || !d.textContent.trim()) continue;
        const r = document.createRange(); r.selectNodeContents(d);
        const box = r.getBoundingClientRect(), hidden = [...d.querySelectorAll("[data-at]")].some((s) => +s.style.opacity < 0.1);
        const q = /^Hint:/.test(d.textContent) ? -0.2 : 0.16; // the hint has a frame
        if (box.width) list.push([box.left, box.top + box.height * q, box.right, box.bottom - box.height * q, d.textContent.slice(0, 34), hidden]);
      }
      const out = [];
      list.forEach((a, i) => { if (a[0] < 24 || a[1] < 12 || a[2] > 1896 || a[3] > 1072) out.push(`off the page: "${a[4]}"`); list.slice(i + 1).forEach((b) => { if (!a[5] && !b[5] && !/^\[\d[\d +]*\]$/.test(a[4]) && !/^\[\d[\d +]*\]$/.test(b[4]) /* the marks: exam.js keeps them clear */ && a[4] !== b[4] && Math.min(a[2], b[2]) - Math.max(a[0], b[0]) > 4 && Math.min(a[3], b[3]) - Math.max(a[1], b[1]) > 4) out.push(`"${a[4]}" on "${b[4]}"`); }); });
      return out;
    }, t);
    for (const b of bad) if (!said.has(b)) { said.add(b); console.log(slug.split("-")[0], k, t.toFixed(1), b); }
  }
  // Lines that do not fit and break by themselves (a problem of "Your turn" may).
  const wraps = only ? [] : await page.evaluate(() => {
    for (const g of document.querySelectorAll("[data-scene]")) g.style.display = "";
    return [...document.querySelectorAll(".tx > div")].filter((d) => {
      if (d.closest("foreignObject").getAttribute("width") === "1090" || /^1\.2[46]/.test(d.style.lineHeight) || /^1\.2[46]/.test(d.parentNode.style.lineHeight) || !d.textContent.trim()) return false;
      const h = d.getBoundingClientRect().height, was = d.style.whiteSpace; d.style.whiteSpace = d.textContent.includes("\n") ? "pre" : "nowrap";
      const k = d.getBoundingClientRect().height; d.style.whiteSpace = was; return h > k + 12;
    }).map((d) => `breaks: "${d.textContent.slice(0, 50)}"`);
  });
  for (const b of new Set(wraps)) { said.add(b); console.log(slug.split("-")[0], b); }
  // Pages that stay empty for longer than two and a half seconds.
  const empty = await page.evaluate(() => {
    const out = []; let since = null;
    for (let t = 3; t < TOTAL - 1; t += 0.5) {
      window.__timelines.main.time(t);
      const g = [...document.querySelectorAll("[data-scene]")].find((e) => e.style.display !== "none" && +e.style.opacity > 0.5);
      // The dark background, hidden words, empty lines and things outside the page do not count.
      const shown = (e) => e.style.display !== "none" && (e.style.opacity === "" || +e.style.opacity > 0.05);
      const inside = (e) => { const r = e.getBoundingClientRect(); return Math.max(r.width, r.height) > 5 && r.right > 5 && r.left < 1915 && r.bottom > 5 && r.top < 1075; };
      const words = (d) => [...d.childNodes].some((c) => c.nodeType === 3 ? c.data.trim() : shown(c) && words(c));
      const seen = (e) => shown(e) && !e.dataset.fix && !(e.tagName === "rect" && e.getAttribute("width") === "1920" && e.getAttribute("height") === "1080") && (e.tagName === "g" ? [...e.children].some(seen) : e.tagName === "foreignObject" ? words(e) : inside(e));
      const full = !g || [...g.children].some(seen);
      if (full) { if (since !== null && t - since > 2.5) out.push(`empty from ${since} to ${t} (scene ${g?.dataset.scene})`); since = null; } else since ??= t;
    }
    return out;
  });
  for (const b of empty) { said.add(b); console.log(slug.split("-")[0], b); }
  console.log(slug, said.size ? `${said.size} to look at` : "ok");
  await page.close();
}
await browser.close();
