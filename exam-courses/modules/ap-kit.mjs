// Drawings shared by the A Level Physics lessons (AP*.mjs). A lesson takes them with js: kit, or js: kit + its own.
const F = {
  // Wrong on the left, right on the right: [moment, wrong, moment, right] each; $...$ for formulas.
  TRAP: (s, rows, size = 58) => rows.forEach(([m, a, k, b], i) => { const d = rows.length > 3 ? 205 : 250, y = (rows.length > 3 ? 245 : 290) + i * d, h = rows.length > 3 ? 165 : 180; s.box(500, y, 800, h, "#fdeae6", { st: "r", r: 26 }).in(m, "fade"); s.t(545, y, a, size, { w: 690 }).in(m); s.no(160, y, 0.7).in(m); s.box(1420, y, 840, h, "#edf6ea", { st: "e", r: 26 }).in(k, "fade"); s.t(1465, y, b, size, { w: 730 }).in(k); s.yes(1060, y, 0.7).in(k); }),
  // An arrow that may move, with its name beside the tip: f() gives [x1, y1, x2, y2]; o: dx, dy from the tip, size, w, out.
  ARW: (s, f, str, c, when, o = {}) => { const g = typeof f === "function" ? f : () => f, a = s.vec(g, c, o.w || 13).in(when), n = str ? s.t(0, 0, str, o.size || 56, { c, w: 600 }).in(when, "fade") : null; if (n) n.fn((v) => { const [x, y, p, q] = g(), L = Math.hypot(p - x, q - y) || 1; v.x = p + ((p - x) / L) * 46 + (o.dx || 0); v.y = q + ((q - y) / L) * 46 + (o.dy || 0); }); if (o.out) { a.out(o.out); n?.out(o.out); } return a; },
  // The ground: a line with strokes under it (or on a slope, from a to b).
  GROUND: (s, x0, x1, y, when = 0.2, out) => { const n = s.g(0, 0, (g) => { g.ln([[x0, y], [x1, y]], "k", 7); for (let x = x0 + 30; x <= x1; x += 44) g.ln([[x, y + 4], [x - 26, y + 32]], "q", 4); }).in(when, "fade"); if (out) n.out(out); return n; },
  // A list with words on the left and a formula on the right of each line: [moment, words, formula, colour].
  ROWS: (s, rows, { x = 140, x2 = 760, y = 220, d = 100, size = 58, c = "b" } = {}) => rows.forEach(([m, a, b, k], i) => { s.t(x, y + i * d, a, size, { a: "left", w: x2 - x }).in(m, "up"); if (b) s.f(x2, y + i * d, b, size + 6, { a: "left", w: 1100, c: k || c }).in(m + "+0.4"); }),
  // A graph drawn along a time u: the curve grows to u() and a dot runs at its end.
  GROW: (s, A, f, u, c, when, o = {}) => { const a = A.live(f, c, { a: o.a ?? 0, b: () => u(), w: o.w || 9 }).in(when), d = A.run(() => [u(), f(u())], c, o.r || 14).in(when, "fade"); if (o.out) { a.out(o.out); d.out(o.out); } return a; },
};
export const kit = Object.entries(F).map(([k, f]) => `window.${k} = ${f};`).join("\n");
// Drawings that another lesson made: from("AP13.1", "MOON", "RAD") gives their lines.
import fs from "node:fs";
export const from = (id, ...names) => names.map((n) => fs.readFileSync(new URL(`./${id}.mjs`, import.meta.url), "utf8").split("\n").find((l) => l.startsWith(`window.${n} = `))).join("\n") + "\n";
