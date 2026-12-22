"""Drawing helpers that several modules share: formulas for the right column, and
JavaScript for landscapes (SURF) and computation graphs (GRAPH)."""
from build import frac

# Fractions of partial derivatives, and small matrices, for the right column.
lim = lambda hi, lo: f'∫<span style="display:inline-flex;flex-direction:column;justify-content:space-between;height:2.9em;vertical-align:middle;font-size:.42em;line-height:1;margin:0 .35em 0 .05em"><span style="padding-left:.45em">{hi}</span><span>{lo}</span></span>'
par = lambda a, b: frac(f"∂{a}", f"∂{b}")
mat = lambda *rows: ("<span style='display:inline-grid;grid-template-columns:repeat(%d,auto);column-gap:36px;row-gap:10px;vertical-align:middle;text-align:center;line-height:1.1;"
                     "border:solid;border-width:0 6px;border-radius:22px;padding:0 22px'>" % len(rows[0]) + "".join(f"<span>{c}</span>" for r in rows for c in r) + "</span>")
i_ = lambda s: f"<i>{s}</i>"
red, blue, shade = (lambda c: lambda s: f"<span class='{c}'>{s}</span>")("red"), (lambda c: lambda s: f"<span class='{c}'>{s}</span>")("blue"), (lambda c: lambda s: f"<span class='{c}'>{s}</span>")("shade")

# Landscapes: a surface seen from the south, drawn back to front, that can be
# tipped up until it is a map. `a` is the turn and `p` the tilt, in degrees.
SURF = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", SOFT = "#d9d1c0";
const blend = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
const surface = ({ f, r: [x0, x1, y0, y1], z: [lo, hi], n = 30, k = 1, cx = 560, cy = 560, parent = "art", sea = null, low = [246, 236, 212], high = [226, 164, 19] }) => {
  const g = add("g", {}, parent), S = { g, f, a: -35, p: 35, s: 150 }, xm = (x0 + x1) / 2, ym = (y0 + y1) / 2, zm = (lo + hi) / 2, quads = [];
  const px = (i) => x0 + ((x1 - x0) * i) / n, py = (j) => y0 + ((y1 - y0) * j) / n;
  for (let j = n - 1; j >= 0; j--) for (let i = 0; i < n; i++) quads.push([i, j, add("path", { stroke: INK, "stroke-opacity": 0.16, "stroke-width": 1.5, "stroke-linejoin": "round" }, g)]);
  const paint = () => quads.forEach(([i, j, e]) => {
    const h = [S.f(px(i), py(j)), S.f(px(i + 1), py(j)), S.f(px(i + 1), py(j + 1)), S.f(px(i), py(j + 1))], z = (h[0] + h[1] + h[2] + h[3]) / 4;
    const dx = ((h[1] + h[2] - h[0] - h[3]) / 2 / (px(1) - px(0))) * k, dy = ((h[2] + h[3] - h[0] - h[1]) / 2 / (py(1) - py(0))) * k, lit = (0.55 * dx - 0.35 * dy + 0.76) / Math.hypot(dx, dy, 1);
    const c = blend(sea === null ? low : [203, 217, 226], blend(low, high, clamp((z - lo) / (hi - lo))), sea === null ? 1 : clamp((z - sea) / 0.09 + 0.5));
    e.setAttribute("fill", `rgb(${c.map((v) => Math.round(v * clamp(0.84 + 0.2 * lit))).join()})`);
  });
  S.pt = (x, y, z = S.f(x, y)) => {
    const c = Math.cos(S.a * R), s = Math.sin(S.a * R), X = (x - xm) * c - (y - ym) * s, Y = (x - xm) * s + (y - ym) * c;
    return [cx + S.s * X, cy - S.s * (Y * Math.sin(S.p * R) + (z - zm) * k * Math.cos(S.p * R))];
  };
  // Can this point be seen, or does the surface stand in front of it?
  S.seen = (x, y, z = S.f(x, y)) => {
    const c = Math.cos(S.p * R), dx = -c * Math.sin(S.a * R), dy = -c * Math.cos(S.a * R), dz = Math.sin(S.p * R) / k, e = (hi - lo) * 0.012;
    for (let t = 0.04; t < 9; t += 0.06) {
      const X = x + t * dx, Y = y + t * dy, Z = z + t * dz;
      if (Z > hi || X < x0 || X > x1 || Y < y0 || Y > y1) return true;
      if (S.f(X, Y) > Z + e) return false;
    }
    return true;
  };
  const xy = (p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`;
  S.path = (pts, all) => { let d = "", pen = false; for (const p of pts) { if (!all && !S.seen(...p)) { pen = false; continue; } d += (pen ? "L" : "M") + xy(S.pt(...p)); pen = true; } return d; };
  S.curve = (fn, a, b, m = 80, all) => S.path(Array.from({ length: m + 1 }, (_, i) => fn(a + ((b - a) * i) / m)), all);
  S.level = (v, m = 60) => contour(S.f, [x0, x1, y0, y1], v, m).filter(([p]) => S.seen(p[0], p[1], v)).map(([p, q]) => "M" + xy(S.pt(p[0], p[1], v)) + "L" + xy(S.pt(q[0], q[1], v))).join("");
  let last = "", painted = null;
  S.view = (o, view = {}, version = 0) => {
    Object.assign(S, view); g.style.opacity = o;
    if (o === 0) return;
    if (painted !== version) { painted = version; paint(); }
    const key = [S.a, S.p, S.s, version].join();
    if (key === last) return; last = key;
    const grid = Array.from({ length: n + 1 }, (_, j) => Array.from({ length: n + 1 }, (_, i) => xy(S.pt(px(i), py(j)))));
    quads.forEach(([i, j, e]) => e.setAttribute("d", `M${grid[j][i]}L${grid[j][i + 1]}L${grid[j + 1][i + 1]}L${grid[j + 1][i]}Z`));
  };
  // Arrows and names for the two inputs, along the front edges.
  S.axes = (nx, ny, base = lo) => {
    const G = add("g", {}, parent), m = (x1 - x0) * 0.07, it = nx.length === 1 ? { "font-style": "italic" } : {}, e = [0, 1].map(() => add("path", { fill: INK }, G)), t = [nx, ny].map((s) => add("text", { "text-anchor": "middle", class: "q", text: s, ...it }, G));
    return (o) => {
      G.style.opacity = o; if (!o) return;
      const at3 = (x, y) => S.pt(x, y, base), A = at3(x0, y0 - m), B = at3(x1, y0 - m), C = at3(x1 + m, y0), D = at3(x1 + m, y1);
      set(e[0], { d: arrow(...A, ...B, 5) }); set(e[1], { d: arrow(...C, ...D, 5) });
      set(t[0], { x: (A[0] + B[0]) / 2 - (nx.length > 1 ? 70 : 40), y: (A[1] + B[1]) / 2 + 62 }); set(t[1], { x: (C[0] + D[0]) / 2 + (ny.length > 1 ? 96 : 62), y: (C[1] + D[1]) / 2 + 46 });
    };
  };
  return S;
};
// Short pieces of the line where f equals v.
const contour = (f, [x0, x1, y0, y1], v, n = 60) => {
  const out = [], hx = (x1 - x0) / n, hy = (y1 - y0) / n, F = Array.from({ length: n + 1 }, (_, j) => Array.from({ length: n + 1 }, (_, i) => f(x0 + i * hx, y0 + j * hy) - v || 1e-9));
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const c = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], hit = [];
    for (let q = 0; q < 4; q++) { const [a, b] = c[q], [d, e] = c[(q + 1) % 4], u = F[b][a], w = F[e][d]; if (u > 0 !== w > 0) { const t = u / (u - w); hit.push([x0 + (a + (d - a) * t) * hx, y0 + (b + (e - b) * t) * hy]); } }
    for (let q = 0; q + 1 < hit.length; q += 2) out.push([hit[q], hit[q + 1]]);
  }
  return out;
};
const lines = (P, segs) => segs.map(([p, q]) => `M${P.X(p[0]).toFixed(1)} ${P.Y(p[1]).toFixed(1)}L${P.X(q[0]).toFixed(1)} ${P.Y(q[1]).toFixed(1)}`).join("");
const pen = (col, w, parent = "art", more = {}) => add("path", { fill: "none", stroke: col, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", ...more }, parent);
const shape = (col, parent = "art") => add("path", { fill: col }, parent);
const word = (x, y, text, cls = "", parent = "art", anchor = "middle") => add("text", { x, y, "text-anchor": anchor, class: cls, text }, parent);
'''

GRAPH = SURF + r'''
// A graph of boxes: [name, x, y, value, moment of the value, slope that comes back, its moment].
const graph = (nodes, edges, r = 56) => {
  const g = add("g", {}), at0 = Object.fromEntries(nodes.map((n) => [n[0], n]));
  const es = edges.map(([a, b, s, m, side = 1, back]) => {
    const [, x1, y1] = at0[a], [, x2, y2] = at0[b], L = Math.hypot(x2 - x1, y2 - y1), c = (x2 - x1) / L, q = (y2 - y1) / L, k = r + 6;
    const plain = add("path", { d: arrow(x1 + c * k, y1 + q * k, x2 - c * k, y2 - q * k, 7), fill: INK }, g);
    const hot = shape(RED, g);
    word((x1 + x2) / 2 + q * 40 * side, (y1 + y2) / 2 - c * 40 * side + 15, s, "shade", g).dataset.m = m;
    return [g.lastChild, m, hot, [x2 - c * k, y2 - q * k, x1 + c * k, y1 + q * k], back, plain];
  });
  const ns = nodes.map(([name, x, y, v, m, s, ms, below]) => {
    add("circle", { cx: x, cy: y, r, fill: INK }, g);
    const val = word(x, y + 19, v, "on", g), n = word(x, below ? y + r + 52 : y - r - 24, name, "q", g); if (name.length === 1) n.setAttribute("font-style", "italic");
    const back = s ? word(x, y + r + (below ? 104 : 52), s, "red", g) : null; return [val, m, back, ms];
  });
  const api = (o) => {
    g.style.opacity = o; if (!o) return;
    es.forEach(([e, m, hot, [x1, y1, x2, y2], back, plain]) => { set(e, { o: go(m) }); if (back) { const k = go(back, 0.45); set(hot, { d: arrow(x1, y1, x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, 13), o: k > 0 ? 1 : 0 }); set(plain, { o: 1 - k }); } });
    ns.forEach(([v, m, b, ms]) => { set(v, { o: go(m) }); if (b) set(b, { o: go(ms) }); });
  };
  api.plain = es.map((e) => e[5]);
  return api;
};
const network = (sizes) => {
const net = add("g", {}), X = (i) => 150 + i * 205, Y = (i, j) => 540 + (j - (sizes[i] - 1) / 2) * 170, wires = [], boxes = [];
sizes.forEach((c, i) => { if (i) for (let a = 0; a < sizes[i - 1]; a++) for (let b = 0; b < c; b++) wires.push([i, add("line", { x1: X(i - 1), y1: Y(i - 1, a), x2: X(i), y2: Y(i, b), "stroke-width": 4 }, net)]); });
sizes.forEach((c, i) => { for (let j = 0; j < c; j++) boxes.push([i, add("rect", { x: X(i) - 38, y: Y(i, j) - 38, width: 76, height: 76, rx: 10 }, net)]); }); word(X(4), 660, "loss", "q", net);
return (o, on) => { set(net, { o }); wires.forEach(([i, e]) => set(e, { stroke: on(i - 0.5) ? RED : SOFT })); boxes.forEach(([i, e]) => set(e, { fill: on(i) ? RED : INK })); };
};
'''

# Paths of a search, drawn step by step, and round or narrow valleys seen from above.
KIT = SURF + r'''
// The first k steps of a walk through pts, k need not be whole. Returns the path and its head, in pixels.
const trace = (P, pts, k) => {
  k = Math.max(0, Math.min(pts.length - 1, k)); const n = Math.floor(k), q = pts.slice(0, n + 1).map(([x, y]) => [P.X(x), P.Y(y)]);
  if (k > n) { const [a, b] = q[n], c = P.X(pts[n + 1][0]), e = P.Y(pts[n + 1][1]); q.push([a + (c - a) * (k - n), b + (e - b) * (k - n)]); }
  return { d: "M" + q.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L"), head: q.at(-1) };
};
// A dot swells and settles at each moment, so that a still picture follows the voice.
const pulse = (e, ...ms) => { const r = +(e.dataset.r ??= e.getAttribute("r")), k = ms.reduce((s, m) => s + Math.sin(Math.PI * go(m, 0.9)), 0); e.setAttribute("r", (r * (1 + Math.min(0.5, 14 / r) * k)).toFixed(2)); };
const run = (next, p, n) => { const out = [p]; for (let i = 0; i < n; i++) out.push(next(out.at(-1), i)); return out; };
const rings = (P, n, kap, parent = "art") => { const g = add("g", {}, parent), e = Array.from({ length: n }, () => add("ellipse", { cx: P.X(0), cy: P.Y(0), fill: "none", stroke: "#a89f8b", "stroke-width": 4 }, g)); const fit = (k) => e.forEach((c, i) => { const r = (P.X(10) - P.X(0)) * ((i + 1) / n); set(c, { rx: r, ry: r / Math.sqrt(k) }); }); fit(kap); return { g, fit }; };
const disc = (col, r = 18, parent = "art") => add("circle", { r, fill: col }, parent);
const put = (e, [x, y], o = 1) => set(e, { cx: x, cy: y, o });
// Repeatable noise.
const dice = (seed) => { let s = seed; const u = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; return { u, n: () => Math.sqrt(-2 * Math.log(u())) * Math.cos(6.28318 * u()) }; };
const plain = (o) => plane({ step: [0, 0], ...o });
'''
sq = "<sup>2</sup>"
X, Y = "<i>x</i>", "<i>y</i>"
