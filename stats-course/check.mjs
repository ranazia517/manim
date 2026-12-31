// Looks for errors, words that cover other words, words off the page and empty pages. Usage: node check.mjs <lesson> ...
import { chromium, open, slugs } from "./browser.mjs";
const browser = await chromium.launch(); let total = 0;
for (const slug of slugs(process.argv.slice(2))) {
  const id = slug.split("-")[0], [page, bad] = await open(browser, slug), said = new Set();
  if (bad.length) { console.log(id, "ERROR", bad.join("; ")); total++; await page.close(); continue; }
  const found = await page.evaluate(() => {
    const out = [], T = Object.entries(CUES).flatMap(([k, [a, b]]) => [0.2, 0.45, 0.7, 1].map((q) => [k, a + (b - a) * q + (q === 1 ? 0.25 : 0)]));
    for (const [k, t] of T) {
      seek(t); const list = [];
      for (const d of document.querySelectorAll(".scene > .words > .n > div")) {
        const n = d.parentNode, sc = n.parentNode.parentNode; if (sc.style.display === "none" || +sc.style.opacity < 0.9 || n.style.display === "none" || +n.style.opacity < 0.55 || !d.textContent.trim()) continue;
        let q; if (d.className === "sheet") q = d.getBoundingClientRect(); else { const r = document.createRange(); r.selectNodeContents(d); q = r.getBoundingClientRect(); const own = d.getBoundingClientRect(); if (own.width < q.width) q = own; if (n.classList.contains("tex")) { const rs = [...d.querySelectorAll(".katex-html *")].filter((z) => [...z.childNodes].some((c) => c.nodeType === 3 && c.data.trim() && c.data !== "\u200b") && getComputedStyle(z).opacity !== "0").map((z) => { const g = document.createRange(); g.selectNodeContents(z); return g.getBoundingClientRect(); }).filter((z) => z.width); if (rs.length) { const l = Math.min(...rs.map((z) => z.left)), t = Math.min(...rs.map((z) => z.top + z.height * 0.12)), rr = Math.max(...rs.map((z) => z.right)), bb = Math.max(...rs.map((z) => z.bottom - z.height * 0.15)); q = { left: l, top: t, right: rr, bottom: bb, width: rr - l, height: bb - t }; } } }
        const m = d.className === "sheet" ? 0 : n.classList.contains("tex") ? 0 : 0.2; if (q.width) list.push([q.left, q.top + q.height * m, q.right, q.bottom - q.height * m, (d.querySelector("annotation") || d).textContent.slice(0, 40), d.className === "sheet"]);
      }
      if (!list.length && !document.querySelector(`.scene[data-scene="${/^s(\d+)/.exec(k)[1]}"] g`)) out.push([k, "empty"]);
      list.forEach((a, i) => { if (a[0] < 30 || a[1] < 0 || a[2] > 1892 || a[3] > 1062) out.push([k, `off the page: "${a[4]}" ${a.slice(0, 4).map(Math.round)}`]); if (a[1] < 80 && a[0] < 760 && !a[5]) out.push([k, `under the header: "${a[4]}"`]); list.slice(i + 1).forEach((b) => { if (a[5] || b[5]) return; if (Math.min(a[2], b[2]) - Math.max(a[0], b[0]) > 5 && Math.min(a[3], b[3]) - Math.max(a[1], b[1]) > 5) out.push([k, `"${a[4]}" on "${b[4]}"`]); }); });
    }
    return out;
  });
  // Histograms grow between the lines too, so step through the whole lesson.
  await page.evaluate(() => { for (let t = 0; t < TOTAL; t += 0.25) seek(t); }); for (const b of new Set(bad)) found.push(["", b]);
  for (const [k, b] of found) if (!said.has(b)) { said.add(b); console.log(id, k, b); }
  total += said.size; if (!said.size) console.log(id, "ok"); await page.close();
}
await browser.close(); console.log(total ? `${total} to look at` : "all ok");
