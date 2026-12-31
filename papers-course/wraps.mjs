// Finds formulas in the last two scenes that are too wide and break onto a new line. Usage: node wraps.mjs <lesson> ...
import { chromium, open, slugs } from "./browser.mjs";
const browser = await chromium.launch();
for (const slug of slugs(process.argv.slice(2))) {
  const [page] = await open(browser, slug);
  const r = await page.evaluate(() => { seek(Object.values(CUES).at(-1)[1] - 0.1); document.querySelectorAll(".scene").forEach((s) => { s.style.display = "block"; }); const out = [];
    for (const d of document.querySelectorAll(".n.wrap > div")) { d.parentNode.style.display = ""; const w = parseFloat(d.style.width), old = d.style.cssText; if (!d.querySelector(".katex")) continue; d.style.width = "max-content"; d.style.whiteSpace = "nowrap"; const s = d.offsetWidth; d.style.cssText = old; if (s > w) out.push([Math.round(s), w, d.textContent.slice(0, 50)]); } return out; });
  for (const x of r) console.log(slug.split("-")[0], ...x); await page.close();
}
await browser.close();
