/* Statistics pieces on top of paper.js: people, live histograms, pills. Every random picture has a fixed seed. */
window.STATS = (s, { svg, put, node, G, col, R, go, mix, clamp, COL }) => {
  // People as small figures. pts: [[x, y], ...], z: height in pixels, c: a colour or i => colour.
  //   .color(moment, i => colour)   .move(moment, i => [x, y], seconds, delay from first to last)
  s.people = (pts, z = 60, c = "q") => {
    const n = node(G(), 0, 0, "fade"), k = z / 60, cf = (f, i) => col(typeof f === "function" ? f(i) : f), layers = [], moves = [];
    const cells = pts.map(([x, y], i) => { const g = svg("g", {}, n.e); svg("circle", { cx: 0, cy: -19 * k, r: 10.5 * k }, g); svg("path", { d: `M${-15 * k} ${28 * k}V${7 * k}a${15 * k} ${13 * k} 0 0 1 ${30 * k} 0V${28 * k}Z` }, g); return { g, x, y, i }; });
    n.come = null; const len = pts.length;
    n.in = (ref, d = 0.6) => { n.i = [R(ref), "fade", 0.05]; n.come = [R(ref), d]; return n; };
    n.color = (ref, f, d = 0) => { layers.push([R(ref), f, d]); return n; };
    n.move = (ref, f, d = 0.9, lag = 0.3) => { moves.push([R(ref), f, d, lag]); return n; };
    n.draws.push(() => cells.forEach((q) => {
      let { x, y } = q; for (const [r, f, d, lag] of moves) { const u = go(r + (lag * q.i) / len, d); if (u) { const [a, b] = f(q.i); x = mix(x, a, u); y = mix(y, b, u); } }
      const a = n.come ? go(n.come[0] + (n.come[1] * q.i) / len, 0.3) : 1; let h = c; for (const [r, f, d] of layers) if (s.now() >= r + (d * q.i) / len) h = f;
      put(q.g, "transform", `translate(${x.toFixed(1)} ${y.toFixed(1)})`); put(q.g, "fill", cf(h, q.i)); put(q.g, "opacity", a.toFixed(2));
    }));
    return n;
  };
  // Places in rows and columns, centred on x, y.
  s.rows = (x, y, cols, rows, dx, dy = dx) => Array.from({ length: cols * rows }, (_, i) => [x + ((i % cols) - (cols - 1) / 2) * dx, y + (Math.floor(i / cols) - (rows - 1) / 2) * dy]);
  // A histogram of the first m() values, on the plane P. o: from, w (bin width), bins, c, hot (x => true for bars in another colour), hc, hotAt, total (share of all)
  s.hist = (P, data, m, o = {}) => {
    const { from, w, bins, c = "b", hot, hc = "r", hotAt = 0, gap = 3, op = 0.85 } = o, n = node(G(), 0, 0, "fade"), at = R(hotAt);
    const idx = data.map((v) => Math.floor((v - from) / w)), bars = Array.from({ length: bins }, () => svg("rect", { "fill-opacity": op }, n.e)), cnt = new Array(bins); let last = -1;
    n.draws.push(() => {
      const k = Math.max(1, Math.min(data.length, Math.round(m())));
      if (k !== last) { last = k; cnt.fill(0); for (let i = 0; i < k; i++) if (idx[i] >= 0 && idx[i] < bins) cnt[idx[i]]++; bars.forEach((b, i) => { const y = P.Y(o.count ? cnt[i] : cnt[i] / k), x = P.X(from + i * w), W = P.X(from + (i + 1) * w) - x; put(b, "x", (x + gap / 2).toFixed(1)); put(b, "width", (W - gap).toFixed(1)); put(b, "y", y.toFixed(1)); put(b, "height", Math.max(0, P.Y(0) - y).toFixed(1)); }); }
      if (P.max && k >= 30 && Math.max(...cnt) / (o.count ? 1 : k) > P.max * 1.1) console.error(`histogram higher than its axes at ${k} values`);
      const lit = s.now() >= at; bars.forEach((b, i) => put(b, "fill", col(hot && lit && hot(from + (i + 0.5) * w) ? hc : c)));
    });
    return n;
  };
  // The first values as balls that fall into piles, one after another. o: from, w, r, at (moment), d (seconds for all)
  s.drops = (P, data, o = {}) => {
    const { from, w, r = 11, c = "b", at = 0.2, d = 3 } = o, n = node(G(), 0, 0, "fade"), t0 = R(at), h = {};
    const balls = data.map((v, i) => { const b = Math.floor((v - from) / w), k = (h[b] = (h[b] || 0) + 1); return { x: P.X(from + (b + 0.5) * w), y: P.Y(0) - r - 3 - (k - 1) * 2 * r, t: t0 + (d * i) / data.length, e: svg("circle", { r: r - 1, fill: col(c) }, n.e) }; });
    n.draws.push(() => balls.forEach((b) => { const u = clamp((s.now() - b.t) / 0.5); put(b.e, "opacity", u > 0 ? 1 : 0); put(b.e, "cx", b.x.toFixed(1)); put(b.e, "cy", mix(110, b.y, u * u).toFixed(1)); }));
    n.in(at, "fade", 0.05); return n;
  };
  // A two-coloured tablet.
  s.pill = (x, y, z = 1, c = "r") => { const n = node(G(), x, y, "pop"), g = svg("g", { transform: "rotate(-28)" }, n.e); svg("path", { d: `M0 ${-34 * z}H${-62 * z}a${34 * z} ${34 * z} 0 0 0 0 ${68 * z}H0Z`, fill: col(c) }, g); svg("path", { d: `M0 ${-34 * z}H${62 * z}a${34 * z} ${34 * z} 0 0 1 0 ${68 * z}H0Z`, fill: "#fffdf8" }, g); svg("rect", { x: -96 * z, y: -34 * z, width: 192 * z, height: 68 * z, rx: 34 * z, fill: "none", stroke: "#fffdf8", "stroke-width": 5 }, g); return n; };
  // A cup seen from the side, about 120 z high, centred on x, y.
  s.cup = (x, y, z = 1, c = "r") => { const n = node(G(), x, y, "pop"), g = svg("g", { transform: `scale(${z})` }, n.e); svg("path", { d: "M34 -26h16a22 22 0 0 1 0 46h-20", fill: "none", stroke: col(c), "stroke-width": 9 }, g); svg("path", { d: "M-44 -46H44L34 46a10 10 0 0 1 -10 9H-24a10 10 0 0 1 -10 -9Z", fill: col(c) }, g); svg("path", { d: "M-44 -46H44L42.5 -32H-42.5Z", fill: "#fffdf8", "fill-opacity": 0.85 }, g); return n; };
  // Take several things away at one moment: s.off("2-0.2", a, b, ...)
  s.off = (ref, ...l) => l.flat().forEach((n) => n.out(ref));
  // A cooking pot, w wide and h high, with its rim centred on x, y.
  s.pot = (x, y, w, h, c = "q") => { const n = node(G(), x, y, "fade"); svg("path", { d: `M${-w / 2} 0V${h - 50}a50 50 0 0 0 50 50H${w / 2 - 50}a50 50 0 0 0 50 -50V0`, fill: COL.w, stroke: col(c), "stroke-width": 9 }, n.e); svg("path", { d: `M${-w / 2 - 26} 0H${w / 2 + 26}M${-w / 2} 60h-60v50h60M${w / 2} 60h60v50h-60`, fill: "none", stroke: col(c), "stroke-width": 12, "stroke-linecap": "round", "stroke-linejoin": "round" }, n.e); return n; };
  s.spoon = (x, y, z = 1, c = "k") => { const n = node(G(), x, y, "fade"); svg("path", { d: `M${-60 * z} 0a${60 * z} ${38 * z} 0 0 0 ${120 * z} 0ZM${52 * z} ${-6 * z}L${250 * z} ${-190 * z}`, fill: col(c), stroke: col(c), "stroke-width": 14 * z, "stroke-linecap": "round" }, n.e); return n; };
  // An aeroplane seen from above, nose up, about 900 z wide.
  s.aircraft = (x, y, z = 1, c = "q") => { const n = node(G(), x, y, "fade"), g = svg("g", { transform: `scale(${z})`, fill: COL.w, stroke: col(c), "stroke-width": Math.min(16, 6 / Math.sqrt(z) + (z < 0.5 ? 4 : 0)), "stroke-linejoin": "round" }, n.e); [-235, -125, 125, 235].forEach((q) => svg("rect", { x: q - 22, y: -150, width: 44, height: 90, rx: 18 }, g)); svg("path", { d: "M-40 -110L-440 -30V30L-40 60ZM40 -110L440 -30V30L40 60Z" }, g); svg("path", { d: "M-22 270L-170 320V355L0 345L170 355V320L22 270Z" }, g); svg("path", { d: "M0 -270C34 -250 44 -200 44 -120L26 330Q0 380 -26 330L-44 -120C-44 -200 -34 -250 0 -270Z" }, g); return n; };
  // A row of houses standing on y, about 440 z wide; and a bicycle, about 200 z wide.
  s.city = (x, y, z = 1, c = "b", n0 = 6) => { const n = node(G(), x, y, "fade"), g = svg("g", { transform: `scale(${z})` }, n.e), H = [150, 230, 120, 290, 180, 210, 140, 250]; for (let i = 0; i < n0; i++) { const l = (i - n0 / 2) * 74, h = H[i % 8]; svg("rect", { x: l, y: -h, width: 68, height: h, rx: 5, fill: col(c), "fill-opacity": 0.35 + 0.12 * (i % 3), stroke: col(c), "stroke-width": 4 }, g); for (let r = 0; r * 44 + 60 < h; r++) for (let q = 0; q < 2; q++) svg("rect", { x: l + 13 + q * 25, y: -h + 20 + r * 44, width: 16, height: 22, fill: (i * 3 + r * 5 + q) % 4 ? COL.g : COL.d, "fill-opacity": 0.8 }, g); } return n; };
  s.bike = (x, y, z = 1, c = "o") => { const n = node(G(), x, y, "pop"), g = svg("g", { transform: `scale(${z})`, fill: "none", stroke: col(c), "stroke-width": 9, "stroke-linecap": "round", "stroke-linejoin": "round" }, n.e); [-62, 62].forEach((q) => svg("circle", { cx: q, cy: 22, r: 40 }, g)); svg("path", { d: "M-62 22L-28 -38H38L62 22M-28 -38L0 22H-62M0 22L38 -38L30 -62H52M-34 -56H-14M-28 -38L-26 -54" }, g); return n; };
  // A shooting target: rings of radius r around x, y.
  s.target = (x, y, r = 170) => { const n = node(G(), x, y, "fade"); [1, 0.66, 0.33].forEach((k, i) => svg("circle", { r: r * k, fill: [COL.w, "#1d3357", "#2b4a7a"][i], stroke: COL.l, "stroke-width": 4 }, n.e)); return n; };
  // Take m of 0..n-1 at random, with the generator u.
  s.pick = (u, n, m) => { const a = Array.from({ length: n }, (_, i) => i); for (let i = 0; i < m; i++) { const j = i + Math.floor(u() * (n - i)); [a[i], a[j]] = [a[j], a[i]]; } return a.slice(0, m); };
  // Pearson's r of [[x, y], ...]; its least squares line [a, b]; and n pairs with mean 0, sd 1 and a correlation of exactly r.
  s.cor = (P) => { const n = P.length, a = P.reduce((q, p) => q + p[0], 0) / n, b = P.reduce((q, p) => q + p[1], 0) / n; let u = 0, v = 0, w = 0; P.forEach(([x, y]) => { u += (x - a) ** 2; v += (y - b) ** 2; w += (x - a) * (y - b); }); return w / Math.sqrt(u * v); };
  s.fit = (P) => { const n = P.length, a = P.reduce((q, p) => q + p[0], 0) / n, b = P.reduce((q, p) => q + p[1], 0) / n; let u = 0, w = 0; P.forEach(([x, y]) => { u += (x - a) ** 2; w += (x - a) * (y - b); }); return [b - (w / u) * a, w / u]; };
  s.pairs = (seed, n, r) => { const u = s.rng(seed), z = (A) => { const m = A.reduce((a, b) => a + b) / n, d = Math.sqrt(A.reduce((a, b) => a + (b - m) ** 2, 0) / n); return A.map((v) => (v - m) / d); }, X = z(Array.from({ length: n }, () => u.g())), E0 = Array.from({ length: n }, () => u.g()), k = E0.reduce((q, e, i) => q + e * X[i], 0) / n, E = z(E0.map((e, i) => e - k * X[i])); return X.map((x, i) => [x, r * x + Math.sqrt(1 - r * r) * E[i]]); };
  // Dots that pop up one after another: pts in pixels, from moment ref, d seconds in all.
  s.pops = (pts, c = "b", r = 14, ref = 0.2, d = 2, o) => pts.map(([x, y], i) => s.dot(x, y, r, typeof c === "function" ? c(i) : c, o).in(typeof ref === "string" ? `${ref}+${((d * i) / pts.length).toFixed(2)}` : ref + (d * i) / pts.length));
  // A stork, a baby in a blanket, an ice cream cone, a flame, an umbrella and a coin: small drawings centred on x, y.
  const art = (x, y, z, parts, kind = "fade") => { const n = node(G(), x, y, kind), g = svg("g", { transform: `scale(${z})`, "stroke-linecap": "round", "stroke-linejoin": "round" }, n.e); parts.forEach(([d, f, st, w]) => svg("path", { d, fill: f ? col(f) : "none", stroke: st ? col(st) : "none", "stroke-width": w || 0 }, g)); return n; };
  s.stork = (x, y, z = 1) => art(x, y, z, [["M10 60L4 190M4 190L34 196M42 60L58 190M58 190L88 196", 0, "r", 9], ["M-70 -10C-60 -50 20 -60 110 10C130 26 150 40 170 44C120 74 40 90 -10 70C-50 54 -76 30 -70 -10Z", "k"], ["M40 6C90 10 140 40 178 52C130 74 80 72 40 50Z", "d", "l", 4], ["M-58 0C-96 -40 -30 -92 -66 -136", 0, "k", 24], ["M-92 -146a26 26 0 1 1 48 14a26 26 0 0 1 -48 -14Z", "k"], ["M-90 -150L-196 -118L-86 -128Z", "o"], ["M-74 -148a5 5 0 1 0 0.1 0Z", "d"]]);
  s.baby = (x, y, z = 1) => art(x, y, z, [["M-110 30C-110 -50 110 -50 110 30C110 110 60 130 0 130C-60 130 -110 110 -110 30Z", "b"], ["M-58 -36a58 58 0 1 1 116 0a58 58 0 1 1 -116 0Z", "#ffd9b8"], ["M-22 -40a5 5 0 1 0 0.1 0ZM22 -40a5 5 0 1 0 0.1 0Z", "d"], ["M-16 -16q16 16 32 0M-6 -92q10 -22 20 -4", 0, "d", 5], ["M-96 60Q0 10 96 60", 0, "k", 6]]);
  s.cone = (x, y, z = 1) => art(x, y, z, [["M-56 -10L0 140L56 -10Z", "o"], ["M-34 20L20 90M-14 -4L34 50M34 20L-20 90M14 -4L-34 50", 0, "d", 3], ["M-66 -20a66 66 0 1 1 132 0Z", "r"], ["M-40 -72a42 42 0 1 1 80 0Z", "k"]]);
  s.flame = (x, y, z = 1) => art(x, y, z, [["M0 -130C40 -70 96 -40 88 40C82 100 40 120 0 120C-40 120 -86 98 -88 40C-90 0 -50 -20 -46 -60C-20 -44 -6 -80 0 -130Z", "r"], ["M4 -40C30 0 52 20 46 62C40 96 20 108 0 108C-24 108 -46 92 -46 60C-46 34 -14 14 4 -40Z", "o"], ["M2 30C16 50 24 62 20 82C16 98 8 104 0 104C-12 104 -22 94 -22 80C-22 62 -4 54 2 30Z", "#fff1b8"]]);
  s.umb = (x, y, z = 1) => art(x, y, z, [["M0 -20V100a22 22 0 0 0 44 0", 0, "k", 9], ["M-130 0C-120 -110 120 -110 130 0C105 -26 70 -26 44 0C20 -26 -20 -26 -44 0C-70 -26 -105 -26 -130 0Z", "p"], ["M0 -82V-98M-44 0C-36 -40 -16 -70 0 -82C16 -70 36 -40 44 0", 0, "k", 4]]);
  s.coin = (x, y, z = 1) => art(x, y, z, [["M-90 0a90 90 0 1 0 180 0a90 90 0 1 0 -180 0Z", "g", "o", 10], ["M-64 0a64 64 0 1 0 128 0a64 64 0 1 0 -128 0Z", 0, "o", 5], ["M-22 -26a26 26 0 1 1 28 34V20M6 42V44", 0, "d", 10]], "pop");
  // Shuffle test: K of N got better, n of N are in the first group; reps differences "first minus second".
  s.shuffles = (seed, N, K, n, reps) => { const u = s.rng(seed); return Array.from({ length: reps }, () => { let left = K, x = 0; for (let i = 0; i < n; i++) if (u() < left / (N - i)) { left--; x++; } return x - (K - x); }); };
};
window.CAFE = [["customer", "drink", "size", "cups", "minutes", "table"], ["Ana", "latte", "large", "2", "4.5", "12"], ["Ben", "tea", "small", "1", "2.0", "4"], ["Cem", "latte", "medium", "1", "3.2", "7"], ["Dia", "mocha", "large", "3", "6.1", "12"], ["Eli", "tea", "medium", "1", "2.4", "3"]];
window.CW = [260, 260, 260, 200, 280, 220];
window.FLIGHTS = [[66, 0, 0, 0], [70, 1, 0, 0], [69, 0, 0, 0], [68, 0, 0, 0], [67, 0, 0, 0], [72, 0, 0, 0], [73, 0, 0, 0], [70, 0, 0, 0], [57, 1, 0, 0], [63, 1, 0, 0], [70, 1, 44, 0], [78, 0, 0, 0], [67, 0, 0, 40], [53, 2, 0, 0], [67, 0, 0, 80], [75, 0, 0, 0], [70, 0, 0, 40], [81, 0, 0, 0], [76, 0, 0, 0], [79, 0, 0, 0], [75, 2, 0, 0], [76, 0, 0, 40], [58, 1, 0, 0]]; // temperature in °F, damaged rings, shift to the right, shift up

// Anscombe's quartet, 1973.
window.ANS = (() => { const x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], z = (y, X = x) => y.map((v, i) => [X[i], v]); return [z([8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]), z([9.14, 8.14, 8.74, 8.77, 9.26, 8.1, 6.13, 3.1, 9.13, 7.26, 4.74]), z([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]), z([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.5, 5.56, 7.91, 6.89], [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8])]; })();
// Moves and stretches a cloud so that both means are 0, both sds 1 and the correlation is r.
window.WHITE = (P, r) => { const n = P.length, st = (A) => { const m = A.reduce((a, b) => a + b, 0) / n, d = Math.sqrt(A.reduce((a, b) => a + (b - m) ** 2, 0) / n); return A.map((v) => (v - m) / d); }, X = st(P.map((p) => p[0])), Y = st(P.map((p) => p[1])), k = Y.reduce((q, y, i) => q + y * X[i], 0) / n, E = st(Y.map((y, i) => y - k * X[i])); return X.map((x, i) => [x, r * x + Math.sqrt(1 - r * r) * E[i]]); };
// Four clouds of N dots with the same five numbers: a cloud, a ring, a cross and stripes.
window.SHAPES = (s, N) => { const u = s.rng(77), j = () => u.g() * 0.05, A = Array.from({ length: N }, () => [u.g(), u.g()]), by = (B) => { const o = (V, f) => V.map((v, i) => i).sort((a, b) => f(V[a]) - f(V[b])), ia = o(A, (p) => Math.atan2(p[1], p[0])), ib = o(B, (p) => Math.atan2(p[1], p[0])), R = []; ia.forEach((q, k) => { R[q] = B[ib[k]]; }); return R; }; const ring = Array.from({ length: N }, (_, i) => { const a = (2 * Math.PI * i) / N; return [Math.cos(a) + j(), Math.sin(a) + j()]; }), cross = Array.from({ length: N }, (_, i) => { const t = ((i >> 1) / (N / 2)) * 2 - 1; return i % 2 ? [t + j(), t + j()] : [t + j(), -t + j()]; }), stripes = Array.from({ length: N }, (_, i) => [(i % 5) - 2 + j() * 1.2, u() * 4 - 2]); return [A, ring, cross, stripes].map((B, i) => window.WHITE(i ? by(B) : B, 0.3)); };
// Two thousand random walks of ten years; the one that fits the first best.
window.LUCK = (s) => { const u = s.rng(19), z = (A) => { const m = A.reduce((a, b) => a + b) / 10, d = Math.sqrt(A.reduce((a, b) => a + (b - m) ** 2, 0) / 10); return A.map((v) => (v - m) / d); }, w = () => { let v = 0; return z(Array.from({ length: 10 }, () => (v += u.g()))); }, base = w(), all = Array.from({ length: 2000 }, w), r = (V) => V.reduce((q, v, i) => q + v * base[i], 0) / 10; let best = all[0]; all.forEach((V) => { if (r(V) > r(best)) best = V; }); return { base, best, r: r(best), some: all.slice(0, 40) }; };
// A dinosaur in dots, our own sketch: points along its outline, x and y from 0 to 100.
window.DINO = (() => { const o = [[30, 92], [40, 97], [55, 97], [64, 92], [66, 82], [62, 74], [50, 72], [46, 68], [47, 60], [55, 50], [63, 40], [72, 30], [86, 20], [97, 16], [86, 12], [70, 14], [60, 18], [58, 8], [58, 2], [50, 2], [50, 10], [44, 16], [38, 10], [38, 2], [29, 2], [30, 12], [27, 24], [27, 38], [28, 50], [30, 58], [30, 66], [26, 74], [25, 84], [30, 92]].map(([x, y]) => [x, y]), P = []; for (let i = 1; i < o.length; i++) { const [a, b] = o[i - 1], [c, d] = o[i], n = Math.max(1, Math.round(Math.hypot(c - a, d - b) / 3.2)); for (let k = 0; k < n; k++) P.push([a + ((c - a) * k) / n, b + ((d - b) * k) / n]); } [[55, 88], [48, 78], [52, 78], [56, 78], [60, 78], [48, 46], [52, 43], [56, 44], [44, 48]].forEach((q) => P.push(q)); return P; })();

// Berkeley 1973, six largest departments: name, percent of men accepted, men, percent of women accepted, women (UCBAdmissions in R).
window.UCB = [["A", 62, 825, 82, 108], ["B", 63, 560, 68, 25], ["C", 37, 325, 34, 593], ["D", 33, 417, 35, 375], ["E", 28, 191, 24, 393], ["F", 6, 373, 7, 341]];
