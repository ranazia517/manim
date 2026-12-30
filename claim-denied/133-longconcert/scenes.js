const BG = ["#6a4a9a", "#7756a8"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const PIPES = [[-210, 330], [-150, 420], [-90, 500], [-30, 560], [30, 560], [90, 500], [150, 420], [210, 330]];
const organ = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0, n = o.n ?? 8; return g(x, y, s, o.r || 0, PIPES.map(([a, h], i) => i < n || o.drop === undefined ? g(a, i === 7 && o.drop !== undefined ? -900 * (1 - o.drop) : 0, 1, 0, cut(box(-25, -h - 150, 50, h, i === 7 && o.drop !== undefined ? MUST : "#c9ced8", 10), "big") + box(-13, -230, 26, 34, "#4a5060", 8)) : "").join("")
  + cut(box(-270, -170, 540, 460, "#8a5a34", 14), "big") + cut(box(-300, -190, 600, 40, "#6d4527", 8)) + (o.who ? (o.blink ? line("M-140 -60H-50M50 -60H140", 12, INK) : cut(el(-95, -60, 54, 58, "#fff") + el(95, -60, 54, 58, "#fff")) + el(-95 + 20 * L, -52, 21, 25, INK) + el(95 + 20 * L, -52, 21, 25, INK) + (o.lid ? p("M-151 -66A56 60 0 0 1 -39 -66Z", "#6d4527") + p("M39 -66A56 60 0 0 1 151 -66Z", "#6d4527") : "")) + (o.sad ? line("M-150 -122L-60 -146M150 -122L60 -146", 13, INK) : "")
  + cut(box(-170, 50, 340, 74 + 56 * m, "#2a1b16", 20)) + lite(() => Array.from({ length: 9 }, (_, i) => box(-156 + i * 35, 62, 31, 40, "#fff", 3)).join("") + [0, 1, 3, 4, 5, 7].map((i) => box(-132 + i * 35, 62, 17, 23, INK, 2)).join("")) : cut(box(-180, 20, 360, 60, "#2a1b16", 6)) + lite(() => Array.from({ length: 10 }, (_, i) => box(-170 + i * 34, 28, 30, 40, "#fff", 3)).join("")))); };
const church = () => box(-20, -20, 1120, 1960, "#d8cbb4", 0) + lite(() => Array.from({ length: 40 }, (_, i) => box((i % 6) * 200 - 60 + (Math.floor(i / 6) % 2) * 100, 280 + Math.floor(i / 6) * 170, 150, 90, "#cbbca2", 8)).join("")) + [120, 960].map((x) => cut(p(`M${x - 80} 820V520Q${x} 380 ${x + 80} 520V820Z`, "#8fc7d8")) + line(`M${x} 440V820M${x - 80} 640H${x + 80}`, 9, "#6d6350")).join("") + layer("M-20 1400H1100V1960H-20Z", "#a08a6c");
const lady = (o = {}) => person({ who: "P", skin: "#edc09a", shirt: "#5a3f86", trousers: "#2a2436", hat: "long", hatColor: "#c98a3c", ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), lady({ look: .6, armL: 14, ...o }));
const mnote = (x, y, s, r = 0) => g(x, y, s, r, line("M34 40V-90L90 -70", 13, INK) + el(8, 44, 32, 24, INK));
const sing = (t) => [0, 1, 2].map((i) => { const q = ((t * .45 + i / 3) % 1); return mnote(560 + 170 * i + 26 * Math.sin(t * 3 + i), 660 - 260 * q, .9 * Math.min(1, 4 * q, 4 * (1 - q)) + .001, 8 * Math.sin(t * 4 + i)); }).join("");
const folk = (n, y, s) => Array.from({ length: n }, (_, i) => g(90 + (i % 7) * 152 + (Math.floor(i / 7) % 2) * 70, y + Math.floor(i / 7) * 130, s, 0, person({ who: "", shirt: [MUST, TEAL, "#7a4a9a", "#e8553f", "#3f9a55"][i % 5], hat: ["short", "long", "bun", "bald", "cap", "brim"][i % 6], hatColor: ["#5a3a28", "#2a1b16", "#c98a3c", "#8a8a92", "#2a4a8a", "#5a3a28"][i % 6], skin: ["#edc09a", "#8a5a3c", "#d9a27c"][i % 3], look: 0, mood: .6, armL: 14, armR: 14 }))).join("");
episode({ no: "133", scenes: [
  [0, (t) => church() + organ(740, 1210, .82) + sing(t) + tag(700, 480, go(t, .9, .2, back), -4, 540, RED, "639 YEARS", 104) + M({ mood: 1, armR: 116, blink: blinkAt(1.3) })],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => { const k = t > E.silent; return church() + organ(740, 1210, .82) + tag(720, 480, go(t, at("p2"), .2, back), -4, 380, INK, "2001", 124) + (k ? g(740, 760, go(t, E.silent, .2, back) + .001, 0, cut(box(-210, -60, 420, 120, "#fff", 50), "big") + txt("(silence)", 0, 24, 76, "#8a8a92")) : "") + M({ mood: k ? .2 : 1, armR: k ? 60 : 112, blink: blinkAt(at("p2", 2.4)) }); }],
  [at("c1", -.35), (t) => plain("#b08a5c", "#ba9566") + organ(540, 1110, 1.15, { who: "C", sad: 1, look: Math.sin(t * 6) * .8, r: .5 * Math.sin(t * 40), blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .4, brow: .5 }),
  [at("p3", -.2), (t) => church() + organ(740, 1210, .82) + box(470, 640, 700, 26, INK, 13) + mnote(480 + ((t * 60) % 500), 620, 1) + tag(720, 480, go(t, E.two, .2, back), -4, 500, "#6a4a9a", "2.5 YEARS", 96) + M({ mood: 1, armR: 118, blink: blinkAt(at("p3", 1.2)) })],
  [at("c2", -.3), (t) => plain("#b08a5c", "#ba9566") + organ(540, 1110, 1.15 + .012 * Math.sin(t * 9), { who: "C", sad: 1, look: 0, blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => church() + organ(740, 1130, .82, { n: 7, drop: go(t, E.note - .3, .35) }) + (t > E.note ? sing(t) : "") + folk(14, 1700, .5) + tag(740, 500, go(t, at("p4", .6), .2, back) * (t < E.note - .3 ? 1 : 0), -4, 500, "#3f9a55", "150 FANS", 104) + M({ mood: 1, armR: 118, blink: blinkAt(at("p4", 1.7)) })],
  [at("c3", -.3), (t) => plain("#b08a5c", "#ba9566") + sing(t) + organ(540, 1110, 1.15, { who: "C", lid: 1, look: .2, blink: blinkAt(end("c3", .1)) })],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => church() + organ(740, 1210, .82) + (t > E.ticket ? g(720, 760, go(t, E.ticket, .25, back) + .001, -6 + sway(2), cut(box(-270, -110, 540, 220, MUST, 14), "big") + line("M130 -100V100", 7, INK) + txt("TICKET", -70, -8, 92, INK) + txt("4 Sept 2640", -70, 66, 54, INK) + txt("1", 200, 34, 100, RED)) : "") + tag(720, 480, go(t, at("p5"), .2, back), -4, 380, INK, "2640", 124) + M({ mood: 1, armR: 100, blink: blinkAt(at("p5", 1.6)) })],
  [at("c4", -.35), (t) => plain("#b08a5c", "#ba9566") + organ(540, 1110, 1.15, { who: "C", lid: 1, look: -.4, blink: blinkAt(end("c4", .1)) })],
  [at("a5", -.45), (t) => claimForm(t, { no: "133", rows: [["LENGTH", "639 years"], ["STARTED", "2001"], ["ENDS", "2640"], ["ENCORE", "No"]], verdict: "NO RUSH", ok: true, foot: ["True story.", "Halberstadt, Germany."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    const room = box(-20, -20, 1120, 1960, "#e4d6ee", 0) + layer("M-20 1360H1100V1960H-20Z", "#9a86b0");
    if (a > .5) { const q = clamp((a - .9) / 4); return room + organ(790, 1370, .62) + mnote(700 + 26 * Math.sin(t * 3), 840, .8, 8 * Math.sin(t * 4)) + g(290, 1700, 1.0, 0, adjuster({ look: .8, lid: mix(.1, .9, q), brow: .6, arm: 20, blink: blinkAt(E.last + 3.6) })) + note(t, "Next new note:", "October 2027."); }
    return room + organ(310, 1190, .72, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
