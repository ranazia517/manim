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

export const V3D = String.raw`
// Drawings in three dimensions. V3(cx, cy, scale, turn, tilt): a camera; turn and lift are angles in radians, numbers or functions. P(x, y, z) gives [X, Y]; z is up, y to the right, x to the front.
window.V3 = (cx, cy, k, turn = 0.5, lift = 0.35) => (x, y, z) => { const a = typeof turn === "function" ? turn() : turn, tilt = typeof lift === "function" ? lift() : lift; return [cx + k * (y * Math.cos(a) - x * Math.sin(a)), cy - k * (z * Math.cos(tilt) - (x * Math.cos(a) + y * Math.sin(a)) * Math.sin(tilt))]; };
// Axes with labels: V3.axes(s, P, length or [lx, ly, lz], moment, names)
V3.axes = (s, P, L, m = 0.3, names = ["x", "y", "z"], c = "ink") => { const l = Array.isArray(L) ? L : [L, L, L]; [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach((u, i) => { const e = u.map((v) => v * l[i]), q = u.map((v) => v * l[i] * 1.09); s.vec(() => [...P(0, 0, 0), ...P(...e)], c, 6).in(m); V3.lab(s, P, q, names[i], 50, c, [0, 0]).in(m); }); };
// A line between two points, an arrow between two points, a label at a point (moves with the camera)
V3.seg = (s, P, a, b, c = "ink", w = 7, o) => o ? s.path(() => { const p = P(...a), q = P(...b); return "M" + p.join(" ") + "L" + q.join(" "); }, c, w, o) : s.seg(() => [...P(...a), ...P(...b)], c, w);
V3.vec = (s, P, a, b, c = "r", w = 12) => s.vec(() => [...P(...a), ...P(...b)], c, w);
V3.lab = (s, P, a, tex, z = 50, c = "ink", d = [0, -40]) => s.f(0, 0, tex, z, { w: 320, c }).fn((v) => { const p = P(...a); v.x = p[0] + d[0]; v.y = p[1] + d[1]; });
V3.dot = (s, P, a, c = "r", w = 14) => s.dot(0, 0, w, c).fn((v) => { [v.x, v.y] = P(...a); });
V3.poly = (s, P, pts, c, fill, w = 5) => s.path(() => pts.map((p, i) => (i ? "L" : "M") + P(...p).map((v) => v.toFixed(1)).join(" ")).join("") + "Z", c, w, { fill });
// The twelve edges of a box from the origin
V3.box = (s, P, [a, b, h], c, w, m) => { [[[0, 0, 0], [a, 0, 0], [a, b, 0], [0, b, 0], [0, 0, 0]], [[0, 0, h], [a, 0, h], [a, b, h], [0, b, h], [0, 0, h]]].forEach((L) => s.path(() => L.map((p, i) => (i ? "L" : "M") + P(...p).join(" ")).join(""), c, w).in(m)); [[0, 0], [a, 0], [a, b], [0, b]].forEach(([x, y]) => V3.seg(s, P, [x, y, 0], [x, y, h], c, w).in(m)); };`;
