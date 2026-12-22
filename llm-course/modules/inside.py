"""References that modules E to I share."""
AIAYN = "Vaswani et al., Attention Is All You Need, the paper that introduced the transformer (2017): https://arxiv.org/abs/1706.03762"
GPT2 = "Radford et al., Language Models are Unsupervised Multitask Learners, the GPT-2 paper (2019): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf"
BIG = "The numbers on screen were computed with GPT-2 Large, an open model from 2019: https://huggingface.co/openai-community/gpt2-large"
SMALL = "The numbers on screen were computed with GPT-2 Small, an open model from 2019: https://huggingface.co/openai-community/gpt2"
BERT = "The numbers on screen were computed with BERT, an open model from 2018: https://huggingface.co/google-bert/bert-base-uncased"
JAY = "Jay Alammar, The Illustrated Transformer: https://jalammar.github.io/illustrated-transformer/"
BLUE = lambda what, page: f"3Blue1Brown, {what}: https://www.3blue1brown.com/lessons/{page}"
DIGITS = "The network on screen was trained for this lesson on a public set of 1,797 small pictures of handwritten digits: https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits"

# Drawing helpers of modules E to I, to put after KIT.
IN = r'''// A moment shifted by seconds, up or down.
const aft = (ref, s) => at(ref) + s;
// Rough width of a text in EB Garamond at a given size.
const wide = (s, z = 54) => [...s].reduce((a, c) => a + ("mwMW".includes(c) ? 0.82 : "iljtfr.,'!:; ".includes(c) ? 0.3 : /[A-Z0-9%]/.test(c) ? 0.6 : 0.47), 0) * z;
// A row of word tiles centred on (cx, y). Each tile keeps its X, Y and w.
const row = (words, cx, y, p, { h = 96, fill = INK, cls = "on", gap = 14, pad = 44, more = {}, z = 54 } = {}) => {
  const ws = words.map((s) => wide(s, z) + pad), g = G(p); let x = cx - (ws.reduce((a, c) => a + c, 0) + gap * (words.length - 1)) / 2; g.x0 = x;
  g.all = words.map((s, i) => { const e = tile(ws[i], h, s, Array.isArray(fill) ? fill[i] : fill, g, Array.isArray(cls) ? cls[i] : cls, more); e.X = x + ws[i] / 2; e.Y = y; e.w = ws[i]; x += ws[i] + gap; return put(e, e.X, y); }); g.x1 = x - gap; return g; };
// A line of cells for a list of numbers: red above zero, blue below, stronger colour for bigger numbers.
const strip = (v, x, y, w, h, p, { down = false, gap = 5, max = 1, stroke = INK } = {}) => { const g = G(p); g.c = v.map((a, i) => box(x + (down ? 0 : i * (w + gap)), y + (down ? i * (h + gap) : 0), w, h, CREAM, g, { rx: 6, stroke, "stroke-width": 3 })); g.f = v.map((a, i) => box(x + (down ? 0 : i * (w + gap)), y + (down ? i * (h + gap) : 0), w, h, a < 0 ? BLUE : RED, g, { rx: 6 }));
  g.to = (u) => u.forEach((a, i) => set(g.f[i], { fill: a < 0 ? BLUE : RED, "fill-opacity": Math.min(1, Math.abs(a) / max).toFixed(3) })); g.to(v); return g; };
// Bars lying down: [name, value]. b.to(i, value, shown) sets one.
const hbars = (items, p, { x = 330, y = 300, dy = 110, h = 72, s = 10, fill = BLUE, first = RED, say = (v) => v.toFixed(1) + "%" } = {}) => { const g = G(p); g.b = items.map(([w, v], i) => { const q = G(g), Y = y + i * dy; q.w = T(x - 26, Y + 17, w, "", q, "end"); q.r = box(x, Y - h / 2, 0, h, i ? fill : first, q, { rx: 8 }); q.n = T(x, Y + 16, "", "sm q", q, "start"); q.v = v; return q; });
  g.to = (i, v, k = 1) => { const q = g.b[i]; op(q, k > 0 ? Math.min(1, k * 3) : 0); set(q.r, { width: Math.max(v * s, k > 0 ? 5 : 0).toFixed(1) }); set(q.n, { x: x + Math.max(v * s, 5) + 20, text: say(v) }); }; return g; };
// A curved link from x1 to x2 above the line y.
const arc = (x1, x2, y, h) => `M${x1} ${y}C${x1} ${y - h} ${x2} ${y - h} ${x2} ${y}`;
// A dog's head, about 220 wide, centred.
const dog = (p, c = "#8a5a33") => { const g = G(p); add("ellipse", { cx: 0, cy: 0, rx: 84, ry: 88, fill: c }, g); for (const s of [-1, 1]) { add("path", { d: `M${s * 58} -74Q${s * 128} -66 ${s * 108} 40Q${s * 84} 58 ${s * 70} -8Z`, fill: "#5f3b1f" }, g); dot(s * 32, -16, 11, INK, g); }
  add("ellipse", { cx: 0, cy: 42, rx: 44, ry: 34, fill: CREAM }, g); add("ellipse", { cx: 0, cy: 24, rx: 17, ry: 12, fill: INK }, g); ln("M0 36V50M0 50Q-14 64 -26 52M0 50Q14 64 26 52", INK, 5, g); return g; };
// An arrow made of a path; a.to(x1, y1, x2, y2) moves it.
const arr = (c, p, w = 12) => { const e = add("path", { fill: c }, p); e.to = (a, b, x, y) => set(e, { d: arrow(a, b, x, y, w) }); return e; };
'''
