// Drawings for the statistics lessons (AM4.*, AM5.*): js: STAT. X is a function from a value to a place on the page (P.X of s.ax, or your own).
export const STAT = String.raw`
window.PDF = (x, m = 0, d = 1) => Math.exp(-(((x - m) / d) ** 2) / 2) / d / Math.sqrt(2 * Math.PI);
window.NCR = (n, k) => { let q = 1; for (let i = 1; i <= k; i++) q = q * (n - k + i) / i; return q; };
window.BIN = (n, p, k) => NCR(n, k) * p ** k * (1 - p) ** (n - k);
window.POI = (l, k) => { let q = Math.exp(-l); for (let i = 1; i <= k; i++) q *= l / i; return q; };
window.LATER = (when, d) => (typeof when === "number" ? when + d : /[+-][\d.]+$/.test(when) ? when.replace(/([+-][\d.]+)$/, (m) => { const v = +m + d; return (v < 0 ? "-" : "+") + Math.abs(v).toFixed(2); }) : when + (d < 0 ? "-" : "+") + Math.abs(d).toFixed(2));
// Bars that grow, one after the other: rows [[from, to, height, colour], ...] on the axes P. o: step (seconds between bars), fill (colour or function of i), sw
const FIL = { b: "#bcd3ec", r: "#f2c3b8", e: "#bfe0c6", g: "#f3dd9d", p: "#d6c6ec", q: "#ddd6c6" };
window.HIS = (s, P, rows, c = "b", when = 0.3, o = {}) => rows.map(([a, b, h, k], i) => { const m = LATER(when, i * (o.step ?? 0.25)), v = s.val(0, [m, 0.7, 1]), C = k || c; return s.path(() => { const y = P.Y(h * v()); return "M" + P.X(a).toFixed(1) + " " + P.Y(0).toFixed(1) + "V" + y.toFixed(1) + "H" + P.X(b).toFixed(1) + "V" + P.Y(0).toFixed(1) + "Z"; }, C, o.sw ?? 5, { fill: FIL[C] }).in(m); });
// A box plot at height y: five values, h is its height
window.BOXP = (s, X, y, [a, q1, m, q3, b], c = "b", when = 0.3, h = 90) => { const n = (v) => X(v).toFixed(1), H = h / 2; s.ln("M" + n(a) + " " + y + "H" + n(q1) + "M" + n(q3) + " " + y + "H" + n(b) + "M" + n(a) + " " + (y - H * 0.6) + "V" + (y + H * 0.6) + "M" + n(b) + " " + (y - H * 0.6) + "V" + (y + H * 0.6), c, 6).in(when, "fade"); s.ln("M" + n(q1) + " " + (y - H) + "H" + n(q3) + "V" + (y + H) + "H" + n(q1) + "Z", c, 6, { fill: FIL[c] }).in(when, "fade"); return s.ln([[+n(m), y - H], [+n(m), y + H]], c, 10).in(LATER(when, 0.4)); };
// Values as dots that fall and pile up on the line at height y. o: r, step, col (function of value and index)
window.PIL = (s, X, y, vals, c = "b", when = 0.3, o = {}) => { const k = {}, R0 = o.r || 17; return vals.map((v, i) => { const n = (k[v] = (k[v] || 0) + 1), m = LATER(when, i * (o.step ?? 0.08)), f = s.val(0, [m, 0.6, 1]), Y1 = y - R0 - 4 - (n - 1) * (2 * R0 + 3); return s.dot(0, 0, R0, o.col ? o.col(v, i) : c).in(m).fn((q) => { q.x = typeof X === "function" ? X(v) : v; q.y = Y1 - 260 * (1 - f()); }); }); };
// A number line: values from a to b every step, X the map, at height y
window.LIN = (s, X, y, a, b, step, when = 0.3, o = {}) => { s.ln([[X(a) - 20, y], [X(b) + 20, y]], "ink", 6).in(when, "fade"); for (let v = a; v <= b + 1e-9; v += step) { s.ln([[X(v), y - 9], [X(v), y + 9]], "ink", 5).in(when, "fade"); s.t(X(v), y + 14 + (o.size || 36) * 0.8, String(+v.toFixed(3)).replace("-", "−"), o.size || 36, { c: "q", w: 200 }).in(when, "fade"); } if (o.name) s.t((X(a) + X(b)) / 2, y + 40 + (o.size || 36) * 1.8, o.name, (o.size || 36) + 8, { w: 900 }).in(when, "fade"); };
// A small person, feet at (x, y); k is the size, 1 is about 110 high
window.MAN = (s, x, y, c = "b", when = 0.3, k = 1) => s.g(x, y, (g) => { g.ln("M" + -24 * k + " 0V" + -52 * k + "Q" + -24 * k + " " + -74 * k + " 0 " + -74 * k + "T" + 24 * k + " " + -52 * k + "V0Z", c, 4, { fill: FIL[c] }); g.dot(0, -92 * k, 17 * k, c); }).in(when);
`;
