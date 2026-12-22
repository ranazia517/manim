// Thumbnails of module P. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text }) => ({
  "P1-parts-of-a-good-prompt": ["4 parts of<br>a prompt", tile(700, 70, 500, 130, "task", RED, "#f4efe4", 76) + tile(700, 220, 500, 130, "context", BLUE, "#f4efe4", 76) + tile(700, 370, 500, 130, "example", "#805600", "#f4efe4", 76) + tile(700, 520, 500, 130, "format", INK, "#f4efe4", 76)],
  "P2-show-dont-tell": ["Show,<br>don’t tell", tile(660, 110, 330, 120, "Too small", "#fffdf7", INK) + tile(1040, 110, 180, 120, "size", BLUE) + tile(660, 270, 330, 120, "Not here", "#fffdf7", INK) + tile(1040, 270, 180, 120, "late", RED) + tile(660, 480, 330, 120, "2 weeks!", "#fffdf7", INK) + tile(1040, 480, 180, 120, "?", GOLD, INK, 90)],
  "P3-break-a-big-job-into-steps": ["Big job?<br>3 steps", tile(700, 480, 500, 150, "1  plan", RED, "#f4efe4", 80) + tile(760, 300, 440, 150, "2  pieces", BLUE, "#f4efe4", 80) + tile(820, 120, 380, 150, "3  check", INK, "#f4efe4", 80)],
  "P4-get-the-shape-you-want": ["Ask for<br>a table", `<rect x="680" y="110" width="540" height="480" rx="16" fill="#fffdf7" stroke="${INK}" stroke-width="10"/><rect x="680" y="110" width="540" height="120" rx="16" fill="${INK}"/><path d="M680 350H1220M680 470H1220M960 230V590" stroke="#d9d1c0" stroke-width="7"/>` + text(820, 190, "planet", "#f4efe4", 60) + text(1090, 190, "moons", "#f4efe4", 60) + ["Mercury", "Venus", "Mars"].map((s, i) => text(820, 312 + i * 120, s, INK, 60) + text(1090, 312 + i * 120, "002"[i], RED, 70)).join("")],
  "P5-prompt-myths": ["Threaten<br>your AI?", tile(690, 60, 510, 120, "I’ll pay you $200", "#3f7d4e") + tile(690, 200, 510, 120, "I’ll switch you off!", RED) + bot(945, 530, 1.25)],
});
