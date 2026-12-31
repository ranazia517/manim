/* Scene kit, taken from the olympiad courses (olympiad-course/shared/olym.js), on top of lesson.js, kids.js and props.js.
   Changed here: $...$ is a KaTeX formula, and exam.js lays out questions and worked solutions (AUTO).
   A lesson is a list of scenes; each scene has spoken lines and a draw(s) that places things once.
   Things then move by themselves at moments of the scene:
     "3" when its third line starts, "3.end" when it ends, "a" at the word marked [a] in the lines,
     each with + or - seconds; a number is seconds from the start of the scene. */
(() => {
  const { at: when, go, add, set, clamp } = window.L, K = window.K, { C, G, put, op } = K;
  const COL = { r: "#c8381a", a: "#9a6700", b: "#1f5fa8", g: "#9a6700", e: "#2f7a3b", q: "#6b6860", w: "#ffffff", k: "#22252b", o: "#d9702b", p: "#7a4a9c" };
  Object.assign(C, { water: "#5aa9d6", orange: "#d9702b", purple: "#7a4a9c", paper: "#f4efe4", rule: "#d9d1c0", quiet: "#6b6860" });
  const col = (c) => COL[c] || C[c] || c;
  const TAGS = { puzzle: ["The puzzle", "#c8381a"], try: ["Try it", "#9a6700"], idea: ["The idea", "#1f5fa8"], solve: ["The solution", "#2f7a3b"], trap: ["The trap", "#7a4a9c"], more: ["One more", "#b4561d"], turn: ["Your turn", "#1f5fa8"], ...window.KINDS }; // KINDS and KIT: another series' own kinds of scene and drawings

  /* Text: {r:red} {b:} {g:} {e:green} {q:grey} {i:italic} {f:a|b} fraction, {s:lower index} {u:the same} {rt:root} {x:crossed out}
     {@a:shown at a}, x^2, x^{10}, ~x for an italic letter, \n for a new line. */
  const esc = (c) => (c === "<" ? "&lt;" : c === "&" ? "&amp;" : c === "\n" ? "<br>" : c);
  const parse = (str) => {
    let i = 0;
    const run = (stop) => {
      let out = "";
      while (i < str.length && !stop.includes(str[i])) {
        const c = str[i], m = c === "{" && /^\{(@[^:{}]+|[a-z]{1,2}):/.exec(str.slice(i));
        if (m) {
          i += m[0].length; const k = m[1], a = run(k === "f" ? "|}" : "}"); let b = "";
          if (k === "f") { i++; b = run("}"); }
          i++;
          out += k[0] === "@" ? `<span data-at="${k.slice(1)}">${a}</span>` : k === "f" ? `<span class="fr"><span>${a}</span><span>${b}</span></span>` : k === "s" || k === "u" ? `<sub>${a}</sub>` : k === "i" ? `<i>${a}</i>` : k === "rt" ? `<span class="rt"><svg viewBox="0 0 10 20" preserveAspectRatio="none"><path d="M.4 12.4L2.6 11L5.6 19L9.7 .5"/></svg>${a}</span>` : k === "x" ? `<s>${a}</s>` : `<span style="color:${COL[k]}">${a}</span>`;
        } else if (c === "$") { const j = str.indexOf("$", i + 1); out += window.TEX(str.slice(i + 1, j)); i = j + 1; }
        else if (c === "^" && str[i + 1] === "{") { i += 2; out += `<sup>${run("}")}</sup>`; i++; }
        else if (c === "^") { const e = /^\^([−-]?[A-Za-z0-9]+)/.exec(str.slice(i)); out += `<sup>${e[1]}</sup>`; i += e[0].length; }
        else if (c === "~") { out += `<i>${str[i + 1]}</i>`; i += 2; }
        else { out += esc(c); i++; }
      }
      return out;
    };
    return run("");
  };

  const builder = (R, parent, update) => {
    const s = { C, P: window.P, K, R };
    // A thing on the page: its place, and what happens to it when.
    const node = (e, x = 0, y = 0, kind = "pop") => {
      const n = { e, x, y, s: 1, a: 0, o: 1, keys: [], fns: [], draws: [] };
      if (parent.dataset.top && !e.dataset.fix) { n.group = parent.dataset.top === "g"; (R.first ||= []).push(n); }
      n.in = (ref, k = kind, d = 0.45) => { n.i = [R(ref), k, d]; return n; };
      n.out = (ref, d = 0.35) => { n.u = [R(ref), d]; return n; };
      const key = (p) => (ref, v, d = 0.7) => { n.keys.push([R(ref), d, { [p]: v }]); return n; };
      n.mv = (ref, X, Y, d = 0.8) => { n.keys.push([R(ref), d, { x: X, y: Y }]); return n; };
      n.sc = key("s"); n.rot = key("a"); n.fd = key("o");
      n.at = (S, a = 0) => { n.s = S; n.a = a; return n; };
      n.hop = (ref, h = 50, d = 0.5) => { const r = R(ref); n.fns.push((v) => { v.y += K.hop(r, h, d); }); return n; };
      n.shk = (ref, a = 14) => { const r = R(ref); n.fns.push((v) => { v.x += K.shake(r, a); }); return n; };
      n.pulse = (ref, k = 0.25) => { const r = R(ref); n.fns.push((v, t) => { const u = clamp((t - r) / 0.6); v.s *= 1 + k * Math.sin(Math.PI * u); }); return n; };
      n.fn = (f) => { n.fns.push(f); return n; };
      n.col = (ref, c, d = 0.4) => { (n.cols ||= []).push([R(ref), col(c), d]); return n; };
      update.push((t) => {
        const v = { x: n.x, y: n.y, s: n.s, a: n.a, o: n.o };
        for (const [r, d, to] of n.keys) { const k = go(r, d); if (k) for (const p in to) v[p] += (to[p] - v[p]) * k; }
        for (const f of n.fns) f(v, t);
        let k = 1;
        if (n.i) {
          const [r, kind, d] = n.i;
          if (kind === "pop") { k = t > r ? 1 : 0; v.s *= Math.max(0.001, K.pop(r, d)); }
          else if (kind === "up") { k = go(r, d); v.y += 26 * (1 - k); }
          else if (kind === "draw") { k = t > r ? 1 : 0; }
          else k = go(r, d);
        }
        if (n.u) k *= 1 - go(...n.u);
        k *= v.o;
        op(e, k);
        if (k <= 0.001) return;
        if (n.i?.[1] === "draw" || n.pen) { const q = n.i ? go(n.i[0], n.i[2]) : 1; n.pen?.(q); }
        put(e, v.x, v.y, v.s * (v.sx ?? 1), v.a, v.s * (v.sy ?? 1));
        if (n.cols && n.paint) { let c = null; for (const [r, to] of n.cols) if (t >= r) c = to; if (c !== n.now) { n.now = c; n.paint(c); } }
        n.draws.forEach((f) => f(t));
      });
      return n;
    };
    s.node = node; s.at = (ref) => R(ref); s.go = (ref, d) => go(R(ref), d); s.pop = (ref, d) => K.pop(R(ref), d); s.each = (f) => update.push(f);
    // Text, centred on x, y (or starting at x with a: "left"); w is where it wraps.
    s.t = (x, y, str, size = 64, o = {}) => {
      const g = G(parent), n = node(g, x, y, o.kind || "up"), w = o.w || 1700, H = 1000, a = o.a || "center";
      const f = add("foreignObject", { x: a === "left" ? 0 : a === "right" ? -w : -w / 2, y: -H / 2, width: w, height: H }, g);
      const d = document.createElement("div"); d.className = "tx"; d.style.cssText = `width:${w}px;height:${H}px;justify-content:${a === "left" ? "flex-start" : a === "right" ? "flex-end" : "center"};font-size:${size}px;color:${col(o.c || "k")};text-align:${a};line-height:${o.lh || 1.22}`;
      d.innerHTML = `<div${o.bg ? ` style="background:${col(o.bg)};border-radius:0.25em;padding:0 0.28em 0.04em"` : ""}>${parse(String(str))}</div>`; f.appendChild(d); n.d = d;
      const spans = [...d.querySelectorAll("[data-at]")].map((e) => [e, R(e.dataset.at)]);
      if (spans.length) n.draws.push(() => spans.forEach(([e, r]) => { e.style.opacity = go(r, 0.35).toFixed(3); }));
      n.paint = (c) => { d.style.color = c || col(o.c || "k"); };
      n.text = (v) => { const h = parse(String(v)); if (h !== n.h) { n.h = h; d.firstChild.innerHTML = h; } };
      return n;
    };
    // Text that changes: f(t) gives the words.
    s.num = (x, y, f, size = 64, o = {}) => { const n = s.t(x, y, "", size, o); const C = { ...COL }; n.draws.push((t) => { const D = { ...COL }; Object.assign(COL, C); n.text(f(t)); Object.assign(COL, D); }); return n; };
    // Lines of working, each [moment, words], one below the other.
    s.steps = (x, y, list, { size = 60, gap = 92, w = 900, a = "left", c } = {}) => list.map(([r, str, sz], i) => s.t(x, y + i * gap, str, sz || size, { w, a, c }).in(r));
    const label = (g, str, size, c, w = 900) => { if (str === undefined || str === "") return; const q = builder(R, g, update).t(0, 0, str, size, { c, w: Math.max(900, w) }); return q; };
    // A box centred on x, y.
    s.box = (x, y, w, h, c = "blue", o = {}) => { const g = G(parent), n = node(g, x, y), b = K.box(-w / 2, -h / 2, w, h, col(c), g, o.r ?? 14, { stroke: col(o.st || "none"), "stroke-width": o.sw || 6, "fill-opacity": o.o ?? 1 }); n.b = b; n.l = label(g, o.t, o.size || h * 0.5, o.tc || "w", w); n.paint = (q) => set(b, { fill: q || col(c) }); return n; };
    s.dot = (x, y, r = 20, c = "red", o = {}) => { const g = G(parent), n = node(g, x, y), b = K.dot(0, 0, r, col(c), g, { stroke: col(o.st || "none"), "stroke-width": o.sw || 6, "fill-opacity": o.o ?? 1 }); n.b = b; n.l = label(g, o.t, o.size || r, o.tc || "w"); n.paint = (q) => set(b, { fill: q || col(c) }); return n; };
    // A line through points, or an SVG path, drawn when it comes in.
    s.ln = (pts, c = "ink", w = 8, o = {}) => {
      const g = G(parent), n = node(g, 0, 0, "draw"), d = typeof pts === "string" ? pts : "M" + pts.map((p) => p.join(" ")).join("L") + (o.close ? "Z" : "");
      const e = K.ln(d, col(c), w, g, o.dash ? { "stroke-dasharray": o.dash } : { pathLength: 1, "stroke-dasharray": "1 2" });
      if (o.fill) set(e, { fill: col(o.fill), "fill-opacity": o.o ?? 0.25 });
      n.pen = (k) => (o.dash ? (e.style.opacity = k) : set(e, { "stroke-dashoffset": 1 - k })); n.l = e; n.paint = (q) => set(e, { stroke: q || col(c) }); n.d = (v) => set(e, { d: v });
      return n;
    };
    s.arr = (x1, y1, x2, y2, c = "red", w = 12) => { const g = G(parent), n = node(g, 0, 0, "draw"), e = K.shape("", col(c), g); n.to = [x1, y1, x2, y2]; n.pen = (k) => { const [a, b, p, q] = n.to; set(e, { d: K.arrow(a, b, a + (p - a) * k, b + (q - b) * k, w) }); }; n.paint = (q) => set(e, { fill: q || col(c) }); return n; };
    s.poly = (pts, c = "gold", o = {}) => { const g = G(parent), n = node(g, 0, 0, "fade"), e = K.shape("M" + pts.map((p) => p.join(" ")).join("L") + "Z", col(c), g, { "fill-opacity": o.o ?? 0.35, stroke: col(o.st || c), "stroke-width": o.sw ?? 7 }); n.b = e; n.paint = (q) => set(e, { fill: q || col(c) }); n.pts = (p) => set(e, { d: "M" + p.map((z) => z.map((v) => v.toFixed(1)).join(" ")).join("L") + "Z" }); return n; };
    // The mark of an angle at x, y from a0 to a1 degrees, anticlockwise from east; 90 gives a square corner.
    s.ang = (x, y, r, a0, a1, c = "red", str = "", size = 48, far = 1.6) => {
      const g = G(parent), n = node(g, 0, 0, "fade"), q = (a, k = r) => [x + k * Math.cos((a * Math.PI) / 180), y - k * Math.sin((a * Math.PI) / 180)], f = (v) => v.map((z) => z.toFixed(1)).join(" ");
      if (Math.abs(a1 - a0 - 90) < 0.01 && !str) { const m = [q(a0)[0] + q(a1)[0] - x, q(a0)[1] + q(a1)[1] - y]; K.ln(`M${f(q(a0))}L${f(m)}L${f(q(a1))}`, col(c), 6, g); }
      else K.shape(`M${x} ${y}L${f(q(a0))}A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 0 ${f(q(a1))}Z`, col(c), g, { "fill-opacity": 0.3, stroke: col(c), "stroke-width": 5 });
      if (str) { const [X, Y] = q((a0 + a1) / 2, r * far); builder(R, g, update).t(X, Y, str, size, { w: 500, c: "k" }); }
      return n;
    };
    // Geometry with points [x, y]: the middle, a point k of the way, the foot of a height, the meeting point of two lines, a point on a circle.
    // A spring between two moving ends: f(t) gives [x1, y1, x2, y2].
    s.spring = (f, when = 0.2, c = "q", { n = 9, amp = 28, w = 7 } = {}) => { const l = s.ln([[0, 0], [1, 1]], c, w).in(when, "fade"); s.each((t) => { const [x1, y1, x2, y2] = f(t), L = Math.hypot(x2 - x1, y2 - y1) || 1, u = [(x2 - x1) / L, (y2 - y1) / L], e = Math.min(26, L / 6), P = [[x1, y1], [x1 + u[0] * e, y1 + u[1] * e]]; for (let i = 0; i < 2 * n; i++) { const k = e + ((L - 2 * e) * (i + 0.5)) / (2 * n), z = i % 2 ? amp : -amp; P.push([x1 + u[0] * k - u[1] * z, y1 + u[1] * k + u[0] * z]); } P.push([x2 - u[0] * e, y2 - u[1] * e], [x2, y2]); l.d("M" + P.map((q) => q.map((v) => v.toFixed(1)).join(" ")).join("L")); }); return l; };
    // A moving curve from x0 to x1: f(x, t) gives y.
    // windmill: a line turns clockwise about one of the points and changes its pivot at every point it meets
    s.windmill = (pts, p0, phi0, rot, when = 0.4, { len = 900, c = "red", r = 20, count = true } = {}) => { const D = Math.PI / 180, ev = [[0, p0]], dir = (i, j) => Math.atan2(pts[i][1] - pts[j][1], pts[j][0] - pts[i][0]) / D; let p = p0, last = -1, tot = 0; while (tot < 4000) { let b = 1e9, q = -1; pts.forEach((_, j) => { if (j === p) return; let d = (((phi0 - tot - dir(p, j)) % 180) + 180) % 180; if (d < 1e-6 || (j === last && d < 1e-6)) d = 180; if (d < b) { b = d; q = j; } }); tot += b; last = p; p = q; ev.push([tot, p]); }
      const l = s.ln([[0, 0], [1, 1]], c, 9).in(when), blue = pts.map((q) => s.dot(q[0], q[1], r, "blue", { st: "ink" }).in(when)), gold = pts.map((q) => s.dot(q[0], q[1], r, "gold", { st: "ink" }).in(when)), red = pts.map((q) => s.dot(q[0], q[1], r + 5, c, { st: "ink" }).in(when)); const at = (t) => { const a = Math.max(0, rot(t)); let i = 0; while (i + 1 < ev.length && ev[i + 1][0] <= a) i++; return [ev[i][1], (phi0 - a) * D]; };
      const side = (q, P, f) => Math.cos(f) * -(q[1] - P[1]) - Math.sin(f) * (q[0] - P[0]); s.each((t) => { const [i, f] = at(t), P = pts[i], u = [Math.cos(f) * len, -Math.sin(f) * len]; l.d(`M${P[0] - u[0]} ${P[1] - u[1]}L${P[0] + u[0]} ${P[1] + u[1]}`); }); pts.forEach((q, j) => { const f = (k) => (v, t) => { const [i, a] = at(t), w = i === j ? 2 : side(q, pts[i], a) > 0 ? 0 : 1; if (w !== k) v.o = 0; }; blue[j].fn(f(0)); gold[j].fn(f(1)); red[j].fn(f(2)); }); return { at, ev }; };
    // a thin lens standing at (x, y): bulging (w > 0) or hollow (w < 0)
    // rocket flying to the right, about 260 px long at scale 1: s.rocket(x, y, scale, colour); move it with .fn((v) => v.x = …)
    s.rocket = (x, y, z = 1, c = "red") => s.g(x, y, (g) => { g.poly([[-128, -16], [-190, 0], [-128, 16]], "#f3c96b", { o: 1 }); g.poly([[-120, -30], [-150, -74], [-70, -34]], c, { o: 1, st: "ink" }); g.poly([[-120, 30], [-150, 74], [-70, 34]], c, { o: 1, st: "ink" }); g.poly([[-125, -36], [40, -36], [90, -24], [132, 0], [90, 24], [40, 36], [-125, 36]], "#eef1f5", { o: 1, st: "ink" }); g.dot(20, 0, 17, "#9cc3ea", { st: "ink" }); g.dot(-45, 0, 17, "#9cc3ea", { st: "ink" }); }).fn((v) => { v.s = z; });
    s.lens = (x, y, h = 360, w = 46, c = "#9cc3ea") => { const P = [], e = w < 0 ? -w + 10 : 0; for (let i = 0; i <= 24; i++) { const u = -1 + i / 12; P.push([x + e + (w * (1 - u * u)), y + (u * h) / 2]); } for (let i = 24; i >= 0; i--) { const u = -1 + i / 12; P.push([x - e - (w * (1 - u * u)), y + (u * h) / 2]); } return s.poly(P, c, { o: 0.75, st: "blue", sw: 5 }); };
    s.wave = (f, x0, x1, when = 0.2, c = "blue", w = 9, N = 160) => { const l = s.ln([[0, 0], [1, 1]], c, w).in(when, "fade"); s.each((t) => { let d = ""; for (let i = 0; i <= N; i++) { const x = x0 + ((x1 - x0) * i) / N; d += `${i ? "L" : "M"}${x.toFixed(1)} ${f(x, t).toFixed(1)}`; } l.d(d); }); return l; };
    // A charge: "+" is red, "−" is blue, anything else is grey; it can be moved with fn.
    s.charge = (x, y, sign = "+", r = 38) => s.g(x, y, (q) => { q.dot(0, 0, r, sign.startsWith("+") ? "red" : sign.startsWith("−") ? "blue" : "q", { st: "ink" }); q.t(0, -r * 0.05, sign, r * (sign.length > 1 ? 1.05 : 1.7), { c: "w" }); });
    // Circuits. A part sits in the middle of the wire from p to q; its label stands above (or right of) it, off < 0 puts it on the other side.
    const part = (p, q, str, gap, { c = "ink", off, size = 54, tc, w = 8 } = {}, f) => { const L = s.dist(p, q), u = [(q[0] - p[0]) / L, (q[1] - p[1]) / L], m = s.mid(p, q), at = (k, z) => [u[0] * k - u[1] * z, u[1] * k + u[0] * z], flat = Math.abs(u[0]) > 0.5, o = off ?? (flat ? 66 : 96), k = flat ? (u[0] > 0 ? -1 : 1) : u[1] > 0 ? -1 : 1;
      return s.g(m[0], m[1], (g) => { g.ln([at(-L / 2, 0), at(-gap, 0)], c, w); g.ln([at(gap, 0), at(L / 2, 0)], c, w); f(g, at); if (str) g.t(...at(0, k * o), str, size, { c: tc || "k", w: 600 }); }); };
    s.res = (p, q, str = "", o = {}) => part(p, q, str, 62, o, (g, at) => g.poly([at(-62, -25), at(62, -25), at(62, 25), at(-62, 25)], o.fill || "#fffdf7", { o: 1, st: o.c || "ink", sw: 8 }));
    // A battery: the long line, plus, is on the side of q.
    s.cell = (p, q, str = "", o = {}) => part(p, q, str, 13, o, (g, at) => { g.ln([at(13, -48), at(13, 48)], o.c || "ink", 8); g.ln([at(-13, -24), at(-13, 24)], o.c || "ink", 17); });
    s.cap = (p, q, str = "", o = {}) => part(p, q, str, 15, o, (g, at) => { g.ln([at(15, -48), at(15, 48)], o.c || "ink", 11); g.ln([at(-15, -48), at(-15, 48)], o.c || "ink", 11); });
    s.lampr = (p, q, str = "", o = {}) => part(p, q, str, 40, { off: 82, ...o }, (g, at) => { g.dot(...at(0, 0), 40, o.fill || "#fffdf7", { st: "ink", sw: 8 }); g.ln([at(-28, -28), at(28, 28)], "ink", 7); g.ln([at(-28, 28), at(28, -28)], "ink", 7); });
    s.coil = (p, q, str = "", o = {}) => part(p, q, str, 110, { off: 62, ...o }, (g, at) => { const P = []; for (let i = 0; i <= 100; i++) P.push(at(-110 + 2.2 * i, -36 * Math.abs(Math.sin((Math.PI * 5 * i) / 100)))); g.ln(P, o.c || "orange", 10); });
    s.ac = (x, y, r = 48, c = "ink") => s.g(x, y, (g) => { g.dot(0, 0, r, "#fffdf7", { st: c, sw: 8 }); const P = []; for (let i = 0; i <= 30; i++) P.push([-r * 0.6 + (r * 1.2 * i) / 30, -r * 0.36 * Math.sin((Math.PI * 2 * i) / 30)]); g.ln(P, c, 7); });
    s.diode = (p, q, str = "", o = {}) => part(p, q, str, 32, o, (g, at) => { g.poly([at(-32, -36), at(32, 0), at(-32, 36)], o.fill || "ink", { o: 1, st: "ink", sw: 5 }); g.ln([at(32, -38), at(32, 38)], "ink", 9); });
    s.wire = (when, ...pts) => s.ln(pts, "ink", 8).in(when, "fade");
    s.meter = (x, y, str = "V", c = "purple") => s.g(x, y, (g) => { g.dot(0, 0, 48, "#fffdf7", { st: c, sw: 9 }); g.t(0, -2, str, 58, { c }); });
    // Charges running along a path of points, v in units per second (a number or a function of t); they come in at when.
    s.flow = (pts, when = 0.3, v = 90, { n, c = "gold", r = 13, out } = {}) => { const L = pts.slice(1).map((q, i) => s.dist(pts[i], q)), T = L.reduce((x, y) => x + y, 0), N = n || Math.max(1, Math.round(T / 130)), D = []; let d = 0; for (let i = 0; i < N; i++) { const e = s.dot(pts[0][0], pts[0][1], r, c, { st: "ink", sw: 4 }).in(when); if (out) e.out(out); e.fn((q) => { let k = ((((i * T) / N + d) % T) + T) % T, j = 0; while (j < L.length - 1 && k > L[j]) k -= L[j++]; [q.x, q.y] = s.along(pts[j], pts[j + 1], k / L[j]); }); D.push(e); } update.push((t) => { if (typeof v === "function") { d = 0; const S = 60; for (let i = 0; i < S; i++) d += (v((t * (i + 0.5)) / S) * t) / S; } else d = v * t; }); return D; };
    // A magnetic field through the page: crosses go in, dots come out. s.magnet has its north end at the top (or left with flat).
    s.field = (x0, y0, x1, y1, way = "in", when = 0.3, { step = 110, c = "purple", r = 9 } = {}) => s.g(0, 0, (g) => { const nx = Math.round((x1 - x0) / step), ny = Math.round((y1 - y0) / step); for (let i = 0; i <= nx; i++) for (let j = 0; j <= ny; j++) { const x = x0 + ((x1 - x0) * i) / (nx || 1), y = y0 + ((y1 - y0) * j) / (ny || 1); if (way === "in") g.ln(`M${x - r} ${y - r}L${x + r} ${y + r}M${x + r} ${y - r}L${x - r} ${y + r}`, c, 5); else g.dot(x, y, r * 0.8, c); } }).in(when, "fade");
    s.magnet = (x, y, w = 80, h = 200, { flat = false, flip = false } = {}) => s.g(x, y, (g) => { const [A, B] = flip ? [["blue", "S"], ["red", "N"]] : [["red", "N"], ["blue", "S"]], z = Math.min(w, h) * 0.62; [A, B].forEach(([c, n], i) => { const k = i ? 1 : -1; if (flat) g.box((k * w) / 4, 0, w / 2, h, c, { st: "ink", r: 5, t: n, size: z }); else g.box(0, (k * h) / 4, w, h / 2, c, { st: "ink", r: 5, t: n, size: z }); }); });
    // Molecules that bounce in a box [x0, y0, x1, y1]; the box may be a function of t. run(t) is how far they have flown, for changing speeds.
    s.gas = (box, when = 0.3, { n = 12, v = 170, c = "blue", r = 13, run, out } = {}) => { const B = typeof box === "function" ? box : () => box, tri = (u) => 1 - Math.abs((((u % 2) + 2) % 2) - 1), D = []; for (let i = 0; i < n; i++) { const e = s.dot(0, 0, r, c, { st: "ink", sw: 4 }).in(when); if (out) e.out(out); const a = 2.4 * i + 0.5, k = 0.75 + 0.5 * ((i * 0.618) % 1); e.fn((q, t) => { const [x0, y0, x1, y1] = B(t), d = run ? run(t) : v * t, w = Math.max(1, x1 - x0 - 2 * r), h = Math.max(1, y1 - y0 - 2 * r); q.x = x0 + r + w * tri(i * 1.5098 + (Math.cos(a) * k * d) / 400); q.y = y0 + r + h * tri(i * 1.1397 + 0.2 + (Math.sin(a) * k * d) / 400); }); D.push(e); } return D; };
    // An upright cylinder with gas and a piston whose lower side is at y = top(t).
    s.cylinder = (x0, y0, x1, y1, top, { when = 0.2, fill = "blue", rod = 110, ...o } = {}) => { const f = s.box((x0 + x1) / 2, y1 - 50, x1 - x0, 100, fill, { o: 0.16, st: "none", r: 0 }).in(when); f.fn((v, t) => { v.sy = (y1 - top(t)) / 100; v.y = (y1 + top(t)) / 2; }); const g = s.gas((t) => [x0 + 8, top(t) + 4, x1 - 8, y1 - 8], when, o); s.ln([[x0, y0], [x0, y1], [x1, y1], [x1, y0]], "ink", 12).in(when, "fade"); const P = s.g((x0 + x1) / 2, 0, (q) => { if (rod) q.box(0, -28 - rod / 2, 22, rod, "q", { st: "ink", sw: 5, r: 0 }); q.box(0, -15, x1 - x0 - 14, 30, "#8d94a3", { st: "ink", sw: 6, r: 4 }); }).in(when); P.fn((v, t) => { v.y = top(t); }); return { f, g, P }; };
    s.mid = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
    s.along = (p, q, k) => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k];
    s.foot = (p, a, b) => { const d = [b[0] - a[0], b[1] - a[1]]; return s.along(a, b, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)); };
    s.meet = (a, b, c, d) => { const r = [b[0] - a[0], b[1] - a[1]], q = [d[0] - c[0], d[1] - c[1]]; return s.along(a, b, ((c[0] - a[0]) * q[1] - (c[1] - a[1]) * q[0]) / (r[0] * q[1] - r[1] * q[0])); };
    s.on = (c, r, deg) => [c[0] + r * Math.cos((deg * Math.PI) / 180), c[1] - r * Math.sin((deg * Math.PI) / 180)];
    // Centres of a triangle: circumcentre, incentre, orthocentre.
    s.cc = (a, b, c) => { const m = s.mid(a, b), n = s.mid(b, c); return s.meet(m, [m[0] - b[1] + a[1], m[1] + b[0] - a[0]], n, [n[0] - c[1] + b[1], n[1] + c[0] - b[0]]); };
    s.ic = (a, b, c) => { const x = s.dist(b, c), y = s.dist(c, a), z = s.dist(a, b), S = x + y + z; return [0, 1].map((i) => (x * a[i] + y * b[i] + z * c[i]) / S); };
    s.hc = (a, b, c) => s.meet(a, s.foot(a, b, c), b, s.foot(b, c, a));
    // A named point: a dot, with its letter in the direction deg.
    s.pt = (p, name, deg = 90, when = 0.3, c = "ink", o = {}) => { const d = s.dot(p[0], p[1], o.r || 15, c).in(when), q = s.on(p, o.off || 52, deg); if (name) s.t(q[0], q[1], name, o.size || 66, { c: o.tc || "k" }).in(when); return d; };
    // turn a point (degrees, counterclockwise as seen), mirror it at a line, invert it in a circle
    s.rot = (p, c, deg, k = 1) => { const w = (-deg * Math.PI) / 180, x = p[0] - c[0], y = p[1] - c[1]; return [c[0] + k * (x * Math.cos(w) - y * Math.sin(w)), c[1] + k * (x * Math.sin(w) + y * Math.cos(w))]; };
    s.refl = (p, a, b) => { const f = s.foot(p, a, b); return [2 * f[0] - p[0], 2 * f[1] - p[1]]; };
    s.inv = (p, c, r) => { const d = s.dist(p, c); return s.along(c, p, (r / d) ** 2); };
    // where a line meets a circle (first the one nearer to a), where two circles meet, the whole circle line
    s.lc = (a, b, c, r) => { const f = s.foot(c, a, b), h = Math.sqrt(Math.max(0, r * r - s.dist(f, c) ** 2)), L = s.dist(a, b), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]; return [[f[0] - u[0] * h, f[1] - u[1] * h], [f[0] + u[0] * h, f[1] + u[1] * h]]; };
    s.c2 = (a, r, b, q) => { const d = s.dist(a, b), k = (d * d + r * r - q * q) / (2 * d), h = Math.sqrt(Math.max(0, r * r - k * k)), u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d]; return [1, -1].map((e) => [a[0] + u[0] * k + e * u[1] * h, a[1] + u[1] * k - e * u[0] * h]); };
    s.circ = (c, r, col, w = 7) => s.ring(c[0], c[1], r, r, col, w);
    s.line = (a, b, k0 = 0, k1 = 1, col = "ink", w = 7, o) => s.ln([s.along(a, b, k0), s.along(a, b, k1)], col, w, o);
    s.dist = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]);
    // The angle at q between p and r (the smaller one); a right angle gets its square corner.
    s.angp = (p, q, r, z = 80, c = "red", str = "", size = 48, far = 1.6) => {
      const d = (v) => ((Math.atan2(q[1] - v[1], v[0] - q[0]) * 180) / Math.PI + 360) % 360, [u, v] = [d(p), d(r)].sort((a, b) => a - b);
      return v - u > 180 ? s.ang(q[0], q[1], z, v, u + 360, c, str, size, far) : s.ang(q[0], q[1], z, u, v, c, str, size, far);
    };
    // n little strokes across the middle of p to q: equal lengths.
    s.tick = (p, q, n = 1, c = "red", z = 20) => { const m = s.mid(p, q), l = s.dist(p, q), u = [(q[0] - p[0]) / l, (q[1] - p[1]) / l]; let d = ""; for (let i = 0; i < n; i++) { const k = (i - (n - 1) / 2) * 18, x = m[0] + u[0] * k, y = m[1] + u[1] * k; d += `M${x - u[1] * z} ${y + u[0] * z}L${x + u[1] * z} ${y - u[0] * z}`; } return s.ln(d, c, 8); };
    // A shape with letters at its corners, "ABC"; o.off: how far out the letters stand.
    s.tri = (pts, c, names = "", o = {}) => { const g = G(parent), n = node(g, 0, 0, "fade"), q = builder(R, g, update), m = [0, 1].map((i) => pts.reduce((a, p) => a + p[i], 0) / pts.length); if (c === "none") q.ln(pts, "ink", o.sw || 9, { close: true }); else q.poly(pts, c, { st: "ink", o: 0.18, sw: 9, ...o }); [...names].forEach((w, i) => { if (w === " ") return; const l = s.dist(pts[i], m) || 1, f = o.off || 52; q.t(pts[i][0] + ((pts[i][0] - m[0]) / l) * f, pts[i][1] + ((pts[i][1] - m[1]) / l) * f, w, o.size || 72, { w: 200 }); }); return n; };
    // Rows and columns of dots or squares, centred; color: a name or (i, j) => name; they come in one after another over `d` seconds.
    s.grid = (x, y, cols, rows, z = 60, c = "blue", o = {}) => {
      const g = G(parent), n = node(g, x, y, "fill"), e = [], gap = o.gap ?? 6, colour = (f, i, j) => col(typeof f === "function" ? f(i, j) : f), layers = [];
      for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { const X = (i - (cols - 1) / 2) * z, Y = (j - (rows - 1) / 2) * z, q = G(g), b = o.dots ? K.dot(0, 0, z * 0.36, colour(c, i, j), q) : K.box(-(z - gap) / 2, -(z - gap) / 2, z - gap, z - gap, colour(c, i, j), q, z * 0.1); put(q, X, Y); e.push({ q, b, X, Y, i, j }); }
      n.cells = e; n.color = (ref, f) => { layers.push([R(ref), f]); return n; };
      n.move = (ref, f, d = 0.8) => { const r = R(ref); (n.moves ||= []).push([r, f, d]); return n; };
      n.draws.push((t) => { const k = n.i ? (t - n.i[0]) / Math.max(0.3, n.i[2]) : 2; e.forEach((q, m) => { const u = clamp((k - (0.85 * (o.by === "col" ? q.i * rows + q.j : m)) / e.length) / 0.15); let X = q.X, Y = q.Y; (n.moves || []).forEach(([r, f, d]) => { const [a, b] = f(q.i, q.j) || [0, 0], w = go(r, d); X += a * w; Y += b * w; }); put(q.q, X, Y, Math.max(0.001, u)); op(q.q, u > 0.01 ? 1 : 0); let f = c; for (const [r, h] of layers) if (t >= r) f = h; if (f !== q.f) { q.f = f; const v = colour(f, q.i, q.j); set(q.b, { fill: v }); q.b.style.opacity = v === "none" ? 0 : 1; } }); });
      return n;
    };
    // Cards with a digit or word each, centred on x, y.
    s.cards = (x, y, list, z = 150, o = {}) => list.map((v, i) => s.box(x + (i - (list.length - 1) / 2) * z * (o.gap || 1.15), y, z * (o.w || 1), z * (o.h || 1.15), (o.cs && o.cs[i]) || o.c || "#fffdf7", { st: o.st || "gold", sw: 8, t: v, size: o.size || z * 0.75, tc: o.tc || "k", r: 20 }));
    // A number line; X(v) is where v stands. jump(ref, a, b, words, colour, height).
    s.nl = (x0, x1, y, a, b, o = {}) => {
      const g = G(parent), n = node(g, 0, 0, "fade"), X = (v) => x0 + ((v - a) / (b - a)) * (x1 - x0), step = o.step || 1, q = builder(R, g, update);
      K.ln(`M${x0 - 30} ${y}H${x1 + 30}`, C.ink, 7, g);
      for (let v = a, i = 0; v <= b + 1e-9; v += step, i++) { K.ln(`M${X(v)} ${y - 14}V${y + 14}`, C.ink, 6, g); if (o.labels !== false && i % (o.every || 1) === 0) q.t(X(v), y + 56, o.f ? o.f(v) : String(+v.toFixed(3)).replace("-", "−"), o.size || 46, { w: 300 }); }
      n.X = X; n.jump = (ref, p, r, str = "", c = "red", h = 90) => { const u = X(p), v = X(r), m = s.ln(`M${u} ${y - 10}Q${(u + v) / 2} ${y - 2 * h} ${v} ${y - 10}`, c, 9).in(ref, "draw", 0.6); if (str) s.t((u + v) / 2, y - h - 42, str, o.js || 46, { w: 400, c }).in(ref + (/[+-][\d.]+$/.test(ref) ? "" : "+0.3")); return m; };
      return n;
    };
    // A table: rows of cells, centred on x. in: what comes in when, by row ["a", "b"] or by cell [["a", "b"], ...].
    s.table = (x, y, rows, { cw = 200, rh = 100, size = 56, ins = [], head = true } = {}) => {
      const cws = Array.isArray(cw) ? cw : rows[0].map(() => cw), W = cws.reduce((a, b) => a + b, 0), g = G(parent), n = node(g, 0, 0, "fade"), q = builder(R, g, update); n.t = [];
      rows.forEach((r, j) => { let X = x - W / 2; n.t.push(r.map((v, i) => { K.box(X, y + j * rh, cws[i], rh, head && !j ? "#eadfc8" : "#fbf7ee", g, 0, { stroke: C.rule, "stroke-width": 4 }); const e = q.t(X + cws[i] / 2, y + (j + 0.5) * rh, v, size, { w: cws[i] }); const m = Array.isArray(ins[j]) ? ins[j][i] : ins[j]; if (m) e.in(m); X += cws[i]; return e; })); });
      return n;
    };
    // A curly brace from x1 to x2 with words; up: it stands above the thing.
    s.brace = (x1, x2, y, str = "", { up = false, c = "q", size = 50, h = 28 } = {}) => { const k = up ? -1 : 1, m = (x1 + x2) / 2, n = s.ln(`M${x1} ${y}Q${x1} ${y + k * h} ${x1 + h} ${y + k * h}H${m - h}Q${m} ${y + k * h} ${m} ${y + 2 * k * h}Q${m} ${y + k * h} ${m + h} ${y + k * h}H${x2 - h}Q${x2} ${y + k * h} ${x2} ${y}`, c, 6); if (str) { const q = builder(R, n.e, update).t(m, y + k * (2 * h + size * 0.72), str, size, { w: 900, c }); n.l = q; } return n; };
    // A bar in pieces: [width, words, colour] each, from the left end x, centred on y.
    s.bar = (x, y, parts, h = 110, size = 54) => { let X = x; return parts.map(([w, str, c = "blue", tc]) => { const b = s.box(X + w / 2, y, w - 6, h, c, { t: str, size, r: 8, tc }); X += w; return b; }); };
    // A bar cut into n equal parts, k of them coloured, from the left end x, centred on y.
    s.fbar = (x, y, w, h, n, k, c = "blue", o = {}) => { const g = G(parent), m = node(g, x, y, "fade"); m.cells = []; for (let i = 0; i < n; i++) m.cells.push(K.box((i * w) / n, -h / 2, w / n, h, i < k ? col(c) : "#fffdf7", g, 0, { stroke: C.ink, "stroke-width": o.sw || 4 })); return m; };
    // A pie of pieces [size, colour] (sizes add up to 1), clockwise from the top; ins: when each piece comes.
    s.pie = (x, y, r, list, ins = [], o = {}) => { let a = 0; if (o.rim !== false) s.dot(x, y, r, "#fffdf7", { st: "rule", sw: 6 }).in(o.in ?? 0, "fade"); return list.map(([v, c, str], i) => { const q = (u, k = r) => [x + k * Math.sin(2 * Math.PI * u), y - k * Math.cos(2 * Math.PI * u)], [A, B] = [q(a), q(a + v)], g = G(parent), n = node(g, 0, 0, "fade"), m = q(a + v / 2, r * 0.62); K.shape(v > 0.999 ? `M${x} ${y - r}A${r} ${r} 0 1 1 ${x - 0.1} ${y - r}Z` : `M${x} ${y}L${A}A${r} ${r} 0 ${v > 0.5 ? 1 : 0} 1 ${B}Z`, col(c), g, { stroke: C.ink, "stroke-width": 4 }); if (str) builder(R, g, update).t(m[0], m[1], str, o.size || r * 0.28, { c: "w", w: 400 }); a += v; if (ins[i]) n.in(ins[i]); return n; }); };
    // Axes with a grid: x and y are [from, to, step]; curve(f, a, b, colour), X(v), Y(v).
    s.plot = (x, y, w, h, { x: [xa, xb, xs], y: [ya, yb, ys], xl = "", yl = "", size = 40, grid = true }) => {
      const g = G(parent), n = node(g, 0, 0, "fade"), q = builder(R, g, update), X = (v) => x + ((v - xa) / (xb - xa)) * w, Y = (v) => y + h - ((v - ya) / (yb - ya)) * h, f = (v) => String(+v.toFixed(3)).replace("-", "−"), y0 = Y(Math.max(ya, Math.min(0, yb))), x0 = X(Math.max(xa, Math.min(0, xb)));
      for (let v = xa; v <= xb + 1e-9; v += xs) { if (grid) K.ln(`M${X(v)} ${y}V${y + h}`, C.rule, 3, g); if (Math.abs(v) > 1e-9 || !(ya < 0)) q.t(X(v), y0 + 38, f(v), size, { w: 200, c: "q" }); }
      for (let v = ya; v <= yb + 1e-9; v += ys) { if (grid) K.ln(`M${x} ${Y(v)}H${x + w}`, C.rule, 3, g); if (Math.abs(v) > 1e-9) q.t(x0 - 18, Y(v), f(v), size, { w: 200, a: "right", c: "q" }); }
      K.shape(K.arrow(x, y0, x + w + 50, y0, 7), C.ink, g); K.shape(K.arrow(x0, y + h, x0, y - 50, 7), C.ink, g);
      if (xl) q.t(x + w + 40, y0 + (ya < 0 ? -48 : 92), xl, size + 6, { w: 700, a: "right" }); if (yl) q.t(x0 + 26, y - 44, yl, size + 6, { w: 700, a: "left" });
      const path = (u, a, b, N = 90) => { let d = ""; for (let i = 0; i <= N; i++) { const v = a + ((b - a) * i) / N; d += `${i ? "L" : "M"}${X(v).toFixed(1)} ${Y(u(v)).toFixed(1)}`; } return d; };
      Object.assign(n, { X, Y, path, curve: (u, a, b, c = "red", wd = 10) => s.ln(path(u, a, b), c, wd), pt: (a, b, c = "red", r = 16) => s.dot(X(a), Y(b), r, c), seg: (p, c = "red", wd = 10, o) => s.ln(p.map(([a, b]) => [X(a), Y(b)]), c, wd, o) });
      return n;
    };
    s.yes = (x, y, z = 1, c = "e") => s.ln(`M${x - 34 * z} ${y}L${x - 8 * z} ${y + 28 * z}L${x + 38 * z} ${y - 34 * z}`, c, 16 * z);
    s.no = (x, y, z = 1, c = "r") => s.ln(`M${x - 32 * z} ${y - 32 * z}L${x + 32 * z} ${y + 32 * z}M${x + 32 * z} ${y - 32 * z}L${x - 32 * z} ${y + 32 * z}`, c, 15 * z);
    s.ring = (x, y, rx, ry = rx, c = "red", w = 10) => s.ln(`M${x + rx} ${y}A${rx} ${ry} 0 1 0 ${x - rx} ${y}A${rx} ${ry} 0 1 0 ${x + rx} ${y}`, c, w);
    // A drawing from props.js (P) at x, y; n.p is the drawing itself.
    s.prop = (x, y, name, z = 1, ...args) => { const g = G(parent), n = node(g, x, y); n.s = z; n.p = window.P[name](g, ...args); if (name === "candle") update.push(() => n.p.go()); return n; };
    // Noor, Sami or Pip; more: what they do, an object or t => object.
    s.kid = (x, y, z = 1.2, who = "noor", more = {}) => { const g = G(parent), n = node(g, 0, 0, "fade"), e = who === "pip" ? K.pip(g) : K.kid(who, g); n.draws.push((t) => e.pose({ x, y, s: z, ...(typeof more === "function" ? more(t) : more) })); return n; };
    s.g = (x, y, f) => { const g = G(parent), n = node(g, x, y); n.group = true; g.dataset.top = "g"; n.r = f(builder(R, g, update), n); return n; };
    s.stars = (ref, x, y, r = 260) => { const e = K.stars(14, parent), u = R(ref); update.push(() => e.burst(u, x, y, r)); };
    window.KIT?.(s, { R, parent, update, builder, node, col, G, put, op, set, add, go, clamp });
    return s;
  };

  window.O = {
    parse,
    film: (meta, list) => {
      K.film(meta.title, (t) => {
        if (!list.made) { list.made = true; make(meta, list); }
        const i = Math.max(0, list.findLastIndex((z) => t >= z.start));
        const over = i && (list[i].night || list[i].g.dataset.full) && t < list[i].start + 0.3; // a scene with its own background fades in over the last one
        list.forEach((z, j) => { op(z.g, j === i ? (i ? go(z.start, 0.3) : 1) : over && j === i - 1 ? 1 : 0); });
        if (over) list[i - 1].update.forEach((f) => f(t));
        list[i].update.forEach((f) => f(t));
      });
    },
  };
  const make = (meta, list) => {
    const front = document.getElementById("art").firstChild; // the title card stays on top
    const back = G(); K.box(0, 0, 1920, 1080, "#f4efe4", back, 0); K.squares(back); front.parentNode.insertBefore(back, front);
    list.forEach((z, i) => {
      z.start = i ? when(`s${i}l1`) - 0.4 : 0; z.g = G(); z.g.dataset.scene = i; z.g.dataset.top = 1; front.parentNode.insertBefore(z.g, front); z.update = [];
      const marks = (window.MARKS || {})[i] || {};
      const R = (ref) => {
        if (typeof ref === "number") return z.start + ref;
        const m = /^(\w+?)(\.end)?((?:[+-][\d.]+)*)$/.exec(ref); if (!m) throw new Error(`Bad moment ${ref} in scene ${i}`);
        const base = /^\d+$/.test(m[1]) ? `s${i}l${m[1]}` : marks[m[1]]; if (!base) throw new Error(`Unknown moment ${ref} in scene ${i}`);
        return when(base + (m[2] || "")) + (m[3].match(/[+-][\d.]+/g) || []).reduce((q, v) => q + Number(v), 0);
      };
      const s = builder(R, z.g, z.update);
      const flag = (kind, a, b) => { const g = G(z.g), c = TAGS[kind][1], w = (kind === z.k && z.tag) || TAGS[kind][0], wd = 92 + w.length * 20 + 10 * Math.max(0, (w.match(/[A-Z]/g) || []).length - 1) + 12 * (w.match(/[mw]/g) || []).length; g.dataset.fix = 1; K.shape(`M0 -38H${wd}L${wd - 24} 0L${wd} 38H0Z`, c, g); builder(R, g, z.update).t(wd / 2 - 10, -2, w, 46, { c: "w", w: 500 }); const n = s.node(g, 0, 70, "fade"); if (a !== undefined) n.in(a, "fade", 0.3); if (b !== undefined) n.out(b, 0.3); };
      flag(z.k, undefined, z.tryAt); if (z.tryAt) flag("try", z.tryAt);
      const id = s.t(1850, 1040, meta.id, 38, { a: "right", c: "q", w: 300 }); id.o = 0.7; id.e.dataset.fix = 1; 
      R.first = [];
      if (z.k === "turn") turn(s, z, meta); else { const day = { ...COL }; window.META = { meta, i, z, list }; if (z.night) { Object.assign(COL, window.NIGHT); K.box(0, 0, 1920, 1080, window.NIGHT.sky, z.g, 0); z.g.prepend(z.g.lastChild); } window.AUTO(s, z); for (const k in COL) delete COL[k]; Object.assign(COL, day); }
      const held = window.HOLD?.(R, z, list[i + 1] ? when(`s${i + 1}l1`) - 0.4 : TOTAL);
      const first = held ?? Math.min(...R.first.filter((n) => n.i || !n.group).map((n) => (n.i ? n.i[0] : 0))); // a page that begins empty shows its name first
      if (first > z.start + (held === undefined ? 1.3 : 2.2)) s.t(960, 480, z.name || z.tag || { puzzle: meta.title, idea: "The idea", solve: "Let us solve it", more: "One more problem", trap: "Watch out!" }[z.k], 120, { c: z.night ? "#f4efe4" : TAGS[z.k][1] }).in(0.2, "fade").out(first - z.start - 0.35);
      const clock = (a, wait) => {
        const big = z.q && s.top < 760, o = G(z.g), c = s.node(o, big ? 960 : 1750, big ? (s.top + 1000) / 2 : 160, "pop"), g = G(o), b = a + wait; K.dot(0, 0, 84, "#fffdf7", g, { stroke: C.rule, "stroke-width": 16 }); if (big) g.setAttribute("transform", "scale(1.7)");
        const arc = K.ln("M0 -84A84 84 0 1 1 -0.01 -84", C.gold, 16, g, { pathLength: 1, "stroke-dasharray": "1 2" }), n = builder(R, g, z.update).num(0, 0, (t) => String(Math.max(0, Math.ceil(Math.min(wait, b - t)))), 84);
        c.draws.push((t) => set(arc, { "stroke-dashoffset": clamp((t - a) / (b - a)) })); return c;
      };
      for (const [j, w] of z.clocks || []) { const a = R(`${j}.end`); clock(a, w).in(`${j}.end-0.3`).out(a + w - z.start, 0.25); }
      if (z.tryAt) {
        if (z.hint) { const n = s.g(960, z.hintY || 968, (q) => { q.box(0, 0, Math.min(1660, 120 + z.hint.replace(/\{\w+:|[{}~^]/g, "").length * 24 + (z.hint.match(/[∠A-ZΩω⟂→↔≡]/g) || []).length * 12 + (z.hint.match(/∠/g) || []).length * 24), 92, "#fbf1d3", { st: "gold", r: 46, sw: 5 }); q.t(0, -2, `{g:Hint:} ${z.hint}`, 50); }); n.in(z.hintAt, "up"); }
        clock(R(`${z.n}.end`), z.wait).in(`${z.n}.end-0.4`);
      }
    });
  };
  // Three problems on three cards; Noor and Sami wave at the end.
  const turn = (s, z, meta) => {
    const names = [["Easy", "green"], ["Medium", "blue"], ["Contest", "red"]];
    z.turn.forEach(([str], i) => { const y = 250 + i * 220, [w, c] = names[i]; s.g(960, y, (q) => { q.box(0, 0, 1360, 196, "#fffdf7", { st: c, r: 24, sw: 7 }); q.box(-575, 0, 200, 196, c, { t: w, size: 50, r: 24 }); q.t(-440, 0, str, z.size || 50, { a: "left", w: 1090, lh: 1.15 }); }).in(String(i + 2), "up"); });
    s.t(960, 420, "Three problems for you", 100, { c: "b" }).in(0.2, "fade").out("2-0.3");
    s.t(960, 900, "Answers in the description", 48, { c: "q" }).in("5");
    const bye = s.at(String(z.n));
    s.kid(150, 1010, 1.15, "noor", (t) => (t > bye ? { mood: "open", rh: K.wave(1) } : { mood: "hmm", look: [0.7, -0.2] })); s.kid(1770, 1000, 1.15, "sami", (t) => (t > bye ? { mood: "open", lh: K.wave(-1) } : { mood: "smile", look: [-0.7, -0.2] }));
    if (z.next) s.t(960, 990, `Next: ${z.next}`, 56, { c: "b" }).in(String(z.n));
  };
})();
