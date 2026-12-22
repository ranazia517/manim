"""Extra pictures for modules J to N, on top of kit.py."""
from kit import *  # noqa: F401,F403

KIT2 = KIT + r'''// A word on a tile as wide as the word needs.
const tag = (s, fill, p, cls = "on", h = 90, more = {}) => tile(Math.max(90, s.length * 25 + 56), h, s, fill, p, cls, more);
// A page of text, centred, with grey lines.
const doc = (w, h, p, c = CREAM, n = 4, edge = INK) => { const g = G(p); box(-w / 2, -h / 2, w, h, c, g, { rx: 8, stroke: edge, "stroke-width": 5 }); for (let i = 0; i < n; i++) ln(`M${-w * 0.32} ${(-h / 2 + (h * (i + 1)) / (n + 1)).toFixed(1)}H${(i === n - 1 ? 0.05 : 0.32) * w}`, GREY, Math.max(4, h * 0.035), g); return g; };
// A computer chip, 120 wide, centred.
const chip = (p, c = INK) => { const g = G(p); for (const i of [-33, -11, 11, 33]) ln(`M${i} -60V60M-60 ${i}H60`, c, 7, g); g.core = box(-46, -46, 92, 92, c, g, { rx: 10 }); box(-22, -22, 44, 44, GOLD, g, { rx: 6 }); return g; };
// A dial with a hand, radius 40, centred. g.turn(degrees).
const dial = (p, c = INK, r = 40) => { const g = G(p); dot(0, 0, r, CREAM, g, { stroke: c, "stroke-width": 7 }); g.hand = put(G(g), 0, 0); ln(`M0 0V${-r * 0.68}`, RED, 8, g.hand); g.turn = (a) => put(g.hand, 0, 0, 1, a); return g; };
// The Earth, radius 100, centred.
const globe = (p, c = BLUE) => { const g = G(p); dot(0, 0, 100, "#cfe0ea", g, { stroke: c, "stroke-width": 9 }); ln("M-100 0H100M0 -100V100M-87 -50H87M-87 50H87", c, 6, g); for (const r of [45, 80]) add("ellipse", { cx: 0, cy: 0, rx: r, ry: 100, fill: "none", stroke: c, "stroke-width": 6 }, g); return g; };
const drop = (p, c = BLUE) => { const g = G(p); add("path", { d: "M0 -60C30 -15 42 5 42 24A42 42 0 0 1 -42 24C-42 5 -30 -15 0 -60Z", fill: c }, g); return g; };
const house = (c, p) => { const g = G(p); box(-34, -34, 68, 58, c, g); add("path", { d: "M-46 -30L0 -72L46 -30Z", fill: INK }, g); box(-10, -6, 20, 30, CREAM, g); return g; };
const coin = (p, r = 40) => { const g = G(p); dot(0, 0, r, GOLD, g, { stroke: INK, "stroke-width": 6 }); add("text", { x: 0, y: r * 0.42, "text-anchor": "middle", class: "bare", text: "$", style: `font-size:${r * 1.3}px` }, g); return g; };
// A bar that grows from the left; g.to(width).
const hbar = (x, y, h, c, p) => { const e = box(x, y, 0, h, c, p, { rx: 8 }); e.to = (w) => set(e, { width: Math.max(0, w), o: w > 0.5 ? 1 : 0 }); return e; };
const padlock = (p, c = INK) => { const g = G(p); ln("M-34 -8V-40A34 34 0 0 1 34 -40V-8", c, 15, g); box(-56, -12, 112, 88, c, g, { rx: 14 }); dot(0, 26, 12, GOLD, g); return g; };
// The place of item i in a grid.
const cell = (i, n, x, y, dx, dy) => [x + (i % n) * dx, y + Math.floor(i / n) * dy];
const NIL = "none";
'''
