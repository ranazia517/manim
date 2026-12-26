/* Drawing kit for the playlists of ages 3 to 8, on top of lesson.js.
   Everything is a pure function of time. Characters stand on their own origin:
   put() moves, sizes and turns a drawing; who.pose({...}) sets a character. */
(() => {
  const { at, go, line, show, track, set, add, clamp } = window.L;
  const C = { red: "#d8432a", blue: "#2467b3", gold: "#f0b429", ink: "#2b2a33", green: "#5da34b", leaf: "#3f8f4a", sky: "#cfe8f2", grass: "#94c973", hill: "#b4d98f", wood: "#c98a3c", dark: "#8a5a33", cream: "#fff8e8", pink: "#f3a6a0", white: "#ffffff", grey: "#9aa3ad" };
  const AGE = window.AGE || 5, PAPER = AGE >= 9, BOOK = AGE >= 6, UP = PAPER ? 46 : BOOK ? 30 : 0; if (PAPER) Object.assign(C, { red: "#c8381a", blue: "#1f5fa8", gold: "#e2a413", ink: "#22252b", leaf: "#3a7d44", cream: "#fbf7ee" }); // ages 6 to 8: a storybook look, and children with longer legs and smaller heads
  let T = 0; // the time of the frame being drawn
  const G = (p = "art") => add("g", {}, p);
  const put = (e, x, y, s = 1, a = 0, sy) => { e.setAttribute("transform", `translate(${x.toFixed(2)} ${y.toFixed(2)}) rotate(${a.toFixed(2)}) scale(${s.toFixed(4)} ${(sy ?? s).toFixed(4)})`); return e; };
  const op = (e, v) => { e.style.opacity = v; e.style.display = v <= 0.001 ? "none" : ""; return e; };
  const dot = (x, y, r, fill, p, more = {}) => add("circle", { cx: x, cy: y, r, fill, ...more }, p);
  const oval = (x, y, rx, ry, fill, p, more = {}) => add("ellipse", { cx: x, cy: y, rx, ry, fill, ...more }, p);
  const box = (x, y, w, h, fill, p, r = 10, more = {}) => add("rect", { x, y, width: w, height: h, rx: r, fill, ...more }, p);
  const shape = (d, fill, p, more = {}) => add("path", { d, fill, "stroke-linejoin": "round", ...more }, p);
  const ln = (d, stroke, w, p, more = {}) => add("path", { d, fill: "none", stroke, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", ...more }, p);
  const say = (x, y, s, size, fill, p, more = {}) => add("text", { x, y, "text-anchor": "middle", class: "kid", style: `font-size:${size}px;fill:${fill}`, text: s, ...more }, p);
  // Grows from nothing with a little bounce.
  const pop = (ref, d = 0.5) => { const k = clamp((T - at(ref)) / d); return k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2; };
  // Height of a jump that starts at ref: 0, up h, back to 0.
  const hop = (ref, h = 60, d = 0.5) => { const k = clamp((T - at(ref)) / d); return -4 * h * k * (1 - k); };
  const hops = (refs, h, d) => refs.reduce((s, r) => s + hop(r, h, d), 0);
  // While a line (or, for "line:word", about one word) is being spoken.
  const during = (id, before = 0, after = 0) => T >= at(id) - before && T <= (id.includes(":") ? at(id) + 0.6 : at(id + ".end")) + after;
  // A short shake after ref, dying away.
  const shake = (ref, a = 10, d = 0.8, f = 5) => { const k = (T - at(ref)) / d; return k < 0 || k > 1 ? 0 : a * (1 - k) ** 2 * Math.sin(k * d * f * 2 * Math.PI); };

  /* ---- places ---- */
  const cloud = (x, y, s, p) => { const g = G(p); oval(0, 0, 90, 38, C.white, g); dot(-38, -24, 38, C.white, g); dot(22, -34, 50, C.white, g); g.go = () => put(g, ((x + T * 7 * s + 200) % 2320) - 200, y, s); return g; };
  // Soft paint washes for the storybook pages.
  const wash = (p, list) => { if (BOOK) list.forEach(([x, y, rx, ry, c, o = 0.3]) => { for (const k of [1, 0.8, 0.58]) oval(x, y, rx * k, ry * k, c, p, { opacity: o / 2.2 }); }); };
  const meadow = (p = "art") => {
    const g = G(p); box(0, 0, 1920, 1080, BOOK ? "#dcecea" : C.sky, g, 0); wash(g, [[420, 190, 620, 220, "#a9d5e6"], [1360, 330, 700, 240, "#fbe3b4", 0.5], [1700, 170, 330, 260, "#ffe08a", 0.5]]);
    const sun = put(G(g), 1700, 170), rays = G(sun); for (let i = 0; i < 12; i++) ln(`M${95 * Math.cos(i * 0.5236)} ${95 * Math.sin(i * 0.5236)}L${125 * Math.cos(i * 0.5236)} ${125 * Math.sin(i * 0.5236)}`, "#ffd257", 14, rays); dot(0, 0, 76, "#ffd257", sun);
    const cs = [cloud(200, 170, 1.1, g), cloud(900, 110, 0.8, g), cloud(1350, 230, 0.95, g)];
    shape("M0 640Q400 500 860 620T1920 560V1080H0Z", C.hill, g); shape("M0 760Q560 690 1100 745T1920 720V1080H0Z", C.grass, g); wash(g, [[380, 900, 460, 90, "#6fb05a", 0.35], [1450, 960, 560, 90, "#c7dd7c", 0.5]]);
    const flowers = [[110, 860, C.red], [330, 1010, C.white], [1810, 870, C.gold], [1640, 1015, C.pink], [1180, 1035, C.white], [760, 1030, C.gold]].map(([x, y, c]) => { const f = G(g); ln("M0 0V-34", C.leaf, 7, f); for (let i = 0; i < 5; i++) dot(13 * Math.cos(i * 1.257), -42 + 13 * Math.sin(i * 1.257), 11, c, f); dot(0, -42, 9, c === C.gold ? C.dark : C.gold, f); f.go = () => put(f, x, y, 1, 5 * Math.sin(T * 1.3 + x)); return f; });
    g.go = () => { put(rays, 0, 0, 1, T * 6); cs.forEach((c) => c.go()); flowers.forEach((f) => f.go()); };
    g.flowers = flowers; g.sun = sun; return g;
  };
  const room = (p = "art", wall = "#fbe7c8", rug = "#e98a72") => {
    const g = G(p); box(0, 0, 1920, 1080, wall, g, 0); if (BOOK) { wash(g, [[330, 240, 520, 300, "#ffffff", 0.5], [1500, 420, 620, 330, "#ffffff", 0.45], [960, 700, 900, 130, "#c98a3c", 0.12]]); for (let i = 0; i < 66; i++) { const x = 70 + (i % 11) * 178 + (Math.floor(i / 11) % 2) * 89, y = 62 + Math.floor(i / 11) * 122; shape(`M${x} ${y - 13}Q${x + 4} ${y - 4} ${x + 13} ${y}Q${x + 4} ${y + 4} ${x} ${y + 13}Q${x - 4} ${y + 4} ${x - 13} ${y}Q${x - 4} ${y - 4} ${x} ${y - 13}Z`, "#ffffff", g, { opacity: 0.4 }); } } else for (let x = 60; x < 1920; x += 150) box(x, 0, 60, 760, "#ffffff", g, 0, { opacity: 0.22 });
    box(0, 750, 1920, 330, "#dba876", g, 0); box(0, 738, 1920, 22, C.cream, g, 0);
    oval(960, 930, 760, 110, rug, g); oval(960, 930, 640, 84, "none", g, { stroke: C.cream, "stroke-width": 10, "stroke-dasharray": "26 26" });
    const w = put(G(g), 1590, 300); box(-170, -170, 340, 340, C.cream, w, 18); box(-148, -148, 296, 296, C.sky, w, 8); const cl = G(w); oval(0, 0, 60, 24, C.white, cl); dot(-18, -16, 26, C.white, cl); dot(20, -20, 32, C.white, cl); box(-9, -148, 18, 296, C.cream, w, 0); box(-148, -9, 296, 18, C.cream, w, 0);
    g.window = w; g.go = () => put(cl, -60 + 60 * Math.sin(T * 0.12), -50); return g;
  };

  /* ---- people: noor, sami, and mum, who is drawn bigger ---- */
  const kid = (name, p = "art") => {
    const mum = name === "mum", noor = mum || name === "noor", root = G(p), g = G(root), skin = noor ? "#c98f63" : "#b97f55", hair = "#2b1d16", top = mum ? C.leaf : noor ? C.red : C.blue;
    const tail = noor ? shape("M-58 -238Q-96 -150 -62 -112Q0 -96 62 -112Q96 -150 58 -238Z", hair, g) : null;
    if (UP) put(g, 0, -UP); const legs = [0, 1].map(() => { const l = G(g); l.a = ln("", noor ? skin : C.ink, 25, l); l.b = oval(0, 0, 23, 13, noor ? C.gold : C.red, l); return l; });
    const body = G(g);
    if (noor) { shape("M-30 -152Q-40 -100 -60 -58Q0 -42 60 -58Q40 -100 30 -152Z", top, body, { stroke: top, "stroke-width": 10 }); for (const [x, y] of [[-26, -84], [8, -98], [30, -74], [-6, -68]]) dot(x, y, 6, C.cream, body); }
    else { box(-40, -92, 80, 42, C.ink, body, 14); box(-42, -158, 84, 86, top, body, 24); box(-42, -128, 84, 13, C.cream, body, 0); }
    const arms = [0, 1].map(() => { const l = G(g); l.a = ln("", top, 25, l); l.b = dot(0, 0, 15, skin, l); return l; });
    const head = G(g); dot(-64, 4, 13, skin, head); dot(64, 4, 13, skin, head); oval(0, 0, 66, 63, skin, head);
    noor ? shape("M-68 4Q-78 -78 0 -78Q78 -78 68 4Q58 -34 24 -38Q-30 -34 -52 -20Q-62 -10 -68 4Z", hair, head) : shape("M-67 -6Q-74 -76 0 -76Q74 -76 67 -6Q60 -30 40 -36L22 -28L8 -40L-10 -28L-26 -38Q-60 -34 -67 -6Z", hair, head);
    if (noor && !mum) { const b = put(G(head), 44, -62, 1, 20); shape("M0 0L-26 -16V16ZM0 0L26 -16V16Z", C.gold, b, { stroke: C.gold, "stroke-width": 6 }); dot(0, 0, 8, C.cream, b); }
    const face = G(head); for (const x of [-38, 38]) oval(x, 21, 12, 8, "#e0705a", face, { opacity: 0.45 });
    const eyes = [-24, 24].map((x) => { const e = G(face); e.x = x; oval(0, 0, 8, 10, C.ink, e); dot(3, -4, 3, C.white, e); return e; });
    const brows = [-24, 24].map((x) => ln(`M${x - 10} -20Q${x} -25 ${x + 10} -20`, hair, 5, face)), mouth = add("path", { "stroke-linecap": "round", "stroke-width": 5 }, face), seed = noor ? 0 : 1.7;
    // x, y feet; s size; front: arms in front of the face; sit: no legs, for someone behind the side of a boat or sledge; lh and rh: hands, measured from the feet; walk: steps taken; look: -1 to 1; mood: smile, open, oh, sad, hmm.
    g.pose = ({ x, y, s = 1.35, lh, rh, walk = 0, look = [0, 0], mood = "smile", tilt = 0, up = 0, lean = 0, front = false, sit = false, lift = false }) => {
      legs.forEach((l) => op(l, sit ? 0 : 1));
      if (front !== g.front) { arms.forEach((a) => (front ? g.appendChild(a) : g.insertBefore(a, head))); g.front = front; }
      const breathe = Math.sin(T * 2.2 + seed) * 2, step = Math.sin(walk * Math.PI);
      put(root, x, y + up, s, lean);
      legs.forEach((l, i) => { const k = (i ? 1 : -1) * step, fx = (i ? 21 : -21) + k * 22, fy = UP - 9 - Math.max(0, (i ? 1 : -1) * Math.cos(walk * Math.PI)) * (walk % 1 ? 12 : 0) + (up < -4 ? 6 : 0); set(l.a, { d: `M${i ? 19 : -19} -66L${fx} ${fy}` }); set(l.b, { cx: fx + 4 * look[0], cy: fy + 2 }); });
      if (lift) { set(legs[1].a, { d: `M19 -66L50 ${UP - 62}L30 ${UP - 40}` }); set(legs[1].b, { cx: 34, cy: UP - 30 }); }
      put(body, 0, breathe * 0.4);
      const L = lh ? [lh[0], lh[1] + UP] : [-66 - 3 * breathe * 0.4 - step * 10, -84], R = rh ? [rh[0], rh[1] + UP] : [66 + 3 * breathe * 0.4 - step * 10, -84];
      [L, R].forEach(([hx, hy], i) => { const sx = i ? 33 : -33, sy = -136, d = Math.hypot(hx - sx, hy - sy), b = Math.max(0, 74 - d) * 0.55, o = i ? 1 : -1, mx = (sx + hx) / 2 + o * b, my = (sy + hy) / 2 + b * 0.7; set(arms[i].a, { d: `M${sx} ${sy}Q${mx} ${my} ${hx} ${hy}` }); set(arms[i].b, { cx: hx, cy: hy }); });
      const hs = UP && !mum ? (PAPER ? 0.8 : 0.9) : 1; put(head, 0, -204 - 10 * hs + breathe, hs, tilt + 1.6 * Math.sin(T * 1.1 + seed)); if (tail) put(tail, 0, breathe - 214 * (1 - hs), hs, 0);
      put(face, look[0] * 13, look[1] * 9);
      const shut = (T + seed * 2) % 3.9 > 3.76 || mood === "shut" ? 0.12 : 1; eyes.forEach((e) => put(e, e.x, 0, 1, 0, shut));
      const oh = mood === "oh" || mood === "open"; brows.forEach((b) => put(b, 0, mood === "oh" ? -8 : mood === "sad" ? 2 : 0));
      set(mouth, mood === "open" ? { d: "M-20 24Q0 60 20 24Z", fill: "#7a2a22", stroke: "#7a2a22" } : mood === "oh" ? { d: "M0 27a9 11 0 1 0 .1 0Z", fill: "#7a2a22", stroke: "#7a2a22" } : { d: mood === "sad" ? "M-15 40Q0 28 15 40" : mood === "hmm" ? "M-13 34Q2 30 14 34" : "M-19 27Q0 46 19 27", fill: "none", stroke: C.ink });
      g.at = [x, y + up, s]; return root;
    };
    // Where a point given in the character's own measure is on the page.
    root.pose = g.pose; root.out = ([hx, hy]) => { const [x, y, s] = g.at; return [x + hx * s, y + hy * s]; };
    return root;
  };
  const wave = (side = 1, on = 1) => [side * (72 + 14 * Math.sin(T * 11) * on), -232 - UP];
  // Pip the bird, about 130 high; speaks when talk is true.
  const pip = (p = "art") => {
    const g = G(p), legs = [ln("", "#d9822b", 7, g), ln("", "#d9822b", 7, g)], b = G(g);
    const tail = shape("M-44 -48L-86 -74L-82 -40Z", "#d99a1c", b, { stroke: "#d99a1c", "stroke-width": 8 });
    oval(0, -62, 54, 52, C.gold, b); oval(8, -46, 34, 32, "#ffe3a0", b); ln("M-4 -112Q-16 -134 -26 -130M0 -113Q0 -138 8 -140", "#d99a1c", 7, b);
    const wing = [G(b), G(b)]; shape("M0 0Q-34 8 -30 44Q0 40 10 12Z", "#d99a1c", wing[0]); shape("M0 0Q34 8 30 44Q0 40 -10 12Z", "#d99a1c", wing[1]);
    const face = G(b), eyes = [-14, 24].map((x) => { const e = G(face); e.x = x; dot(0, 0, 13, C.white, e); e.p = dot(0, 0, 7, C.ink, e); return e; }), low = shape("M-10 0L10 0L1 15Z", "#c45f12", face), up = shape("M-13 0Q0 -13 14 0L2 9Z", "#e8791f", face);
    g.pose = ({ x, y, s = 1.35, talk = false, flap = 0, look = [0.4, 0], up: h = 0, tilt = 0, mood = "smile", walk = 0, lift = false }) => {
      const open = talk ? Math.max(0, Math.sin(T * 17) * 0.6 + Math.sin(T * 7.3) * 0.5) : 0, bob = Math.sin(T * 3) * 1.6 - open * 3, st = Math.sin(walk * Math.PI) * 12;
      put(g, x, y + h, s, tilt); put(b, 0, bob);
      legs.forEach((l, i) => { const f = (i ? 17 : -15) + (i ? st : -st); set(l, { d: `M${i ? 16 : -14} -16L${f} -2M${f - 10} 0H${f + 12}` }); });
      if (lift) set(legs[1], { d: "M16 -16L30 -20L26 -9M18 -7H38" });
      const a = flap ? 50 + 45 * Math.sin(T * 24) : 4 + 3 * Math.sin(T * 3); put(wing[0], -44, -78, 1, a); put(wing[1], 48, -76, 1, -a);
      put(face, look[0] * 8, -78 + look[1] * 7); const shut = mood === "shut" || (T + 1.1) % 3.3 > 3.17 ? 0.1 : 1; eyes.forEach((e) => { put(e, e.x, 0, 1, 0, shut); set(e.p, { cx: look[0] * 5, cy: look[1] * 5 }); });
      put(up, 8 + look[0] * 6, 19 - open * 3); put(low, 8 + look[0] * 6, 22 + open * 9); op(low, 1); return g;
    };
    return g;
  };

  // A big open hand, palm to us, about 420 high. show([0..1 x5]) raises thumb-side finger first; the fifth is the thumb.
  const palm = (p = "art", skin = "#c98f63", sleeve = C.red) => {
    const g = G(p), fs = [0, 1, 2, 3].map(() => { const f = G(g); box(-25, -185, 50, 210, skin, f, 25); return f; }), th = G(g); box(-24, -140, 48, 170, skin, th, 24);
    box(-108, -50, 216, 190, skin, g, 62); box(-84, 122, 168, 80, sleeve, g, 16); const fold = [0, 1, 2, 3].map((i) => oval([-78, -26, 26, 78][i], -14, 25, 34, "#d9a176", g));
    g.show = (k) => { fs.forEach((f, i) => { put(f, [-78, -26, 26, 78][i], -20, 1, [-9, -3, 3, 9][i], 0.12 + 0.88 * k[i]); op(fold[i], 1 - k[i]); }); put(th, -88, 50, 1, -52 + 40 * (1 - k[4]) , 0.2 + 0.8 * k[4]); };
    return g;
  };

  // Clapping at the given seconds: hands for pose(), and whether they meet now. wide: seconds the hands take to come together.
  const claps = (times, wide = 0.1) => { const near = Math.min(...times.map((c) => (T < c ? (c - T) / wide : (T - c) / wide))), o = clamp(near); return { lh: [-8 - 62 * o, -150 - UP - 12 * o], rh: [8 + 62 * o, -150 - UP - 12 * o], hit: times.some((c) => T >= c && T < c + 0.16) }; };

  /* ---- counting ---- */
  // A big number in a coloured disc, for the corner of the screen.
  const badge = (x, y, r = 105, p = "art") => { const g = G(p); g.c = dot(0, 0, r, C.red, g, { stroke: C.white, "stroke-width": 12 }); g.t = say(0, r * 0.45, "", r * 1.35, C.white, g); g.show = (n, k, fill = C.red) => { set(g.t, { text: n }); set(g.c, { fill }); put(g, x, y, Math.max(0.001, k)); op(g, k > 0.01 ? 1 : 0); }; return g; };
  // [[moment, number], ...] shows the last one reached, each arriving with a bounce; gone at `end`.
  const counter = (b, list, end, fill) => { let i = list.findLastIndex(([r]) => T >= at(r)); if (i < 0) return b.show("", 0); b.show(list[i][1], (0.6 + 0.4 * pop(list[i][0], 0.35)) * (i ? 1 : Math.min(1, pop(list[0][0], 0.35) * 2)) * (end ? 1 - go(end, 0.3) : 1), fill); };
  // Sparkles that fly out at ref.
  const bursts = [], stars = (n = 14, p = "art") => { const g = G(p); bursts.push(g); const e = Array.from({ length: n }, (_, i) => shape("M0 -22L6 -7L22 -6L10 4L14 20L0 11L-14 20L-10 4L-22 -6L-6 -7Z", [C.gold, C.red, C.blue, C.white][i % 4], g)); g.burst = (ref, x, y, R = 260) => { const k = clamp((T - at(ref)) / 1.1); op(g, k > 0 && k < 1 ? 1 : 0); e.forEach((s, i) => { const a = (i / n) * 6.283 + 0.3, q = 1 - (1 - k) ** 3, d = R * q * (0.75 + 0.25 * ((i * 7) % 5) / 4); put(s, x + d * Math.cos(a), y + d * Math.sin(a) * 0.8 + 120 * k * k, 1.5 * (1 - k * k), k * 200 + i * 40); }); }; return g; };
  // A ring drawn round something to point at it.
  const ring = (p = "art", c = C.red) => { const e = oval(0, 0, 10, 10, "none", p, { stroke: c, "stroke-width": 12, "stroke-dasharray": "1", pathLength: 1 }); e.show = (x, y, rx, ry, k) => { set(e, { cx: x, cy: y, rx, ry, "stroke-dashoffset": 1 - k }); op(e, k > 0.01 ? 1 : 0); }; return e; };

  // Hops from place to place: starts at [x, y], then [[moment, seconds, x, y], ...]; h is how high each hop goes.
  const trip = ([x, y], list, h = 200) => { let u = 0; for (const [r, d, X, Y] of list) { const k = go(r, d); x += (X - x) * k; y += (Y - y) * k; u += 4 * k * (1 - k); } return [x, y - h * u]; };
  // Shows one scene at a time: [[drawing, moment it starts], ...], the first from the beginning. Gives the number of the scene.
  // A new page stays empty until its first word or picture. Until then the last page is held, so that the viewer never looks at empty paper.
  let page = 0;
  const seen = (e) => { const s = e.style, a = (k) => e.getAttribute(k); if (s.display === "none" || (s.opacity !== "" && s.opacity < 0.03) || /scale\((0|0\.0[01]\d*)[ )]/.test(a("transform"))) return false; const g = e.tagName; return g === "g" ? [...e.children].some(seen) : g === "text" ? !!e.textContent.trim() : g === "path" ? !!a("d") && !(a("pathLength") && a("stroke-dashoffset") > 0.99) : g === "rect" ? a("width") > 1 && a("height") > 1 : g === "circle" ? a("r") > 1 : true; };
  const empty = () => page && page[0].base && ![...page[0].children].slice(page[0].base).some(seen);
  const scenes = (list) => { const i = Math.max(0, list.findLastIndex(([, r]) => T >= (r === undefined ? -1 : at(r)))); page = i ? [list[i][0], at(list[i][1])] : 0; list.forEach(([g]) => op(g, g === list[i][0] ? 1 : 0)); return i; };

  // The opening card and the goodbye, the same in every lesson.
  // Ages 9 and up: cream squared paper, and a title page in book type. Noor and Sami only open and close the lesson.
  const squares = (g, step = 120) => { let d = ""; for (let x = step / 2; x < 1920; x += step) d += `M${x} 0V1080`; for (let y = step / 2; y < 1080; y += step) d += `M0 ${y}H1920`; return ln(d, "#e6dfcf", 3, g); };
  const paperFilm = (name, draw) => {
    const card = G(); box(0, 0, 1920, 1080, "#f4efe4", card, 0); squares(card); const w = name.length, z = Math.min(/^HCF/.test(name) ? 108 : 190, w > 34 ? 66 : w > 26 ? 80 : w > 23 ? 92 : w > 19 ? 112 : w > 15 ? 128 : w > 11 ? 150 : 190, AGE === 10 ? 2430 / w : 190);
    const t0 = say(150, 330, window.LABEL || `Age ${AGE}  ·  ${window.SUBJECT || "Math"}`, 62, "#6b6860", card, { "text-anchor": "start" }), t1 = say(146, 500, name, z, C.ink, card, { "text-anchor": "start" }), rule = ln("M150 580H1050", C.red, 9, card, { pathLength: 1, "stroke-dasharray": 1 }), kids = AGE < 15, a = kids && kid("noor", card), b = kids && kid("sami", card), wv = ln("", C.blue, 12, card), pt = dot(0, 0, 20, C.gold, card, { stroke: C.ink, "stroke-width": 6 }), ax = ln(kids ? "" : "M150 830H1800", C.ink, 6, card); if (kids) ln("M0 1010H1920", "#d9d1c0", 6, card); else op(pt, 0);
    const wave15 = () => { const k = go(0.1, 1.9), X = 150 + 1600 * k, Y = (x) => 830 - 120 * Math.sin((x - 150) / 85) * Math.exp(-(x - 150) / 1500); let d = "M150 830"; for (let x = 156; x <= X; x += 6) d += `L${x} ${Y(x).toFixed(1)}`; set(wv, { d }); set(pt, { cx: X, cy: Y(X) }); op(pt, 1); };
    op(pt, kids ? 0 : 1); window.L.lesson((t) => { T = t; bursts.forEach((g) => op(g, 0)); draw(t); if (t > 3 && window.L.hold && empty()) { op(card, 0); window.HELD = (window.HELD || 0) + 1; T = page[1] - 0.02; window.L.hold(T); draw(T); bursts.forEach((g) => op(g, 0)); return; } const out = go(2.0, 0.55); op(card, out < 1 ? 1 : 0); put(card, 0, -1130 * out);
      if (out < 1) { set(rule, { "stroke-dashoffset": 1 - go(0.4, 0.9) }); if (!kids) return wave15(); a.pose({ x: 1400, y: 960, s: 1.45, lh: wave(-1), mood: "open" }); b.pose({ x: 1700, y: 960, s: 1.45, rh: wave(1), mood: "open" }); } });
  };
  const film = (name, draw) => {
    if (PAPER) return paperFilm(name, draw);
    const card = G(), pane = box(0, 0, 1920, 1080, BOOK ? "#e9d3a6" : "#ffd88a", card, 0), spots = Array.from({ length: 26 }, (_, i) => dot((i * 397) % 1920, (i * 251) % 1080, 26 + ((i * 13) % 30), (BOOK ? ["#e2c68f", "#f1e0bb"] : ["#ffcb66", "#ffe3a8"])[i % 2], card));
    if (BOOK) { box(70, 60, 1780, 960, C.cream, card, 36, { stroke: C.dark, "stroke-width": 10 }); box(100, 90, 1720, 900, "none", card, 22, { stroke: C.gold, "stroke-width": 7 }); for (const [x, y] of [[100, 90], [1820, 90], [100, 990], [1820, 990]]) { dot(x, y, 34, C.gold, card); dot(x, y, 18, C.cream, card); } wash(card, [[960, 860, 760, 130, "#94c973", 0.7]]); }
    const t1 = say(960, 330, name, name.length > 30 ? 92 : name.length > 25 ? 108 : name.length > 22 ? 128 : 150, C.ink, card), a = kid("noor", card), b = kid("sami", card), c = pip(card), last = () => window.TOTAL;
    window.L.lesson((t) => {
      T = t; bursts.forEach((g) => op(g, 0)); draw(t);
      const out = go(2.0, 0.55), back = 0; op(card, out < 1 ? 1 : 0); put(card, 0, -1130 * out);
      if (out < 1) { put(t1, 0, 0); a.pose({ x: 640, y: 960, s: 1.7, rh: undefined, lh: wave(-1), mood: "open", up: hop(0.5, 40) }); b.pose({ x: 1280, y: 960, s: 1.7, rh: wave(1), mood: "open", up: hop(0.75, 40) }); c.pose({ x: 960, y: 960, s: 1.7, flap: t > 0.9 && t < 1.7, up: hop(0.95, 120, 0.7) }); spots.forEach((s, i) => set(s, { cy: ((i * 251) % 1080) + 12 * Math.sin(t * 2 + i) })); }
    });
  };
  // A few friends who stay where they are: crew(p, { noor: [x, y, size], pip: [...] }), then go({ noor: { mood: ... } }) in every frame.
  // They look at the middle, Pip's beak moves when Pip speaks, and all of them wave at "Bye-bye".
  const last = Object.keys(window.CUES || {}).at(-1), BYE = PAPER ? `${last}` : `${last}:bye-bye`, chat = Object.keys(window.CUES || {}).filter((k) => /^pip\d*$|^pd$|^rem$/.test(k));
  const crew = (p, who) => { const e = Object.entries(who).map(([k, v]) => [k, v, k === "pip" ? pip(p) : kid(k, p)]), g = { bye: BYE };
    g.go = (more = {}) => { const b = T >= at(BYE) - 0.15; e.forEach(([k, [x, y, s = 1.5], d], i) => { const m = more[k] || {}, X = m.x ?? x, side = X < 960 ? 1 : -1; if (m.hide) return op(d, 0); op(d, 1);
      d.pose(k === "pip" ? { x, y, s, look: [side * 0.6, -0.2], talk: chat.some((c) => during(c)), ...m, ...(b ? { up: hop(BYE, 90), flap: 1 } : {}) } : { x, y, s, look: [side * 0.7, -0.15], ...m, ...(b ? { mood: "open", lh: side < 0 ? wave(-1) : undefined, rh: side > 0 ? wave(1) : undefined } : {}) }); }); };
    e.forEach(([k, , d]) => { g[k] = d; }); return g; };
  window.K = { squares, PAPER, crew, wash, BOOK, C, G, put, op, dot, oval, box, shape, ln, say, pop, hop, hops, during, shake, cloud, meadow, room, kid, pip, wave, palm, arrow: window.L.arrow, claps, badge, counter, stars, ring, trip, scenes, film, now: () => T };
})();
