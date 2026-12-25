/* Shared parts for every lesson.

   A moment is written as a string:
     "sum"          when the narration line with id "sum" starts
     "sum:eight"    when the word "eight" is spoken in that line
     "sum:two#2"    the second "two" in that line
     "sum.end"      when the line ends
     "sum:eight+0.4" any of these, shifted by seconds
   In the page, data-in and data-out fade an element at those moments. */
(() => {
  const cues = window.CUES, NS = "http://www.w3.org/2000/svg";
  const $ = (id) => document.getElementById(id);

  const at = (ref) => {
    if (!isNaN(ref)) return Number(ref);
    const m = /^(\w+)(\.end)?(?::([^#+]+?))?(?:#(\d+))?([+-][\d.]+)?$/.exec(ref);
    if (!m || !cues[m[1]]) throw new Error(`Unknown moment: ${ref}`);
    const [start, stop, words] = cues[m[1]];
    let t = m[2] ? stop : start;
    if (m[3]) {
      const hits = words.filter(([w]) => w === m[3].toLowerCase());
      const hit = hits[(m[4] || 1) - 1];
      if (!hit) throw new Error(`No such word: ${ref}`);
      t = hit[1];
    }
    return t + Number(m[5] || 0);
  };
  const clamp = (x) => Math.min(1, Math.max(0, x));
  const ease = (x) => (x < 0.5 ? 4 * x ** 3 : 1 - (2 - 2 * x) ** 3 / 2);
  let now = 0;
  // 0 before the moment, 1 once `d` seconds have passed, eased between.
  const go = (ref, d = 0.6) => ease(clamp((now - at(ref)) / d));
  const line = (ref, d) => clamp((now - at(ref)) / d);
  const show = (from, to, d = 0.4) => go(from, d) * (to ? 1 - go(to, d) : 1);
  // A value that eases from one keyframe to the next: [moment, seconds, value].
  const track = (first, ...keys) => keys.reduce((v, [ref, d, to]) => v + (to - v) * go(ref, d), first);

  const set = (e, attrs) => {
    if (typeof e === "string") e = $(e);
    for (const k in attrs) k === "text" ? (e.textContent = attrs[k]) : k === "o" ? (e.style.opacity = attrs[k]) : e.setAttribute(k, attrs[k]);
    return e;
  };
  const add = (tag, attrs, parent = "art") => {
    const e = document.createElementNS(NS, tag);
    set(e, attrs);
    (typeof parent === "string" ? $(parent) : parent).appendChild(e);
    return e;
  };
  const fix = (v, n = 0) => (Math.abs(v) < 0.5 * 10 ** -n ? 0 : v).toFixed(n).replace("-", "−");

  // Arrow outline between two points in pixels.
  const arrow = (x1, y1, x2, y2, w = 14) => {
    const L = Math.hypot(x2 - x1, y2 - y1);
    if (L < 1) return "";
    const h = Math.min(w * 3.2, L * 0.6), c = (x2 - x1) / L, s = (y2 - y1) / L;
    return "M" + [[0, -w / 2], [L - h, -w / 2], [L - h, -w * 1.45], [L, 0], [L - h, w * 1.45], [L - h, w / 2], [0, w / 2]]
      .map(([x, y]) => `${(x1 + x * c - y * s).toFixed(2)} ${(y1 + x * s + y * c).toFixed(2)}`).join("L") + "Z";
  };

  // Axes over the range [x0, x1] by [y0, y1], drawn in a pixel box.
  const plane = ({ x: [x0, x1], y: [y0, y1], box: [l, t, w, h] = [95, 75, 930, 930], step = [1, 1], parent = "art" }) => {
    const X = (x) => l + ((x - x0) / (x1 - x0)) * w, Y = (y) => t + h - ((y - y0) / (y1 - y0)) * h;
    const g = add("g", {}, parent);
    const rule = (a, main) => add("line", { ...a, stroke: main ? "#22252b" : "#d9d1c0", "stroke-width": 3 }, g);
    for (const pass of [false, true]) {
      if (step[0]) for (let i = Math.ceil(x0 / step[0]); i * step[0] <= x1 + 1e-9; i++) if (!i === pass) rule({ x1: X(i * step[0]), x2: X(i * step[0]), y1: t, y2: t + h }, pass);
      if (step[1]) for (let i = Math.ceil(y0 / step[1]); i * step[1] <= y1 + 1e-9; i++) if (!i === pass) rule({ y1: Y(i * step[1]), y2: Y(i * step[1]), x1: l, x2: l + w }, pass);
    }
    // The graph of f from a to b; leaves out what falls outside the box.
    const path = (f, a, b, n = 160) => {
      let d = "", pen = false;
      if (b - a < 1e-6) return "";
      for (let i = 0; i <= n; i++) {
        const x = a + ((b - a) * i) / n, y = f(x);
        if (y < y0 - 1e-9 || y > y1 + 1e-9 || !isFinite(y)) { pen = false; continue; }
        d += `${pen ? "L" : "M"}${X(x).toFixed(2)} ${Y(y).toFixed(2)}`;
        pen = true;
      }
      return d;
    };
    // An arrow between two points of the plane.
    const vec = (xa, ya, xb, yb, w) => arrow(X(xa), Y(ya), X(xb), Y(yb), w);
    return { X, Y, path, g, vec };
  };

  // A horizontal number line from x0 to x1 at height y.
  const numline = ({ x0, x1, y = 540, l = 130, w = 860, step = 1, parent = "art", labels = true }) => {
    const X = (x) => l + ((x - x0) / (x1 - x0)) * w;
    add("line", { x1: l - 25, x2: l + w + 25, y1: y, y2: y, stroke: "#22252b", "stroke-width": 4 }, parent);
    for (let v = x0; v <= x1 + 1e-9; v += step) {
      add("line", { x1: X(v), x2: X(v), y1: y - 14, y2: y + 14, stroke: "#22252b", "stroke-width": 4 }, parent);
      if (labels) add("text", { x: X(v), y: y + 74, "text-anchor": "middle", class: "sm q", text: fix(v) }, parent);
    }
    return X;
  };

  const lesson = (draw = () => {}) => {
    const fades = [...document.querySelectorAll("[data-in], [data-out]")].map((e) => [e, e.dataset.in || -9, e.dataset.out]);
    fades.forEach(([, a, b]) => { at(typeof a === "string" ? a : 0); if (b) at(b); });
    const render = (t) => {
      now = t;
      for (const [e, a, b] of fades) e.style.opacity = show(a, b);
      // The bar that runs down while the viewer answers the question.
      const wait = $("wait");
      if (wait) {
        const a = at("quiz.end"), b = at("answer");
        wait.style.transform = `scaleX(${1 - clamp((t - a) / (b - a))})`;
        wait.style.opacity = t > a - 0.3 && t < b ? 1 : 0;
      }
      draw(t);
    };
    const clock = { now: 0, set time(v) { this.now = v; render(v); }, get time() { return this.now; } };
    const tl = gsap.timeline({ paused: true });
    tl.fromTo(clock, { time: 0 }, { time: window.TOTAL, duration: window.TOTAL, ease: "none" }, 0);
    render(0);
    window.__timelines = window.__timelines || {};
    window.__timelines.main = tl;
  };
  window.L = { hold: (t) => { now = t; }, $, at, go, line, show, track, set, add, fix, arrow, plane, numline, lesson, clamp, R: Math.PI / 180 };
})();
