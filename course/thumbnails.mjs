// Draws a lesson's YouTube thumbnail, 1280 x 720, from the words and picture below.
// Usage: node course/thumbnails.mjs 2.4-dot-product [more lessons]
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url));
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b";

const arrow = (x1, y1, x2, y2, col, w = 26) => {
  const L = Math.hypot(x2 - x1, y2 - y1), a = (Math.atan2(y2 - y1, x2 - x1) * 180) / Math.PI, h = w * 2.8;
  return `<path transform="translate(${x1} ${y1}) rotate(${a})" fill="${col}" d="M0 ${-w / 2}H${L - h}V${-w * 1.35}L${L} 0L${L - h} ${w * 1.35}V${w / 2}H0Z"/>`;
};
const text = (x, y, s, col = INK, size = 90, extra = "") => `<text x="${x}" y="${y}" fill="${col}" font-size="${size}" ${extra}>${s}</text>`;
const grid = [1, 2, 3, 4, 5, 6].map((i) => `<path d="M${640 + i * 100} 40V680M660 ${i * 100 + 10}H1240" stroke="#d9d1c0" stroke-width="4"/>`).join("");

const curve = (f, a, b, X, Y, col, w = 22) => `<path d="M${Array.from({ length: 161 }, (_, i) => { const v = a + ((b - a) * i) / 160; return `${X(v).toFixed(1)} ${Y(f(v)).toFixed(1)}`; }).join("L")}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const tiles = (vals, x, y, s, cols) => vals.map((v, i) => `<rect x="${x + i * (s + 14)}" y="${y}" width="${s}" height="${s}" rx="12" fill="${cols[i % cols.length]}"/>` + text(x + i * (s + 14) + s / 2, y + s * 0.68, v, "#f4efe4", s * 0.62)).join("");

const thumbs = {
  "1.1-what-ml-does-with-math": ["What does<br>AI learn?", grid + [[700, 560], [800, 470], [900, 450], [1000, 320], [1100, 290], [1200, 170]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="24" fill="${INK}"/>`).join("") + `<path d="M665 597L1235 141" stroke="${RED}" stroke-width="22" stroke-linecap="round"/>`],
  "1.2-numbers-variables-equations": ["Find <i style='color:#c8381a'>x</i>", `<path d="M660 330H1240M950 330V600M860 610H1040" stroke="${INK}" stroke-width="22" stroke-linecap="round"/><rect x="690" y="190" width="130" height="130" rx="10" fill="${RED}"/>` + text(755, 280, "x", "#f4efe4", 100, 'font-style="italic"') + `<circle cx="855" cy="285" r="35" fill="${BLUE}"/>` + [[1045, 285], [1120, 285], [1195, 285], [1082, 220], [1157, 220]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="35" fill="${BLUE}"/>`).join("")],
  "1.3-functions-as-machines": ["Math is a<br>machine", arrow(650, 360, 800, 360, BLUE, 22) + `<rect x="810" y="230" width="260" height="260" rx="26" fill="${INK}"/>` + text(940, 400, "f", "#f4efe4", 170, 'font-style="italic"') + arrow(1080, 360, 1240, 360, RED, 22) + text(710, 300, "3", BLUE, 120) + text(1155, 300, "7", RED, 120)],
  "1.4-lines-parabolas-polynomials": ["Which<br>curve fits?", grid + curve((x) => 0.8 * x, -2.6, 2.6, (x) => 950 + 110 * x, (y) => 380 - 110 * y, BLUE) + curve((x) => x * x - 2, -2.15, 2.15, (x) => 950 + 110 * x, (y) => 380 - 110 * y, RED)],
  "1.5-exponentials-and-logarithms": ["Slow, slow,<br>BOOM", grid + curve((x) => 2 ** x, 0, 6, (x) => 665 + 92 * x, (y) => 625 - 9 * y, RED, 26)],
  "1.6-sine-cosine-and-angles": ["A wheel<br>makes a<br>wave", `<circle cx="780" cy="360" r="140" fill="none" stroke="${INK}" stroke-width="16"/><path d="M780 360L780 220" stroke="${RED}" stroke-width="20"/><circle cx="780" cy="220" r="26" fill="${INK}"/>` + curve(Math.sin, 0, 2 * Math.PI, (x) => 950 + 47 * x, (y) => 360 - 140 * y, RED)],
  "1.7-sums-products-indices": ["It’s just<br>a loop", text(960, 520, "Σ", RED, 520)],
  "1.8-sets-logic-proof": ["How do<br>you <i>know</i>?", `<circle cx="960" cy="360" r="285" fill="none" stroke="${BLUE}" stroke-width="20"/><circle cx="900" cy="410" r="155" fill="${RED}" fill-opacity="0.15" stroke="${RED}" stroke-width="20"/>` + text(900, 450, "P", RED, 130) + text(1090, 250, "Q", BLUE, 130)],
  "1.9-counting": ["How many<br>ways?", [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].map((p, k) => p.map((c, i) => { const x = 700 + (k % 2) * 290 + i * 74, y = 220 + Math.floor(k / 2) * 215, h = [170, 135, 152][c]; return `<rect x="${x}" y="${y - h}" width="64" height="${h}" rx="6" fill="${[RED, BLUE, GOLD][c]}"/>`; }).join("") + `<path d="M${680 + (k % 2) * 290} ${226 + Math.floor(k / 2) * 215}h252" stroke="${INK}" stroke-width="12"/>`).join("")],
  "1.10-python-and-numpy": ["One line,<br>no loop", tiles([1, 2, 3], 720, 130, 150, [INK]) + text(955, 385, "× 2", INK, 100) + tiles([2, 4, 6], 720, 440, 150, [RED])],
  "2.4-dot-product": ["Do these<br>agree?", grid + arrow(700, 600, 1225, 425, RED) + `<path d="M700 600L1126 458" stroke="${GOLD}" stroke-width="30"/><path d="M1040 200L1126 458" stroke="${GOLD}" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round"/>` + arrow(700, 600, 1040, 200, BLUE) + `<circle cx="700" cy="600" r="18" fill="${INK}"/>`],
  "5.1-limits-and-continuity": ["Mind<br>the hole", grid + `<path d="M665 640L1235 90" stroke="${INK}" stroke-width="22" stroke-linecap="round"/><circle cx="950" cy="365" r="40" fill="#f4efe4" stroke="${RED}" stroke-width="18"/>`],
  "5.2-the-derivative": ["Zoom in.<br>It’s a line", grid + curve((x) => x * x, 0, 2.3, (x) => 680 + 240 * x, (y) => 630 - 108 * y, INK) + `<path d="M800 642L1215 269" stroke="${RED}" stroke-width="20" stroke-linecap="round"/>` + `<circle cx="998" cy="464" r="34" fill="${RED}"/>`],
  "5.3-derivative-rules": ["Why is it<br><i>2x</i>?", `<rect x="680" y="250" width="380" height="380" fill="#d9d1c0" stroke="${INK}" stroke-width="12"/><rect x="1072" y="250" width="90" height="386" fill="${RED}"/><rect x="674" y="148" width="392" height="90" fill="${RED}"/><rect x="1072" y="148" width="90" height="90" fill="${GOLD}"/>` + text(870, 490, "x²", INK, 170, 'font-style="italic"')],
  "5.4-the-chain-rule": ["Slopes<br>multiply", [[800, 390, 150, 20, INK, 0], [1041, 390, 75, 10, RED, 18], [1169, 390, 37, 5, BLUE, 36]].map(([x, y, r, n, c, o]) => `<g transform="translate(${x} ${y}) rotate(${o})">${Array.from({ length: n }, (_, i) => `<rect x="${r - 6}" y="-11" width="24" height="22" fill="${c}" transform="rotate(${(i * 360) / n})"/>`).join("")}<circle r="${r}" fill="${c}"/><circle r="${r * 0.15}" fill="#f4efe4"/></g>`).join("") + text(1041, 260, "× 2", RED, 90) + text(1180, 540, "× 2", BLUE, 90)],
  "5.5-maxima-minima-curvature": ["Find the<br>bottom", grid + curve((x) => x ** 3 - 3 * x, -2.05, 2.1, (x) => 950 + 132 * x, (y) => 360 - 105 * y, INK) + `<path d="M982 570H1182" stroke="${GOLD}" stroke-width="18" stroke-linecap="round"/><circle cx="1082" cy="570" r="34" fill="${RED}"/>`],
  "5.6-taylor-series": ["Copy any<br>curve?", grid + curve(Math.cos, -4.4, 4.4, (x) => 950 + 64 * x, (y) => 400 - 170 * y, INK, 24) + curve((x) => 1 - x * x / 2 + x ** 4 / 24, -3.75, 3.75, (x) => 950 + 64 * x, (y) => 400 - 170 * y, RED, 16)],
  "5.7-the-integral": ["Add up<br>the slices", [1, 2, 3, 4, 5, 6, 7].map((i) => `<rect x="${660 + i * 68}" y="${630 - i * 68}" width="60" height="${i * 68}" fill="${RED}"/>`).join("") + `<path d="M660 630L1200 90" stroke="${INK}" stroke-width="20" stroke-linecap="round"/><path d="M650 636H1240" stroke="${INK}" stroke-width="12"/>`],
  "5.8-integration-techniques": ["Why is<br><i>π</i> here?", `<path d="M${Array.from({ length: 101 }, (_, i) => { const v = -2.6 + i * 0.052; return `${(950 + 112 * v).toFixed(1)} ${(600 - 430 * Math.exp(-v * v)).toFixed(1)}`; }).join("L")}Z" fill="${RED}" fill-opacity="0.35"/>` + curve((x) => Math.exp(-x * x), -2.6, 2.6, (x) => 950 + 112 * x, (y) => 600 - 430 * y, RED) + text(950, 520, "√π", INK, 130)],
  "5.9-sequences-and-series": ["Forever<br>adds to 1", `<rect x="680" y="90" width="270" height="540" fill="${RED}"/><rect x="950" y="90" width="270" height="270" fill="${BLUE}"/><rect x="950" y="360" width="135" height="270" fill="${GOLD}"/><rect x="1085" y="360" width="135" height="135" fill="${RED}"/><rect x="1085" y="495" width="67.5" height="135" fill="${BLUE}"/><rect x="1152.5" y="495" width="67.5" height="67.5" fill="${GOLD}"/><rect x="680" y="90" width="540" height="540" fill="none" stroke="${INK}" stroke-width="12"/>` + text(815, 400, "½", "#f4efe4", 170) + text(1085, 265, "¼", "#f4efe4", 120)],
};

const browser = await chromium.launch();
const tab = await browser.newPage({ viewport: { width: 1280, height: 720 } });
for (const slug of process.argv.slice(2)) {
  const [words, art] = thumbs[slug], number = slug.split("-")[0];
  await tab.setContent(`<style>
    @import url("https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,600;1,600&display=block");
    body { margin: 0; background: #f4efe4; color: ${INK}; font-family: "EB Garamond"; font-weight: 600; font-variant-numeric: lining-nums; }
    svg { position: absolute; inset: 0; } p { position: absolute; margin: 0; left: 60px; }
  </style><svg width="1280" height="720" font-family="EB Garamond" font-weight="600" text-anchor="middle">${art}</svg>
  <p style="top:60px;font-size:54px;color:#5c5a55">ML math ${number}</p>
  <p style="top:190px;font-size:136px;line-height:1">${words}</p>`, { waitUntil: "networkidle" });
  await tab.evaluate(() => document.fonts.ready);
  const ok = await tab.evaluate(() => document.fonts.check('600 40px "EB Garamond"') && [...document.fonts].some((f) => f.status === "loaded"));
  if (!ok) throw new Error("The font did not load");
  await tab.screenshot({ path: join(here, "lessons", slug, "thumbnail.png") });
  console.log(slug);
}
await browser.close();
