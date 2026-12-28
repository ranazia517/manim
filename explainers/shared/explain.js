/* Drawings and scene kinds of the explainers, on top of olympiad-course/shared/olym.js.
   A scene with night: true has a dark sky; the letters r b g e q k then stand for lighter colours. */
(() => {
  window.KINDS = { ask: ["The question", "#c8381a"], show: ["The picture", "#1f5fa8"], myth: ["A common mistake", "#7a4a9c"], proof: ["How do we know?", "#2f7a3b"], end: ["The short answer", "#1f5fa8"] };
  window.NIGHT = { sky: "#0e1428", k: "#f4efe4", ink: "#f4efe4", r: "#ff8466", b: "#86bdff", g: "#ffd257", a: "#ffd257", e: "#86d694", q: "#aab3cc", o: "#ffa566", p: "#cba4ec", rule: "#3a4568", panel: "#1b2542" };
  const D = Math.PI / 180, id = (() => { let i = 0; return () => `x${++i}`; })();
  window.KIT = (s, { R, parent, node, G, add, set, op, go, clamp, update }) => {
    // A round glow: list of [part of the radius, colour, how solid].
    s.glow = (x, y, r, list) => { const g = G(parent), q = id(), d = add("radialGradient", { id: q }, add("defs", {}, g)); list.forEach(([o, c, k]) => add("stop", { offset: o, "stop-color": c, "stop-opacity": k }, d)); add("circle", { r, fill: `url(#${q})` }, g); return node(g, x, y, "fade"); };
    s.sky = (n = 90, seed = 1) => { const g = G(parent); for (let i = 1; i <= n; i++) { const u = ((i * 0.754877 + seed * 0.31) % 1) * 1920, v = ((i * 0.569840 + seed * 0.17) % 1) * 1080; add("circle", { cx: u.toFixed(0), cy: v.toFixed(0), r: 1.4 + ((i * 7) % 5) * 0.55, fill: ["#ffffff", "#cfdcff", "#ffe9c7"][i % 3], opacity: 0.35 + ((i * 3) % 5) * 0.12 }, g); } g.dataset.fix = 1; return node(g, 0, 0, "fade"); };
    // A black hole of radius r; disc: a ring of hot gas round it.
    s.hole = (x, y, r, { disc = true, spin = 26, tilt = -12, ring = true } = {}) => s.g(x, y, (g) => {
      g.glow(0, 0, r * (disc ? 3.1 : 1.7), [[0.3, "#ff9a4a", disc ? 0.45 : 0.2], [0.6, "#c8502a", 0.14], [1, "#c8502a", 0]]);
      const rings = [[2.5, "#a43c1c", 0.13], [2.2, "#e0662a", 0.2], [1.85, "#ff9a3c", 0.24], [1.5, "#ffd58a", 0.2]], half = (up) => g.g(0, 0, (q) => rings.forEach(([k, c, w], i) => { const a = r * k, b = a * 0.24, e = q.ln(`M${-a} 0A${a} ${b} 0 0 ${up ? 1 : 0} ${a} 0`, c, r * w), f = q.ln(`M${-a} 0A${a} ${b} 0 0 ${up ? 1 : 0} ${a} 0`, "#fff1cf", r * w * 0.3); f.l.style.opacity = 0.55; set(f.l, { pathLength: 100, "stroke-dasharray": "9 16" }); f.pen = 0; f.fn((v, t) => set(f.l, { "stroke-dashoffset": (((up ? -1 : 1) * t * spin * 0.5) / k + i * 11).toFixed(1) })); })).fn((v) => { v.a = tilt; });
      if (disc) half(true);
      g.dot(0, 0, r, "#000000", { st: ring ? "#ffd9a0" : "none", sw: Math.max(3, r * 0.035) });
      if (disc) half(false);
    });
    // Someone in a space suit, about 230 high, feet down; h: a hand up.
    s.astro = (x, y, z = 1, { c = "#f3f1ea", hand = 0, band = "#d9702b" } = {}) => s.g(x, y, (g) => {
      const st = { st: "#2b3350", sw: 5 }; g.box(0, -6, 104, 96, "#aeb6c6", { ...st, r: 18 });
      g.ln([[-22, 48], [-26, 96]], "#2b3350", 42); g.ln([[22, 48], [26, 96]], "#2b3350", 42); g.ln([[-22, 48], [-26, 94]], c, 32); g.ln([[22, 48], [26, 94]], c, 32); g.box(-30, 106, 46, 22, band, { ...st, r: 9 }); g.box(30, 106, 46, 22, band, { ...st, r: 9 });
      const L = hand ? [[-36, -14], [-70, -34], [-78, -82]] : [[-36, -14], [-62, 12], [-66, 46]], Q = [[36, -14], [62, 12], [66, 46]]; for (const a of [L, Q]) { g.ln(a, "#2b3350", 36); g.ln(a, c, 26); g.dot(...a[2], 15, band, st); }
      g.box(0, 6, 84, 104, c, { ...st, r: 24 }); g.box(0, 18, 46, 28, "#c9d3e6", { ...st, r: 6 }); g.dot(-10, 18, 5, "#d8432a"); g.dot(10, 18, 5, "#5da34b");
      g.dot(0, -72, 46, c, st); g.box(0, -70, 66, 50, "#233a66", { ...st, r: 22 }); g.ln([[-20, -82], [-6, -86]], "#9cc3ea", 8);
    }).fn((v) => { v.s *= z; });
    // The friend's ship, with a telescope that looks right.
    s.ship = (x, y, z = 1) => s.g(x, y, (g) => { const st = { st: "#2b3350", sw: 5 }; g.box(-150, 0, 90, 130, "#3f6fb5", { ...st, r: 6 }); g.ln([[-180, 0], [-120, 0]], "#cfdcff", 4); g.ln([[-150, -60], [-150, 60]], "#cfdcff", 4); g.box(-20, 0, 190, 110, "#e7ebf3", { ...st, r: 40 }); g.dot(-55, 0, 26, "#9cc3ea", st); g.dot(15, 0, 26, "#9cc3ea", st); g.box(110, -4, 110, 44, "#aeb6c6", { ...st, r: 8 }); g.box(165, -4, 26, 62, "#d9702b", { ...st, r: 6 }); }).fn((v) => { v.s *= z; });
    s.earth = (x, y, r) => s.g(x, y, (g) => { g.dot(0, 0, r, "#3f8ccb", { st: "#1d3c66", sw: r * 0.05 }); const l = (d) => g.ln(d.map(([a, b]) => [a * r, b * r]), "#5da34b", 2, { close: true, fill: "#5da34b", o: 1 }); l([[-0.62, -0.5], [-0.2, -0.72], [0.02, -0.46], [-0.18, -0.2], [-0.32, 0.02], [-0.55, -0.16]]); l([[-0.24, 0.1], [0.04, 0.2], [0.02, 0.46], [-0.16, 0.78], [-0.26, 0.42]]); l([[0.3, -0.5], [0.66, -0.4], [0.82, -0.04], [0.6, 0.28], [0.44, 0.56], [0.32, 0.12], [0.2, -0.16]]); });
    s.sun = (x, y, r) => s.g(x, y, (g) => { g.glow(0, 0, r * 2, [[0.4, "#ffd257", 0.7], [1, "#ffb02e", 0]]); g.dot(0, 0, r, "#ffd257", { st: "#f0a020", sw: r * 0.06 }); });
    // A clock with one hand; f(t) is how many times it has gone round.
    s.clock = (x, y, r, f, c = "#d8432a") => s.g(x, y, (g) => { g.dot(0, 0, r, "#fffdf7", { st: "#2b3350", sw: r * 0.09 }); for (let i = 0; i < 12; i++) g.ln([s.on([0, 0], r * 0.76, i * 30), s.on([0, 0], r * 0.88, i * 30)], "#2b3350", r * 0.05); const h = g.g(0, 0, (q) => { q.ln([[0, r * 0.14], [0, -r * 0.72]], c, r * 0.09); }); h.fn((v, t) => { v.a = 360 * f(t); }); g.dot(0, 0, r * 0.09, "#2b3350"); });
    // A plain background, behind the name of the scene; and a day sky with slow clouds.
    s.bg = (c = "#e4f0f7", more) => { const g = G(); window.K.box(0, 0, 1920, 1080, c, g, 0); parent.prepend(g); parent.dataset.full = 1; if (more) more(g); return g; };
    s.day = (c = "#d3e8f4") => { s.bg(c); const n0 = parent.children.length; [[200, 190, 1], [900, 130, 0.7], [1500, 230, 0.9], [2000, 150, 0.6]].forEach(([x, y, z]) => s.g(x, y, (g) => { g.e; [[0, 0, 60], [-60, 18, 42], [62, 16, 46], [110, 30, 28], [-104, 32, 26]].forEach(([a, b, r]) => g.dot(a, b, r, "#ffffff", { o: 0.9 })); g.box(0, 38, 230, 44, "#ffffff", { r: 22, o: 0.9 }); }).fn((v, t) => { v.s = z; v.x = ((x + t * 9 * z + 260) % 2440) - 260; })); const sky = parent.firstChild; [...parent.children].slice(n0).reverse().forEach((e) => sky.after(e)); };
    // A jet seen from the side, nose to the right, about 620 long.
    s.jet = (x, y, z = 1, c = "#2467b3") => s.g(x, y, (g) => { const st = { st: "#22252b", sw: 5, o: 1 }; g.poly([[-290, -20], [-330, -140], [-270, -140], [-190, -30]], c, st); g.ln("M-300 -18Q-250 -48 -180 -48H190Q270 -44 312 -4Q316 14 270 26Q220 44 150 44H-150Q-250 34 -300 -18Z", "#22252b", 5, { fill: "#f7f8fb", o: 1 }); g.poly([[-300, -20], [-352, -44], [-318, -46], [-236, -22]], c, st); for (let i = 0; i < 13; i++) g.dot(-150 + i * 28, -14, 7, "#86bdff"); g.poly([[222, -34], [262, -30], [276, -14], [226, -14]], "#86bdff", { ...st, sw: 3 }); g.ln("M40 14L-90 84L-134 84L-60 14Z", "#22252b", 5, { fill: "#c9d3e0", o: 1 }); g.box(-14, 62, 96, 38, c, { ...st, r: 16 }); }).fn((v) => { v.s *= z; });
    // The real flow of air round a wing (Joukowski's), wind from the left; deg is the tilt, h scales pixels. path(y) starts far left at height y.
    s.wing = (cx, cy, deg, h = 150, { m = [-0.1, 0.12] } = {}) => {
      const mul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]], div = (a, b) => { const d = b[0] ** 2 + b[1] ** 2; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; }, sub = (a, b) => [a[0] - b[0], a[1] - b[1]], plus = (a, b) => [a[0] + b[0], a[1] + b[1]];
      const al = deg * D, r = Math.hypot(1 - m[0], m[1]), be = Math.asin(m[1] / r), Gm = 2 * r * Math.sin(al + be), rot = [Math.cos(al), -Math.sin(al)], px = (q) => { const z = mul(plus(q, div([1, 0], q)), rot); return [cx + z[0] * h, cy - z[1] * h]; };
      const v = (q) => { const c = sub(q, m), w = plus(sub([Math.cos(al), -Math.sin(al)], div(mul([Math.cos(al), Math.sin(al)], [r * r, 0]), mul(c, c))), div([0, Gm], c)), zp = sub([1, 0], div([1, 0], mul(q, q))), u = div(w, zp); return div([u[0], -u[1]], zp); };
      const shape = []; for (let i = 0; i < 120; i++) { const a = (i * 3 - 0.01) * D; shape.push(px(plus(m, [r * Math.cos(a), r * Math.sin(a)]))); }
      const path = (y, x0 = -6, T = 17) => { const z = mul([x0, y], [Math.cos(al), Math.sin(al)]), d = sub(mul(z, z), [4, 0]), n = Math.hypot(...d), a = Math.atan2(d[1], d[0]) / 2, sq = [Math.sqrt(n) * Math.cos(a), Math.sqrt(n) * Math.sin(a)], A = plus(z, sq), B = sub(z, sq); let q = Math.hypot(...A) > Math.hypot(...B) ? [A[0] / 2, A[1] / 2] : [B[0] / 2, B[1] / 2]; const P = [px(q)], dt = 0.01; for (let i = 1; i <= T / dt; i++) { const k = v(q), e = v([q[0] + k[0] * dt / 2, q[1] + k[1] * dt / 2]); q = [q[0] + e[0] * dt, q[1] + e[1] * dt]; if (i % 5 === 0) P.push(px(q)); } P.dt = 0.05; P.at = (t) => { const i = Math.max(0, Math.min(P.length - 1.001, t / 0.05)), j = Math.floor(i); return [P[j][0] + (P[j + 1][0] - P[j][0]) * (i - j), P[j][1] + (P[j + 1][1] - P[j][1]) * (i - j)]; }; return P; };
      return { shape, path };
    };
    // The wing with lines of air and puffs that move along them; ys: heights far to the left.
    s.wind = (w, ys, ref, { c = "blue", every = 2.4, speed = 1.6, dots = true, T = 17, fill = "#c9d3e0", r = 8 } = {}) => {
      const P = ys.map((y) => w.path(y, -6, T)); P.forEach((p) => s.ln(p.filter((_, i) => i % 3 === 0), c, 4).in(ref, "fade").n = 0);
      if (dots) for (let k = 0; k < Math.ceil(T / speed / every) + 1; k++) P.forEach((p) => s.dot(0, 0, r, c).in(ref, "fade").fn((v, t) => { const N = Math.ceil(T / speed / every) + 1, u = ((t + k * every) % (N * every)) * speed; [v.x, v.y] = p.at(u); if (u > T - 0.1 || u < 0.05) v.o = 0; }));
      const b = s.poly(w.shape, fill, { o: 1, st: "ink", sw: 7 }); b.in(ref, "fade"); return P;
    };
    // A closed loop of wire (rectangle): the place at u from 0 to 1, clockwise from the top left.
    s.loop = (x0, y0, x1, y1) => { const w = x1 - x0, h = y1 - y0, L = 2 * (w + h); return (u) => { let d = (((u % 1) + 1) % 1) * L; if (d < w) return [x0 + d, y0]; d -= w; if (d < h) return [x1, y0 + d]; d -= h; if (d < w) return [x1 - d, y1]; return [x0, y1 - (d - w)]; }; };
    // A still wavy line from a to b.
    s.wig = (x0, y0, x1, y1, c = "gold", { amp = 20, waves = 4, sw = 8 } = {}) => { const L = Math.hypot(x1 - x0, y1 - y0), nx = -(y1 - y0) / L, ny = (x1 - x0) / L, P = []; for (let i = 0; i <= waves * 24; i++) { const u = i / (waves * 24), a = amp * Math.sin(u * waves * 2 * Math.PI); P.push([x0 + (x1 - x0) * u + nx * a, y0 + (y1 - y0) * u + ny * a]); } return s.ln(P, c, sw); };
    s.apple = (x, y, z = 1) => s.g(x, y, (g) => { g.ln("M0 -14C-22 -30 -46 -14 -40 14C-36 38 -14 44 0 34C14 44 36 38 40 14C46 -14 22 -30 0 -14Z", "#22252b", 4, { fill: "#c8381a", o: 1 }); g.ln("M0 -14Q2 -30 8 -38", "#5b3a1e", 6); g.ln("M6 -30Q24 -46 36 -34Q22 -22 6 -30Z", "#22252b", 2, { fill: "#5da34b", o: 1 }); }).fn((v) => { v.s *= z; });
    // A train going right, about 700 long; o.open leaves the side open. And a simple standing person, about 210 high, feet at y.
    s.train = (x, y, z = 1, c = "#2467b3") => s.g(x, y, (g) => { const st = { st: "#22252b", sw: 6 }; g.ln("M-350 90V-90Q-350 -110 -330 -110H230Q330 -100 360 40V90Z", "#22252b", 6, { fill: c, o: 1 }); for (let i = 0; i < 5; i++) g.box(-275 + i * 105, -35, 80, 74, "#e4f0f7", { ...st, r: 10 }); g.poly([[232, -72], [300, -56], [326, 2], [232, 2]], "#e4f0f7", { o: 1, st: "#22252b", sw: 6 }); g.box(0, 48, 690, 14, "#ffffff", { r: 0 }); [-260, -160, 140, 250].forEach((u) => { g.dot(u, 98, 28, "#22252b"); g.dot(u, 98, 10, "#aeb6c6"); }); }).fn((v) => { v.s *= z; });
    s.man = (x, y, z = 1, c = "#c8381a", { arm = 0, skin = "#d9a176", legs = "#22252b" } = {}) => s.g(x, y, (g) => { g.ln([[-16, -80], [-20, 0]], legs, 20); g.ln([[16, -80], [20, 0]], legs, 20); g.ln(arm ? [[26, -138], [74, -150]] : [[28, -138], [40, -84]], skin, 16); g.ln([[-28, -138], [-40, -84]], skin, 16); g.box(0, -118, 66, 92, c, { r: 22 }); g.dot(0, -192, 34, skin, { st: "#22252b", sw: 4 }); g.ln("M-32 -200Q-20 -232 4 -228Q32 -224 32 -200Q0 -214 -32 -200Z", "#22252b", 4, { fill: "#22252b", o: 1 }); }).fn((v) => { v.s *= z; });
    // A clock made of light: a bright dot between two mirrors, h apart; pos(t) gives [x of the clock, bounces so far].
    s.lclock = (y, h, pos, { w = 180, c = "gold" } = {}) => { const g = s.g(0, 0, (q) => { q.box(0, -h / 2 - 14, w, 24, "#aeb6c6", { st: "#22252b", sw: 5, r: 4 }); q.box(0, h / 2 + 14, w, 24, "#aeb6c6", { st: "#22252b", sw: 5, r: 4 }); q.dot(0, 0, 21, c, { st: "#22252b", sw: 5 }).fn((v, t) => { const b = pos(t)[1] % 2; v.y = h / 2 - h * (b < 1 ? b : 2 - b); }); }).fn((v, t) => { v.x = pos(t)[0]; v.y = y; }); return g; };
    s.panel = (x, y, w, h, c = "rule", fill = "panel") => s.box(x, y, w, h, fill, { st: c, r: 26, sw: 5 });
    s.fish = (x, y, z = 1, c = "#f0a030") => s.g(x, y, (g) => { g.poly([[48, 0], [92, -32], [84, 0], [92, 32]], c, { o: 1, st: "#22252b", sw: 5 }); const P = []; for (let i = 0; i < 40; i++) { const a = i * 9 * D; P.push([-6 + 62 * Math.cos(a), 32 * Math.sin(a)]); } g.poly(P, c, { o: 1, st: "#22252b", sw: 5 }); g.dot(-40, -8, 6, "#22252b"); }).fn((v) => { v.s *= z; });
    // Seconds since a moment, never less than 0; and a value that goes from a to b in d seconds from that moment.
    s.since = (ref) => { const r = R(ref); return (t) => Math.max(0, t - r); };
    s.lerp = (ref, d, a, b, pow = 0) => { const r = R(ref); return (t) => { let k = clamp((t - r) / d); if (!pow) k = k * k * (3 - 2 * k); return a + (b - a) * k; }; };
  };
})();
