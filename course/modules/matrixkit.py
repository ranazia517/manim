"""Matrices, warped grids, tiles and other drawing parts shared by modules 4, 11, 16, 21 and 26."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

def mx(rows, style=""):
    """A matrix in brackets, for the right column."""
    return (f"<span class='mx' style='grid-template-columns:repeat({len(rows[0])},auto);{style}'>"
            + "".join(f"<span>{c}</span>" for r in rows for c in r) + "</span>")


CSS = """
.mx { display: inline-grid; position: relative; vertical-align: middle; gap: 0 0.42em; padding: 0 0.3em; margin: 0 0.06em; line-height: 1.08; text-align: center; }
.mx::before, .mx::after { content: ""; position: absolute; top: 4px; bottom: -2px; width: 14px; border: 5px solid; }
.mx::before { left: 0; border-right: 0; } .mx::after { right: 0; border-left: 0; }
#art text.tiny { font-size: 38px; }
"""
RED, BLUE, OCHRE = (lambda s: f"<span class='red'>{s}</span>"), (lambda s: f"<span class='blue'>{s}</span>"), (lambda s: f"<span class='shade'>{s}</span>")
T = "<sup>T</sup>"
INV = "<sup>−1</sup>"
OX = "<span style='font-size:.5em;vertical-align:.16em;margin:0 .1em'>⊗</span>"

# Drawing functions this module's lessons share.
KIT = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PAPER = "#f4efe4", RULE = "#d9d1c0";
const I2 = [[1, 0], [0, 1]], mix = (A, B, s) => A.map((r, i) => r.map((v, j) => v + (B[i][j] - v) * s));
const mm = (A, B) => A.map((r) => B[0].map((_, j) => r.reduce((s, v, k) => s + v * B[k][j], 0)));
const ap = (M, [x, y]) => [M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y];
const rot = (d) => [[Math.cos(d * R), -Math.sin(d * R)], [Math.sin(d * R), Math.cos(d * R)]], diag = (a, b) => [[a, 0], [0, b]];
const poly = (pts, end = "") => "M" + pts.map(([x, y]) => `${x.toFixed(2)} ${y.toFixed(2)}`).join("L") + end;
add("path", { d: "M95 75H1025V1005H95Z" }, add("clipPath", { id: "frame" }));
// A plane whose drawings stay inside its frame.
const world = (r, o = {}) => {
  const g = add("g", {}), P = plane({ x: o.x || [-r, r], y: o.y || [-r, r], parent: g }), c = add("g", { "clip-path": "url(#frame)" }, g);
  return { g, c, X: P.X, Y: P.Y, path: P.path, to: (v) => [P.X(v[0]), P.Y(v[1])] };
};
// The grid after a matrix has moved it.
const warp = (W, col = BLUE, n = 9) => {
  const e = add("path", { fill: "none", stroke: col, "stroke-width": 3.5, "stroke-opacity": 0.45 }, W.c);
  return (M, o = 1) => { let d = ""; for (let i = -n; i <= n; i++) d += poly([[i, -n], [i, n]].map((v) => W.to(ap(M, v)))) + poly([[-n, i], [n, i]].map((v) => W.to(ap(M, v)))); set(e, { d, o, "stroke-width": 3.5 + 9 * Math.max(0, 1 - Math.abs(M[0][0] * M[1][1] - M[0][1] * M[1][0]) / 0.06) }); };
};
const vec = (W, col, w = 13) => { const e = add("path", { fill: col }, W.c); return (v, o = 1, from = [0, 0]) => set(e, { d: arrow(...W.to(from), ...W.to(v), w), o }); };
const ray = (W, col, w = 5) => { const e = add("line", { stroke: col, "stroke-width": w, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, W.c); return ([x, y], o = 1) => { const k = 20 / Math.hypot(x, y), a = W.to([-x * k, -y * k]), b = W.to([x * k, y * k]); set(e, { x1: a[0], y1: a[1], x2: b[0], y2: b[1], o }); }; };
// A circle after a matrix has moved it.
const loop = (W, col, w = 9, fill = "none") => { const e = add("path", { fill, "fill-opacity": 0.13, stroke: col, "stroke-width": w, "stroke-linejoin": "round" }, W.c); return (M, o = 1, r = 1) => set(e, { d: poly(Array.from({ length: 97 }, (_, i) => W.to(ap(M, [r * Math.cos(i * 3.75 * R), r * Math.sin(i * 3.75 * R)]))), "Z"), o }); };
const word = (g, cls = "", anchor = "middle") => { const e = add("text", { class: cls, "text-anchor": anchor }, g); return (x, y, text, o = 1) => set(e, { x, y, text, o }); };
// A matrix of numbers in brackets: x, y is its top left corner, s the size of a cell.
const mat = (g, x, y, s, rows, cls = "lg", w = s) => {
  const n = rows.length, m = rows[0].length, box = add("g", {}, g);
  add("path", { d: `M${x + 22} ${y}H${x}V${y + n * s}H${x + 22}M${x + m * w - 22} ${y}H${x + m * w}V${y + n * s}H${x + m * w - 22}`, fill: "none", stroke: INK, "stroke-width": 6 }, box);
  return { box, t: rows.map((r, i) => r.map((v, j) => add("text", { x: x + (j + 0.5) * w, y: y + (i + 0.5) * s + 27, "text-anchor": "middle", class: cls, text: v }, box))) };
};
// Filled tiles, with a number in each if given.
const tiles = (g, x, y, s, rows, fill, cls = "on") => rows.map((r, i) => r.map((v, j) => {
  const c = add("g", {}, g), e = add("rect", { x: x + j * s + 3, y: y + i * s + 3, width: s - 6, height: s - 6, rx: Math.min(8, s / 8), fill: typeof fill === "function" ? fill(v, i, j) : fill }, c);
  return { c, e, t: add("text", { x: x + (j + 0.5) * s, y: y + (i + 0.5) * s + 18, "text-anchor": "middle", class: v === 0 ? cls.replace("on", "bare q") : cls, text: v }, c) };
}));
// The sign for a Kronecker product.
const ox = (g, x, y, r = 34) => add("path", { d: `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0M${x - r / 2} ${y - r / 2}l${r} ${r}M${x + r / 2} ${y - r / 2}l${-r} ${r}`, fill: "none", stroke: INK, "stroke-width": 6 }, g);
const block = (g, x, y, w, h, col, text = "", cls = "lg on") => { const b = add("g", {}, g); add("rect", { x, y, width: w, height: h, rx: 6, fill: col }, b); if (text) add("text", { x: x + w / 2, y: y + h / 2 + 26, "text-anchor": "middle", class: cls, "font-style": "italic", text }, b); return b; };
// Random dots that are the same every time.
const dice = (n, seed = 7) => { let s = seed; const u = () => (s = (s * 48271) % 2147483647) / 2147483647; for (let i = 0; i < 9; i++) u(); return Array.from({ length: n }, () => { const a = Math.sqrt(-2 * Math.log(u())), b = 2 * Math.PI * u(); return [a * Math.cos(b), a * Math.sin(b)]; }); };
'''


def draw(slug, title, first, side, quiz, answer, end, nxt, js, css=""):
    page(slug, title, first, side, quiz, answer, end, nxt, KIT + js, css=CSS + css)


# More drawing functions, for lessons with many texts and groups.
MORE = r'''
// A group, or a text, that shows from one moment to another.
const grp = (i, o, g = "art") => add("g", { ...(i ? { "data-in": i } : {}), ...(o ? { "data-out": o } : {}) }, g);
const tx = (g, x, y, text, cls = "", i, o, anchor = "middle") => add("text", { x, y, class: cls, "text-anchor": anchor, text, ...(i ? { "data-in": i } : {}), ...(o ? { "data-out": o } : {}) }, g);
const stroke = (g, col, w = 8, more = {}) => add("path", { fill: "none", stroke: col, "stroke-width": w, "stroke-linejoin": "round", "stroke-linecap": "round", ...more }, g);
const dot = (g, x, y, r, fill, more = {}) => add("circle", { cx: x, cy: y, r, fill, ...more }, g);
const rnd = (seed) => { let s = seed; const u = () => (s = (s * 48271) % 2147483647) / 2147483647; for (let i = 0; i < 9; i++) u(); return u; };
const range = (n) => Array.from({ length: n }, (_, i) => i);
'''


def pic(slug, title, first, side, quiz, answer, end, nxt, js):
    draw(slug, title, first, side, quiz, answer, end, nxt, MORE + js)


# Words in boxes, arcs, tables of cells and bars.
WORDS = r'''
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const blend = (a, b, s) => { const p = rgb(a), q = rgb(b); return `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * clamp(s))).join(",")})`; };
const lerp = (a, b, s) => a + (b - a) * s, soft = (s) => { const m = Math.max(...s), e = s.map((v) => Math.exp(v - m)), t = e.reduce((a, b) => a + b, 0); return e.map((v) => v / t); };
// A word in a box; move it with set(chip.g, { transform }).
const chip = (g, x, y, w, text, o = {}) => { const c = add("g", { ...(o.i ? { "data-in": o.i } : {}), ...(o.o ? { "data-out": o.o } : {}) }, g), r = add("rect", { x: x - w / 2, y: y - 42, width: w, height: 84, rx: 12, fill: o.fill || "#fbf8f1", stroke: o.stroke || INK, "stroke-width": 5 }, c), t = tx(c, x, y + 17, text, o.cls || "bare"); return { g: c, r, t, x, y, w }; };
// An arc from one box to another, over the words.
const arc = (g, x1, x2, y, h, col, w = 9) => add("path", { d: `M${x1} ${y}C${x1} ${y - h} ${x2} ${y - h} ${x2} ${y}`, fill: "none", stroke: col, "stroke-width": w, "stroke-linecap": "round" }, g);
const cells = (g, x, y, s, n, m, more = () => ({})) => range(n).map((i) => range(m).map((j) => add("rect", { x: x + j * s + 2, y: y + i * s + 2, width: s - 4, height: s - 4, rx: Math.min(8, s / 7), fill: BLUE, ...more(i, j) }, g)));
// Bars side by side on the line y = base.
const barrow = (g, xs, w, base, cols) => { const b = xs.map((x, i) => add("rect", { x: x - w / 2, width: w, rx: 5, fill: Array.isArray(cols) ? cols[i] : cols }, g)); return (hs, o = 1) => b.forEach((e, i) => set(e, { y: base - Math.max(0, hs[i]), height: Math.max(0, hs[i]), o })); };
const ease3 = (x) => { x = clamp(x); return x < 0.5 ? 4 * x ** 3 : 1 - (2 - 2 * x) ** 3 / 2; };
const ital = (e) => { e.setAttribute("font-style", "italic"); return e; };
'''


def talk(slug, title, first, side, quiz, answer, end, nxt, js):
    pic(slug, title, first, side, quiz, answer, end, nxt, WORDS + js)


small = lambda s, px: f"<span style='font-size:{px}px'>{s}</span>"
