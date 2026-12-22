"""Pictures that modules O to S share, on top of kit.py: scenes, chat bubbles,
tables, icons. Import this instead of kit in those modules."""
from kit import *

# The right column: rows of (top, class, html, from, to).
side = lambda *rows: "".join(d(*a) for a in rows)

CARDS = KIT + r'''const acts = [];
// A group shown between moments: scene("a", "b") or scene("a", "b", "c", "d") for two stretches.
const scene = (...m) => { const g = G(); acts.push(() => { let v = 0; for (let i = 0; i < m.length; i += 2) v = Math.max(v, show(m[i], m[i + 1])); op(g, v); }); return g; };
const mo = (m) => (typeof m === "string" ? m.replace("+-", "-") : m); // "word+-0.2" is allowed in on, pop and typing
const on = (e, a, b, k = 0.4) => { a = mo(a); b = mo(b); acts.push(() => op(e, show(a, b, k))); return e; };
// Put a drawing at a place and let it arrive there with a small rise.
const pop = (g, x, y, s, a, b) => { a = mo(a); acts.push(() => { const k = go(a, 0.45); put(g, x, y + 26 * (1 - k), s * (0.86 + 0.14 * k)); op(g, show(a, b, 0.45)); }); return g; };
const dim = (e, a, v = 0.25, b) => { acts.push(() => op(e, 1 - (1 - v) * show(a, b))); return e; };
const typing = (els, lines, a, sec) => acts.push(() => typed(els, lines, count(lines) * line(mo(a), sec) + 1e-6));
const run = (f = () => {}) => lesson((t) => { acts.forEach((a) => a(t)); f(t); });
// A robot that looks about and blinks.
const robot = (p, x, y, s, dx = 0.4, dy = 0, c = INK) => { const b = bot(p, c); acts.push((t) => { put(b, x, y + 4 * Math.sin(t * 1.8), s); b.look(typeof dx === "function" ? dx(t) : dx, dy, t); }); return b; };
// A bubble that fits its lines. o: w, side, fill, cls, lh.
const bub = (p, x, y, ls, o = {}) => { const sm = (o.cls || "").includes("sm"), lh = o.lh || (sm ? 58 : 68), w = o.w || Math.max(...ls.map((s) => s.length)) * (sm ? 21 : 25) + 90, dark = o.fill && ![CREAM, SOFT, GOLD, PALE].includes(o.fill), g = bubble(x, y, w, ls.length * lh + 56, p, o.side || "l", o.fill || CREAM, o.fill && o.fill !== CREAM ? o.fill : INK);
  g.t = para(x + 44, y + 28 + lh * 0.74, ls, (dark ? "on " : "bare ") + (o.cls || ""), g, "start", lh); g.w = w; g.h = ls.length * lh + 56; return g; };
// A white card with lines of text; the first line can be a heading.
const card = (p, x, y, w, h, ls = [], o = {}) => { const g = G(p); sheet(x, y, w, h, g, o.fill || CREAM, o.edge || INK); const lh = o.lh || 64; g.t = para(x + (o.pad || 36), y + (o.top || 72), ls, "bare " + (o.cls ?? "sm"), g, "start", lh); return g; };
const chip = (p, s, c = INK, w, h = 88, cls) => { const light = [GOLD, CREAM, SOFT, PALE].includes(c); return tile(w || s.length * 25 + 60, h, s, c, p, cls || (light ? "bare" : "on")); };
const arr = (p, x1, y1, x2, y2, c = GOLD, w = 16) => add("path", { d: arrow(x1, y1, x2, y2, w), fill: c }, p);
// A table: x, y, column widths, row height, rows of text. Returns rows of text elements.
const table = (p, x, y, cw, rh, rows, o = {}) => { const W = cw.reduce((a, b) => a + b, 0), g = G(p); sheet(x, y, W, rh * rows.length, g); if (!o.plain) box(x, y, W, rh, INK, g, { rx: 14 }); rows.forEach((r, i) => { if (i > 1 || (o.plain && i)) ln(`M${x} ${y + i * rh}H${x + W}`, PALE, 4, g); }); let cx = x; g.c = rows.map(() => []); cw.forEach((w, j) => { if (j) ln(`M${cx} ${y + (o.plain ? 0 : rh)}V${y + rh * rows.length}`, PALE, 4, g); rows.forEach((r, i) => { g.c[i][j] = T(cx + w / 2, y + i * rh + rh / 2 + 17, r[j] ?? "", (i || o.plain ? "bare " : "on ") + (o.cls ?? "sm"), g); }); cx += w; }); return g; };
// Small icons, about 160 wide, centred.
const ICON = {
  sun: (g) => { for (let i = 0; i < 8; i++) ln(`M${62 * Math.cos(i * 0.785)} ${62 * Math.sin(i * 0.785)}L${86 * Math.cos(i * 0.785)} ${86 * Math.sin(i * 0.785)}`, GOLD, 12, g); dot(0, 0, 46, GOLD, g); },
  rain: (g) => { dot(-34, -8, 38, GREY, g); dot(18, -26, 48, GREY, g); dot(54, 0, 32, GREY, g); box(-60, -10, 128, 42, GREY, g, { rx: 20 }); for (const x of [-38, 4, 46]) ln(`M${x} 50L${x - 14} 84`, BLUE, 11, g); },
  file: (g, c = CREAM) => { add("path", { d: "M-56 -76H22L56 -42V76H-56Z", fill: c, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, g); ln("M-30 -26H30M-30 4H30M-30 34H10", GREY, 8, g); },
  folder: (g, c = GOLD) => { add("path", { d: "M-80 -56H-20L0 -34H80V62H-80Z", fill: c, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, g); },
  mail: (g) => { box(-80, -52, 160, 108, CREAM, g, { rx: 10, stroke: INK, "stroke-width": 7 }); ln("M-76 -46L0 14L76 -46", INK, 7, g); },
  lens: (g, c = INK) => { dot(-12, -12, 46, "none", g, { stroke: c, "stroke-width": 15 }); ln("M24 24L66 66", c, 20, g); },
  calc: (g) => { box(-60, -80, 120, 160, INK, g, { rx: 16 }); box(-44, -64, 88, 36, CREAM, g, { rx: 6 }); for (let i = 0; i < 9; i++) box(-44 + (i % 3) * 32, -12 + Math.floor(i / 3) * 28, 24, 20, i === 8 ? RED : GOLD, g, { rx: 5 }); },
  cal: (g) => { sheet(-72, -72, 144, 144, g); box(-72, -72, 144, 42, RED, g, { rx: 12 }); for (let i = 0; i < 9; i++) box(-48 + (i % 3) * 36, -14 + Math.floor(i / 3) * 26, 22, 16, i === 4 ? GOLD : GREY, g, { rx: 3 }); },
  data: (g, c = BLUE) => { box(-60, -52, 120, 110, c, g); add("ellipse", { cx: 0, cy: 58, rx: 60, ry: 22, fill: c }, g); add("ellipse", { cx: 0, cy: -52, rx: 60, ry: 22, fill: CREAM, stroke: c, "stroke-width": 8 }, g); ln("M-58 -12Q0 18 58 -12M-58 24Q0 54 58 24", CREAM, 7, g); },
  shop: (g) => { box(-66, -20, 132, 88, CREAM, g, { stroke: INK, "stroke-width": 7 }); add("path", { d: "M-80 -20L-60 -70H60L80 -20Z", fill: RED, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, g); box(-20, 12, 40, 56, INK, g); },
  map: (g) => { box(-72, -60, 144, 120, "#cfe0ea", g, { rx: 8, stroke: INK, "stroke-width": 7 }); ln("M-60 40L-20 -10L20 20L62 -40", GOLD, 9, g); dot(14, -14, 17, RED, g); },
  lock: (g) => { ln("M-32 -14V-42A32 32 0 0 1 32 -42V-14", INK, 15, g); box(-54, -16, 108, 88, GOLD, g, { rx: 12, stroke: INK, "stroke-width": 7 }); dot(0, 24, 12, INK, g); },
  coin: (g) => { dot(0, 0, 60, GOLD, g, { stroke: INK, "stroke-width": 8 }); T(0, 20, "$", "bare", g); },
  clock: (g) => { dot(0, 0, 64, CREAM, g, { stroke: INK, "stroke-width": 11 }); ln("M0 -36V0L26 16", INK, 10, g); },
  hand: (g) => { box(-34, -10, 70, 70, "#d9a77a", g, { rx: 22 }); for (let i = 0; i < 4; i++) box(-34 + i * 18, -66 + [10, 0, 4, 16][i], 16, 80, "#d9a77a", g, { rx: 8 }); add("path", { d: "M34 20L62 -10Q74 -18 72 0L40 52Z", fill: "#d9a77a" }, g); },
};
const icon = (p, name, ...a) => { const g = G(p); ICON[name](g, ...a); return g; };
// A sound wave from x0 to x1 around y.
const wave = (x0, x1, y, h, f = (u) => Math.sin(u * 37) * Math.sin(u * 5.2) * (0.55 + 0.45 * Math.sin(u * 13)), n = 240) => { let s = ""; for (let i = 0; i <= n; i++) { const u = i / n; s += `${i ? "L" : "M"}${(x0 + (x1 - x0) * u).toFixed(1)} ${(y - h * f(u)).toFixed(1)}`; } return s; };
const ringed = (x, y, w, h, p, c = GOLD) => box(x, y, w, h, "none", p, { rx: 26, stroke: c, "stroke-width": 12 });
'''
