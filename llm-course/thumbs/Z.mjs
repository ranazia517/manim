// Thumbnails of module Z. Picture area: x 690 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
const card = (x, y, w, h, s, c, text, size = 60, ink = "#fffdf7") => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="20" fill="${c}"/>` + text(x + w / 2, y + h / 2 + size * 0.32, s, ink, size);
const G = "#3f7d4e", BR = "#805600";
export default ({ RED, BLUE, GOLD, INK, arrow, text, cat, man }) => ({
  "Z1-what-is-changing-fastest": ["1 hour to<br>27 hours", `<rect x="730" y="610" width="180" height="24" rx="8" fill="${BLUE}"/>` + text(820, 585, "2025", BLUE, 70) + `<rect x="970" y="130" width="220" height="504" rx="14" fill="${RED}"/>` + text(1080, 100, "2026", RED, 70)],
  "Z2-what-experts-disagree-about": ["When will<br>AGI come?", card(720, 60, 480, 190, "2 years", BLUE, text, 90) + card(720, 270, 480, 190, "2050", BR, text, 90) + card(720, 480, 480, 190, "never", RED, text, 90)],
  "Z3-what-it-means-for-jobs": ["Will AI take<br>my job?", bot(1080, 210, 1.3) + `<svg x="700" y="250" width="420" height="430" overflow="visible">${man(210, 250, 1.7, BLUE)}</svg>`],
  "Z4-skills-that-matter": ["4 skills<br>to learn", [["know", BLUE], ["ask", G], ["check", RED], ["people", BR]].map(([s, c], i) => card(710 + (i % 2) * 270, 80 + Math.floor(i / 2) * 290, 255, 275, s, c, text, 70)).join("")],
  "Z5-for-children-and-students": ["Worse<br>at math?", `<path d="M700 380H1230" stroke="${INK}" stroke-width="8"/><rect x="740" y="150" width="200" height="230" rx="10" fill="${BLUE}"/>` + text(840, 125, "+48%", BLUE, 80) + text(840, 450, "practice", INK, 56) + `<rect x="990" y="380" width="200" height="82" rx="10" fill="${RED}"/>` + text(1090, 550, "−17%", RED, 80) + text(1090, 350, "exam", INK, 56)],
  "Z6-for-workers-and-business": ["Start<br>small", card(720, 90, 480, 230, "Big AI plan", INK, text, 78) + `<path d="M745 262L1175 150" stroke="${RED}" stroke-width="20" stroke-linecap="round"/>` + card(780, 430, 360, 150, "one task", G, text, 76)],
  "Z7-your-30-day-plan": ["AI in<br>30 days", Array.from({ length: 30 }, (_, i) => { const w = Math.floor(i / 6), x = 700 + (i % 6) * 90, y = 80 + w * 112; return `<rect x="${x}" y="${y}" width="80" height="100" rx="12" fill="${[BLUE, BR, G, RED, INK][w]}"/>` + text(x + 40, y + 64, i + 1, "#fffdf7", 40); }).join("")],
});
