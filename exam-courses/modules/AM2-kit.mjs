// Drawings that several Pure 2 and 3 lessons share; a lesson takes them with js: PURE (+ its own).
export const PURE = String.raw`
// Long division: LD(s, x, y, divisor, inside, quotient, rows). Columns are cells of LaTeX, one for each power; a cell may be "".
// inside: cells; quotient: [[moment, column, tex], ...]; rows: [[moment, cells, "line" for a sum line under it, colour], ...].
window.LD = (s, x, y, div, inside, quot, rows, { cw = 165, rh = 104, size = 66, when = 0.3, gap = 40 } = {}) => {
  const X = (i) => x + gap + cw * (i + 0.5), n = inside.length;
  s.f(x - 20, y, div, size, { a: "right", w: 600, c: "b" }).in(when);
  s.path(() => "M" + (x - 2) + " " + (y + 48) + "q26 -48 0 -104H" + (X(n - 1) + cw * 0.62), "ink", 6).in(when);
  inside.forEach((c, i) => c && s.f(X(i), y, c, size, { w: cw * 1.5 }).in(when));
  quot.forEach(([m, i, c]) => s.f(X(i), y - Math.max(rh * 1.02, 64 + size * 0.62), c, size, { w: cw * 1.5, c: "e" }).in(m));
  rows.forEach(([m, cells, line, col], j) => { const Y = y + rh * (j + 1); cells.forEach((c, i) => c && s.f(X(i), Y, c, size, { w: cw * 1.5, c: col || (line ? "r" : "ink") }).in(m)); if (line) { const k = cells.map((c, i) => (c ? i : -1)).filter((i) => i >= 0); s.ln([[X(k[0]) - cw * 0.45, Y + rh * 0.47], [X(k[k.length - 1]) + cw * 0.5, Y + rh * 0.47]], "ink", 5).in(m); } });
};`;
