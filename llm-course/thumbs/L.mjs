// Thumbnails of module L. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
import { book, page, paper, say, tick, cross, smallBot } from "./kit2.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text, man, curve, cat }) => ({
  "L1-step-by-step": ["47 × 28?<br>Quick!", `<path d="M660 640H820V500H960V360H1100V220H1240V680H660Z" fill="#e6ddca" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>` + bot(745, 540, 0.5) + text(890, 470, "940", INK, 62) + text(1030, 330, "+ 376", INK, 58) + text(1150, 180, "1,316", RED, 84)],
  "L2-thinking-tokens": ["What is it<br>thinking?", say(690, 60, 530, 150, "#fffdf7") + text(950, 155, "Thinking …", INK, 84) + bot(950, 470, 1.6)],
  "L3-when-to-use-a-thinking-model": ["Fast or<br>thinking?", smallBot(790, 330, 1.05, BLUE) + smallBot(1100, 330, 1.05, RED) + text(790, 540, "fast", BLUE, 100) + text(1090, 540, "thinking", RED, 84)],
  "L4-can-you-trust-the-shown-thinking": ["Its real<br>thoughts?", paper(770, 240, 330, 400) + [0, 1, 2].map((i) => `<rect x="805" y="${300 + i * 95}" width="170" height="18" rx="9" fill="#7c8797"/>` + tick(1040, 308 + i * 95, 0.7)).join("") + text(1180, 520, "?", RED, 230)],
});
