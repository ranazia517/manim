// Drawings that several O Level Mathematics lessons share; a lesson takes them with js: OM (+ its own).
export const OM = String.raw`
["40px KaTeX_Script", "40px KaTeX_Caligraphic", "40px KaTeX_Fraktur"].forEach((f) => document.fonts.load(f));
// Moves a moment: UP("a-0.4", 1) is "a+0.6"
window.UP = (ref, d) => { if (typeof ref === "number") return ref + d; const m = /^(.*?)([+-][\d.]+)?$/.exec(ref), v = +(m[2] || 0) + d; return m[1] + (v < 0 ? "" : "+") + v.toFixed(2); };
// Words (starting with #) or a formula, made smaller until it fits into w.
window.FIT = (s, x, y, str, z, w, o = {}) => { const n = str[0] === "#" ? s.t(x, y, str.slice(1), z, { w: 1900, lh: 1.15, ...o }) : s.f(x, y, str, z, { w: 1900, ...o }), k = s.size(n).width; if (k > w) n.d.style.fontSize = z * w / k + "px"; return n; };
// Rows of a common mistake and what is right: [moment, wrong, moment, right, a question above].
window.TRAP = (s, rows, z = 68) => { const N = rows.length, H = N > 3 ? 160 : 180, gap = N > 3 ? 205 : N > 2 ? 250 : 320, y0 = 590 - gap * (N - 1) / 2; rows.forEach(([m, a, k, b, q], i) => { const y = y0 + i * gap; if (q) s.t(110, y - H / 2 - 40, q, 50, { a: "left", c: "p", w: 1500 }).in(UP(m, -0.8)); s.box(500, y, 800, H, "#fdeae6", { st: "r", r: 26 }).in(m, "fade"); FIT(s, 550, y, a, z, 610).in(m); s.no(170, y, 0.7).in(m); s.box(1410, y, 840, H, "#edf6ea", { st: "e", r: 26 }).in(k, "fade"); FIT(s, 1462, y, b, z, 670).in(k); s.yes(1055, y, 0.7).in(k); }); };
// A factor tree: [number, moment of its branches, left, right]; a plain number is a prime.
window.FTREE = (s, x, y, nd, dx, dy, when, z = 76) => { if (!Array.isArray(nd)) { s.dot(x, y, z * 0.68, "#f3cf6b", { st: "g", t: String(nd), size: z, tc: "k" }).in(when); return; } const [n, ref, L, Q] = nd; s.t(x, y, String(n), z).in(when); [[L, -1], [Q, 1]].forEach(([c, d]) => { s.ln([[x + d * z * 0.3, y + z * 0.55], [x + d * dx * 0.86, y + dy - z * 0.72]], "k", 6).in(ref); FTREE(s, x + d * dx, y + dy, c, dx * 0.56, dy, UP(ref, 0.3), z); }); };
// Two or three circles in a frame: V.a V.b V.c are [x, y]; V.fill(ref, test, colour) shades where test(inA, inB, inC) holds.
window.VENN = (s, x, y, r, { three = false, names = ["A", "B", "C"], frame = true, when = 0.3, size = 66, gap = 0.58, cols = ["b", "r", "e"], pad = [1.0, 0.45] } = {}) => {
  const d = r * gap, P = three ? [[x - d, y - d * 0.62], [x + d, y - d * 0.62], [x, y + d * 0.98]] : [[x - d, y], [x + d, y]], W = 2 * (d + r + r * pad[0] * 0.6), y0 = (three ? y - d * 0.62 : y) - r * (1 + pad[1]), y1 = (three ? y + d * 0.98 : y) + r * (1 + pad[1] * 0.7);
  const V = { P, fr: [x - W / 2, y0, x + W / 2, y1] }, cells = [], N = 150, h = (y1 - y0) / N;
  V.fill = (ref, test, c = "g", o = 0.4) => { let p = ""; for (let j = 0; j < N * 2; j++) { const v = y0 + (j + 0.5) * h / 2, cut = [x - W / 2, x + W / 2]; P.forEach(([a, b]) => { const q = r * r - (v - b) ** 2; if (q > 0) cut.push(a - Math.sqrt(q), a + Math.sqrt(q)); }); cut.sort((a, b) => a - b); for (let i = 0; i < cut.length - 1; i++) { const m = (cut[i] + cut[i + 1]) / 2, I = P.map(([a, b]) => Math.hypot(m - a, v - b) < r); if (cut[i + 1] - cut[i] > 0.5 && test(...I)) p += "M" + cut[i].toFixed(1) + " " + (v - h / 4).toFixed(1) + "H" + cut[i + 1].toFixed(1) + "v" + (h / 2 + 0.4).toFixed(2) + "H" + cut[i].toFixed(1) + "Z"; } } const n = s.ln(p, "none", 0.01, { fill: s.C[c] || { r: "#c8381a", b: "#1f5fa8", g: "#e2a413", e: "#2f7a3b", p: "#7a4a9c" }[c] || c, o }).in(ref, "fade"); n.pen = 0; n.e.parentNode.insertBefore(n.e, V.first); return n; };
  const F = s.box(x, (y0 + y1) / 2, W, y1 - y0, "#fffdf7", { st: "ink", r: 14, sw: 6, o: frame ? 0.6 : 0 }).in(when, "fade"); if (!frame) F.fd(0, 0); V.first = F.e.nextSibling; const rings = P.map(([a, b], i) => s.ring(a, b, r, r, cols[i], 9).in(when)); V.first = rings[0].e;
  if (frame) s.f(x - W / 2 + 50, y0 + 42, "\\mathscr{E}", size * 0.9).in(when);
  P.forEach(([a, b], i) => { const low = three && i === 2, k = i ? 1 : -1; s.f(low ? a + r * 0.92 : a + k * r * 0.72, low ? b + r * 0.78 : b - r * 0.98, names[i], size, { c: cols[i] }).in(when); });
  V.at = three ? { a: [x - d * 1.65, y - d], b: [x + d * 1.65, y - d], c: [x, y + d * 1.75], ab: [x, y - d * 1.15], ac: [x - d * 0.88, y + d * 0.42], bc: [x + d * 0.88, y + d * 0.42], abc: [x, y - d * 0.05], out: [x + W / 2 - 80, y1 - 56] } : { a: [x - r, y], b: [x + r, y], ab: [x, y], out: [x + W / 2 - 80, y1 - 56] };
  V.put = (k, str, ref, z = size, o = {}) => s.f(V.at[k][0] + (o.dx || 0), V.at[k][1] + (o.dy || 0), str, z, { w: 700, ...o }).in(ref);
  return V; };
// A clock face with an hour hand and a minute hand; T(t) is the time in hours, like 15.667.
window.CLOCK = (s, x, y, r, T) => {
  return s.g(x, y, (g) => {
    g.dot(0, 0, r, "#fffdf7", { st: "#2b3350", sw: r * 0.08 });
    for (let i = 0; i < 12; i++) g.ln([s.on([0, 0], r * 0.78, i * 30), s.on([0, 0], r * 0.88, i * 30)], "#2b3350", r * 0.05);
    g.g(0, 0, (q) => q.ln([[0, r * 0.1], [0, -r * 0.46]], "#2b3350", r * 0.1)).fn((v, t) => { v.a = 30 * T(t); });
    g.g(0, 0, (q) => q.ln([[0, r * 0.14], [0, -r * 0.72]], "#d8432a", r * 0.07)).fn((v, t) => { v.a = 360 * T(t); });
    g.dot(0, 0, r * 0.08, "#2b3350");
  });
};
// A product as an area: cols and rows are [label, size in pixels]; cells[j][i] = [formula, moment, fill colour]; x, y is the top left corner.
window.AREA = (s, x, y, cols, rows, cells, { size = 76, when = 0.4, cc = "b", rc = "r", out = 60 } = {}) => {
  const boxes = []; let yy = y; rows.forEach(([rl, h], j) => { let xx = x; cols.forEach(([cl, w], i) => { const [t, ref, c] = cells[j][i]; boxes.push(s.box(xx + w / 2, yy + h / 2, w, h, c || "#fffdf7", { st: "ink", sw: 6, r: 0 }).in(when, "fade")); if (t) FIT(s, xx + w / 2, yy + h / 2, t, size, w - 24).in(ref); if (!j && cl) s.f(xx + w / 2, y - out, cl, size, { c: cc }).in(when); xx += w; }); if (rl) s.f(x - out - 14 * (rl.length > 1 ? Math.min(rl.length, 4) : 0), yy + h / 2, rl, size, { c: rc }).in(when); yy += h; }); return boxes; };
// Bearings: BRG(p, deg, L) is the point L away from p on that bearing; NORTH draws the north arrow at p; BANG the angle clockwise from north with its words.
window.BRG = (p, deg, L) => [p[0] + L * Math.sin(deg * Math.PI / 180), p[1] - L * Math.cos(deg * Math.PI / 180)];
window.NORTH = (s, p, L, when, z = 48) => { s.arr(p[0], p[1], p[0], p[1] - L, "b", 7).in(when); s.t(p[0], p[1] - L - 34, "N", z, { c: "b", b: 1 }).in(when); };
window.BANG = (s, p, deg, r, str, c, when, { from = 0, z = 52, far = 1.55, at } = {}) => { const m = at ?? (from + deg) / 2, q = BRG(p, m, r * far); s.path(() => s.arcd(p, r, 90 - deg, 90 - from, true), c, 6, { fill: c, o: 0.25 }).in(when); if (str) s.t(q[0], q[1], str, z, { c, b: 1 }).in(when); };
// A circle with named points: RIM(s, C, R, { A: 80, B: 200 }, when) draws it with its centre O and gives the points back (degrees, anticlockwise from the right).
window.RIM = (s, C, R, pts, when, { z = 54, o = true, w = 9, dx = 0, dy = -40, off = 44 } = {}) => { const P = { O: C }; s.circ(C, R, "ink", w).in(when); if (o) { s.dot(C[0], C[1], 12, "ink").in(when); s.t(C[0] + dx, C[1] + dy, "O", z * 0.9).in(when); } Object.entries(pts).forEach(([k, d]) => { P[k] = s.on(C, R, d); const q = s.on(C, R + off, d); s.dot(P[k][0], P[k][1], 12, "ink").in(when); s.t(q[0], q[1], k, z).in(when); }); return P; };
// Lines through named points: JOIN(s, P, "AB BC", colour, width, when)
window.JOIN = (s, P, str, c, w, when, o = {}) => str.split(" ").forEach((t, i) => s.ln([...t].map((k) => P[k]), c, w, o).in(UP(when, i * 0.15)));
// A little square for the right angle at V, and a name beside the side from P to Q (above it when the side runs to the right; a negative off puts it on the other side).
window.RT = (s, A, V, B, when, z = 34, c = "ink") => { const u = (P) => { const l = Math.hypot(P[0] - V[0], P[1] - V[1]); return [(P[0] - V[0]) / l * z, (P[1] - V[1]) / l * z]; }, a = u(A), b = u(B); s.ln([[V[0] + a[0], V[1] + a[1]], [V[0] + a[0] + b[0], V[1] + a[1] + b[1]], [V[0] + b[0], V[1] + b[1]]], c, 6).in(when); };
window.LAB = (s, P, Q, str, when, { off = 42, z = 52, c = "k", at = 0.5 } = {}) => { const l = Math.hypot(Q[0] - P[0], Q[1] - P[1]), x = P[0] + (Q[0] - P[0]) * at + (Q[1] - P[1]) / l * off, y = P[1] + (Q[1] - P[1]) * at - (Q[0] - P[0]) / l * off; return (str[0] === "$" ? s.f(x, y, str.slice(1), z, { c }) : s.t(x, y, str, z, { b: 1, c })).in(when); };
// Points in space for a picture seen from the front, a little from above: P3(X, Y, u)(x, depth, height), u pixels for one unit.
window.P3 = (X, Y, u, kx = 0.5, ky = 0.36) => (x, y, z) => [X + (x + y * kx) * u, Y - (z + y * ky) * u];
// Shapes that move on a graph A: SHP draws the corners f (or f() when they move). TURNP(C, deg), FLIP(a point, a direction) and ENL(C) give a mover: m(corners, how far) (deg, 1 to -1, scale factor).
window.SHP = (s, A, f, c, when, { o = 0.3, w = 8 } = {}) => s.path(() => "M" + (typeof f === "function" ? f() : f).map(([x, y]) => A.X(x).toFixed(1) + " " + A.Y(y).toFixed(1)).join("L") + "Z", c, w, { fill: c, o }).in(when);
window.TURNP = ([a, b]) => (P, deg) => { const q = deg * Math.PI / 180, C = Math.cos(q), S = Math.sin(q); return P.map(([x, y]) => [a + (x - a) * C - (y - b) * S, b + (x - a) * S + (y - b) * C]); };
window.FLIP = ([a, b], [u, v]) => (P, k) => P.map(([x, y]) => { const t = ((x - a) * u + (y - b) * v) / (u * u + v * v), X = a + t * u, Y = b + t * v; return [X + k * (x - X), Y + k * (y - Y)]; });
window.ENL = ([a, b]) => (P, k) => P.map(([x, y]) => [a + k * (x - a), b + k * (y - b)]);
window.SLID = ([u, v]) => (P, k) => P.map(([x, y]) => [x + k * u, y + k * v]);
// Named arrows between named points: VEC(s, P, "OA", "\\v{a}", colour, when) draws the arrow from P.O to P.A with its formula beside it; MIDP and CUT give points on a side.
window.VEC = (s, P, k, str, c, when, { off = 46, w = 11, z = 62, at = 0.5, out, dash } = {}) => { const [A, B] = [...k].map((q) => P[q]), n = s.arr(A[0], A[1], B[0], B[1], c, w).in(when); if (out) n.out(out); if (str) { const m = LAB(s, A, B, "$" + str, when, { off, z, c, at }); if (out) m.out(out); } return n; };
window.CUT = (A, B, t) => [A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t];
window.DOTS = (s, P, o, when, z = 54) => Object.entries(o).forEach(([k, [dx, dy]]) => { s.dot(P[k][0], P[k][1], 11, "ink").in(when); s.t(P[k][0] + dx, P[k][1] + dy, k, z).in(when); });
// Probability: BAG draws balls, one letter for each colour ("rrrbb"), n in a row, and gives them back; TWO draws a table for two choices, f(a, b) in each cell, and T.hl(test, moment, colour) shades cells.
window.TRE = (s, x, y, list, { dx = 300, dy = 150, size = 54, up = 62 } = {}) => { const N = list.reduce((q, l) => q + (l[2]?.length || 1), 0); let k = 0; const Yk = (i) => y + (i - (N - 1) / 2) * dy, W = (w) => 44 + w.length * size * (w.length > 1 ? 0.46 : 0.8); const arm = (x1, y1, x2, y2, p, w, ref) => { s.ln([[x1, y1], [x2, y2]], "k", 6).in(ref); if (p) s.t((x1 + x2) / 2 - 4, (y1 + y2) / 2 + (y2 < y1 ? -up : up), p, size, { c: "b", w: 300 }).in(ref + "+0.3"); s.t(x2 + 20, y2, w, size, { a: "left", w: 400 }).in(ref); }; list.forEach(([w, p, sub, ref]) => { const m = sub?.length || 1, Y = Yk(k + (m - 1) / 2), wd = W(w); arm(x, y, x + dx, Y, p, w, ref); (sub || []).forEach(([w2, p2, r2, e, r3]) => { const Y2 = Yk(k++); arm(x + dx + wd, Y, x + 2 * dx + wd, Y2, p2, w2, r2); if (e) s.t(x + 2 * dx + wd + W(w2) + 24, Y2, e, size, { a: "left", w: 900 }).in(r3 || r2); }); if (!sub) k++; }); };
window.BAG = (s, x, y, str, when, { q = 40, n = 5, frame = true } = {}) => { const L = [...str.replace(/ /g, "")], m = Math.ceil(L.length / n), W = Math.min(n, L.length) * q * 2.3; if (frame) s.box(x, y, W + q * 1.2, m * q * 2.3 + q * 1.2, "#fffdf7", { st: "ink", r: q, sw: 7 }).in(when, "fade"); return L.map((c, i) => s.dot(x - W / 2 + q * 1.15 + (i % n) * q * 2.3, y + (Math.floor(i / n) - (m - 1) / 2) * q * 2.3, q, { r: "red", b: "blue", e: "green", g: "gold", w: "#ffffff", k: "#3a3d46" }[c] || c, { st: "ink", sw: 5 }).in(UP(when, 0.1 + i * 0.05))); };
window.TWO = (s, x, y, A, B, f, when, { u = 92, h = 78, size = 44, names = ["", ""], step = 0 } = {}) => { const X = (j) => x + (j + 1) * u, Y = (i) => y + (i + 1) * h, T = {}; B.forEach((b, j) => { s.box(X(j), y, u, h, "#cfe0f1", { st: "ink", r: 0, sw: 4 }).in(when, "fade"); s.t(X(j), y, String(b), size, { b: 1, c: "b" }).in(when); }); A.forEach((a, i) => { s.box(x, Y(i), u, h, "#f6d5cc", { st: "ink", r: 0, sw: 4 }).in(when, "fade"); s.t(x, Y(i), String(a), size, { b: 1, c: "r" }).in(when); B.forEach((b, j) => { const w = UP(when, 0.3 + step * (i * B.length + j)); s.box(X(j), Y(i), u, h, "#fffdf7", { st: "ink", r: 0, sw: 3 }).in(when, "fade"); s.t(X(j), Y(i), String(f(a, b)), size).in(w); }); }); if (names[0]) s.t(x + u * (B.length + 1) / 2, y - h * 0.95, names[0], size, { c: "b", w: 900 }).in(when); T.hl = (test, ref, c = "g", out) => A.forEach((a, i) => B.forEach((b, j) => { if (test(a, b)) { const n = s.box(X(j), Y(i), u - 4, h - 4, { g: "gold", e: "green", r: "red", b: "blue", p: "purple" }[c] || c, { st: "none", r: 0, o: 0.42 }).in(ref, "fade"); if (out) n.out(out); } })); return T; };
// A solid seen from the front and a little from above: cuboid, prism, cylinder, cone, sphere, half, pyramid, tetra; w wide, h high. SOL.off(w, h) is the step to the back.
window.SOL = (s, kind, x, y, w, h, c = "blue", { d, o = 0.22, k = 7 } = {}) => s.g(x, y, (g) => {
  const D = d ?? Math.min(w, h) * 0.42, a = D, b = -D * 0.62, W = w / 2, H = h / 2, L = (p) => g.ln(p, "ink", k), Q = (p) => g.ln(p, "#8b8678", k * 0.7, { dash: "14 12" }), F = (p, u = o) => g.poly(p, c, { o: u, st: "ink", sw: k }), R = W, r = W * 0.27, E = (yy, low) => ("M" + (-R) + " " + (yy) + "A" + (R) + " " + (r) + " 0 0 " + (low ? 0 : 1) + " " + (R) + " " + (yy));
  if (kind === "cuboid") { Q([[-W + a, H + b], [-W + a, -H + b]]); Q([[-W + a, H + b], [-W, H]]); Q([[-W + a, H + b], [W + a, H + b]]); F([[-W, H], [W, H], [W, -H], [-W, -H]]); F([[-W, -H], [-W + a, -H + b], [W + a, -H + b], [W, -H]], o * 0.5); F([[W, H], [W + a, H + b], [W + a, -H + b], [W, -H]], o * 1.7); }
  if (kind === "prism") { Q([[-W + a, H + b], [-W, H]]); Q([[-W + a, H + b], [W + a, H + b]]); Q([[-W + a, H + b], [a, -H + b]]); F([[-W, H], [W, H], [0, -H]]); F([[W, H], [W + a, H + b], [a, -H + b], [0, -H]], o * 1.7); }
  if (kind === "cylinder") { g.ln(("M" + (-R) + " " + (-H) + "V" + (H) + "A" + (R) + " " + (r) + " 0 0 0 " + (R) + " " + (H) + "V" + (-H) + "Z"), "ink", k, { fill: c, o, dash: "none" }); Q(E(H, 0)); g.ln(("" + (E(-H, 0)) + "A" + (R) + " " + (r) + " 0 0 1 " + (-R) + " " + (-H) + "Z"), "ink", k, { fill: "#fffdf7", o: 0.85, dash: "none" }); }
  if (kind === "cone") { g.ln(("M0 " + (-H) + "L" + (-R) + " " + (H) + "A" + (R) + " " + (r) + " 0 0 0 " + (R) + " " + (H) + "Z"), "ink", k, { fill: c, o, dash: "none" }); Q(E(H, 0)); }
  if (kind === "sphere") { g.dot(0, 0, R, c, { o, st: "ink", sw: k }); L(E(0, 1)); Q(E(0, 0)); }
  if (kind === "half") { g.ln(("M" + (-R) + " " + (-H) + "A" + (R) + " " + (R) + " 0 0 0 " + (R) + " " + (-H)), "ink", k, { fill: c, o, dash: "none" }); g.ln(("" + (E(-H, 0)) + "A" + (R) + " " + (r) + " 0 0 1 " + (-R) + " " + (-H) + "Z"), "ink", k, { fill: "#fffdf7", o: 0.85, dash: "none" }); }
  if (kind === "pyramid") { const A = [-W, H], B = [W - a * 0.5, H], C = [W + a * 0.5, H + b], P = [-W + a, H + b], T = [0 + a * 0.25, -H]; Q([A, P]); Q([P, C]); Q([P, T]); F([A, B, T]); F([B, C, T], o * 1.7); }
  if (kind === "tetra") { const A = [-W, H - h * 0.12], B = [W * 0.25, H], C = [W, H - h * 0.3], T = [0, -H]; Q([A, C]); F([A, B, T]); F([B, C, T], o * 1.7); }
});
`;
// lesson() with the shared drawings. In the spoken lines, A~ or AB~ is shown as A or AB and spoken letter by letter (the voice reads a single A as "uh").
export const om = (o) => {
  const say = { ...(o.say || {}) }, bare = (s) => s.trim().split(/\s+/).map((w) => w.replace(/^((?:\[[^\]]*\])*)/, "")).join(" "), one = (s) => {
    if (/[^\s(]\[[a-z]/.test(s)) throw new Error("a mark inside a word: " + s.slice(0, 60));
    const shown = s.replace(/~/g, ""), spoken = s.replace(/([A-Za-z]+)~/g, (_, w) => [...w].map((c) => (/a/i.test(c) ? "eigh" : c)).join(" ")); if (bare(shown) !== bare(spoken)) say[bare(shown)] = bare(spoken); return shown; };
  const scenes = o.scenes.map((z) => ({ ...z, say: z.say.map((l) => (Array.isArray(l) ? [one(l[0]), l[1]] : one(l))) }));
  lesson({ ...o, js: OM + (o.js || ""), scenes, say });
};
