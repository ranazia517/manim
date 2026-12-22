// Draws a lesson's YouTube thumbnail, 1280 x 720, from the words and picture below.
// Usage: node course/thumbnails.mjs 2.4-dot-product [more lessons]
import { readFileSync } from "node:fs";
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

// A picture made for lesson 4.7.
const picture = (name, x, y, s) => `<image href="data:image/png;base64,${readFileSync(join(here, "lessons/4.7-low-rank/assets", `${name}.png`)).toString("base64")}" x="${x}" y="${y}" width="${s}" height="${s}" style="image-rendering: pixelated"/><rect x="${x}" y="${y}" width="${s}" height="${s}" fill="none" stroke="${INK}" stroke-width="10"/>`;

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
  "4.1-eigenvectors": ["Arrows that<br>won’t turn", grid + arrow(700, 600, 1225, 300, RED) + `<path d="M665 620L1245 288" stroke="${RED}" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>` + arrow(700, 600, 860, 170, "#b9b2a2", 20) + arrow(700, 600, 1070, 130, INK, 24)],
  "4.2-diagonalisation": ["A¹⁰⁰<br>made easy", grid + arrow(690, 640, 1225, 239, RED) + [230, 150, 95, 58].map((d, i) => { const x = 760 + i * 105, y = 640 - (x - 690) * 0.75 - 14; return arrow(x, y, x - d * 0.36, y - d * 0.93, BLUE, 24 - i * 4); }).join("")],
  "4.3-spectral-theorem": ["Always a<br>right angle", `<ellipse cx="950" cy="370" rx="330" ry="130" transform="rotate(-38 950 370)" fill="${INK}" fill-opacity="0.1" stroke="${INK}" stroke-width="16"/>` + arrow(950, 370, 1206, 170, RED) + arrow(950, 370, 870, 268, BLUE)],
  "4.4-quadratic-forms": ["Bowl or<br>saddle?", curve((x) => x * x, -1.45, 1.45, (x) => 950 + 185 * x, (y) => 400 - 150 * y, RED, 26) + curve((x) => -x * x, -1.45, 1.45, (x) => 950 + 185 * x, (y) => 400 - 120 * y, BLUE, 26) + `<circle cx="950" cy="400" r="34" fill="${INK}"/>`],
  "4.5-lu-cholesky-qr": ["Split it<br>into easy<br>pieces", [0, 1, 2].map((i) => [0, 1, 2].map((j) => `<rect x="${650 + j * 92}" y="${220 + i * 92}" width="82" height="82" rx="8" fill="${j <= i ? RED : "#e0d8c6"}"/><rect x="${960 + j * 92}" y="${220 + i * 92}" width="82" height="82" rx="8" fill="${j >= i ? BLUE : "#e0d8c6"}"/>`).join("")).join("")],
  "4.6-svd": ["Turn,<br>stretch,<br>turn", `<circle cx="760" cy="360" r="110" fill="none" stroke="${INK}" stroke-width="16"/>` + arrow(885, 360, 985, 360, GOLD, 18) + `<ellipse cx="1115" cy="360" rx="270" ry="85" transform="rotate(-68 1115 360)" fill="none" stroke="${INK}" stroke-width="16"/>` + arrow(1115, 360, 1212, 120, RED) + arrow(1115, 360, 1042, 331, BLUE, 18)],
  "4.7-low-rank": ["3× smaller,<br>same photo", picture("k5", 690, 60, 270) + picture("k20", 850, 280, 380)],
  "4.8-pseudoinverse-and-norms": ["How big is<br>a matrix?", `<path d="M700 570H1160" stroke="${RED}" stroke-width="34" stroke-linecap="round"/><path d="M1160 570V240" stroke="${BLUE}" stroke-width="34" stroke-linecap="round"/><path d="M700 570L1160 240" stroke="${GOLD}" stroke-width="28" stroke-linecap="round"/>` + text(890, 350, "?", INK, 150)],
  "4.9-nmf-and-tensors": ["Find the<br>hidden parts", [[1, 1, 1, 0, 0], [1, 1, 1, 0, 0], [0, 0, 2, 2, 2], [0, 0, 2, 2, 2], [1, 1, 3, 2, 2]].map((r, i) => r.map((v, j) => `<rect x="${790 + j * 90}" y="${140 + i * 90}" width="82" height="82" rx="10" fill="${["#e0d8c6", RED, BLUE, "#744a61"][v]}"/>`).join("")).join("")],
  "4.10-useful-identities": ["3 matrix<br>shortcuts", Array.from({ length: 16 }, (_, i) => Array.from({ length: i + 1 }, (_, j) => ((i & j) === j ? `<rect x="${690 + j * 34}" y="${90 + i * 34}" width="31" height="31" fill="${RED}"/>` : "")).join("")).join("")],
  "2.1-what-a-vector-is": ["An arrow<br>is a list", grid + arrow(700, 600, 1140, 307, RED, 30) + `<path d="M700 600H1140V307" fill="none" stroke="${GOLD}" stroke-width="16" stroke-dasharray="4 24" stroke-linecap="round"/><circle cx="700" cy="600" r="20" fill="${INK}"/>` + text(930, 170, "(3, 2)", RED, 130)],
  "2.2-adding-and-scaling": ["Tip<br>to tail", grid + arrow(700, 600, 1160, 470, RED) + arrow(1160, 470, 980, 150, BLUE) + arrow(700, 600, 980, 150, INK)],
  "2.3-length-and-distance": ["Which<br>way is<br>shorter?", grid + `<path d="M700 600H840V460H980V320H1120V160" fill="none" stroke="${BLUE}" stroke-width="22" stroke-linejoin="round"/>` + arrow(700, 600, 1120, 160, RED) + `<rect x="676" y="576" width="48" height="48" fill="${INK}"/><rect x="1096" y="126" width="48" height="48" fill="${INK}"/>`],
  "2.5-projection": ["The<br>closest<br>point", grid + `<path d="M660 610L1240 320" stroke="${INK}" stroke-width="18" stroke-linecap="round"/><path d="M920 130L1032 424" stroke="${GOLD}" stroke-width="20" stroke-dasharray="4 32" stroke-linecap="round"/><circle cx="920" cy="130" r="36" fill="${BLUE}"/><circle cx="1032" cy="424" r="36" fill="${RED}"/>`],
  "2.6-span-basis-dimension": ["Where can<br>you go?", `<path d="M660 470L960 640L1240 470L940 300Z" fill="${GOLD}" fill-opacity="0.45" stroke="${GOLD}" stroke-width="10"/>` + arrow(940, 470, 1150, 480, BLUE, 24) + arrow(940, 470, 790, 520, INK, 24) + arrow(940, 470, 980, 130, RED, 24)],
  "2.7-lines-planes-hyperplanes": ["Draw<br>the line", [[720, 180], [800, 270], [700, 340], [860, 150], [770, 440]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="32" fill="${BLUE}"/>`).join("") + [[1180, 560], [1090, 470], [1210, 420], [1010, 590], [1130, 330]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="32" fill="${RED}"/>`).join("") + `<path d="M760 660L1160 90" stroke="${INK}" stroke-width="22" stroke-linecap="round"/>`],
  "2.8-vector-spaces": ["Sounds<br>are<br>vectors", curve((x) => Math.sin(x), 0, 12.57, (x) => 660 + 46 * x, (y) => 180 - 80 * y, BLUE, 18) + curve((x) => 0.6 * Math.sin(3 * x), 0, 12.57, (x) => 660 + 46 * x, (y) => 350 - 80 * y, GOLD, 18) + curve((x) => Math.sin(x) + 0.6 * Math.sin(3 * x), 0, 12.57, (x) => 660 + 46 * x, (y) => 550 - 80 * y, RED, 20)],
  "2.9-many-dimensions": ["Space gets<br>weird", `<rect x="700" y="110" width="500" height="500" fill="none" stroke="${INK}" stroke-width="18"/><circle cx="950" cy="360" r="240" fill="${RED}" fill-opacity="0.15" stroke="${RED}" stroke-width="18"/>` + [[740, 150], [1160, 150], [740, 570], [1160, 570]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="24" fill="${BLUE}"/>`).join("")],
  "2.4-dot-product": ["Do these<br>agree?", grid + arrow(700, 600, 1225, 425, RED) + `<path d="M700 600L1126 458" stroke="${GOLD}" stroke-width="30"/><path d="M1040 200L1126 458" stroke="${GOLD}" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round"/>` + arrow(700, 600, 1040, 200, BLUE) + `<circle cx="700" cy="600" r="18" fill="${INK}"/>`],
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
