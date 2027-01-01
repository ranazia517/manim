const AIR = "#bfe3ea", SEA2 = "#1d7f8c", PEEL = "#f2c230", BAG = "#3d3550", BAG2 = "#574c70", DOCK = "#a8703f", WALL = "#d95f43", WALL2 = "#e27056", GREEN = "#2f6f66", GREEN2 = "#37796f", GREY = "#8a95a3";
HATS.skipper = (c) => `<g transform="translate(0 -36)">${HATS.officer(c)}</g>`;
const skipper = (o = {}) => person({ who: "C", skin: "#e3a98a", shirt: "#27496d", trousers: "#2f3b4d", shoes: "#2c2338", hat: "skipper", hatColor: CREAM, brows: "#8d8a92", beard: "#e9e4dc", deco: [-420, -340, -260].map((y) => el(-26, y, 10, 10, MUST) + el(26, y, 10, 10, MUST)).join(""), ...o });
const carolina = (o = {}) => person({ who: "N", skin: "#c98a62", shirt: "#4e8f5b", trousers: "#5b5672", hat: "brim", hatColor: "#c9a06a", moustache: "#4b2a18", mood: 1, brows: "#4b2a18", ...o });
const louisiana = (o = {}) => person({ who: "L", skin: "#8a5638", shirt: "#8c4fa0", trousers: "#8c4fa0", hat: "bun", hatColor: "#2c1d1a", brows: "#2c1d1a", glasses: true, deco: p("M-40 -500L0 -420L40 -500Z", CREAM), ...o });
// One piece of garbage: bag, box, fish bone, tyre, can.
const junk = (i) => [() => p("M-60 50Q-90 -30 -20 -50L-34 -84L34 -84L20 -50Q90 -30 60 50Z", i % 2 ? BAG : BAG2) + line("M-22 -52H22", 7, "#8d80a8"),
  () => box(-56, -46, 112, 92, "#c99a5e", 4) + line("M-56 -14H56M0 -46V-14", 6, "#93683a"),
  () => line("M-60 0H40M-34 -24V24M-8 -28V28M18 -20V20", 9, CREAM) + p("M40 -26L84 0L40 26Z", CREAM) + p("M-60 0L-88 -24V24Z", CREAM) + el(58, -3, 6, 6, INK),
  () => el(0, 0, 58, 58, "#2c2838") + el(0, 0, 28, 28, GREY),
  () => box(-34, -52, 68, 104, "#b9c2cc", 8) + box(-34, -26, 68, 52, RED, 0),
  () => p("M-50 10Q0 -70 50 10L30 14Q0 -26 -30 14Z", PEEL) + p("M-6 -34L6 -34L14 40L-8 44Z", "#e0ac1c")][Math.floor(rnd(i + 3) * 6)]();
const heap = (w, h, n) => lite(() => p(`M${-w} 10Q${-w * .8} ${-h * .8} ${-w * .3} ${-h * .82}Q0 ${-h * 1.1} ${w * .35} ${-h * .8}Q${w * .85} ${-h * .7} ${w} 10Z`, BAG) + Array.from({ length: n }, (_, i) => { const u = i / n, r = rnd(i + 40), q = r * 2 - 1, x = q * w * .92, y = -h * Math.sqrt(1 - .8 * q * q) * (1 - .85 * u) * .86; return g(x, y - 20, .95, rnd(i + 9) * 80 - 40, junk(i)); }).join(""));
const flat = "M-440 -10H440L410 90H-410Z";
const barge = (n = 34) => g(0, 0, 1, 0, heap(390, 330, n)) + cut(p(flat, "#7a4038") + line("M-420 16H420", 8, "#5a2b28") + txt("MOBRO", 0, 72, 54, CREAM), "big");
const tug = () => cut(box(-70, -190, 150, 120, CREAM, 6) + box(-48, -170, 44, 44, "#7fb7c4") + box(14, -170, 44, 44, "#7fb7c4") + box(-10, -270, 50, 90, RED, 4) + box(-10, -250, 50, 18, CREAM, 0) + p("M-160 -80H170L130 60H-120Z", "#27496d") + line("M-150 -56H160", 9, RED), "big") + g(15, -280, .4, 0, smoke(4, "#7d7889"));
const waves = (y, ph = 0) => { const w = Math.sin(Math.floor(T * 6) / 6 * 1.8 + ph) * 16; return g(w, 0, 1, 0, layer(`M-200 ${y}Q-120 ${y - 34} -40 ${y}T120 ${y}T280 ${y}T440 ${y}T600 ${y}T760 ${y}T920 ${y}T1080 ${y}T1300 ${y}V2200H-200Z`, ph ? "#58b8b4" : SEA)); };
const sky = (c = AIR) => box(-200, -200, 1500, 2400, c, 0) + sun(850, 400) + cloud(230, 330, 1);
const bob = (t) => Math.sin(Math.floor(t * 6) / 6 * 2.2) * 9;
// The barge calling at a place.
const convoy = (t, x, y, s, flip = 1) => g(x, y + bob(t), [s * flip, s], 0, line("M430 20Q520 60 600 0", 8, INK) + g(720, 10, .95, 0, tug())) + g(x, y + bob(t), s, sway(.3), barge());
const call = (t, name, c, t0, who) => sky() + waves(1010) + convoy(t, mix(-200, 200, go(t, t0, .9)), 1060, .62) + waves(1130, 1) + layer("M560 1290Q700 1230 1300 1220V2200H500Z", c) + sign(790, 560, 2, 500, 170, "#2f7f68", [[name, 28, Math.min(100, 780 / name.length), "#fff"]], 720) + (who || "");
const no = (t, s, inner) => { const k = go(t, s, .25, back); return g(540, mix(2500, 1980, k), 1.45, sway(.5), inner); };
const noSign = g(0, -20, 1, 0, cut(box(-9, -10, 18, 150, "#8a5a3c") + el(0, -90, 110, 110, RED) + el(0, -90, 92, 92, "#fff"), "big") + txt("NO", 0, -50, 110, RED));
const close = (t, a, b, o, extra = "") => plain(a, b) + g(540, 2010, 1.72, sway(.5), adjuster(o)) + extra;
const jet = (x, y, s) => g(x, y, s, -8, cut(p("M-200 20L-150 -20H60L190 10L60 40H-150Z", GREY) + p("M-40 10L-130 110H-60L50 14Z", "#6e7a89") + p("M-170 -14L-210 -90H-160L-110 -18Z", "#6e7a89") + el(80, -4, 34, 14, "#bfe8ee"), "big") + line("M-220 14H-420M-220 34H-360", 12, "#fff"));
const navy = (x, y) => g(x, y, 1, 0, cut(box(-90, -330, 180, 130, "#a9b3be", 4) + box(-30, -470, 22, 150, GREY, 2) + box(-68, -300, 136, 34, "#2c3a4a", 4) + box(-200, -210, 400, 80, "#9aa5b1", 4) + line("M-230 -190L-370 -250", 24, "#6e7a89") + el(-220, -170, 56, 46, "#6e7a89") + p("M-430 -140H400L340 60H-330Z", GREY) + line("M-390 -100H370", 7, "#6e7a89") + p("M-10 -470H110V-400H-10Z", "#fff") + p("M-10 -470H30V-400H-10Z", "#1f8a56") + p("M70 -470H110V-400H70Z", RED), "big"));
const shirt = (t) => g(540, 960, mix(.4, 1, go(t, EV.shirt, .3, back)), sway(1) * 2, cut(p("M-190 -440Q0 -350 190 -440L450 -300L370 -90L270 -140V470H-270V-140L-370 -90L-450 -300Z", CREAM) + line("M-190 -440Q0 -340 190 -440", 16, "#d9cfc0") + txt("GARBAGE BARGE", 0, -160, 66, INK) + txt("WORLD TOUR", 0, 290, 84, RED) + txt("'87", 0, 400, 110, INK), "big") + g(0, 120, .42, 0, barge(20)));
const plant = (t) => box(-200, -200, 1500, 2400, "#f0a56b", 0) + layer("M-200 1180H1300V2200H-200Z", "#6f6a86") + g(760, 560, 1.3, 0, smoke(6, "#5a5468")) + cut(box(690, 540, 140, 700, "#a5483f", 4) + box(690, 580, 140, 40, CREAM, 0) + box(690, 680, 140, 40, CREAM, 0) + box(120, 820, 700, 460, "#8a5a5a", 6) + box(250, 960, 440, 320, "#2b1c22", 10) + box(170, 850, 600, 80, CREAM, 6) + txt("INCINERATOR", 470, 912, 68, INK), "big") + g(470, 1270, 1.05, 0, fire(1)) + g(330, 1270, .7, 0, fire(4)) + g(610, 1270, .7, 0, fire(8))
  + lite(() => [0, 1, 2, 3].map((i) => { const u = (t * 1.1 + i / 4) % 1; return g(mix(-80, 470, u), 1230 - 420 * u * (1 - u) * 2, 1.2 - .5 * u, u * 300, junk(i * 3 + 1)); }).join(""));
const mound = (t, name) => box(-200, -200, 1500, 2400, "#a8dbe6", 0) + sun(210, 420) + cloud(760, 330, 1) + layer("M-200 1080Q300 990 700 1060T1300 1020V2200H-200Z", "#7da14c") + (name ? sign(540, 640, -2, 760, 230, "#2f7f68", [["WELCOME TO", -30, 70, "#fff"], ["ISLIP, NEW YORK", 66, 92, MUST]], 560) : "") + layer("M-200 1230Q540 1170 1300 1240V2200H-200Z", "#8fb35a") + cut(p("M200 1360Q300 1130 520 1110Q760 1100 880 1360Z", "#8c8794") + [0, 1, 2, 3, 4, 5].map((i) => el(330 + i * 88, 1290 - 60 * Math.sin(i / 5 * 3.1), 22, 14, "#a9a4b0")).join(""), "big");
const digger = (t) => mound(t, false) + g(300, 1840, 1.2, sway(.5), skipper({ look: .5, armR: 62 + 30 * Math.sin(t * 7), holdR: g(0, 0, 1, 150, line("M0 90V-190", 16, "#8a5a3c") + cut(p("M-50 -180H50V-260Q0 -310 -50 -260Z", GREY))) }));
// The whole trip on one map, there and back.
const ROUTE = [[800, 420], [700, 640], [560, 900], [500, 1110], [330, 960], [230, 1200], [400, 1330]];
const chart = (t) => { const k = clamp((t - at("a6")) / (end("a6", -.1) - at("a6"))), u = 1 - Math.abs(k * 2 - 1), n = u * (ROUTE.length - 1), i = Math.min(ROUTE.length - 2, Math.floor(n)), f = n - i, [a, b] = [ROUTE[i], ROUTE[i + 1]], x = mix(a[0], b[0], f), y = mix(a[1], b[1], f);
  return box(-200, -200, 1500, 2400, "#8fd0d6", 0) + layer("M-200 -200H900L770 330L660 420L640 620L500 800L440 1020L380 1000L360 860L200 850L110 900L60 1100L120 1330L330 1420L420 1600V2200H-200Z", "#e9cf94") + line("M" + ROUTE.map((q) => q.join(" ")).join("L"), 10, RED, 'stroke-dasharray="4 26"')
    + [[590, 690, "NO"], [250, 800, "NO"], [120, 1210, "NO"], [560, 1290, "NO"]].map(([a, b, s]) => sign(a, b, -4, 130, 84, RED, [[s, 26, 70, "#fff"]])).join("") + sign(560, 330, -2, 330, 120, "#2f7f68", [["ISLIP", 32, 96, "#fff"]]) + g(x, y, .36, k > .5 ? 4 : -4, barge(24)); };
const E = EV;
const open = (t, wide) => sky() + waves(960) + convoy(t, wide ? 420 : 330, 1050, wide ? .98 : .7) + waves(1190, 1);
episode({ no: "012", scenes: [
  [0, (t) => open(t, false) + g(560, 2030, 1.35, sway(.5), skipper({ look: 0, armR: t > .5 ? 128 : 60, blink: blinkAt(at("c1", .8)) }))],
  [at("a1", -.12), (t) => close(t, WALL, WALL2, { look: 0, brow: 1, blink: blinkAt(end("a1", .1)) })],
  [at("c2", -.1), (t) => open(t, true) + g(420, 760, 1, 0, flies(12, 330, 0)) + g(860, 2330, 1.15, sway(.5), skipper({ look: -.6, armL: 110 }))],
  [at("a2", -.45), (t) => close(t, WALL, WALL2, { look: 0, lid: t > at("a2", -.1) ? .5 : .1, brow: 1, blink: blinkAt(end("a2", .1)) }, (() => { const u = clamp((t - at("a2", -.45)) / .3); return g(mix(60, 700, u), mix(500, 1010, u * u), 1.5, mix(0, 70, u), cut(junk(2) && line("M-60 0H40M-34 -24V24M-8 -28V28M18 -20V20", 9, CREAM) + p("M40 -26L84 0L40 26Z", CREAM) + p("M-60 0L-88 -24V24Z", CREAM) + el(58, -3, 6, 6, INK))); })())],
  [at("c3", -.1), (t) => call(t, "N. CAROLINA", "#8fb35a", at("c3"))],
  [at("n1", -.1), (t) => call(t, "N. CAROLINA", "#8fb35a", 0, no(t, at("n1", -.1), carolina({ armL: 20, armR: 148, holdR: g(0, 0, .72, 0, noSign) })))],
  [at("c4", -.1), (t) => call(t, "LOUISIANA", "#7da14c", at("c4", -.2))],
  [at("l1", -.1), (t) => call(t, "LOUISIANA", "#7da14c", 0, no(t, at("l1", -.1), louisiana({ armL: 148, armR: 148, mood: 1, holdL: g(0, 0, .72, 0, noSign), holdR: g(0, 0, .72, 0, noSign) })))],
  [at("c5", -.1), (t) => call(t, "MEXICO", SAND, at("c5", -.3))],
  [at("c6", -.1), (t) => sky("#f3c9a0") + waves(1000) + convoy(t, mix(250, 60, go(t, at("c6"), 2.2)), 1080, .5) + navy(mix(1500, 740, go(t, at("c6", -.1), .7)), 1190 + bob(t + 1)) + waves(1240, 1) + (t > E.jets - .1 ? jet(mix(-300, 1700, (t - E.jets + .1) / .9), 620, 1.1) + jet(mix(-700, 1500, (t - E.jets) / 1), 790, .85) : "")],
  [at("a3", -.12), (t) => close(t, GREEN, GREEN2, { arm: Math.floor(t * 8) % 2, blink: blinkAt(end("a3", .1)) })],
  [at("c7", -.1), (t) => t < E.shirt ? plain("#3f7f9e", "#4a8bab") + g(540, 2000, 1.5, sway(.5), skipper({ look: 0, armR: 118, armL: 26, holdR: cut(line("M-34 0V-70M-16 -4V-84M4 -4V-86M24 0V-76M40 10L64 -34", 16, "#e3a98a")), blink: blinkAt(at("c7", .5)) })) : plain("#3f7f9e", "#4a8bab") + shirt(t)],
  [at("a4", -.12), (t) => close(t, WALL, WALL2, { lid: .3, brow: 1, blink: blinkAt(end("a4", .1)) })],
  [at("c8", -.1), (t) => t < E.bury ? plant(t) : digger(t)],
  [at("a5", -.12), (t) => close(t, WALL, WALL2, { look: 0, lid: .15, brow: 1, blink: blinkAt(end("a5", .1)) })],
  [at("c9", -.1), (t) => mound(t, true)],
  [at("a6", -.12), chart],
  [at("a7", -.45), (t) => close(t, "#e0a03a", "#e8ad4c", { lid: .45, arm: Math.floor(t * 8) % 2 })],
  [E.stamp - .2, (t) => { const u = clamp((t - E.last) / .35); return claimForm(t, { no: "012", rows: [["SENT BY", "Islip, New York"], ["REFUSED BY", "6 states, 3 countries"], ["TRIP", "5 months"], ["DELIVERED", "As ash"]], verdict: "TRY RECYCLING", ok: true, foot: ["True story. New York, 1987.", "The tour shirt was real too."], bg: ["#3f8f6c", "#4a9a77"] }) + (t > E.last ? g(790, mix(-150, 1690, u), 1.7, u < 1 ? t * 400 : 20, cut(junk(5))) : ""); }],
] });
