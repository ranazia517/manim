// Thumbnails of module K. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
import { paper, say, tick, cross } from "./kit2.mjs";
export default ({ RED, BLUE, GOLD, INK, text, man }) => ({
  "K1-learning-to-follow-instructions": ["It did not<br>answer me", say(690, 60, 540, 120, BLUE, 1) + text(960, 138, "Write a poem.", "#f4efe4", 62) + bot(790, 540, 1.1) + paper(700, 250, 530, 130) + text(965, 332, "Write a poem. Write a", INK, 54) + text(1060, 560, "???", RED, 150)],
  "K2-learning-from-preferences": ["Which one<br>is better?", paper(690, 90, 240, 330) + paper(970, 90, 240, 330) + text(810, 290, "A", BLUE, 170) + text(1090, 290, "B", RED, 170) + tick(810, 500, 1.7) + man(1090, 580, 1.5, BLUE)],
  "K3-simpler-and-rule-based-ways": ["Who writes<br>the rules?", paper(720, 60, 460, 580) + text(950, 160, "THE RULES", INK, 74) + ["1. Be honest", "2. Be helpful", "3. Do no harm"].map((s, i) => text(765, 290 + i * 115, s, i === 2 ? RED : INK, 62, 'text-anchor="start"')).join("")],
  "K4-learning-from-checkable-answers": ["Try. Check.<br>Try again.", [["64", 0], ["78", 0], ["68", 1]].map(([s, ok], i) => tile(740, 230 + i * 150, 220, 120, s, ok ? BLUE : INK, "#f4efe4", 84) + (ok ? tick(1070, 290 + i * 150, 1.3) : cross(1070, 290 + i * 150, 1.1))).join("") + text(950, 150, "17 × 4 = ?", RED, 110)],
  "K5-manners-limits-system-prompt": ["The hidden<br>note", bot(820, 460, 1.4) + `<g transform="rotate(7 1090 280)">` + paper(960, 90, 270, 330, "#f4e3b8") + ["You are", "a shop", "helper."].map((s, i) => text(1095, 180 + i * 85, s, INK, 62)).join("") + "</g>"],
});
