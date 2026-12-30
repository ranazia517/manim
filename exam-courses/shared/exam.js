/* What the O Level and A Level lessons add to olym.js and explain.js: KaTeX formulas with named parts,
   exam questions, worked solutions with their marks, graphs whose curves move, and the title page. */
(() => {
  const { go: ease, set, add, clamp, at } = window.L;
  window.KINDS = { hook: ["Why this matters", "#c8381a"], idea: ["The idea", "#1f5fa8"], show: ["See it move", "#1f5fa8"], rule: ["The rule", "#1f5fa8"], ex: ["Worked example", "#2f7a3b"], exam: ["Exam question", "#9a6700"], trap: ["Where marks are lost", "#7a4a9c"], recap: ["Remember this", "#1f5fa8"] };
  const THEME = { OM: "#1f5fa8", OA: "#b4561d", OP: "#2f7a3b", AM: "#8f2d4f", AP: "#5a3f9a" };
  window.r = String.raw;
  const cache = {};
  window.TEX = (s) => (cache[s] ||= katex.renderToString(s, { trust: true, strict: false, throwOnError: true, macros: { "\\p": "\\htmlClass{p-#1}{#2}", "\\d": "\\mathrm{d}", "\\dd": "\\frac{\\mathrm{d}#1}{\\mathrm{d}#2}", "\\u": "\\,\\mathrm{#1}", "\\v": "\\mathbf{#1}", "\\vv": "\\overrightarrow{#1}", "\\col": "\\begin{pmatrix}#1\\end{pmatrix}", "\\so": "\\Rightarrow\\;", "\\E": "\\mathrm{E}", "\\P": "\\mathrm{P}", "\\Var": "\\mathrm{Var}" } }));
  const colr = (c) => ({ r: "#c8381a", b: "#1f5fa8", g: "#9a6700", e: "#2f7a3b", p: "#7a4a9c", q: "#6b6860", k: "#22252b", o: "#d9702b", w: "#ffffff" })[c] || c;
  // What the words or the formula of a text node cover, measured from its place.
  const rectOf = (els) => { const B = document.getElementById("art").getBoundingClientRect(), rs = els.map((e) => e.getBoundingClientRect()).filter((q) => q.width); const l = Math.min(...rs.map((q) => q.left)) - B.left, rr = Math.max(...rs.map((q) => q.right)) - B.left, t = Math.min(...rs.map((q) => q.top)) - B.top, b = Math.max(...rs.map((q) => q.bottom)) - B.top; return { l, r: rr, t, b, x: (l + rr) / 2, y: (t + b) / 2, w: rr - l, h: b - t }; };
  const base = window.KIT;
  window.KIT = (s, k) => {
    const { R, parent, node, G, update, col } = k, region = s.field;
    base(s, k); s.bar_field = s.field; s.field = region; // s.field: crosses or dots of a field through the page; s.bar_field: lines round a bar magnet
    s.now = () => window.K.now();
    // A value that changes: s.val(1, ["a", 0.8, 5], ...) goes to 5 in 0.8 s from moment a. Call it to read it.
    s.val = (first, ...keys) => { const K = keys.map(([r, d, v]) => [R(r), d, v]); return () => K.reduce((v, [r, d, to]) => v + (to - v) * ease(r, d), first); };
    s.size = (n) => { const e = n.d.firstChild; e.style.whiteSpace ||= ""; return e.getBoundingClientRect(); };
    // A formula in TeX. \p{name}{...} names a part: n.hl(name, moment, colour, off), n.show(name, moment), n.note(name, words, moment).
    s.f = (x, y, tex, size = 84, o = {}) => {
      const n = s.t(x, y, `$\\displaystyle ${tex}$`, size, o), els = (p) => { const e = [...n.d.querySelectorAll(`.p-${p}`)]; if (!e.length) throw new Error(`No part ${p} in ${tex}`); return e; };
      const paint = (e, key, v) => { if ((e.__c ||= {})[key] !== v) { e.__c[key] = v; e.style[key] = v; } };
      n.hl = (ps, ref, c = "r", off) => { const a = R(ref), b = off === undefined ? 1e9 : R(off); ps.split(" ").forEach((p) => { const e = els(p); (e[0].__h ||= []).push([a, b, colr(c)]); if (e[0].__h.length === 1) n.draws.push((t) => { let q = ""; for (const [u, v, w] of e[0].__h) if (t >= u && t < v) q = w; e.forEach((z) => paint(z, "color", q)); }); }); return n; };
      n.show = (ps, ref) => { ps.split(" ").forEach((p) => { const e = els(p), a = R(ref); n.draws.push(() => { const v = ease(a, 0.4).toFixed(3); e.forEach((z) => paint(z, "opacity", v)); }); }); return n; };
      n.rect = (p) => { const q = rectOf(p ? els(p) : [n.d.firstChild]); return { ...q, l: q.l + n.x, r: q.r + n.x, x: q.x + n.x, t: q.t + n.y, b: q.b + n.y, y: q.y + n.y }; };
      // Words with a line to a part. o: up, dx, dy, c, size, out
      n.note = (p, str, ref, q = {}) => { const e = n.rect(p), c = q.c || "r", up = q.up, X = e.x + (q.dx || 0), z = q.size || 48, Y = up ? e.t - (q.dy || 90) : e.b + (q.dy || 90); const l = s.ln(`M${e.l} ${up ? e.t - 6 : e.b + 6}H${e.r}M${e.x} ${up ? e.t - 6 : e.b + 6}L${X} ${up ? Y + z * 0.62 : Y - z * 0.55}`, c, 5).in(ref, "fade"), w = s.t(X, Y, str, z, { c, w: q.w || 700 }).in(ref); if (q.out) { l.out(q.out); w.out(q.out); } n.hl(p, ref, c, q.out); return n; };
      return n;
    };
    // Axes: s.ax({ x: [from, to, step], y: [...], box: [left, top, width, height], names: ["x", "y"], ticks: false })
    s.ax = ({ x: [x0, x1, xs], y: [y0, y1, ys], box: [l, t, w, h], names = ["x", "y"], ticks = true, grid = true, size = 38, in: when = 0.2, out, every = 1, eq = false }) => {
      if (window.META.z.q && t < s.top + 64) { h -= s.top + 64 - t; t = s.top + 64; } // stay clear of the question
      if (eq) { const u = Math.min(w / (x1 - x0), h / (y1 - y0)); l += (w - u * (x1 - x0)) / 2; w = u * (x1 - x0); t += (h - u * (y1 - y0)) / 2; h = u * (y1 - y0); } // the same scale on both axes
      const X = (v) => l + ((v - x0) / (x1 - x0)) * w, Y = (v) => t + h - ((v - y0) / (y1 - y0)) * h, ax = Math.min(x1, Math.max(0, x0)), ay = Math.min(y1, Math.max(0, y0)), f = (v) => String(+v.toFixed(4)).replace("-", "−");
      const P = s.g(0, 0, (g) => {
        const C = "#d9d1c0"; if (xs && grid) for (let i = Math.ceil(x0 / xs - 1e-9); i * xs <= x1 + 1e-9; i++) g.ln([[X(i * xs), t], [X(i * xs), t + h]], C, 3); if (ys && grid) for (let i = Math.ceil(y0 / ys - 1e-9); i * ys <= y1 + 1e-9; i++) g.ln([[l, Y(i * ys)], [l + w, Y(i * ys)]], C, 3);
        g.arr(l - 6, Y(ay), l + w + 34, Y(ay), "ink", 6); g.arr(X(ax), t + h + 6, X(ax), t - 34, "ink", 6);
        if (xs && ticks) for (let i = Math.ceil(x0 / xs - 1e-9); i * xs <= x1 + 1e-9; i++) if ((Math.abs(i * xs - ax) > 1e-9 || y0 >= 0) && i % every === 0) g.t(X(i * xs), Y(ay) + size * 0.85, f(i * xs), size, { c: "q", w: 200 }); if (ys && ticks) for (let i = Math.ceil(y0 / ys - 1e-9); i * ys <= y1 + 1e-9; i++) if (Math.abs(i * ys - ay) > 1e-9 && i % every === 0) g.t(X(ax) - 16, Y(i * ys), f(i * ys), size, { c: "q", w: 200, a: "right" });
        if (names[0]) g.t(l + w + 40, Y(ay) - (names[0].length < 4 ? -8 : 46), names[0], size + 8, { a: names[0].length < 4 ? "left" : "right", w: 700 }); if (names[1]) g.t(X(ax) + (names[1].length < 4 ? 0 : -30), t - 62, names[1], size + 8, { a: names[1].length < 4 ? "center" : "left", w: 700 });
      }); P.in(when, "fade"); if (out) P.out(out);
      const path = (u, a = x0, b = x1, N = 180) => { let d = "", pen = false; if (b - a < 1e-6) return ""; const e = 1e-6 * (y1 - y0); for (let i = 0; i <= N; i++) { const v = a + ((b - a) * i) / N, q = u(v); if (!isFinite(q) || q < y0 - e || q > y1 + e) { pen = false; continue; } d += `${pen ? "L" : "M"}${X(v).toFixed(1)} ${Y(q).toFixed(1)}`; pen = true; } return d || "M-9 -9"; };
      const many = (n) => { if (out) n.out(out); return n; };
      return Object.assign(P, { X, Y, path,
        // a circle with centre (a, b) and radius r
        circ: (a, b, r, c = "b", q = 9) => many(s.ring(X(a), Y(b), X(r) - X(0), Y(0) - Y(r), c, q)),
        // the square corner at point p between the directions to a and b
        corner: (p, a, b, k = 26, c = "ink") => { const u = [a, b].map((z) => { const d = [X(z[0]) - X(p[0]), Y(z[1]) - Y(p[1])], L = Math.hypot(...d); return [(d[0] * k) / L, (d[1] * k) / L]; }), O = [X(p[0]), Y(p[1])]; return many(s.ln([[O[0] + u[0][0], O[1] + u[0][1]], [O[0] + u[0][0] + u[1][0], O[1] + u[0][1] + u[1][1]], [O[0] + u[1][0], O[1] + u[1][1]]], c, 5)); },
        curve: (u, c = "r", { a, b, w: q = 9, dash } = {}) => many(s.ln(path(u, a, b), c, q, { dash })),
        // a curve that changes: u(x) may read s.val values; a and b may be functions
        live: (u, c = "r", { a, b, w: q = 9 } = {}) => { const n = many(s.ln("M0 0", c, q)); n.pen = 0; set(n.l, { "stroke-dasharray": "none" }); n.draws.push(() => n.d(path(u, typeof a === "function" ? a() : a, typeof b === "function" ? b() : b))); n.in0 = n.in; n.in = (r) => n.in0(r, "fade"); return n; },
        area: (u, a, b, c = "g", o = 0.32, low = () => ay) => { const n = many(s.ln("M0 0", "none", 1, { fill: c, o })); n.pen = 0; const lim = (v) => Math.min(y1, Math.max(y0, v)); n.draws.push(() => { const A = typeof a === "function" ? a() : a, B = typeof b === "function" ? b() : b; let d = "", e = ""; for (let i = 0; i <= 90; i++) { const v = A + ((B - A) * i) / 90; d += `${i ? "L" : "M"}${X(v).toFixed(1)} ${Y(lim(u(v))).toFixed(1)}`; e = `L${X(v).toFixed(1)} ${Y(lim(low(v))).toFixed(1)}` + e; } n.d(d + e + "Z"); }); n.in0 = n.in; n.in = (r) => n.in0(r, "fade"); return n; },
        pt: (a, b, c = "r", q = 14, o) => many(s.dot(X(a), Y(b), q, c, o)), run: (u, c = "r", q = 15) => many(s.dot(0, 0, q, c, { st: "ink", sw: 4 })).fn((v) => { const [a, b] = u(); v.x = X(a); v.y = Y(b); }),
        seg: (p, c = "q", q = 6, o) => many(s.ln(p.map(([a, b]) => [X(a), Y(b)]), c, q, o)), vec: (a, b, c, d, k = "r", q = 11) => many(s.arr(X(a), Y(b), X(c), Y(d), k, q)), t: (a, b, str, z = 44, o = {}) => many(s.t(X(a) + (o.dx || 0), Y(b) + (o.dy || 0), str, z, o)),
      });
    };
    // A line that moves: f() gives [x1, y1, x2, y2].
    s.seg = (f, c = "k", w = 8, o = {}) => { const n = s.ln([[0, 0], [1, 1]], c, w, { dash: o.dash || "none" }); n.draws.push(() => { const [a, b, p, q] = f(); n.d(`M${a.toFixed(1)} ${b.toFixed(1)}L${p.toFixed(1)} ${q.toFixed(1)}`); }); return n; };
    // A path that changes: f(t) gives the SVG path.
    s.path = (f, c = "k", w = 8, o = {}) => { const n = s.ln("M0 0", c, w, { ...o, dash: "none" }); n.draws.push((t) => n.d(f(t))); n.pen = null; n.in0 = n.in; n.in = (r) => n.in0(r, "fade"); return n; };
    // The path of an arc about C with radius r from angle a to b (degrees); far = true gives the whole sector.
    s.arcd = (C, r, a, b, far) => { const p = s.on(C, r, a), q = s.on(C, r, b), z = (v) => v.map((k) => k.toFixed(1)).join(" "); return `${far ? `M${z(C)}L` : "M"}${z(p)}A${r} ${r} 0 ${Math.abs(b - a) > 180 ? 1 : 0} ${b > a ? 0 : 1} ${z(q)}${far ? "Z" : ""}`; };
    // An arrow that moves: f() gives [x1, y1, x2, y2].
    s.vec = (f, c = "r", w = 13) => { const n = s.arr(0, 0, 1, 1, c, w); n.draws.push(() => { n.to = f(); }); const pen = n.pen; n.pen = (q) => { n.to = f(); pen(q); }; n.in0 = n.in; n.in = (r) => n.in0(r, "fade"); return n; };
    // A white card with words or a table in it; h is how high it came out.
    s.card = (x, y, w, str, { c = "b", size = 52, a = "left", head } = {}) => s.g(x, y, (g, n) => { const t = g.t(a === "left" ? -w / 2 + 44 : 0, 0, str, size, { a, w: w - 88, lh: 1.24 }), h = t.d.firstChild.getBoundingClientRect().height + (head ? 118 : 56); g.box(0, 0, w, h, "#fffdf7", { st: "rule", r: 20, sw: 4 }); g.box(-w / 2 + 7, 0, 14, h, c, { r: 7 }); if (head) { t.y += 34; g.t(-w / 2 + 44, -h / 2 + 46, head, size * 0.82, { a: "left", c, w: w - 88 }); } t.e.parentNode.appendChild(t.e); n.h = h; });
    // A tree of chances: s.tree(x, y, [[word, p, [[word, p, ref2], ...], ref], ...]) two steps.
    s.tree = (x, y, list, { dx = 330, dy = 210, size = 50, end } = {}) => { const N = list.reduce((q, l) => q + (l[2]?.length || 1), 0); let k = 0; const Yk = (i) => y + (i - (N - 1) / 2) * dy, arm = (x1, y1, x2, y2, p, w, ref) => { s.ln([[x1, y1], [x2, y2]], "k", 6).in(ref); s.t((x1 + x2) / 2 - 6, (y1 + y2) / 2 + (y2 < y1 ? -38 : 38), p, size, { c: "b", w: 300 }).in(`${ref}+0.3`); s.t(x2 + 22, y2, w, size, { a: "left", w: 300 }).in(ref); }; list.forEach(([w, p, sub, ref]) => { const m = sub?.length || 1, Y = Yk(k + (m - 1) / 2), wd = 40 + w.replace(/\{\w+:|\}/g, "").length * size * 0.5; arm(x, y, x + dx, Y, p, w, ref); (sub || []).forEach(([w2, p2, r2, e, r3]) => { const Y2 = Yk(k++); arm(x + dx + wd, Y, x + 2 * dx + wd, Y2, p2, w2, r2 || ref); if (e) s.t(x + 2 * dx + wd + 60 + w2.length * size * 0.5, Y2, e, size, { a: "left", w: 900 }).in(r3 || r2); }); if (!sub) k++; }); };
  };

  // Lays out what a scene lists: q (a question with its marks), work (lines of a solution), points, wrong and right; then its own draw.
  window.AUTO = (s, z) => {
    s.top = 150; s.left = 110;
    if (z.q) {
      const w = 1800, y0 = 124, c = s.g(960, 0, (g, n) => { let tw = w - 100; const mk = 60 + 21 * String(z.marks || "").length, put = () => g.t(-w / 2 + 50, 0, z.q, z.qsize || 50, { a: "left", w: tw, lh: 1.26 }); let t = put(); if (z.marks) { const R = document.createRange(); R.selectNodeContents(t.d.firstChild); const q = [...R.getClientRects()], k = t.d.getBoundingClientRect().width / tw, bot = Math.max(...q.map((b) => b.bottom)), left = t.d.getBoundingClientRect().left; if (Math.max(...q.filter((b) => b.bottom > bot - 34 * k).map((b) => b.right)) > left + (w - 90 - mk) * k) { t.e.remove(); tw = w - Math.max(250, 70 + mk); t = put(); } } /* the marks stand beside the last line: narrower only if that line is long */ const h = Math.max(104, t.d.firstChild.getBoundingClientRect().height + 44); g.box(0, 0, w, h, "#fffdf7", { st: "rule", r: 18, sw: 4 }); g.box(-w / 2 + 7, 0, 14, h, z.k === "exam" ? "#e2a413" : "e", { r: 7 }); if (z.marks) g.t(w / 2 - 30, h / 2 - 44, `[${z.marks}]`, 52, { w: 400, a: "right" }); t.e.parentNode.appendChild(t.e); n.y = y0 + h / 2; n.h = h; });
      c.in(z.qin ?? 0.2, "up"); s.top = y0 + c.h + 40;
    }
    if (z.work) {
      const o = { x: 110, w: z.draw ? 1020 : 1540, size: 68, gap: 24, low: 1024, ...z.lay }, top = (o.top ?? s.top) - 6, shifts = [], rows = []; let y = top, S = 0;
      const scroll = () => shifts.reduce((q, [r, d]) => q + d * ease(r, 0.6), 0);
      z.work.forEach(([ref, str, mark, note], i) => {
        const ans = str[0] === "!", b = ans ? str.slice(1) : str, n = s.t(o.x + (ans ? 18 : 0), 0, b[0] === "#" ? b.slice(1).trim() : `$\\displaystyle ${b}$`, b[0] === "#" ? o.size * (ans ? 0.92 : 0.84) : o.size, { a: "left", w: o.w, lh: 1.2 }), e = n.d.firstChild; if (ans) e.style.cssText += ";background:#fbe9b7;border-radius:.2em;padding:.06em .3em .08em;margin-left:-.3em";
        const room = o.w - (mark && z.draw ? 100 : 0) - (ans ? 18 : 0), was = e.style.whiteSpace; if (b[0] !== "#") { e.style.whiteSpace = "nowrap"; const wd = e.getBoundingClientRect().width; if (wd > room) n.d.style.fontSize = `${(b[0] === "#" ? 1 : o.size) * room / wd}px`; e.style.whiteSpace = was; }
        const q = e.getBoundingClientRect(), h = Math.max(q.height, o.size * 1.15), Y = y + h / 2, r0 = s.at(ref); y += h + o.gap; n.y = Y; n.in(ref, "up");
        const need = Math.max(0, y - o.gap - o.low); if (need > S + 1) { shifts.push([r0 - 0.15, need - S]); S = need; }
        const put = [n]; if (note) put.push(s.t(o.x + q.width + 46, Y, note, 42, { a: "left", c: "q", w: 900 }).in(`${ref}+0.5`));
        if (mark) put.push(s.g(o.x + o.w - (z.draw ? 45 : -30), Y, (g) => { const m = mark[0], c = m === "M" ? "b" : m === "A" ? "e" : m === "B" ? "g" : "p", wd = 40 + mark.length * 25; g.box(0, 0, wd, 58, "#fffdf7", { st: c, r: 29, sw: 5 }); g.t(0, -2, mark, 38, { c, w: 300 }); }).in(`${ref}+0.7`));
        const next = z.work[i + 1] && s.at(z.work[i + 1][0]);
        put.forEach((p, j) => p.fn((v) => { const k = scroll(); v.y -= k; const up = Y - k - h / 2; if (up < top - 4) v.o *= clamp(1 - (top - 4 - up) / 36); if (next && j < 2 && !ans) v.o *= 1 - 0.38 * ease(next, 0.5); })); rows.push(n);
      });
      s.rows = rows; s.top2 = y;
    }
    if (z.points) { const o = { x: 230, size: 70, w: 1560, y: 0, ...z.lay }; const N = z.points.map(([ref, str, c]) => { const n = s.t(o.x, 0, str, o.size, { a: "left", w: o.w, lh: 1.25 }); return [n, Math.max(100, n.d.firstChild.getBoundingClientRect().height), ref, c]; }), H = N.reduce((q, n) => q + n[1], 0), gap = Math.min(70, (820 - H) / Math.max(1, N.length)); let y = o.y || 150 + Math.max(20, (860 - H - gap * (N.length - 1)) / 2); N.forEach(([n, h, ref, c], i) => { n.y = y + h / 2; n.in(ref); s.dot(o.x - 90, y + h / 2, 38, c || THEME[window.META.meta.course], { t: String(i + 1), size: 46 }).in(ref); y += h + gap; }); }
    if (z.wrong) [[z.wrong, 510, "r", "Wrong"], [z.right, 1410, "e", "Right"]].forEach(([[ref, ...l], x, c, name], j) => { const N = l.map((q) => s.t(x, 0, q[0] === "#" ? q.slice(1).trim() : `$\\displaystyle ${q}$`, z.size || 60, { w: 800 })), hs = N.map((n) => n.d.firstChild.getBoundingClientRect().height + 22), H = Math.max(z.panel || 340, hs.reduce((a, b) => a + b, 150)), y0 = z.panelY || 170; const b = s.box(x, y0 + H / 2, 860, H, j ? "#eef5ea" : "#fbeae5", { st: c, r: 24, sw: 6 }).in(ref, "fade"); N[0].e.parentNode.insertBefore(b.e, N[0].e); s.t(x, y0 + 50, name, 52, { c }).in(ref); (j ? s.yes : s.no)(x + 370, y0 + 56, 0.8).in(`${ref}+0.4`); let y = y0 + 105 + (H - 150 - hs.reduce((a, q) => a + q, 0)) / 2; N.forEach((n, i) => { n.y = y + hs[i] / 2; n.in(`${ref}+${i * 0.5}`); y += hs[i]; }); s.top = Math.max(s.top, y0 + H + 40); });
    // traps: [[moment, wrong, moment, right], ...] as rows of a red and a green box
    if (z.traps) z.traps.forEach(([m, a, k, b], i, l) => { const d = l.length > 3 ? 200 : 250, h = l.length > 3 ? 160 : 180, y = (l.length > 3 ? 250 : 290) + i * d, fit = (x, str, w, ref) => { const n = s.t(x, y, str[0] === "#" ? str.slice(1).trim() : `$\\displaystyle ${str}$`, z.size || 62, { w }), e = n.d.firstChild; if (str[0] !== "#") { e.style.whiteSpace = "nowrap"; const q = e.getBoundingClientRect().width; if (q > w) n.d.style.fontSize = `${((z.size || 62) * w) / q}px`; } n.in(ref); }; s.box(500, y, 800, h, "#fdeae6", { st: "r", r: 26 }).in(m, "fade"); fit(545, a, 670, m); s.no(160, y, 0.7).in(m); s.box(1420, y, 840, h, "#edf6ea", { st: "e", r: 26 }).in(k, "fade"); fit(1465, b, 710, k); s.yes(1060, y, 0.7).in(k); });
    z.draw?.(s);
    // The chapters at the foot of the page.
    const { i, list } = window.META, g = window.K.G(s.now && list[i].g), n = list.length, W = 1920 / n; g.dataset.fix = 1; for (let j = 0; j < n; j++) window.K.box(j * W + 3, 1070, W - 6, 6, j < i ? THEME[window.META.meta.course] : "#ddd4c1", g, 3); const me = window.K.box(i * W + 3, 1070, 0, 6, THEME[window.META.meta.course], g, 3), lines = z.n; list[i].update.push((t) => { let q = 0; for (let j = 1; j <= lines; j++) if (t >= s.at(`${j}`)) q = j; const wd = ((W - 6) * q) / lines; if (me.__w !== wd) { me.__w = wd; me.setAttribute("width", wd); } });
  };

  // The title page: course, unit, number, title and syllabus point, with a curve that draws itself.
  window.K.film = (name, draw) => {
    const K = window.K, m = window.CARD, c = THEME[m.course], g = K.G(), w = (x, y, s, z, f, a = "start", weight = 500) => add("text", { x, y, "text-anchor": a, class: "kid", style: `font-size:${z}px;fill:${f};font-weight:${weight}`, text: s }, g);
    K.box(0, 0, 1920, 1080, "#f4efe4", g, 0); K.squares(g); K.box(0, 0, 470, 1080, c, g, 0);
    w(235, 330, m.level, 74, "#fff", "middle"); w(235, 410, m.subject, 74, "#fff", "middle"); K.ln("M120 460H350", "#ffffff", 4, g); w(235, 600, m.num, 150, "#fff", "middle", 600); w(235, 980, m.code, 44, "#ffffffcc", "middle");
    w(560, 300, m.unit, 54, "#6b6860");
    const lines = [], cap = name.length > 40 ? 24 : 21; let cur = ""; name.split(" ").forEach((x) => { if ((cur + " " + x).trim().length > cap && cur) { lines.push(cur); cur = x; } else cur = (cur + " " + x).trim(); }); lines.push(cur);
    const z = lines.length > 2 ? 104 : Math.max(...lines.map((l) => l.length)) > 17 ? 124 : 146; lines.forEach((l, i) => w(554, 440 + i * z * 1.08, l, z, "#22252b"));
    const y0 = 440 + (lines.length - 1) * z * 1.08 + 70, rule = K.ln(`M560 ${y0}H1500`, c, 8, g, { pathLength: 1, "stroke-dasharray": 1 }), curve = K.ln("", c, 11, g), pt = K.dot(0, 0, 19, K.C.gold, g, { stroke: "#22252b", "stroke-width": 6 }); K.ln("M560 900H1840", "#22252b", 5, g);
    const F = /P$/.test(m.course) ? (x) => 900 - 105 * Math.sin((x - 560) / 70) * Math.exp(-(x - 560) / 1500) : (x) => 900 - 250 * (((x - 560) / 640 - 1) ** 2 * 0.95 - 0.1);
    let T = 0; K.now = () => T;
    K.pop = (ref, d = 0.5) => { const k = clamp((T - at(ref)) / d); return k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2; };
    K.hop = (ref, h = 60, d = 0.5) => { const k = clamp((T - at(ref)) / d); return -4 * h * k * (1 - k); };
    K.shake = (ref, a = 10, d = 0.8, f = 5) => { const k = (T - at(ref)) / d; return k < 0 || k > 1 ? 0 : a * (1 - k) ** 2 * Math.sin(k * d * f * 2 * Math.PI); };
    window.L.lesson((t) => { T = t; window.K.T = t; draw(t); const out = ease(2.05, 0.55); K.op(g, out < 1 ? 1 : 0); if (out < 1) { K.put(g, -1930 * out, 0); set(rule, { "stroke-dashoffset": 1 - ease(0.2, 0.8) }); const X = 560 + 1200 * ease(0.1, 1.9); let d = ""; for (let x = 560; x <= X; x += 6) d += `${d ? "L" : "M"}${x} ${F(x).toFixed(1)}`; set(curve, { d }); set(pt, { cx: X, cy: F(X) }); } });
  };
})();
