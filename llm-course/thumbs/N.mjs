// Thumbnails of module N. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
import { book, page, paper, say, tick, cross, smallBot } from "./kit2.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text, man, curve, cat }) => ({
  "N1-mixture-of-experts": ["8 experts,<br>2 at work", Array.from({ length: 8 }, (_, i) => man(730 + (i % 4) * 150, 220 + Math.floor(i / 4) * 280, 1.35, i === 1 || i === 6 ? RED : "#b9b3a4")).join("")],
  "N2-quantisation": ["Shrink it<br>to fit", bot(790, 340, 1.35) + arrow(960, 360, 1050, 360, GOLD, 30) + bot(1150, 380, 0.6) + text(790, 610, "140 GB", INK, 84) + text(1130, 610, "35 GB", RED, 84)],
  "N3-distillation": ["Big helps<br>small", bot(800, 400, 1.35) + smallBot(1120, 500, 0.8, RED) + `<path d="M790 40L900 90L790 140L680 90Z" fill="none"/>` + text(800, 640, "teacher", INK, 72) + text(1120, 640, "student", RED, 72)],
  "N4-faster-attention": ["Too many<br>handshakes", (() => { const P = Array.from({ length: 12 }, (_, i) => [990 + 215 * Math.sin((i * Math.PI) / 6), 360 - 215 * Math.cos((i * Math.PI) / 6)]); return P.map((a, i) => P.slice(0, i).map((b) => `<path d="M${a.map((v) => v.toFixed(1)).join(" ")}L${b.map((v) => v.toFixed(1)).join(" ")}" stroke="${GOLD}" stroke-width="5"/>`).join("")).join("") + P.map(([x, y]) => `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="32" fill="${BLUE}"/>`).join(""); })()],
  "N5-guess-ahead-then-check": ["Guess first,<br>check later", smallBot(760, 520, 0.75, RED) + bot(1080, 490, 1.2) + [["on", 1], ["the", 1], ["sun", 0]].map(([s, ok], i) => tile(690 + i * 185, 120, 170, 110, s, ok ? BLUE : INK, "#f4efe4", 70) + (ok ? tick(775 + i * 185, 290, 0.8) : cross(775 + i * 185, 290, 0.8))).join("")],
  "N6-other-designs": ["Another<br>way?", smallBot(760, 520, 0.8, INK) + smallBot(955, 520, 0.8, BLUE) + smallBot(1150, 520, 0.8, RED) + Array.from({ length: 48 }, (_, i) => `<rect x="${710 + (i % 12) * 42}" y="${230 + Math.floor(i / 12) * 42}" width="34" height="34" rx="5" fill="${(i * 7) % 5 < 2 ? RED : "#b9b3a4"}"/>`).join("")],
});
