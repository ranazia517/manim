// Thumbnails of module V. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
const grid = (x, y, n, m, s, c) => Array.from({ length: n * m }, (_, i) => `<rect x="${x + (i % m) * s}" y="${y + Math.floor(i / m) * s}" width="${s - 6}" height="${s - 6}" rx="5" fill="${c}" opacity="${(0.4 + 0.6 * (((i * 37) % 17) / 17)).toFixed(2)}"/>`).join("");
const cards = (x, y, n, c, every, bad) => Array.from({ length: n }, (_, i) => `<rect x="${x + (i % 5) * 48}" y="${y + Math.floor(i / 5) * 66}" width="40" height="54" rx="7" fill="${every && i % every === 1 ? bad : c}"/>`).join("");
export default ({ RED, BLUE, GOLD, INK, text }) => ({
  "V1-prompt-search-or-fine-tune": ["Should you<br>train it?", [["1. prompt", BLUE], ["2. search", "#3f7d4e"], ["3. train", RED]].map(([s, c], i) => tile(740 + i * 40, 90 + i * 190, 400, 150, s, c, "#fffdf7", 84)).join("")],
  "V2-lora": ["Train 1<br>in 500", grid(680, 120, 9, 7, 54, BLUE) + text(1105, 390, "+", INK, 120) + grid(1160, 120, 9, 1, 54, RED)],
  "V3-good-examples": ["100 beat<br>400", cards(690, 150, 25, BLUE, 0) + cards(970, 150, 25, "#8b8577", 3, RED) + text(800, 560, "clean", BLUE, 64) + text(1085, 560, "messy", RED, 64)],
  "V4-run-a-fine-tune": ["Stop here!", `<path d="M680 120V600H1230" fill="none" stroke="${INK}" stroke-width="10"/><path d="M700 160C760 420 860 540 1220 580" fill="none" stroke="${BLUE}" stroke-width="16"/><path d="M700 170C780 440 860 470 930 440S1120 330 1220 220" fill="none" stroke="${RED}" stroke-width="16"/><circle cx="872" cy="452" r="38" fill="none" stroke="${GOLD}" stroke-width="16"/>`],
  "V5-did-it-help": ["Did it<br>help?", [[700, 76, BLUE], [880, 152, GOLD], [1060, 172, RED]].map(([x, v, c]) => `<rect x="${x}" y="${620 - v * 2.8}" width="150" height="${v * 2.8}" rx="10" fill="${c}"/>` + text(x + 75, 600 - v * 2.8, v, INK, 76)).join("")],
});
