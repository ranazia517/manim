/* Scene kit of the statistics course, taken from papers-course.
   A lesson is a list of scenes; each scene has spoken lines and a draw(s) that places things once.
   Moments: "3" when the scene's third line starts, "3.end" when it ends, "a" at the word marked [a],
   each with + or - seconds; a number is seconds from the start of the scene.
   In formulas \p{name}{...} names a part, so that it can be coloured, hidden, boxed or explained. */
(() => {
  const NS = "http://www.w3.org/2000/svg", CUES = window.CUES, MARKS = window.MARKS;
  // Night colours. w is the fill of cards, l lines and frames, s soft fills, q quiet words.
  const COL = { r: "#ff6f61", b: "#58b2ff", g: "#ffc95c", o: "#ffae2b", e: "#46d58c", p: "#c394ff", q: "#9fb0c9", k: "#f3f6fb", w: "#14233d", l: "#33486b", s: "#1b2c4a", d: "#0b1526", n: "none" };
  const col = (c) => COL[c] || c;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, k) => a + (b - a) * k;
  const ease = (x) => (x < 0.5 ? 4 * x ** 3 : 1 - (2 - 2 * x) ** 3 / 2), over = (x) => { const c = 1.4; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), blend = (a, b, k) => (k <= 0 ? a : k >= 1 ? b : "#" + rgb(a).map((v, i) => Math.round(mix(v, rgb(b)[i], k)).toString(16).padStart(2, "0")).join(""));
  let now = 0, dirty = true;
  const put = (e, k, v) => { const c = (e.__c ||= {}); if (c[k] === v) return; c[k] = v; dirty = true; if (k === "html") e.innerHTML = v; else if (k in { opacity: 1, transform: 1, color: 1, display: 1, width: 1, background: 1 } && !(e instanceof SVGElement && k === "transform")) e.style[k] = v; else e.setAttribute(k, v); };
  const cue = (id) => { const c = CUES[id]; if (!c) throw new Error(`No line ${id}`); return c; };
  // The time of a moment in scene i.
  const time = (i, ref) => {
    if (typeof ref === "number") return cue(`s${i}l1`)[0] + ref;
    const m = /^(\w+?)(\.end)?((?:[+-]{1,2}[\d.]+)*)$/.exec(ref); if (!m) throw new Error(`Bad moment "${ref}"`);
    const d = (m[3].replace(/\+-|-\+/g, "-").match(/[+-][\d.]+/g) || []).reduce((q, v) => q + Number(v), 0);
    if (/^\d+$/.test(m[1])) return cue(`s${i}l${m[1]}`)[m[2] ? 1 : 0] + d;
    const k = MARKS[i]?.[m[1]]; if (!k) throw new Error(`Scene ${i} has no mark [${m[1]}]`);
    const [id, w, n] = k, hit = cue(id)[2].filter(([x]) => x === w)[n - 1]; if (!hit) throw new Error(`No word ${w} in ${id}`);
    return hit[1] + d;
  };
  const go = (t0, d = 0.5) => ease(clamp((now - t0) / d));
  const tex = (s, display = true) => katex.renderToString(s, { displayMode: display, trust: true, strict: false, throwOnError: true, macros: { "\\p": "\\htmlClass{p-#1}{#2}", "\\R": "\\mathbb{R}", "\\E": "\\mathbb{E}", "\\N": "\\mathcal{N}", "\\L": "\\mathcal{L}", "\\T": "^{\\top}", "\\argmax": "\\operatorname*{arg\\,max}", "\\argmin": "\\operatorname*{arg\\,min}", "\\softmax": "\\operatorname{softmax}", "\\KL": "D_{\\mathrm{KL}}", "\\d": "\\mathrm{d}", "\\norm": "\\lVert #1\\rVert", "\\ip": "\\langle #1\\rangle", "\\diag": "\\operatorname{diag}", "\\tr": "\\operatorname{tr}", "\\Var": "\\operatorname{Var}", "\\Cov": "\\operatorname{Cov}", "\\b": "\\boldsymbol{#1}", "\\one": "\\mathbf{1}" } });
  // Words: $tex$, {r:red words}, \n
  const words = (s) => String(s).replace(/\\\$/g, "\u0001").split(/(\$[^$]+\$)/).map((p) => (p[0] === "$" && p.length > 1 ? tex(p.slice(1, -1), false) : p.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/ {2,}/g, (g) => "\u00a0".repeat(g.length)).replace(/\n/g, "<br>").replace(/\{([a-z]):/g, (_, c) => (c === "i" ? "<i>" : `<span style="color:${col(c)}">`)).replace(/\}/g, "</span>"))).join("").replace(/<i>([^<]*)<\/span>/g, "<i>$1</i>").replace(/\u0001/g, "$");
  const svg = (tag, a, p) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); p.appendChild(e); return e; };
  const arrowD = (x1, y1, x2, y2, w) => { const L = Math.hypot(x2 - x1, y2 - y1); if (L < 1) return ""; const h = Math.min(w * 3.2, L * 0.6), c = (x2 - x1) / L, s = (y2 - y1) / L; return "M" + [[0, -w / 2], [L - h, -w / 2], [L - h, -w * 1.45], [L, 0], [L - h, w * 1.45], [L - h, w / 2], [0, w / 2]].map(([x, y]) => `${(x1 + x * c - y * s).toFixed(1)} ${(y1 + x * s + y * c).toFixed(1)}`).join("L") + "Z"; };
  const fmt = (v, n = 2) => { const s = (Math.abs(v) < 0.5 * 10 ** -n ? 0 : v).toFixed(n); return s.replace("-", "−"); };

  const scene = (i, root, ups) => {
    const art = svg("svg", { viewBox: "0 0 1920 1080" }, root), layer = document.createElement("div"); layer.className = "words"; root.appendChild(layer);
    const R = (r) => time(i, r), s = { R, col, fmt, mix, clamp, tex, words, L: Math.log, nodes: [], now: () => now };
    s.go = (ref, d) => go(R(ref), d); s.each = (f) => ups.push(f);
    // A value that changes: s.track(1, ["a", 0.8, 5], ...) goes to 5 in 0.8 s from moment a. Call it to read it.
    s.track = (first, ...keys) => { const K = keys.map(([r, d, v]) => [R(r), d, v]); return () => K.reduce((v, [r, d, to]) => (Array.isArray(to) ? to.map((z, q) => mix(v[q], z, go(r, d))) : mix(v, to, go(r, d))), first); };
    // A thing on the page.
    const node = (e, x, y, kind = "fade") => {
      const n = { e, x, y, s: 1, keys: [], fns: [], draws: [], kind }; s.nodes.push(n);
      const key = (f) => (ref, ...a) => { f(R(ref), ...a); return n; };
      n.in = (ref, k = n.kind, d = k === "draw" ? 0.8 : 0.45) => { n.i = [R(ref), k, d]; return n; };
      n.out = (ref, d = 0.35) => { n.u = [R(ref), d]; return n; };
      n.mv = key((r, X, Y, d = 0.8) => n.keys.push([r, d, { x: X, y: Y }])); n.sc = key((r, v, d = 0.6) => n.keys.push([r, d, { s: v }])); n.fd = key((r, v, d = 0.4) => n.keys.push([r, d, { o: v }]));
      n.pulse = key((r, k = 0.18) => n.fns.push((v) => { v.s *= 1 + k * Math.sin(Math.PI * clamp((now - r) / 0.6)); }));
      n.fn = (f) => { n.fns.push(f); return n; };
      n.at = () => n.v || { x, y, s: 1 };
      ups.push(() => {
        const v = { x: n.x, y: n.y, s: n.s, o: 1 };
        for (const [r, d, to] of n.keys) { const k = go(r, d); if (k) for (const p in to) v[p] = mix(v[p], to[p], k); }
        for (const f of n.fns) f(v, now);
        let k = 1;
        if (n.i) { const [r, kd, d] = n.i, q = clamp((now - r) / d); if (kd === "pop") { k = clamp(q * 3); v.s *= Math.max(0.01, over(q)); } else if (kd === "up") { k = ease(q); v.y += 24 * (1 - k); } else if (kd === "draw") k = now > r ? 1 : 0; else k = ease(q); }
        if (n.u) k *= 1 - go(...n.u);
        k *= v.o; n.v = v; n.k = k;
        put(e, "opacity", k.toFixed(3)); if (k < 0.002) { put(e, "display", "none"); return; }
        put(e, "display", "");
        const T = `${v.x.toFixed(1)}`, U = `${v.y.toFixed(1)}`, S = v.s.toFixed(4);
        put(e, "transform", e instanceof SVGElement ? `translate(${T} ${U}) scale(${S})` : `translate(${T}px, ${U}px) scale(${S})`);
        if (n.pen) n.pen(n.i && n.i[1] === "draw" ? go(n.i[0], n.i[2]) : 1);
        n.draws.forEach((f) => f());
      });
      return n;
    };
    const html = (cls, a) => { const e = document.createElement("div"), d = document.createElement("div"); e.className = `n ${cls} ${a === "l" ? "l" : a === "r" ? "rt" : ""}`; e.appendChild(d); layer.appendChild(e); return [e, d]; };
    // Text. o: c colour, a "l" / "r" anchor, w width to wrap at, b bold, i italic
    s.t = (x, y, str, size = 60, o = {}) => {
      const [e, d] = html(`${o.cls || "txt"}${o.w ? " wrap" : ""}`, o.a), n = node(e, x, y, o.kind || "up");
      d.style.cssText = `font-size:${size}px;color:${col(o.c || "k")};${o.w ? `width:${o.w}px;` : ""}${o.b ? "font-weight:600;" : ""}${o.i ? "font-style:italic;" : ""}${o.bg ? `background:${col(o.bg)};border-radius:.3em;padding:.05em .4em;` : ""}`;
      d.innerHTML = o.raw ? str : words(str); n.d = d;
      n.col = (ref, c, off) => { const r = R(ref), z = off && R(off); n.draws.push(() => { const k = go(r, 0.3) * (z ? 1 - go(z, 0.3) : 1); put(d, "color", blend(col(o.c || "k"), col(c), k)); }); return n; };
      return n;
    };
    // Text that changes: f() gives the words at this moment.
    s.num = (x, y, f, size = 60, o = {}) => { const n = s.t(x, y, "", size, o); n.draws.push(() => put(n.d, "html", words(f()))); return n; };
    // A formula. Its parts are named with \p{name}{...}.
    s.f = (x, y, str, size = 100, o = {}) => {
      const [e, d] = html("tex", o.a), n = node(e, x, y, o.kind || "up"), base = col(o.c || "k"); d.style.cssText = `font-size:${size}px;color:${base}`; d.innerHTML = tex(str); n.d = d; n.size = size;
      const parts = {}, get = (p) => { if (!parts[p]) { const els = [...d.querySelectorAll(`.p-${p}`)]; if (!els.length) throw new Error(`No part "${p}" in ${str}`); parts[p] = { els, cols: [], shows: [] }; } return parts[p]; };
      n.has = (p) => !!d.querySelector(`.p-${p}`);
      // The place of a part, in pixels from the formula's anchor.
      n.rect = (p) => { const B = e.getBoundingClientRect(), k = e.__k || 1; const rs = (p ? get(p).els : [d.querySelector(".katex-html")]).flatMap((q) => [...q.querySelectorAll("*")].filter((z) => z.childNodes.length && [...z.childNodes].some((c) => c.nodeType === 3 && c.data.trim() && c.data !== "\u200b")).concat(q.querySelector("*") ? [] : [q])).map((q) => { const g = document.createRange(); g.selectNodeContents(q); return g.getBoundingClientRect(); }).filter((r) => r.width); const l = Math.min(...rs.map((r) => r.left)), r = Math.max(...rs.map((z) => z.right)), t = Math.min(...rs.map((z) => z.top + z.height * 0.05)), b = Math.max(...rs.map((z) => z.bottom - z.height * 0.1)); return { l: l - B.left, r: r - B.left, t: t - B.top, b: b - B.top, x: (l + r) / 2 - B.left, y: (t + b) / 2 - B.top }; };
      let dims = [];
      n.hl = (p, ref, c = "r", off) => { p.split(" ").forEach((q) => get(q).cols.push([R(ref), col(c), off ? R(off) : 1e9])); return n; };
      // Fade everything but some parts, from a moment to another.
      n.only = (p, ref, off) => { const ps = p.split(" "); ps.forEach(get); dims.push([R(ref), off ? R(off) : 1e9, ps]); return n; };
      n.show = (p, ref, off) => { p.split(" ").forEach((q) => get(q).shows.push([R(ref), off ? R(off) : 1e9])); return n; };
      n.pulseP = (p, ref) => { const r = R(ref); n.draws.push(() => {}); return n.hl(p, ref); };
      n.draws.push(() => {
        const D = dims.reduce((k, [a, z]) => Math.max(k, go(a, 0.35) * (1 - go(z, 0.35))), 0); put(d, "color", blend(base, "#3d4f6e", D));
        for (const p in parts) {
          const q = parts[p]; let c = null, lit = 0;
          for (const [a, z, ps] of dims) if (ps.includes(p)) lit = Math.max(lit, go(a, 0.35) * (1 - go(z, 0.35)));
          if (lit) c = blend(blend(base, "#3d4f6e", D), base, lit);
          for (const [r, to, z] of q.cols) { const k = go(r, 0.3) * (1 - go(z, 0.3)); if (k) c = blend(c || (D ? blend(base, "#3d4f6e", D) : base), to, D && dims.some(([a, w, ps]) => now >= a && now < w && !ps.includes(p)) ? k * 0.25 : k); }
          for (const el of q.els) put(el, "color", c || "");
          if (q.shows.length) { let o = 0; for (const [a, z] of q.shows) o = Math.max(o, go(a, 0.4) * (1 - go(z, 0.35))); for (const el of q.els) put(el, "opacity", o.toFixed(3)); }
        }
      });
      // A note with a line to a part. o: up, dx, dy (distance), c, size, off, w
      n.note = (p, str2, ref, o2 = {}) => {
        const r = n.rect(p), up = o2.up, c = o2.c || "r", gap = o2.dy ?? 95, all = n.rect(), sz = o2.size || 50, lines = String(str2).split("\n").length, edge = up ? r.t : r.b, yy = (up ? Math.min(all.t, r.t) : Math.max(all.b, r.b)) + (up ? -1 : 1) * (gap + ((lines - 1) * sz * 1.2) / 2), X = x + r.x + (o2.dx || 0);
        const lb = s.t(X, y + yy, str2, sz, { c, w: o2.w }).in(ref); lb.fn((v) => { const q = n.at(); v.x += (q.x - x) + (r.x + (o2.dx || 0)) * (q.s - 1); v.y += (q.y - y) + yy * (q.s - 1); });
        const g = svg("g", {}, art), l = node(g, 0, 0, "fade"); l.in(ref); const pth = svg("path", { fill: "none", stroke: col(c), "stroke-width": 4, "stroke-linecap": "round" }, g);
        l.pen = () => { const q = n.at(), Z = (v) => q.x + v * q.s, W = (v) => q.y + v * q.s, e0 = W(edge) + (up ? -8 : 8), y1 = lb.at().y + (up ? 1 : -1) * (lines * sz * 0.6 + 4), xa = Z(r.x), xb = lb.at().x; put(pth, "d", `M${Z(r.l).toFixed(1)} ${e0.toFixed(1)}H${Z(r.r).toFixed(1)}M${xa.toFixed(1)} ${e0.toFixed(1)}C${xa.toFixed(1)} ${mix(e0, y1, 0.6).toFixed(1)} ${xb.toFixed(1)} ${mix(e0, y1, 0.4).toFixed(1)} ${xb.toFixed(1)} ${y1.toFixed(1)}`); };
        if (o2.off) { lb.out(o2.off); l.out(o2.off); } if (o2.hl !== false) n.hl(p, ref, c, o2.off); n.last = lb;
        return n;
      };
      n.box = (p, ref, c = "o", off) => { const r = n.rect(p), g = svg("g", {}, art), l = node(g, 0, 0, "fade"), b = svg("rect", { rx: 14, fill: col(c), "fill-opacity": 0.28 }, g); l.in(ref); if (off) l.out(off); l.pen = () => { const q = n.at(); put(b, "x", (q.x + (r.l - 14) * q.s).toFixed(1)); put(b, "y", (q.y + (r.t - 12) * q.s).toFixed(1)); put(b, "width", ((r.r - r.l + 28) * q.s).toFixed(1)); put(b, "height", ((r.b - r.t + 24) * q.s).toFixed(1)); }; return n; };
      return n;
    };
    // Several formulas one after another in the same place: [[moment, tex], ...]; or below each other.
    s.swap = (x, y, list, size = 100, o = {}) => list.map(([r, str, sz], q) => { const n = s.f(x, y, str, sz || size, { ...o, kind: "fade" }).in(r); if (list[q + 1]) n.out(`${list[q + 1][0]}`, 0.25); return n; });
    s.steps = (x, y, list, { size = 80, gap = 130, a, c } = {}) => list.map(([r, str, sz], q) => s.f(x, y + q * gap, str, sz || size, { a, c }).in(r));
    // The reading line: [[words, moment, part, colour], ...]; lights up the parts of formula f as they are read.
    s.read = (y, f, list, size = 62, o = {}) => { const n = s.t(o.x || 960, y, list.map(([w], q) => `<span class="rd${q}">${words(w)}</span>`).join(" "), size, { raw: true, w: o.w || 1560, i: true }); const e = list.map((_, q) => n.d.querySelector(`.rd${q}`)), rs = list.map(([, r]) => R(r)); n.draws.push(() => e.forEach((z, q) => { put(z, "opacity", (0.16 + 0.84 * go(rs[q], 0.25)).toFixed(3)); put(z, "color", list[q][3] ? blend(COL.k, col(list[q][3]), go(rs[q], 0.25)) : ""); })); list.forEach(([, r, p, c]) => p && f.hl(p, r, c || "r")); n.in(o.in ?? list[0][1] + (typeof list[0][1] === "string" && !/[+-]/.test(list[0][1]) ? "-0.3" : ""), "fade"); return n; };
    // Shapes.
    const G = () => svg("g", {}, art);
    s.ln = (pts, c = "k", w = 6, o = {}) => { const g = G(), n = node(g, 0, 0, "draw"), p = svg("path", { d: typeof pts === "string" ? pts : "M" + pts.map((q) => q.join(" ")).join("L") + (o.close ? "Z" : ""), fill: o.fill ? col(o.fill) : "none", "fill-opacity": o.o ?? 0.25, stroke: col(c), "stroke-width": w, "stroke-linecap": o.cap || "round", "stroke-linejoin": "round", ...(o.dash ? { "stroke-dasharray": o.dash } : { pathLength: 1, "stroke-dasharray": "1 2" }) }, g); n.p = p; n.pen = (k) => (o.dash ? put(p, "stroke-opacity", k.toFixed(3)) : put(p, "stroke-dashoffset", (1 - k).toFixed(4))); n.d = (v) => put(p, "d", v); return n; };
    s.arr = (x1, y1, x2, y2, c = "r", w = 12) => { const g = G(), n = node(g, 0, 0, "draw"), p = svg("path", { fill: col(c) }, g); n.to = [x1, y1, x2, y2]; n.pen = (k) => { const [a, b, q, z] = n.to; put(p, "d", arrowD(a, b, mix(a, q, k), mix(b, z, k), w)); }; return n; };
    // A curved arrow; bend in pixels to the side.
    s.bend = (x1, y1, x2, y2, bend = 80, c = "q", w = 6) => { const L = Math.hypot(x2 - x1, y2 - y1), mx = (x1 + x2) / 2 - ((y2 - y1) / L) * bend, my = (y1 + y2) / 2 + ((x2 - x1) / L) * bend, a = Math.atan2(y2 - my, x2 - mx), h = w * 3.4, n = s.ln(`M${x1} ${y1}Q${mx} ${my} ${x2} ${y2}`, c, w), H = svg("path", { fill: "none", stroke: col(c), "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", d: `M${x2 - h * Math.cos(a - 0.5)} ${y2 - h * Math.sin(a - 0.5)}L${x2} ${y2}L${x2 - h * Math.cos(a + 0.5)} ${y2 - h * Math.sin(a + 0.5)}` }, n.e), pen = n.pen; n.pen = (k) => { pen(k); put(H, "opacity", k > 0.95 ? 1 : 0); }; return n; };
    s.box = (x, y, w, h, c = "b", o = {}) => { const g = G(), n = node(g, x, y, "pop"); n.b = svg("rect", { x: -w / 2, y: -h / 2, width: w, height: h, rx: o.r ?? 14, fill: col(o.fill || c), "fill-opacity": o.o ?? (o.fill ? 1 : 0.14), stroke: col(o.st || c), "stroke-width": o.sw ?? 5 }, g); if (o.t !== undefined) { n.l = s.t(x, y, o.t, o.size || Math.min(60, h * 0.5), { c: o.tc || c, kind: "pop", w: o.tw }); link(n, n.l); } return n; };
    s.dot = (x, y, r = 16, c = "r", o = {}) => { const g = G(), n = node(g, x, y, "pop"); n.b = svg("circle", { r, fill: col(o.fill || c), "fill-opacity": o.o ?? 1, stroke: col(o.st || "n"), "stroke-width": o.sw ?? 5 }, g); if (o.t !== undefined) { n.l = s.t(x, y, o.t, o.size || r, { c: o.tc || "w", kind: "pop" }); link(n, n.l); } return n; };
    // A label that follows its shape.
    const link = (n, l) => { l.tied = 1; l.fns.push((v) => { const q = n.v || { x: n.x, y: n.y, s: 1 }; v.x = q.x; v.y = q.y; v.s = q.s; }); ups.push(() => put(l.e, "opacity", (n.k ?? 1).toFixed(3))); };
    s.link = link;
    // Axes: s.plane({ x: [0, 5], y: [0, 3], box: [l, t, w, h], step: [1, 1], ticks: true, names: ["x", "y"] })
    s.plane = (o) => {
      const [x0, x1] = o.x, [y0, y1] = o.y, [l, t, w, h] = o.box, P = { X: (x) => l + ((x - x0) / (x1 - x0)) * w, Y: (y) => t + h - ((y - y0) / (y1 - y0)) * h, max: y1, all: [] }, g = G(), n = node(g, 0, 0, "fade"), ax = clamp(0, x0, x1), ay = clamp(0, y0, y1); P.n = n; P.all.push(n);
      const rule = (a, main) => svg("line", { ...a, stroke: main ? COL.k : COL.l, "stroke-width": main ? 5 : 3, "stroke-linecap": "round" }, g), lab = (x, y, v, c = "q") => P.all.push(s.t(x, y, v, o.size || 40, { c, kind: "fade" }));
      if (o.step?.[0]) for (let k = Math.ceil(x0 / o.step[0] - 1e-9); k * o.step[0] <= x1 + 1e-9; k++) { const v = k * o.step[0]; if (o.grid !== false) rule({ x1: P.X(v), x2: P.X(v), y1: t, y2: t + h }); if (o.ticks) lab(P.X(v), P.Y(ay) + 40, "$" + +v.toFixed(3) + "$"); }
      if (o.step?.[1]) for (let k = Math.ceil(y0 / o.step[1] - 1e-9); k * o.step[1] <= y1 + 1e-9; k++) { const v = k * o.step[1]; if (o.grid !== false) rule({ y1: P.Y(v), y2: P.Y(v), x1: l, x2: l + w }); if (o.ticks && Math.abs(v - ay) > 1e-9) lab(P.X(ax) - 48, P.Y(v), "$" + +v.toFixed(3) + "$"); }
      if (!o.bare) { rule({ x1: l, x2: l + w, y1: P.Y(ay), y2: P.Y(ay) }, true); rule({ x1: P.X(ax), x2: P.X(ax), y1: t, y2: t + h }, true); }
      if (o.names?.[0]) lab(l + w + (o.nx || 0), P.Y(ay) + (o.ticks ? 92 : 50), o.names[0], "k"); if (o.names?.[1]) lab(P.X(ax) + (o.ny || 0), t - 38, o.names[1], "k");
      P.path = (f, a = x0, b = x1, N = 160) => { let d = "", pen = false; if (b - a < 1e-6) return ""; for (let k = 0; k <= N; k++) { const x = mix(a, b, k / N), y = f(x); if (!isFinite(y) || y < y0 - 1e-6 * (y1 - y0) || y > y1 + 1e-6 * (y1 - y0)) { pen = false; continue; } d += `${pen ? "L" : "M"}${P.X(x).toFixed(1)} ${P.Y(y).toFixed(1)}`; pen = true; } return d; };
      P.fill = (f, a, b, N = 120) => { if (b - a < 1e-6) return ""; let d = `M${P.X(a).toFixed(1)} ${P.Y(ay)}`; for (let k = 0; k <= N; k++) { const x = mix(a, b, k / N); d += `L${P.X(x).toFixed(1)} ${P.Y(clamp(f(x), y0, y1)).toFixed(1)}`; } return d + `L${P.X(b).toFixed(1)} ${P.Y(ay)}Z`; };
      P.fn = (f, c = "r", { a, b, w = 8, dash } = {}) => s.ln(P.path(f, a, b), c, w, { dash });
      // A graph that moves: f(x) may read tracks.
      P.live = (f, c = "r", { a, b, w = 8, N } = {}) => { const q = s.ln("", c, w); q.kind = "fade"; q.p.removeAttribute("stroke-dasharray"); q.p.removeAttribute("pathLength"); q.draws.push(() => q.d(P.path(f, a, b, N))); return q; };
      P.area = (f, a, b, c = "o", o = 0.4) => { const g = G(), q = node(g, 0, 0, "fade"), p = svg("path", { fill: col(c), "fill-opacity": o }, g); q.draws.push(() => put(p, "d", P.fill(f, typeof a === "function" ? a() : a, typeof b === "function" ? b() : b))); return q; };
      P.dot = (x, y, r = 15, c = "r", o) => s.dot(P.X(x), P.Y(y), r, c, o); P.t = (x, y, str, size, o) => s.t(P.X(x), P.Y(y), str, size, o);
      P.seg = (x1, y1, x2, y2, c = "q", w = 5, o) => s.ln([[P.X(x1), P.Y(y1)], [P.X(x2), P.Y(y2)]], c, w, o); P.vec = (x1, y1, x2, y2, c = "r", w = 12) => s.arr(P.X(x1), P.Y(y1), P.X(x2), P.Y(y2), c, w);
      // A dot whose place is given by f() = [x, y].
      P.run = (f, r = 16, c = "r") => { const q = s.dot(0, 0, r, c); q.fn((v) => { const [x, y] = f(); v.x = P.X(x); v.y = P.Y(y); }); return q; };
      P.in = (r) => { P.all.forEach((q) => q.in(r, "fade")); return P; }; P.out = (r) => { P.all.forEach((q) => q.out(r)); return P; };
      return P;
    };
    // A number line.
    s.line = (x0, x1, y, { l = 260, w = 1400, step = 1, ticks = true, size = 44, f } = {}) => { const X = (v) => l + ((v - x0) / (x1 - x0)) * w, g = G(), n = node(g, 0, 0, "fade"), all = [n]; svg("path", { d: `M${l - 30} ${y}H${l + w + 30}`, stroke: COL.k, "stroke-width": 5, "stroke-linecap": "round" }, g); for (let v = x0; v <= x1 + 1e-9; v += step) { svg("path", { d: `M${X(v)} ${y - 13}V${y + 13}`, stroke: COL.k, "stroke-width": 4 }, g); if (ticks) all.push(s.t(X(v), y + 52, `$${f ? f(v) : +v.toFixed(3)}$`, size, { c: "q", kind: "fade" })); } return { X, y, in: (r) => all.forEach((q) => q.in(r, "fade")), out: (r) => all.forEach((q) => q.out(r)) }; };
    // Bars: values v, bottom at y, first bar centred on x. n.to(moment, values) changes them.
    s.bars = (x, y, v, o = {}) => {
      const { w = 90, gap = 40, h = 300, c = "b", labels, dp = 2, size = 42, vals = true, max } = o, keys = [], n = { X: (k) => x + k * (w + gap) }, val = () => keys.reduce((a, [r, d, to]) => a.map((z, q) => mix(z, to[q], go(r, d))), v), all = [];
      v.forEach((_, k) => { const cc = Array.isArray(c) ? c[k] : c, g = G(), b = node(g, n.X(k), y, "fade"), r = svg("rect", { x: -w / 2, width: w, rx: 6, fill: col(cc) }, g); b.draws.push(() => { const z = val()[k] * h * (n.grow ? go(n.grow + k * 0.08, 0.6) : 1); put(r, "y", Math.min(0, -z).toFixed(1)); put(r, "height", Math.max(2, Math.abs(z)).toFixed(1)); }); all.push(b); if (vals) { const q = s.num(n.X(k), y, () => (o.f ? o.f(val()[k], k) : fmt(val()[k], dp)), size, { c: cc === "o" ? "g" : cc, kind: "fade" }); q.fn((z) => { const a = val()[k] * h; z.y = y - (a >= 0 ? a + size * 0.75 : a - size * 0.75); }); all.push(q); } if (labels) all.push(s.t(n.X(k), y + (o.ly || 42), labels[k], o.ls || size, { kind: "fade", c: "k" })); });
      const base = s.ln([[x - w / 2 - 25, y], [n.X(v.length - 1) + w / 2 + 25, y]], "k", 5); base.kind = "fade"; all.push(base);
      n.to = (r, to, d = 0.8) => { keys.push([R(r), d, to]); return n; }; n.in = (r) => { n.grow = R(r); all.forEach((q) => q.in(r, "fade", 0.3)); return n; }; n.out = (r) => { all.forEach((q) => q.out(r)); return n; }; n.val = val;
      return n;
    };
    // A matrix or vector of cells centred on x, y. o: cell [w, h], size, c, br (brackets), heat (colour by value), dp
    s.mat = (x, y, rows, o = {}) => {
      const [cw, ch] = o.cell || [110, 88], R0 = rows.length, C0 = rows[0].length, W = cw * C0, H = ch * R0, n = { x, y, W, H, cx: (j) => x - W / 2 + cw * (j + 0.5), cy: (k) => y - H / 2 + ch * (k + 0.5), all: [], cells: [] }, g = G(), base = node(g, 0, 0, "fade"), mx = Math.max(...rows.flat().map((v) => Math.abs(+v) || 0)); n.all.push(base);
      rows.forEach((r, k) => { n.cells[k] = []; r.forEach((v, j) => { if (o.heat) svg("rect", { x: n.cx(j) - cw / 2 + 3, y: n.cy(k) - ch / 2 + 3, width: cw - 6, height: ch - 6, rx: 8, fill: col(+v < 0 ? "b" : o.heat === true ? "r" : o.heat), "fill-opacity": (0.06 + 0.7 * Math.abs(+v || 0) / mx).toFixed(3) }, g); else if (o.grid) svg("rect", { x: n.cx(j) - cw / 2 + 3, y: n.cy(k) - ch / 2 + 3, width: cw - 6, height: ch - 6, rx: 8, fill: col(o.grid === true ? "s" : o.grid), "fill-opacity": o.grid === true ? 1 : 0.18 }, g); if (v === "" || v === null || o.vals === false) return; const q = s.t(n.cx(j), n.cy(k), typeof v === "number" ? `$${o.dp !== undefined ? v.toFixed(o.dp) : v}$` : v, o.size || 54, { c: o.c || "k", kind: "fade" }); n.cells[k][j] = q; n.all.push(q); }); });
      if (o.br !== false && !o.heat && !o.grid || o.br) { const a = x - W / 2 - 8, b = x + W / 2 + 8, t = y - H / 2 - 6, u = y + H / 2 + 6; svg("path", { d: `M${a + 18} ${t}H${a}V${u}H${a + 18}M${b - 18} ${t}H${b}V${u}H${b - 18}`, fill: "none", stroke: col(o.bc || "k"), "stroke-width": 6 }, g); }
      // Highlight: "r0" a row, "c1" a column, "0,1" a cell, "all".
      n.hl = (what, ref, c = "o", off) => { const m = /^(r|c)(\d+)$/.exec(what), [i0, j0] = what.split(",").map(Number), b = m ? (m[1] === "r" ? [x - W / 2, n.cy(+m[2]) - ch / 2, W, ch] : [n.cx(+m[2]) - cw / 2, y - H / 2, cw, H]) : what === "all" ? [x - W / 2, y - H / 2, W, H] : [n.cx(j0) - cw / 2, n.cy(i0) - ch / 2, cw, ch]; const q = node(G(), 0, 0, "fade"); svg("rect", { x: b[0], y: b[1], width: b[2], height: b[3], rx: 12, fill: col(c), "fill-opacity": 0.3, stroke: col(c), "stroke-width": 4 }, q.e); q.in(ref); if (off) q.out(off); return n; };
      n.show = (k, j, ref) => { n.cells[k][j].in(ref); n.late ||= new Set(); n.late.add(n.cells[k][j]); return n; };
      n.in = (r) => { n.all.forEach((q) => n.late?.has(q) || q.in(r, "fade")); return n; }; n.out = (r) => { n.all.forEach((q) => q.out(r)); return n; };
      return n;
    };
    // A table. rows of words; o: cw widths, rh, size, in: moments of the rows, head
    s.table = (x, y, rows, o = {}) => { const cw = o.cw || rows[0].map(() => 300), rh = o.rh || 92, W = cw.reduce((a, b) => a + b), H = rh * rows.length, L0 = x - W / 2, T0 = y - H / 2, all = []; rows.forEach((r, k) => { let cx = L0; const at = o.in?.[k]; const g = node(G(), 0, 0, "fade"); svg("path", { d: `M${L0} ${T0 + rh * (k + 1)}H${L0 + W}`, stroke: k === 0 && o.head !== false ? COL.k : COL.l, "stroke-width": k === 0 && o.head !== false ? 5 : 3 }, g.e); if (at !== undefined) g.in(at); all.push(g); r.forEach((v, j) => { const a = o.a?.[j] || "c", q = s.t(a === "l" ? cx + 16 : cx + cw[j] / 2, T0 + rh * (k + 0.5), v, o.size || 50, { a: a === "l" ? "l" : undefined, c: k === 0 && o.head !== false ? "q" : o.c?.[j] || "k", kind: "fade" }); if (at !== undefined) q.in(at); all.push(q); cx += cw[j]; }); }); return { in: (r) => all.forEach((q) => q.in(r, "fade")), out: (r) => all.forEach((q) => q.out(r)), y: (k) => T0 + rh * (k + 0.5), x: (j) => L0 + cw.slice(0, j).reduce((a, b) => a + b, 0) + cw[j] / 2, cw, L: L0, W, rh }; };
    // Lines of code: words or [words, moment]. {r:..} colours work.
    s.code = (x, y, list, size = 44, o = {}) => { const h = size * 1.55, all = [], W = o.w || Math.max(...list.map((l) => (Array.isArray(l) ? l[0] : l).replace(/\{[a-z]:|\}/g, "").length)) * size * 0.61 + 80, H = h * list.length + 50, b = s.box(x + W / 2 - 40, y + H / 2 - h / 2 - 25, W, H, "l", { fill: "#0d1a30", o: 1, r: 16, sw: 3 }); b.kind = "fade"; all.push(b); list.forEach((l, k) => { const [str, r] = Array.isArray(l) ? l : [l], q = s.t(x, y + k * h, str, size, { a: "l", cls: "code", kind: "fade" }); if (r !== undefined) { q.in(r); q.own = 1; } all.push(q); }); if (list.every((l) => Array.isArray(l) && l[1] !== undefined)) b.i = [Math.min(...list.map((l) => R(l[1]))) - 0.3, "fade", 0.45]; return { in: (r) => all.forEach((q) => q.own || q.in(r, "fade")), out: (r) => all.forEach((q) => q.out(r)), W, H }; };
    // A sheet of a paper: grey lines of words, with formulas or words set at given heights: [[y, "$tex$" or words, size], ...]
    s.sheet = (x, y, w, h, o = {}) => { const [e, d] = html("sheetn"), n = node(e, x, y, "up"); d.className = "sheet"; d.style.cssText = `width:${w}px;height:${h}px`; const inner = [`<div style="position:absolute;left:0;right:0;top:${o.ty || 34}px;text-align:center;font-size:${o.ts || 40}px;font-weight:500;line-height:1.1;padding:0 40px;white-space:normal">${words(o.title || "")}</div><div style="position:absolute;left:0;right:0;top:${(o.ty || 34) + (o.ts || 40) * (o.tl || 1) * 1.15 + 6}px;text-align:center;font-size:${(o.ts || 40) * 0.62}px;color:${COL.q}">${words(o.by || "")}</div>`]; const put0 = (o.body || []).map(([yy]) => yy); for (let z = (o.ty || 34) + (o.ts || 40) * (o.tl || 1) * 1.15 + 80, k = 0; z < (o.plain ? 0 : h - 40); z += 30, k++) { if ((o.body || []).some(([yy, , sz = 50, H = sz * 1.5]) => Math.abs(z - yy) < H / 2 + 14)) continue; inner.push(`<div style="position:absolute;left:50px;top:${z - 5}px;height:9px;border-radius:5px;background:#e6dfd0;width:${k % 6 === 5 ? (w - 100) * 0.55 : w - 100}px"></div>`); } (o.body || []).forEach(([yy, str, sz = 50]) => inner.push(`<div style="position:absolute;left:0;right:0;top:${yy}px;transform:translateY(-50%);text-align:center;font-size:${sz}px;white-space:nowrap">${words(str)}</div>`)); d.innerHTML = inner.join(""); return n; };
    // A small network: sizes of layers in a box.
    s.net = (sizes, [l, t, w, h], o = {}) => { const all = [], pos = sizes.map((m, k) => Array.from({ length: m }, (_, j) => [l + (w * k) / (sizes.length - 1), t + h / 2 + (j - (m - 1) / 2) * Math.min(o.gap || 110, h / m)])), g = node(G(), 0, 0, "fade"); pos.slice(1).forEach((q, k) => q.forEach((b) => pos[k].forEach((a) => svg("path", { d: `M${a.join(" ")}L${b.join(" ")}`, stroke: col(o.lc || "l"), "stroke-width": o.lw || 4 }, g.e)))); all.push(g); const dots = pos.map((q, k) => q.map(([x, y]) => { const e = s.dot(x, y, o.r || 26, (o.c || ["b", "o", "r"])[k % 3 === 0 && k ? 2 : Math.min(k, 2)] || "b", { st: "k", sw: 4 }); all.push(e); return e; })); return { pos, dots, in: (r) => all.forEach((q, k) => q.in(r, "fade")), out: (r) => all.forEach((q) => q.out(r)), all }; };
    // Many points at once: pts [[x, y], ...] in pixels.
    s.cloud = (pts, c = "b", r = 8, o = 0.6) => { const n = node(G(), 0, 0, "fade"); pts.forEach(([x, y]) => svg("circle", { cx: x.toFixed(1), cy: y.toFixed(1), r, fill: col(c), "fill-opacity": o }, n.e)); return n; };
    s.rng = (seed = 7) => { let a = seed; const u = () => { a = (a + 0x6d2b79f5) | 0; let v = Math.imul(a ^ (a >>> 15), 1 | a); v = (v + Math.imul(v ^ (v >>> 7), 61 | v)) ^ v; return ((v ^ (v >>> 14)) >>> 0) / 4294967296; }; u.g = () => Math.sqrt(-2 * Math.log(1 - u())) * Math.cos(2 * Math.PI * u()); return u; };
    s.bell = (x, m = 0, q = 1) => Math.exp(-0.5 * ((x - m) / q) ** 2) / (q * Math.sqrt(2 * Math.PI));
    s.brace = (x1, x2, y, str, c = "r", o = {}) => { const up = o.up ? -1 : 1, m = (x1 + x2) / 2, h = 26 * up, n = s.ln(`M${x1} ${y}q0 ${h / 2} ${20} ${h / 2}H${m - 20}q20 0 20 ${h / 2}q0 ${-h / 2} 20 ${-h / 2}H${x2 - 20}q20 0 20 ${-h / 2}`, c, 5); n.kind = "fade"; if (str) { n.l = s.t(m, y + up * (o.dy || 66), str, o.size || 48, { c }); const i0 = n.in, u0 = n.out; n.in = (r) => { i0(r, "fade"); n.l.in(r); return n; }; n.out = (r) => { u0(r); n.l.out(r); return n; }; } return n; };
    window.STATS?.(s, { svg, put, node, G, col, R, go, mix, clamp, COL });
    return s;
  };

  window.R = String.raw;
  // The path of an ellipse, for s.ln: circles of sets and so on.
  window.ring = (x, y, rx, ry = rx) => `M${x - rx} ${y}a${rx} ${ry} 0 1 0 ${2 * rx} 0a${rx} ${ry} 0 1 0 ${-2 * rx} 0`;
  window.film = (o) => {
    window.READY = (async () => {
      await Promise.all([...document.fonts].map((f) => f.load().catch(() => 0))); await document.fonts.ready;
      const root = document.getElementById("root"), S = [], N = o.scenes.length, first = (i) => cue(`s${i}l1`)[0];
      o.scenes.forEach((z, i) => { const d = document.createElement("div"); d.className = "scene"; d.dataset.scene = i; root.appendChild(d); const ups = [], s = scene(i, d, ups); try { z.draw(s); const t0 = i ? first(i) : 2, end = i < N - 1 ? first(i + 1) - 0.4 : t0; /* while nothing else is on the page, the scene's name is */ let at = t0; const say = (a, b) => { if (z.name && b > a + 0.9) { const big = s.motif && b > a + 2.2, fade = (v, now) => { v.o = Math.min(clamp((now - a) / 0.35), clamp((b + 0.1 - now) / 0.35)); }; s.t(960, big ? 300 : 480, z.name, 120, { c: "o", kind: "fade" }).in(0, "fade").fn(fade).i = null; if (big) s.motif(a, b, Math.round(parseFloat(o.id.split(".")[1]) + parseFloat(o.id) * 2 + i), fade); } }; const gaps = []; s.nodes.filter((n) => !n.tied && (n.i || n.e.innerHTML)).map((n) => [n.i ? n.i[0] : 0, n.u ? n.u[0] + n.u[1] : 1e9]).filter(([a, b]) => b > a).sort((p, q) => p[0] - q[0]).forEach(([a, b]) => { if (a > at + 0.9 && at < end) gaps.push([at === t0 ? t0 - 0.35 : at, a]); at = Math.max(at, b); }); if (end > at + 0.9) gaps.push([at, end + 0.3]); gaps.forEach((g) => say(...g)); } catch (e) { e.message = `scene ${i}: ${e.message}`; throw e; } S.push({ d, ups, a: i ? first(i) - 0.35 : 2.0, z: i < N - 1 ? first(i + 1) - 0.4 : 1e9 }); });
      const head = document.createElement("div"); head.className = "scene"; head.innerHTML = `<div class="n l"><div style="font-size:40px;color:${COL.q}">${o.id}&ensp;${words(o.title)}</div></div><div class="n"><div style="font-size:150px;color:${COL.r};font-weight:500">${o.id}</div></div><div class="n wrap"><div style="font-size:${o.title.length > 30 ? 104 : 124}px;width:1600px;line-height:1.05">${words(o.title)}</div></div><div class="n"><div style="font-size:46px;color:${COL.q}">${o.label}</div></div><div style="position:absolute;left:0;top:1070px;height:10px;background:${COL.o}"></div>`; root.appendChild(head);
      const [a, b, c, e, bar] = head.children; const place = (el, x, y) => put(el, "transform", `translate(${x}px, ${y}px)`); place(a, 70, 58);
      const render = (t) => {
        now = t; dirty = false; const k = go(1.85, 0.5), k0 = go(0.05, 0.5);
        for (const z of S) { const v = go(z.a, 0.35) * (1 - go(z.z, 0.35)); put(z.d, "opacity", v.toFixed(3)); put(z.d, "display", v > 0.002 ? "" : "none"); if (v > 0.002) z.ups.forEach((f) => f()); }
        put(a, "opacity", k.toFixed(3)); [b, c, e].forEach((q) => put(q, "opacity", (k0 * (1 - k)).toFixed(3))); place(b, 960, 330 - 30 * k); place(c, 960, 530 - 30 * k); place(e, 960, 730 - 30 * k); put(bar, "width", `${Math.floor((t / window.TOTAL) * 480) * 4}px`);
        return dirty;
      };
      render(0); S.forEach((z) => { z.d.style.display = "none"; });
      const clock = { now: 0, set time(v) { this.now = v; render(v); }, get time() { return this.now; } }, tl = gsap.timeline({ paused: true });
      tl.fromTo(clock, { time: 0 }, { time: window.TOTAL, duration: window.TOTAL, ease: "none" }, 0);
      window.seek = render; window.whenIs = time; window.__timelines = { main: tl }; render(0);
    })();
  };
})();
