// Thumbnails of module O. Picture area: x 640 to 1240, y 40 to 680.
import { bot, tile } from "./kit.mjs";
export default ({ RED, BLUE, GOLD, INK, arrow, text, cat, man }) => {
  const rnd = (s) => () => { s = (s * 16807) % 2147483647; return s / 2147483647; }, r = rnd(7);
  const noise = Array.from({ length: 256 }, (_, i) => `<rect x="${650 + (i % 16) * 17}" y="${220 + Math.floor(i / 16) * 17}" width="18" height="18" fill="rgb(${[0, 0, 0].map(() => Math.floor(r() * 255))})"/>`).join("");
  const grid = Array.from({ length: 8 }, (_, i) => `<path d="M${690 + i * 72} 90V640M680 ${105 + i * 72}H1230" stroke="#f4efe4" stroke-width="9"/>`).join("");
  return {
    "O1-how-a-model-sees": ["How AI<br>sees", `<rect x="680" y="90" width="550" height="550" fill="#cfe0ea"/>` + cat(955, 380, 2.2, "#d9822b") + grid],
    "O2-how-a-model-hears-and-speaks": ["This voice<br>is AI", bot(950, 260, 1.4) + Array.from({ length: 17 }, (_, i) => { const h = 30 + 170 * Math.abs(Math.sin(i * 1.1) * Math.cos(i * 0.4)); return `<rect x="${680 + i * 33}" y="${560 - h / 2}" width="20" height="${h}" rx="10" fill="${i % 2 ? RED : BLUE}"/>`; }).join("")],
    "O3-how-ai-makes-pictures": ["Noise to<br>a cat", noise + `<path d="M935 356H985" stroke="${RED}" stroke-width="16"/><path d="M980 330L1015 356L980 382Z" fill="${RED}"/>` + cat(1125, 370, 0.95, "#d9822b")],
    "O4-one-model-for-everything": ["One AI<br>for all?", tile(680, 60, 250, 120, "text", INK) + tile(960, 60, 250, 120, "photos", RED) + tile(680, 200, 250, 120, "sound", BLUE) + tile(960, 200, 250, 120, "robots", "#3f7d4e") + bot(945, 530, 1.25)],
  };
};
