// Thumbnails of module Q. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text }) => {
  const sheet = (x, y, w, h, c = INK) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#fffdf7" stroke="${c}" stroke-width="9"/>`;
  const line = (x, y, w, c = "#7d8a99", k = 13) => `<path d="M${x} ${y}h${w}" stroke="${c}" stroke-width="${k}" stroke-linecap="round"/>`;
  return {
    "Q1-learn-anything": ["AI tutor<br>or cheat?", `<path d="M660 560H1220" stroke="${INK}" stroke-width="9"/><rect x="700" y="170" width="200" height="390" fill="#7d8a99"/><rect x="980" y="240" width="200" height="320" fill="${RED}"/>` + text(1080, 430, "−17%", "#f4efe4", 74) + text(800, 640, "no chatbot", INK, 48) + text(1080, 640, "chatbot", INK, 48) + text(930, 100, "exam score", INK, 54)],
    "Q2-write-with-it": ["Keep it<br>yours", sheet(680, 70, 520, 540) + [150, 210, 270, 450, 510].map((y, i) => line(730, y, [420, 380, 300, 400, 220][i])).join("") + text(940, 372, "every Tuesday", RED, 68)],
    "Q3-research-with-sources": ["Is that<br>link true?", sheet(680, 80, 540, 180) + line(720, 140, 330) + line(720, 200, 240) + text(1140, 190, "[1]", BLUE, 74) + arrow(950, 280, 950, 395, GOLD, 26) + tile(740, 410, 420, 200, "?", RED, "#f4efe4", 150)],
    "Q4-numbers-and-spreadsheets": ["176<br>or 240?", sheet(660, 60, 300, 560) + ["42", "38", "51", "45", "64"].map((s, i) => text(810, 146 + i * 108, s, INK, 72)).join("") + `<rect x="684" y="76" width="252" height="418" rx="18" fill="none" stroke="${RED}" stroke-width="12"/>` + text(1100, 330, "176", RED, 120) + text(1100, 420, "=SUM(B2:B5)", INK, 38)],
    "Q5-coding-without-being-a-coder": ["Build it,<br>no code", sheet(690, 70, 500, 540) + `<rect x="690" y="70" width="500" height="80" rx="14" fill="${INK}"/>` + text(860, 250, "bill", INK, 60) + text(1080, 250, "60", INK, 72) + text(860, 360, "people", INK, 60) + text(1080, 360, "0", RED, 72) + tile(730, 430, 420, 140, "∞", RED, "#f4efe4", 130)],
    "Q6-for-a-small-business": ["4 jobs<br>for AI", tile(700, 70, 500, 130, "replies", RED, "#f4efe4", 76) + tile(700, 220, 500, 130, "posts", BLUE, "#f4efe4", 76) + tile(700, 370, 500, 130, "contracts", "#805600", "#f4efe4", 76) + tile(700, 520, 500, 130, "lists", INK, "#f4efe4", 76)],
  };
};
