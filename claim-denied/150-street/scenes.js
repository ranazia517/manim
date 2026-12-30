const BG = ["#3a6a6e", "#45787c"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];


const ST = "#b9a68a", SD = "#a18e72", DB = "#2f5fa8", DL = "#3f74c4";
const sky = () => box(-20, -20, 1120, 1960, "#b5cfdc", 0) + cloud(240 + 9 * T, 380, .9) + cloud(860 - 7 * T, 300, .6);
const bricks = (x, y, w, h) => lite(() => { let s = ""; for (let r = 0; r * 60 < h - 20; r++) for (let c = 0; c * 110 < w - 40; c++) if ((r * 7 + c * 3) % 4 === 0) s += box(x + 16 + c * 110 + (r % 2) * 40, y + 16 + r * 60, 70, 28, SD, 5); return s; });
const plate = (x, y, s, r = 0, a = "EBENEZER PLACE") => g(x, y, s, r, cut(box(-250, -48, 500, 96, "#fff", 8), "big") + `<rect x="-238" y="-36" width="476" height="72" rx="6" fill="none" stroke="${INK}" stroke-width="6"/>` + txt(a, 0, 19, 50, INK));
// The front door, small.
const door = (x, y, s) => g(x, y, s, 0, box(-84, -300, 168, 300, "#efe6d2", 6) + cut(box(-66, -282, 132, 282, DB, 4)) + box(-46, -262, 92, 90, "#cfe4ee", 6) + box(-46, -140, 92, 24, MUST, 6) + el(46, -96, 10, 10, MUST) + box(-46, -80, 92, 60, DL, 4));
// The corner of the hotel: a narrow front with one door between two long sides.
const hotel = (x, y, s, o = {}) => g(x, y, s, 0, cut(p("M-150 0V-760L-520 -640V60Z", SD), "big") + cut(p("M150 0V-760L520 -640V60Z", SD), "big") + lite(() => [-430, -300].map((q) => [-520, -330, -150].map((v) => box(q - 34, v - (q + 520) * .1, 78, 110, "#dfeaf0", 4)).join("")).join("") + [300, 430].map((q) => [-520, -330, -150].map((v) => box(q - 34, v - (520 - q) * .1, 78, 110, "#dfeaf0", 4)).join("")).join("")) + cut(box(-160, -770, 320, 770, ST), "big") + bricks(-160, -770, 320, 400) + cut(p("M-200 -760H200L150 -860H-150Z", "#5a6070")) + box(-56, -640, 112, 140, "#dfeaf0", 5) + box(-5, -640, 10, 140, "#fff", 0) + door(0, 0, 1) + (o.sign ? plate(0, -400, .6 * o.sign, -2) : ""));
const road = (y = 1240) => layer(`M-20 ${y}Q300 ${y - 6} 560 ${y}T1100 ${y}V1960H-20Z`, "#8d93a0") + box(-20, y + 90, 1120, 700, "#6f7684", 0) + lite(() => [0, 1, 2, 3, 4].map((i) => box(40 + i * 230, y + 330, 120, 18, "#fff", 0)).join(""));
const scene = (sg = 1) => sky() + hotel(740, 1240, .92, { sign: sg }) + road();
const boss = (o = {}) => person({ who: "P", skin: "#e8b08a", shirt: "#7a3a4a", trousers: "#2f3a4a", hat: "short", hatColor: "#b5562a", beard: "#c9652f", moustache: "#c9652f", brows: "#a34a1e", deco: p("M-46 -500L0 -300L46 -500Z", "#fff") + p("M-16 -470L0 -300L16 -470L0 -490Z", "#3a7a5a"), ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), boss({ look: .6, armL: 14, ...o }));
// The door that talks: the letter flap is the mouth.
const big = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, cut(box(-330, -470, 660, 1200, "#efe6d2", 10), "big") + cut(box(-270, -410, 540, 1140, DB, 8), "big") + box(-220, -360, 440, 300, DL, 10) + box(-220, 210, 200, 440, DL, 8) + box(20, 210, 200, 440, DL, 8) + cut(el(200, 160, 32, 32, MUST)) + (o.blink ? line("M-150 -200H-60M60 -200H150", 13, "#fff") : cut(el(-104, -200, 60, 66, "#fff") + el(104, -200, 60, 66, "#fff")) + el(-104 + 20 * L, -192, 26, 30, INK) + el(104 + 20 * L, -192, 26, 30, INK) + el(-94 + 20 * L, -206, 8, 9, "#fff") + el(114 + 20 * L, -206, 8, 9, "#fff")) + (o.lid ? p("M-168 -204A64 70 0 0 1 -40 -204Z", "#2a5496") + p("M40 -204A64 70 0 0 1 168 -204Z", "#2a5496") : "") + txt("1", 0, -84, 76, MUST)
  + cut(box(-150, 20, 300, 110, "#b5852a", 14)) + box(-124, 44, 248, 62, "#2a1a1a", 8) + cut(box(-134, 36 - 22 * m, 268, 74 - 44 * m, MUST, 10)) + (m < .06 && !o.lid ? line("M-60 70Q0 96 60 70", 8, "#8a6220") : "")); };
const K = (o) => big(540, 860, 1.04, { who: "C", ...o });
const B1 = () => plain("#c9824a", "#d48f57");
episode({ no: "150", scenes: [
  [0, (t) => { const k = io((t - .35) / .5); return scene(1) + (k > 0 ? line(`M${740 - 120 * k} 1300H${740 + 120 * k}`, 14, RED) + line(`M${740 - 120 * k} 1270V1330M${740 + 120 * k} 1270V1330`, 14, RED) : "") + tag(740, 610, go(t, .9, .2, back), -4, 440, RED, "2 METRES", 92) + M({ mood: 1, armR: 100, blink: blinkAt(1.3) }); }],
  ask("a1", { look: .2, lid: .45, brow: .3 }),
  [at("p2", -.2), (t) => { const d = t > E.door; return scene(go(t, at("p2") + .6, .3, back)) + (d ? `<rect x="640" y="940" width="200" height="306" rx="12" fill="none" stroke="${RED}" stroke-width="14"/>` : "") + tag(740, 620, go(t, E.door, .2, back), -4, 440, RED, "ONE DOOR", 92) + M({ mood: 1, armR: 100, blink: blinkAt(at("p2", 1.2)) }); }],
  [at("c1", -.35), (t) => B1() + K({ look: 0, blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .1, brow: 1 }),
  [at("p3", -.2), (t) => { const h = t > E.short, n = t > E.name; return box(-20, -20, 1120, 1960, "#d9cfa8", 0) + lite(() => [[-20, 520, 1120, 60], [-20, 1290, 1120, 60]].map(([x, y, w, q]) => box(x, y, w, q, "#c9be94", 0)).join("")) + cut(p("M420 640L1060 560V1290L420 1010Z", "#f7f2e2"), "big") + cut(p("M480 770L980 640V1200L480 960Z", ST), "big") + txt("HOTEL", 770, 950, 90, "#fff") + (h ? line("M480 770V960", 30, RED) + tag(560, 660, go(t, E.short, .2, back), -4, 260, RED, "SHORT", 64) : "") + (n ? plate(700, 1330, go(t, E.name, .25, back) * 1.05, -3) : "") + M({ armR: 88, blink: blinkAt(at("p3", 2.6)) }); }],
  [at("c2", -.3), (t) => B1() + K({ look: .7, lid: 1, blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const k = io((t - E.ruler) / .5); return scene(1) + (k > 0 ? g(740, 1330, [k, 1], 0, cut(box(-170, -34, 340, 68, MUST, 6), "big") + lite(() => Array.from({ length: 13 }, (_, i) => line(`M${-156 + i * 26} -30V${i % 3 ? -12 : 4}`, 5)).join(""))) : "") + tag(740, 600, go(t, at("p4") + .3, .2, back), -4, 480, "#c98a24", "100+ YEARS", 80) + M({ mood: 1, armR: 100, blink: blinkAt(at("p4", 1.6)) }); }],
  [at("c3", -.3), (t) => B1() + K({ look: 0, r: 1.5 * Math.sin(t * 24) * clamp(1 - (t - at("c3")) / 1.2), blink: t < at("c3", .5) }) + g(540, 1640, 1, 0, cut(box(-330, -40, 660, 80, MUST, 6), "big") + lite(() => Array.from({ length: 22 }, (_, i) => line(`M${-314 + i * 30} -36V${i % 5 ? -14 : 8}`, 6)).join("")))],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const a = io((t - at("p5") - .5) / .8), b = io((t - E.three + .5) / .4); return plain("#d9a24a", "#e0ad58") + cut(box(430, 700, 620 * a + 4, 120, "#8d93a0", 8), "big") + (a > .9 ? txt("OLD: 5 m", 740, 782, 72, "#fff") : "") + cut(box(430, 960, 246 * b + 4, 120, "#3f9a55", 8), "big") + (b > .9 ? txt("2 m", 553, 1042, 72, "#fff") + g(880, 1020, go(t, E.three, .25, back), 0, cut(el(0, 0, 110, 110, MUST), "big") + p("M-50 84L-70 190L-20 160L0 200L20 160L70 190L50 84Z", RED) + el(0, 0, 80, 80, "#f7d77a") + txt("1", 0, 38, 110, RED)) : "") + M({ mood: 1, armR: 100, blink: blinkAt(at("p5", 1.4)) }); }],
  [at("c4", -.35), (t) => B1() + K({ look: 0, lid: 1, blink: blinkAt(end("c4", .1)) }) + g(890, 1320, 1, 8, cut(el(0, 0, 120, 120, RED), "big") + el(0, 0, 94, 94, DB) + line("M-70 -70L70 70", 26, RED))],
  [at("a5", -.45), (t) => claimForm(t, { no: "150", rows: [["STREET", "Ebenezer Place"], ["LENGTH", "2.05 metres"], ["DOORS", "1"], ["PARKING", "No"]], verdict: "SHORT CUT", ok: true, foot: ["True story.", "Wick, Scotland."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    if (a > .5) { const X = a < 1.7 ? mix(330, 790, io((a - .8) / .5)) : mix(790, 330, io((a - 1.9) / .5)); const st = (a > .8 && a < 1.3) || (a > 1.9 && a < 2.4) ? 10 * Math.abs(Math.sin(a * 22)) : 0; return sky() + hotel(560, 1240, .92, { sign: 1 }) + road() + [[250, "START"], [880, "END"]].map(([x, w]) => g(x, 1270, 1, 0, line("M0 0V-300", 14, "#5a6070") + cut(box(-104, -390, 208, 96, "#3f7a55", 8), "big") + txt(w, 0, -322, 58, "#fff"))).join("") + g(X, 1660 - st, .92, 0, adjuster({ look: a < 1.7 ? .8 : a < 2.6 ? -.8 : 0, lid: a > 2.6 ? .55 : .15, brow: a > 2.6 ? 0 : .7, blink: blinkAt(E.last + 3.6) })) + note(t, "You can walk it", "in two seconds."); }
    return scene(1) + big(290, 1160, .74, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
