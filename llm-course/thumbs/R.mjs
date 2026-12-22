// Thumbnails of module R. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text }) => {
  const sheet = (x, y, w, h, c = INK) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#fffdf7" stroke="${c}" stroke-width="9"/>`;
  const line = (x, y, w, c = "#7d8a99", k = 13) => `<path d="M${x} ${y}h${w}" stroke="${c}" stroke-width="${k}" stroke-linecap="round"/>`;
  const dot = (x, y, c, s) => `<circle cx="${x}" cy="${y}" r="20" fill="${c}"/>` + text(x + 34 + s.length * 14, y + 18, s, INK, 58);
  return {
    "R1-open-book-answers": ["Open the<br>book", `<path d="M950 130Q800 60 660 120V480Q800 420 950 490Q1100 420 1240 480V120Q1100 60 950 130Z" fill="#fffdf7" stroke="${INK}" stroke-width="10"/><path d="M950 130V490" stroke="${INK}" stroke-width="8"/>` + [190, 250, 310, 370].map((y, i) => line(710, y, 180, i === 2 ? GOLD : "#7d8a99", i === 2 ? 28 : 13) + line(1010, y, 180)).join("") + tile(800, 530, 300, 120, "RAG", RED, "#f4efe4", 90)],
    "R2-search-by-meaning": ["Words on<br>a map", `<rect x="700" y="70" width="520" height="560" rx="18" fill="#e6ddca"/><circle cx="915" cy="215" r="150" fill="none" stroke="${RED}" stroke-width="8" stroke-dasharray="18 14"/>` + dot(820, 180, RED, "dog") + dot(850, 270, RED, "puppy") + dot(1010, 460, BLUE, "car") + dot(970, 560, BLUE, "truck")],
    "R3-cutting-documents-well": ["Where to<br>cut?", sheet(700, 60, 460, 580) + [120, 170, 220, 330, 380, 430, 540, 590].map((y, i) => line(750, y, [350, 340, 230, 350, 320, 250, 340, 200][i])).join("") + `<path d="M640 275H1230M640 485H1230" stroke="${RED}" stroke-width="11" stroke-dasharray="26 18"/>`],
    "R4-chat-with-my-documents": ["Ask your<br>own files", [["rules", -8, 720], ["prices", 3, 890], ["times", 9, 1060]].map(([s, a, x]) => `<g transform="rotate(${a} ${x + 75} 250)">` + sheet(x - 20, 80, 190, 300) + text(x + 75, 160, s, INK, 54) + "</g>").join("") + `<rect x="670" y="360" width="550" height="250" rx="14" fill="#8a5a34" stroke="${INK}" stroke-width="10"/><circle cx="945" cy="485" r="26" fill="${GOLD}"/>`],
    "R5-when-it-fails": ["Why was<br>it wrong?", bot(940, 200, 1.1) + sheet(760, 350, 360, 150, RED) + text(940, 445, "last year", RED, 70) + `<path d="M670 520H1210" stroke="${INK}" stroke-width="22"/><path d="M730 520V660M1150 520V660" stroke="${INK}" stroke-width="22"/>`],
  };
};
