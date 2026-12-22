// Thumbnails of module W. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
const paper = (x, y, w, h, INK) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#fffdf7" stroke="${INK}" stroke-width="9"/>`;
const tick = (x, y, s, c) => `<path d="M${x - 22 * s} ${y}L${x - 5 * s} ${y + 18 * s}L${x + 26 * s} ${y - 22 * s}" fill="none" stroke="${c}" stroke-width="${12 * s}" stroke-linecap="round"/>`;
export default ({ RED, BLUE, GOLD, INK, text }) => ({
  "W1-benchmarks": ["90%<br>of what?", paper(700, 70, 330, 460, INK) + text(865, 150, "exam", INK, 74) + [0, 1, 2, 3].map((i) => tick(755, 225 + i * 80, 1, "#3f7d4e") + `<path d="M810 ${225 + i * 80}H980" stroke="#7d8a99" stroke-width="14"/>`).join("") + bot(1100, 520, 0.9)],
  "W2-arenas-and-leaderboards": ["Which AI<br>is best?", bot(790, 280, 0.95) + bot(1110, 280, 0.95) + text(950, 290, "or", INK, 80) + text(790, 500, "1305", BLUE, 110) + text(1110, 500, "1300", RED, 110) + text(950, 630, "almost a tie", INK, 72)],
  "W3-your-own-test": ["Make your<br>own test", [["20", 20, "#3f7d4e"], ["17", 17, BLUE], ["15", 15, BLUE], ["11", 11, RED]].map(([s, n, c], i) => `<rect x="680" y="${90 + i * 150}" width="${n * 21}" height="105" rx="10" fill="${c}"/>` + text(680 + n * 21 + 70, 172 + i * 150, s, INK, 92)).join("")],
  "W4-a-model-as-the-judge": ["Is the<br>judge fair?", bot(950, 250, 1.1) + paper(680, 440, 210, 220, INK) + text(785, 585, "A", BLUE, 130) + paper(1010, 440, 210, 220, INK) + text(1115, 585, "B", RED, 130)],
  "W5-after-launch": ["After the<br>launch", `<g transform="translate(950 330) scale(1.5)"><path d="M0 -170Q75 -80 60 70H-60Q-75 -80 0 -170Z" fill="${RED}"/><circle cy="-50" r="30" fill="#fffdf7" stroke="${INK}" stroke-width="7"/><path d="M-60 10L-105 90L-55 70ZM60 10L105 90L55 70Z" fill="${INK}"/><path d="M-36 74H36L0 180Z" fill="${GOLD}"/></g>`],
});
