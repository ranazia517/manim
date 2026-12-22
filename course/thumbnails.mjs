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
  "2.1-what-a-vector-is": ["An arrow<br>is a list", grid + arrow(700, 600, 1140, 307, RED, 30) + `<path d="M700 600H1140V307" fill="none" stroke="${GOLD}" stroke-width="16" stroke-dasharray="4 24" stroke-linecap="round"/><circle cx="700" cy="600" r="20" fill="${INK}"/>` + text(930, 170, "(3, 2)", RED, 130)],
  "2.2-adding-and-scaling": ["Tip<br>to tail", grid + arrow(700, 600, 1160, 470, RED) + arrow(1160, 470, 980, 150, BLUE) + arrow(700, 600, 980, 150, INK)],
  "2.3-length-and-distance": ["Which<br>way is<br>shorter?", grid + `<path d="M700 600H840V460H980V320H1120V160" fill="none" stroke="${BLUE}" stroke-width="22" stroke-linejoin="round"/>` + arrow(700, 600, 1120, 160, RED) + `<rect x="676" y="576" width="48" height="48" fill="${INK}"/><rect x="1096" y="126" width="48" height="48" fill="${INK}"/>`],
  "2.5-projection": ["The<br>closest<br>point", grid + `<path d="M660 610L1240 320" stroke="${INK}" stroke-width="18" stroke-linecap="round"/><path d="M920 130L1032 424" stroke="${GOLD}" stroke-width="20" stroke-dasharray="4 32" stroke-linecap="round"/><circle cx="920" cy="130" r="36" fill="${BLUE}"/><circle cx="1032" cy="424" r="36" fill="${RED}"/>`],
  "2.6-span-basis-dimension": ["Where can<br>you go?", `<path d="M660 470L960 640L1240 470L940 300Z" fill="${GOLD}" fill-opacity="0.45" stroke="${GOLD}" stroke-width="10"/>` + arrow(940, 470, 1150, 480, BLUE, 24) + arrow(940, 470, 790, 520, INK, 24) + arrow(940, 470, 980, 130, RED, 24)],
  "2.7-lines-planes-hyperplanes": ["Draw<br>the line", [[720, 180], [800, 270], [700, 340], [860, 150], [770, 440]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="32" fill="${BLUE}"/>`).join("") + [[1180, 560], [1090, 470], [1210, 420], [1010, 590], [1130, 330]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="32" fill="${RED}"/>`).join("") + `<path d="M760 660L1160 90" stroke="${INK}" stroke-width="22" stroke-linecap="round"/>`],
  "2.8-vector-spaces": ["Sounds<br>are<br>vectors", curve((x) => Math.sin(x), 0, 12.57, (x) => 660 + 46 * x, (y) => 180 - 80 * y, BLUE, 18) + curve((x) => 0.6 * Math.sin(3 * x), 0, 12.57, (x) => 660 + 46 * x, (y) => 350 - 80 * y, GOLD, 18) + curve((x) => Math.sin(x) + 0.6 * Math.sin(3 * x), 0, 12.57, (x) => 660 + 46 * x, (y) => 550 - 80 * y, RED, 20)],
  "2.9-many-dimensions": ["Space gets<br>weird", `<rect x="700" y="110" width="500" height="500" fill="none" stroke="${INK}" stroke-width="18"/><circle cx="950" cy="360" r="240" fill="${RED}" fill-opacity="0.15" stroke="${RED}" stroke-width="18"/>` + [[740, 150], [1160, 150], [740, 570], [1160, 570]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="24" fill="${BLUE}"/>`).join("")],
  "6.1-functions-as-landscapes": ["Read any<br>mountain", [[0, 0, 285, 235], [-18, 12, 215, 172], [-34, 24, 145, 112], [-48, 34, 75, 55]].map(([dx, dy, a, b], i) => `<ellipse cx="${950 + dx}" cy="${360 + dy}" rx="${a}" ry="${b}" fill="${GOLD}" fill-opacity="${0.18 + 0.1 * i}" stroke="${INK}" stroke-width="12"/>`).join("") + `<circle cx="902" cy="394" r="24" fill="${RED}"/>`],
  "6.2-partial-derivatives-gradient": ["Which<br>way<br>is up?", grid + arrow(720, 600, 1160, 600, RED) + arrow(720, 600, 720, 260, BLUE) + arrow(720, 600, 1160, 260, GOLD, 32) + `<circle cx="720" cy="600" r="24" fill="${INK}"/>`],
  "6.3-directional-derivatives": ["The<br>steepest<br>way", [-2, -1, 0, 1, 2].map((i) => `<path d="M${680 + i * 54} ${375 - i * 72}l360 270" stroke="#c9bfa9" stroke-width="10"/>`).join("") + arrow(860, 510, 1100, 190, GOLD, 34) + `<circle cx="860" cy="510" r="26" fill="${INK}"/>`],
  "6.4-the-jacobian": ["Zoom in:<br>it’s a<br>matrix", [0, 1, 2, 3, 4].map((i) => curve((x) => Math.sqrt(x) * 1.15 + i * 0.5, 0, 4, (x) => 690 + 130 * x, (y) => 640 - 120 * y, RED, 12) + `<path d="M${690 + 130 * i * i / 4} ${640 - 120 * 1.15 * i / 2}V${640 - 120 * (1.15 * i / 2 + 2)}" stroke="${BLUE}" stroke-width="12"/>`).join("")],
  "6.5-chain-rule-computation-graphs": ["Multiply<br>your way<br>back", [[720, 200], [720, 520], [950, 360], [1180, 360]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="62" fill="${INK}"/>`).join("") + arrow(1110, 360, 1022, 360, RED, 22) + arrow(890, 318, 782, 243, RED, 22) + arrow(890, 402, 782, 477, RED, 22) + ["2", "3", "6", "4"].map((v, i) => text([720, 720, 950, 1180][i], [228, 548, 388, 388][i], v, "#f4efe4", 84)).join("")],
  "6.6-the-hessian": ["Valley or<br>saddle?", curve((x) => x * x, -1.6, 1.6, (x) => 950 + 165 * x, (y) => 400 - 105 * y, RED, 26) + curve((x) => -x * x, -1.6, 1.6, (x) => 950 + 165 * x, (y) => 400 - 105 * y, BLUE, 26) + `<circle cx="950" cy="400" r="32" fill="${INK}"/>`],
  "6.7-multivariable-taylor": ["Copy any<br>surface", grid + curve((x) => Math.exp(-x) + 0.6 * x, -1.5, 2.1, (x) => 910 + 145 * x, (y) => 660 - 145 * y, INK, 24) + curve((x) => Math.E - 0.6 - 2.118 * (x + 1), -1.45, 0.1, (x) => 910 + 145 * x, (y) => 660 - 145 * y, BLUE, 18) + curve((x) => Math.E - 0.6 - 2.118 * (x + 1) + 1.359 * (x + 1) ** 2, -1.5, 1.05, (x) => 910 + 145 * x, (y) => 660 - 145 * y, RED, 18) + `<circle cx="765" cy="353" r="28" fill="${INK}"/>`],
  "6.8-matrix-calculus": ["Let the<br>shapes<br>decide", [0, 1].map((r) => tiles(["", "", "", "", ""], 640, 230 + r * 94, 80, [INK])).join("") + [0, 1, 2, 3, 4].map((r) => `<rect x="1150" y="${135 + r * 94}" width="80" height="80" rx="12" fill="${RED}"/>`).join("") + text(870, 190, "2Xᵀ", INK, 110, 'font-style="italic"')],
  "6.9-automatic-differentiation": ["Forward or<br>backward?", arrow(760, 250, 1220, 250, RED, 46) + arrow(1220, 480, 760, 480, BLUE, 46)],
  "6.10-multiple-integrals": ["Why the<br>extra <i style='color:#c8381a'>r</i>?", [1, 2, 3, 4].flatMap((r) => Array.from({ length: 12 }, (_, a) => { const p = (q, b) => `${(960 + 70 * q * Math.cos((b * Math.PI) / 6)).toFixed(1)} ${(370 - 70 * q * Math.sin((b * Math.PI) / 6)).toFixed(1)}`; return `<path d="M${p(r - 1, a)}L${p(r, a)}A${70 * r} ${70 * r} 0 0 0 ${p(r, a + 1)}L${p(r - 1, a + 1)}A${70 * (r - 1)} ${70 * (r - 1)} 0 0 1 ${p(r - 1, a)}Z" fill="${a === 1 && r === 4 ? RED : a === 1 && r === 2 ? BLUE : "#e9cf8f"}" stroke="#f4efe4" stroke-width="7"/>`; })).join("")],
  "6.11-divergence-and-laplacian": ["Does it<br>flow out?", Array.from({ length: 12 }, (_, i) => { const a = (i * Math.PI) / 6, c = Math.cos(a), s = Math.sin(a); return arrow(950 + 90 * c, 365 + 90 * s, 950 + 275 * c, 365 + 275 * s, INK, 13); }).join("") + `<circle cx="950" cy="365" r="165" fill="none" stroke="${RED}" stroke-width="20"/>`],
  "6.12-implicit-differentiation": ["A slope<br>with no<br>formula", `<circle cx="920" cy="410" r="235" fill="none" stroke="${INK}" stroke-width="22"/><path d="M885 91L1237 355" stroke="${RED}" stroke-width="24" stroke-linecap="round"/><circle cx="1061" cy="222" r="30" fill="${INK}"/>`],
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
