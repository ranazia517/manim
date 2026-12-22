// Thumbnails of module V. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
const grid = (x, y, n, m, s, c) => Array.from({ length: n * m }, (_, i) => `<rect x="${x + (i % m) * s}" y="${y + Math.floor(i / m) * s}" width="${s - 6}" height="${s - 6}" rx="5" fill="${c}" opacity="${(0.4 + 0.6 * (((i * 37) % 17) / 17)).toFixed(2)}"/>`).join("");
export default ({ RED, BLUE, GOLD, INK, text }) => ({
  "V1-prompt-search-or-fine-tune": ["Should you<br>train it?", [["1. prompt", BLUE], ["2. search", "#3f7d4e"], ["3. train", RED]].map(([s, c], i) => tile(740 + i * 40, 90 + i * 190, 400, 150, s, c, "#fffdf7", 84)).join("")],
  "V2-lora": ["Train 1<br>in 500", grid(680, 120, 9, 7, 54, BLUE) + text(1105, 390, "+", INK, 120) + grid(1160, 120, 9, 1, 54, RED)],
});
