// Thumbnails, 1280 x 720: a big formula with coloured parts and a few words. Usage: node thumbs.mjs <lesson> ...
// thumb: { tex, words, c }   In tex, \p{r}{..}, \p{b}{..}, \p{g}{..} colour a part.
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const all = JSON.parse(readFileSync(join(HOME, "thumbs.json"))), browser = await chromium.launch();
for (const slug of slugs(process.argv.slice(2))) {
  const [page, bad] = await open(browser, slug, 1, { width: 1280, height: 720 }); if (bad.length) { console.log(slug, "ERROR", bad.join("; ")); continue; }
  await page.evaluate(({ tex, words, c = "r", id }) => {
    const C = { r: "#c8381a", b: "#1f5fa8", g: "#8a5c00", e: "#2f7a3b", p: "#7a4a9c", k: "#22252b" };
    document.body.innerHTML = `<style>html,body{width:1280px;height:720px}${Object.entries(C).map(([k, v]) => `.p-${k}{color:${v}}`).join("")}</style><div style="position:absolute;inset:0;background:#f4efe4"></div><div id="f" style="position:absolute;left:640px;top:265px;white-space:nowrap;font-size:230px;color:#22252b"></div><div style="position:absolute;left:0;bottom:0;width:1280px;height:196px;background:${C[c]}"></div><div id="w" style="position:absolute;left:46px;bottom:0;height:196px;line-height:186px;color:#fff;font:700 116px/186px 'EB Garamond';white-space:nowrap"></div><div style="position:absolute;right:30px;bottom:30px;width:136px;height:136px;border-radius:50%;background:#f4efe4;color:#22252b;font:700 58px/136px 'EB Garamond';text-align:center">${id}</div>`;
    const f = document.getElementById("f"), w = document.getElementById("w"); w.textContent = words;
    f.innerHTML = katex.renderToString(tex, { displayMode: true, trust: true, strict: false, macros: { "\\p": "\\htmlClass{p-#1}{#2}", "\\R": "\\mathbb{R}", "\\E": "\\mathbb{E}", "\\N": "\\mathcal{N}", "\\L": "\\mathcal{L}", "\\T": "^{\\top}", "\\argmax": "\\operatorname*{arg\\,max}", "\\argmin": "\\operatorname*{arg\\,min}", "\\softmax": "\\operatorname{softmax}", "\\KL": "D_{\\mathrm{KL}}", "\\d": "\\mathrm{d}", "\\norm": "\\lVert #1\\rVert", "\\ip": "\\langle #1\\rangle", "\\diag": "\\operatorname{diag}", "\\tr": "\\operatorname{tr}", "\\Var": "\\operatorname{Var}", "\\Cov": "\\operatorname{Cov}", "\\b": "\\boldsymbol{#1}", "\\one": "\\mathbf{1}" } });
    const h = f.querySelector(".katex-html"); h.style.display = "inline-block"; const q = h.getBoundingClientRect(), k = Math.min(1160 / q.width, 400 / q.height, 1.5); f.style.transform = `scale(${k}) translate(-50%,-50%)`; f.style.transformOrigin = "0 0";
    const m = Math.min(1, 1030 / w.getBoundingClientRect().width); w.style.fontSize = `${116 * m}px`;
  }, { ...all[slug], id: slug.split("-")[0] });
  await page.waitForTimeout(60); await page.screenshot({ path: join(HOME, "lessons", slug, "thumbnail.png") }); await page.close();
}
await browser.close();
