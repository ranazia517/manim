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

// The grid after a matrix [[a, b], [c, d]], its two arrows, and a table of numbers in brackets.
const moved = (a, b, c, d, s = 100, x0 = 950, y0 = 370, col = "#7f97b5") => `<clipPath id="k"><rect x="660" y="40" width="580" height="640"/></clipPath><path clip-path="url(#k)" d="${Array.from({ length: 25 }, (_, i) => i - 12).map((k) => [[k, -12, k, 12], [-12, k, 12, k]].map(([p, q, r, t]) => `M${x0 + s * (a * p + b * q)} ${y0 - s * (c * p + d * q)}L${x0 + s * (a * r + b * t)} ${y0 - s * (c * r + d * t)}`).join("")).join("")}" stroke="${col}" stroke-width="5" fill="none"/>`;
const mat = (rows, x, y, w, h, size, cols) => { const W = rows[0].length * w, H = rows.length * h; return `<path d="M${x + 26} ${y}H${x}V${y + H}H${x + 26}M${x + W - 26} ${y}H${x + W}V${y + H}H${x + W - 26}" fill="none" stroke="${INK}" stroke-width="14"/>` + rows.map((r, i) => r.map((v, j) => text(x + w * (j + 0.5), y + h * (i + 0.5) + size * 0.32, v, cols[j % cols.length], size)).join("")).join(""); };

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
  "3.1-a-matrix-moves-space": ["A matrix<br>moves<br>space", moved(2, -1, 1, 1, 105, 900, 430) + arrow(900, 430, 1110, 325, RED) + arrow(900, 430, 795, 325, BLUE)],
  "3.2-matrix-multiplication": ["Two<br>moves<br>in one", mat([[1, 2], [3, 1]], 665, 220, 125, 140, 120, [RED]) + mat([[2, 0], [1, 3]], 970, 220, 125, 140, 120, [BLUE])],
  "3.3-special-matrices": ["6 kinds<br>worth<br>knowing", [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map((r, i) => r.map((v, j) => `<rect x="${700 + j * 175}" y="${105 + i * 175}" width="160" height="160" rx="14" fill="${v ? RED : "#e3dac6"}"/>`).join("")).join("")],
  "3.4-transpose-and-trace": ["Flip the<br>table", mat([[5, 1], [4, 2], [1, 5]], 660, 170, 95, 125, 100, [RED, BLUE]) + arrow(870, 360, 945, 360, GOLD, 20) + `<path d="M985 235H965V485H985M1225 235H1245V485H1225" fill="none" stroke="${INK}" stroke-width="14"/>` + [[5, 4, 1], [1, 2, 5]].map((r, i) => r.map((v, j) => text(1010 + j * 95, 330 + i * 125, v, i ? BLUE : RED, 100)).join("")).join("")],
  "3.5-solving-linear-systems": ["Where do<br>they<br>cross?", grid + `<path d="M680 120L1220 600" stroke="${RED}" stroke-width="24" stroke-linecap="round"/><path d="M1130 80L800 650" stroke="${BLUE}" stroke-width="24" stroke-linecap="round"/><circle cx="978" cy="385" r="0"/>` + (() => { const x = (120 - 80 - (680 * 480) / 540 - (1130 * 570) / 330) / (-(570 / 330) - 480 / 540), y = 120 + ((x - 680) * 480) / 540; return `<circle cx="${x}" cy="${y}" r="38" fill="${GOLD}"/>`; })()],
  "3.6-determinant": ["It’s just<br>area", grid + `<path d="M720 600L1140 460L1240 180L820 320Z" fill="${GOLD}" fill-opacity="0.75"/>` + arrow(720, 600, 1140, 460, RED) + arrow(720, 600, 820, 320, BLUE) + text(980, 430, "5", INK, 150)],
  "3.7-inverse": ["Can you<br>undo it?", text(930, 480, "A", RED, 380, 'font-style="italic"') + text(1130, 280, "−1", BLUE, 170)],
  "3.8-rank-and-four-subspaces": ["What gets<br>lost?", grid + `<path d="M680 90L1220 630" stroke="${BLUE}" stroke-width="24" stroke-linecap="round"/><path d="M680 630L1220 90" stroke="${RED}" stroke-width="24" stroke-linecap="round"/><circle cx="950" cy="360" r="34" fill="${INK}"/>`],
  "3.9-change-of-basis": ["New grid,<br>new<br>numbers", moved(2, -1, 1, 1, 95, 850, 560) + arrow(850, 560, 1040, 465, RED) + arrow(850, 560, 755, 465, BLUE) + `<circle cx="1135" cy="275" r="38" fill="${GOLD}"/>`],
  "3.10-orthogonality-and-gram-schmidt": ["Subtract<br>the<br>shadow", `<path d="M760 610L1001 429" stroke="${GOLD}" stroke-width="44" stroke-linecap="round"/><path d="M760 108L1001 429" stroke="${GOLD}" stroke-width="12" stroke-dasharray="4 22" stroke-linecap="round"/>` + arrow(760, 610, 1160, 310, RED) + arrow(760, 610, 760, 108, BLUE)],
  "3.11-least-squares": ["When no<br>line fits", grid + `<rect x="730" y="515" width="55" height="55" fill="${GOLD}" fill-opacity="0.6"/><rect x="950" y="350" width="170" height="170" fill="${GOLD}" fill-opacity="0.6"/><rect x="1115" y="130" width="55" height="55" fill="${GOLD}" fill-opacity="0.6"/><path d="M680 608L1235 146" stroke="${RED}" stroke-width="22" stroke-linecap="round"/>` + [[730, 510], [950, 525], [1170, 125]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="30" fill="${INK}"/>`).join("")],
  "3.12-tensors-broadcasting-einsum": ["Just stack<br>the tables", [3, 2, 1, 0].map((k) => [0, 1].map((i) => [0, 1, 2].map((j) => `<rect x="${690 + k * 48 + j * 128}" y="${350 - k * 78 + i * 128}" width="120" height="120" rx="12" fill="${[RED, BLUE, GOLD, INK][k]}" stroke="#f4efe4" stroke-width="8"/>`).join("")).join("")).join("")],
  "9.1-surprise-and-entropy": ["How<br>surprised<br>are you?", [[0, 1], [1, 2], [2, 3]].map(([i, n]) => `<rect x="${700 + i * 180}" y="${630 - n * 170}" width="165" height="${n * 170}" fill="${i === 2 ? RED : "#eab4a6"}"/>` + text(782 + i * 180, 600, n, i === 2 ? "#f4efe4" : INK, 120)).join("")],
  "9.2-coding-and-compression": ["As small<br>as it<br>gets", [["0"], ["1", "0"], ["1", "1", "0"], ["1", "1", "1"]].map((c, i) => c.map((v, j) => `<rect x="${690 + j * 180}" y="${70 + i * 150}" width="165" height="135" rx="16" fill="${[GOLD, INK, BLUE, RED][i]}"/>` + text(772 + j * 180, 172 + i * 150, v, i ? "#f4efe4" : INK, 110)).join("")).join("")],
  "9.3-cross-entropy": ["Sure,<br>and<br>wrong", `<path d="M720 90V620H1240" fill="none" stroke="${INK}" stroke-width="16"/>` + curve((x) => -Math.log(x), 0.012, 1, (x) => 735 + 490 * x, (y) => 610 - 115 * y, RED, 30) + `<circle cx="748" cy="180" r="36" fill="${INK}"/>`],
  "9.4-kl-divergence": ["One hill,<br>or both?", curve((x) => 1.05 * Math.exp(-((x + 2) ** 2)) + 0.7 * Math.exp(-((x - 2) ** 2)), -4.5, 4.5, (x) => 950 + 64 * x, (y) => 600 - 330 * y, BLUE, 26) + curve((x) => 0.5 * Math.exp(-((x + 0.25) ** 2) / 8), -4.5, 4.5, (x) => 950 + 64 * x, (y) => 600 - 330 * y, RED, 26)],
  "9.5-mutual-information": ["What do<br>they<br>share?", `<circle cx="850" cy="360" r="190" fill="${RED}"/><circle cx="1050" cy="360" r="190" fill="${BLUE}"/><path d="M950 ${360 - Math.sqrt(190 ** 2 - 100 ** 2)}A190 190 0 0 1 950 ${360 + Math.sqrt(190 ** 2 - 100 ** 2)}A190 190 0 0 1 950 ${360 - Math.sqrt(190 ** 2 - 100 ** 2)}Z" fill="${GOLD}"/>`],
  "9.6-differential-entropy": ["Why the<br>bell<br>curve?", `<path d="M660 600H1240" stroke="${INK}" stroke-width="14"/>` + curve((x) => Math.exp(-x * x / 2), -3, 3, (x) => 950 + 95 * x, (y) => 590 - 430 * y, RED, 34)],
  "9.7-f-divergences": ["How<br>different<br>are they?", `<path d="M680 600C790 600 800 180 860 180S930 600 1040 600Z" fill="${RED}" fill-opacity="0.75"/><path d="M860 600C970 600 980 180 1040 180S1110 600 1220 600Z" fill="${BLUE}" fill-opacity="0.75"/>`],
  "9.8-rate-distortion": ["What can<br>we drop?", curve((x) => Math.sin(x), 0, 6.3, (x) => 670 + 90 * x, (y) => 360 - 220 * y, "#adc3dd", 26) + `<path d="${Array.from({ length: 14 }, (_, i) => { const v = Math.sin((i + 0.5) * 0.45), y = 360 - 220 * (Math.round(v * 1.5 + 0.5) - 0.5) / 1.5; return `${i ? "L" : "M"}${670 + i * 40.5} ${y}H${710.5 + i * 40.5}`; }).join("")}" fill="none" stroke="${RED}" stroke-width="24" stroke-linejoin="round"/>`],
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
