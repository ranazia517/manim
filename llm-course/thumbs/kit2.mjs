// More pictures for the thumbnails of modules J to N.
import { bot } from "./kit.mjs";
export const paper = (x, y, w, h, fill = "#fffdf7", ink = "#22252b") => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="16" fill="${fill}" stroke="${ink}" stroke-width="9"/>`;
export const say = (x, y, w, h, fill, side = 0) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="36" fill="${fill}"/><path d="M${x + (side ? w - 120 : 50)} ${y + h - 4}L${x + (side ? w - 40 : 40)} ${y + h + 56}L${x + (side ? w - 50 : 130)} ${y + h - 4}Z" fill="${fill}"/>`;
export const tick = (x, y, s = 1, c = "#3b7a4b") => `<path d="M${x - 40 * s} ${y}L${x - 10 * s} ${y + 32 * s}L${x + 46 * s} ${y - 40 * s}" fill="none" stroke="${c}" stroke-width="${22 * s}" stroke-linecap="round" stroke-linejoin="round"/>`;
export const cross = (x, y, s = 1, c = "#c8371b") => `<path d="M${x - 34 * s} ${y - 34 * s}L${x + 34 * s} ${y + 34 * s}M${x + 34 * s} ${y - 34 * s}L${x - 34 * s} ${y + 34 * s}" stroke="${c}" stroke-width="${22 * s}" stroke-linecap="round"/>`;
export const book = (x, y, w, h, c) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="${c}"/><rect x="${x + 12}" y="${y + h * 0.32}" width="${w - 24}" height="${h * 0.14}" fill="#f4efe4"/>`;
export const page = (x, y, w, h, r = 0, c = "#fffdf7", ink = "#22252b") => `<g transform="rotate(${r} ${x + w / 2} ${y + h / 2})"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${c}" stroke="${ink}" stroke-width="7"/>` + [0.25, 0.45, 0.65].map((k, i) => `<rect x="${x + w * 0.15}" y="${y + h * k}" width="${w * (i === 2 ? 0.45 : 0.7)}" height="${h * 0.07}" rx="4" fill="#7c8797"/>`).join("") + "</g>";
export const smallBot = (x, y, s, c) => bot(x, y, s).replaceAll(`rx="46" fill="#22252b"`, `rx="46" fill="${c}"`);
