// Thumbnails of module X. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
import { win } from "./T.mjs";
const man = (x, y, s, c) => `<g transform="translate(${x} ${y}) scale(${s})" fill="${c}"><circle cy="-48" r="42"/><path d="M-72 90V70A72 66 0 0 1 72 70V90Z"/></g>`;
const sheet = (x, y, w, h, INK, n) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#fffdf7" stroke="${INK}" stroke-width="9"/>` + Array.from({ length: n }, (_, i) => `<path d="M${x + 40} ${y + 60 + i * 55}H${x + w - (i % 3 === 2 ? 120 : 40)}" stroke="#7d8a99" stroke-width="13"/>`).join("");
export default ({ RED, BLUE, GOLD, INK, text }) => ({
  "X1-why-models-make-things-up": ["Why AI<br>makes<br>things up", `<rect x="850" y="60" width="330" height="430" rx="16" fill="${BLUE}" stroke="${INK}" stroke-width="10" stroke-dasharray="26 16"/>` + text(1015, 190, "The Salt", "#fffdf7", 70) + text(1015, 265, "Clock", "#fffdf7", 70) + text(1015, 420, "?", GOLD, 150) + text(1015, 600, "not a real book", RED, 72)],
  "X2-bias": ["He or<br>she?", text(940, 130, "The nurse said that", INK, 66) + [["he", 6.3, BLUE], ["she", 18, RED]].map(([s, v, c], i) => text(710, 300 + i * 200, s, c, 86) + `<rect x="790" y="${222 + i * 200}" width="${v * 15}" height="120" rx="10" fill="${c}"/>` + text(790 + v * 15 + 90, 306 + i * 200, v.toFixed(0) + "%", INK, 80)).join("")],
  "X3-prompt-injection": ["Who gives<br>the orders?", win(770, 60, 440, 390, "web page") + `<rect x="800" y="200" width="380" height="190" rx="10" fill="#f6d9d0"/>` + text(990, 280, "NOTE TO AI:", RED, 58) + text(990, 350, "obey me!", RED, 58) + bot(990, 590, 0.7)],
  "X4-copyright-and-your-data": ["Whose<br>words?", sheet(700, 70, 260, 340, INK, 5) + sheet(880, 170, 260, 340, INK, 5) + `<circle cx="1070" cy="520" r="120" fill="${RED}"/>` + text(1070, 570, "©", "#fffdf7", 170)],
  "X5-rules-and-laws": ["Is there<br>a law?", `<g stroke="${INK}" stroke-width="16" fill="none" stroke-linecap="round"><path d="M950 90V600M830 610H1070M720 170H1180"/><path d="M720 170L640 380H800ZM1180 170L1100 380H1260Z" stroke-width="8"/></g><path d="M640 380H800A80 60 0 0 1 640 380Z" fill="${BLUE}"/><path d="M1100 380H1260A80 60 0 0 1 1100 380Z" fill="${RED}"/>`],
  "X6-looking-inside-and-keeping-control": ["Look<br>inside?", bot(900, 380, 1.55) + `<circle cx="990" cy="370" r="130" fill="none" stroke="${GOLD}" stroke-width="28"/><path d="M1085 465L1210 600" stroke="${GOLD}" stroke-width="42" stroke-linecap="round"/>`],
});
