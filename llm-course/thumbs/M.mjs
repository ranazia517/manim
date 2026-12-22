// Thumbnails of module M. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
import { book, page, paper, say, tick, cross, smallBot } from "./kit2.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text, man, curve, cat }) => ({
  "M1-the-context-window": ["What can<br>it see?", bot(960, 400, 1.25) + `<rect x="670" y="560" width="570" height="34" rx="8" fill="#805600"/><rect x="700" y="594" width="28" height="90" fill="#805600"/><rect x="1180" y="594" width="28" height="90" fill="#805600"/>` + page(680, 440, 110, 140, -6, "#f4e3b8") + page(1120, 440, 110, 140, 7)],
  "M2-lost-in-the-middle": ["Lost in the<br>middle", `<path d="M680 200Q940 760 1200 330" fill="none" stroke="${RED}" stroke-width="22" stroke-linecap="round"/>` + text(720, 150, "76%", INK, 84) + text(950, 620, "54%", RED, 110) + text(1180, 280, "63%", INK, 84)],
  "M3-why-it-forgets": ["It forgot<br>me!", say(700, 190, 520, 130, BLUE, 1).replace("190", "250") + text(950, 338, "It’s me again!", "#f4efe4", 66) + bot(880, 550, 1) + text(1120, 600, "who?", RED, 100)],
  "M4-the-cache": ["Read it all<br>again?", page(760, 300, 170, 220, -6) + page(900, 280, 170, 220, 4) + page(1040, 300, 170, 220, 8, "#f4e3b8") + text(970, 620, "keep the work", RED, 84)],
});
