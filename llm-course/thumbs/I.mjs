// Thumbnails of module I. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
const C = "#f4efe4", CREAM = "#fffdf7";
const start = 'style="text-anchor:start"', end = 'style="text-anchor:end"';
const bar = (y, h, word, v, px, col, INK) => text2(920, y + h * 0.68, word, INK, 68, end) + `<rect x="945" y="${y}" width="${px}" height="${h}" rx="10" fill="${col}"/>`;
const text2 = (x, y, s, col, size, extra = "") => `<text x="${x}" y="${y}" fill="${col}" font-size="${size}" ${extra}>${s}</text>`;
const die = (x, y, s, eyes, INK) => `<g transform="translate(${x} ${y}) rotate(-10) scale(${s})"><rect x="-55" y="-55" width="110" height="110" rx="22" fill="${CREAM}" stroke="${INK}" stroke-width="7"/>${eyes.map(([a, b]) => `<circle cx="${a * 28}" cy="${b * 28}" r="11" fill="${INK}"/>`).join("")}</g>`;
export default ({ RED, BLUE, GOLD, INK, arrow, text }) => ({
  "I1-a-list-of-chances": ["Coffee<br>or tea?", text(960, 120, "a cup of …", INK, 76) + [["coffee", 290, RED], ["tea", 165, BLUE], ["your", 14, BLUE], ["hot", 11, BLUE]].map(([w, v, c], i) => bar(180 + i * 122, 92, w, v, v, c, INK)).join("")],
  "I2-temperature": ["Careful<br>or wild?", `<rect x="800" y="60" width="96" height="500" rx="48" fill="${CREAM}" stroke="${INK}" stroke-width="12"/><circle cx="848" cy="580" r="88" fill="${RED}" stroke="${INK}" stroke-width="12"/><rect x="826" y="130" width="44" height="440" rx="20" fill="${RED}"/>` + text(1070, 160, "wild", RED, 100) + text(1070, 520, "careful", BLUE, 84)],
  "I3-top-k-and-top-p": ["Cut off<br>the tail", [330, 270, 205, 170, 135, 105, 82, 64].map((h, i) => `<rect x="${690 + i * 44}" y="${540 - h}" width="36" height="${h}" rx="6" fill="${RED}"/>`).join("") + [46, 34, 25, 18].map((h, i) => `<rect x="${1064 + i * 44}" y="${540 - h}" width="36" height="${h}" rx="6" fill="#b9bfc6"/>`).join("") + `<path d="M670 546H1240" stroke="${INK}" stroke-width="9"/><path d="M1051 130V620" stroke="${INK}" stroke-width="12" stroke-dasharray="30 20"/>`],
  "I4-same-question-different-answer": ["New<br>answer<br>each time", die(945, 185, 2.3, [[-1, -1], [1, 1], [1, -1], [-1, 1], [0, 0]], INK) + tile(690, 400, 250, 120, "a cat", RED, C, 76) + tile(960, 400, 270, 120, "a parrot", BLUE, C, 70) + tile(825, 540, 270, 120, "a rabbit", GOLD, INK, 70)],
  "I5-why-answers-appear-bit-by-bit": ["Why does<br>it type?", tile(700, 60, 160, 110, "The", INK, C, 72) + tile(880, 60, 160, 110, "sea", INK, C, 72) + tile(700, 190, 210, 110, "looks", INK, C, 72) + `<rect x="930" y="194" width="210" height="102" rx="18" fill="none" stroke="${RED}" stroke-width="10" stroke-dasharray="26 18"/>` + bot(950, 520, 1.35)],
});
