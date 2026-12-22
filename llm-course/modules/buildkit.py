"""Shared by modules T to X, on top of kit.py: scenes that fade by themselves,
windows, code, chips and bars."""
from kit import *

BUILD = KIT + r'''
const ANIM = [], END = "end-0.2";
// A scene: shown from moment a to moment b, and again at the end if `last` is set.
const sc = (a, b, last = false) => { const g = G(); ANIM.push(() => op(g, Math.max(show(a, b), last ? go(END) : 0))); return g; };
// Fade a thing in at moment a, and out at b if there is one.
const ap = (e, a, b, d = 0.4) => { ANIM.push(() => op(e, show(a, b, d))); return e; };
// Let a thing go pale at moment a (and come back at b).
const pale = (e, a, b, to = 0.25) => { ANIM.push(() => op(e, 1 - (1 - to) * show(a, b))); return e; };
// Move a thing from one place [x, y, size] to others: at(moment), seconds, place.
const mv = (e, from, ...keys) => { const f = [from[0], from[1], from[2] ?? 1]; ANIM.push(() => { const p = f.map((v, i) => track(v, ...keys.map(([m, d, q]) => [m, d, q[i] ?? f[i]]))); put(e, p[0], p[1], p[2]); }); return e; };
// Pop a thing up at its place at moment a.
const pop = (e, x, y, a, s = 1, b) => { ANIM.push(() => { const k = go(a, 0.45); put(e, x, y, s * (0.6 + 0.4 * k)); op(e, b ? show(a, b, 0.45) : k); }); return e; };
// Lines of text that appear word by word from moment a, in d seconds.
const talk = (els, lines, a, d) => { ANIM.push((t) => typed(els, lines, t > at("end-0.2") ? 999 : count(lines) * line(a, d))); return els; };
// Text on a chip that fits it, centred on its origin.
const chip = (s, fill, p, cls = "on", h = 92, w) => tile(w || s.length * 24 + 64, h, s, fill, p, cls, cls.includes("on") ? {} : { stroke: INK, "stroke-width": 5 });
// A window with a title bar.
const win = (x, y, w, h, title, p, fill = CREAM, bar = INK) => { const g = G(p); box(x, y, w, h, fill, g, { rx: 18, stroke: bar, "stroke-width": 6 }); box(x, y, w, 72, bar, g, { rx: 16 }); box(x, y + 40, w, 32, bar, g); [RED, GOLD, GREEN].forEach((c, i) => dot(x + 38 + i * 34, y + 36, 11, c, g)); T(x + w - 30, y + 52, title, "sm on", g, "end"); return g; };
// Lines of code; each is a string, or [string, colour].
const code = (x, y, rows, p, size = 34, lh = 56) => rows.map((r, i) => { const [s, c] = Array.isArray(r) ? r : [r, INK]; const e = add("text", { x, y: y + i * lh, class: "mono", "xml:space": "preserve", text: s }, p); e.setAttribute("style", `font-size:${size}px;fill:${c}`); e.full = s; return e; });
// Type code from moment a, in d seconds.
const keys = (els, a, d) => { const n = els.reduce((v, e) => v + e.full.length, 0); ANIM.push((t) => { let k = t > at("end-0.2") ? 1e6 : n * line(a, d); els.forEach((e) => { set(e, { text: e.full.slice(0, Math.max(0, Math.floor(k))) }); k -= e.full.length; }); }); return els; };
const arr = (x1, y1, x2, y2, c, p, w = 14) => add("path", { d: arrow(x1, y1, x2, y2, w), fill: c }, p);
// A bar that grows to the right from moment a, with its value after it.
const hbar = (x, y, w, h, c, p, a, label = "", d = 0.8, cls = "sm") => { const g = G(p), r = box(x, y - h / 2, 0, h, c, g, { rx: 8 }), n = T(x, y + 16, label, cls, g, "start"); ANIM.push(() => { const k = go(a, d); set(r, { width: w * k }); set(n, { x: x + w * k + 20, o: k }); }); return g; };
const face = (e, dx = 0, dy = 0) => { ANIM.push((t) => e.look(typeof dx === "function" ? dx(t) : dx + 0.35 * Math.sin(t * 1.1), dy, t)); return e; };
// A small sway, so that a picture that stays on screen keeps living.
const sway = (e, x, y, s = 1, a = 3) => { ANIM.push((t) => put(e, x, y, s, a * Math.sin(t * 1.6))); return e; };
// A server: a box with three slots.
const server = (p, c = INK) => { const g = G(p); box(-110, -140, 220, 280, c, g, { rx: 20 }); for (let i = 0; i < 3; i++) { box(-86, -114 + i * 82, 172, 60, CREAM, g, { rx: 8 }); dot(-58, -84 + i * 82, 10, [GREEN, GOLD, RED][i], g); ln(`M-30 ${-84 + i * 82}H64`, GREY, 8, g); } return g; };
// A laptop, about 340 wide, centred.
const laptop = (p, c = INK) => { const g = G(p); box(-150, -120, 300, 190, c, g, { rx: 16 }); g.screen = box(-132, -102, 264, 154, CREAM, g, { rx: 6 }); add("path", { d: "M-185 78H185L165 108H-165Z", fill: c }, g); return g; };
const lock = (p, c = GOLD) => { const g = G(p); ln("M-34 -8V-44A34 34 0 0 1 34 -44V-8", INK, 14, g); box(-58, -10, 116, 90, c, g, { rx: 14, stroke: INK, "stroke-width": 6 }); dot(0, 28, 11, INK, g); ln("M0 30V52", INK, 9, g); return g; };
const run = (f = () => {}) => lesson((t) => { ANIM.forEach((h) => h(t)); f(t); });
'''
