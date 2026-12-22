// Thumbnails of module J. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
import { book, page } from "./kit2.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text, curve }) => ({
  "J1-where-the-text-comes-from": ["Where does<br>it read?", `<g fill="#cfe0ea" stroke="${BLUE}" stroke-width="13"><circle cx="950" cy="270" r="205"/><ellipse cx="950" cy="270" rx="95" ry="205"/><path d="M745 270H1155M775 165H1125M775 375H1125" fill="none"/></g>` + `<path d="M915 490H985V525H1020L950 582L880 525H915Z" fill="${GOLD}"/>` + [RED, BLUE, "#3b7a4b", INK, GOLD].map((c, i) => book(690 + i * 105, 590, 95, 80, c)).join("")],
  "J2-cleaning-the-library": ["Cleaning<br>the web", page(690, 90, 190, 240, -9) + page(1010, 70, 190, 240, 8) + page(850, 150, 200, 250, 2, "#f4e3b8") + `<path d="M720 430H1180L1010 590H890Z" fill="${GOLD}" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/>` + tile(870, 610, 160, 66, "clean", BLUE, "#f4efe4", 52)],
  "J3-the-training-run": ["Guessing<br>for months", `<g fill="${INK}">` + Array.from({ length: 30 }, (_, i) => `<rect x="${700 + (i % 6) * 92}" y="${70 + Math.floor(i / 6) * 92}" width="78" height="78" rx="12" fill="${i === 15 ? RED : INK}"/><rect x="${723 + (i % 6) * 92}" y="${93 + Math.floor(i / 6) * 92}" width="32" height="32" rx="5" fill="${GOLD}"/>`).join("") + "</g>" + text(950, 640, "16,000 chips", RED, 96)],
  "J4-scaling-laws": ["Is bigger<br>better?", bot(720, 560, 0.45) + bot(842, 510, 0.75) + bot(1090, 420, 1.45)],
  "J5-the-bill": ["What does<br>it cost?", `<path d="M740 50H1160V640L1125 610L1090 640L1055 610L1020 640L985 610L950 640L915 610L880 640L845 610L810 640L775 610L740 640Z" fill="#fffdf7" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/>` + text(950, 160, "THE BILL", INK, 78) + [["chips", 270], ["power", 380], ["water", 490]].map(([s, y]) => text(780, y, s, INK, 66, 'text-anchor="start"') + text(1120, y, "$$$", RED, 66, 'text-anchor="end"')).join("")],
});
