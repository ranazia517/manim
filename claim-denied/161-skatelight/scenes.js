const BG = ["#3a5f86", "#456c95"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const GRS = "#86b06a", GRD = "#6a9654", SN = "#e3cf9e", SEAB = "#3f86a8";
const skyb = () => box(-20, -20, 1120, 1960, "#bfe0ec", 0) + sunny() + cloud(300 + 10 * T, 380, .9) + cloud(860 + 6 * T, 300, .6);
const sunny = () => el(930, 200, 74, 74, "#ffe08a");
const waves = (y, c = SEAB) => layer(`M-20 ${y}` + Array.from({ length: 9 }, (_, i) => `Q${i * 130 + 45 + 20 * Math.sin(T * 2)} ${y - 34} ${i * 130 + 110} ${y}`).join("") + "V1960H-20Z", c);
// field: grass on a cliff; e = x of the edge on the left (sea to its left)
const field = (e = -40, y = 1300) => (e > 0 ? waves(y + 170) + lite(() => line(`M20 ${y + 260}Q80 ${y + 230} 140 ${y + 260}`, 8, "#dff0f5")) : "") + cut(p(`M${e} ${y}Q${e + 300} ${y - 24} ${e + 600} ${y}T1120 ${y}V1960H${e - 60}Q${e + 20} ${y + 240} ${e} ${y}Z`, SN), "big") + p(`M${e} ${y}Q${e + 300} ${y - 24} ${e + 600} ${y}T1120 ${y}V${y + 70}Q${e + 300} ${y + 50} ${e + 6} ${y + 60}Z`, GRS);
// the lighthouse: square white tower, base at y. o.wheels, o.face
const light = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0,
  (o.wheels ? [-150, -50, 50, 150].map((q) => cut(el(q, 34, 40, 40, "#3a3f4a")) + g(q, 34, 1, (o.roll || 0), line("M-24 0H24M0 -24V24", 9, MUST))).join("") + cut(box(-210, -26, 420, 44, RED, 14)) : "")
  + cut(p("M-170 -10L-140 -620H140L170 -10Z", "#f7f3ea"), "big") + lite(() => p("M70 -620H140L170 -10H90Z", "#e2dccd") + [[-110, -90], [60, -140], [-90, -520], [70, -560], [-120, -40]].map(([a, b]) => line(`M${a} ${b}h44`, 8, "#d2cab8")).join(""))
  + cut(box(-186, -668, 372, 54, "#c9c2b2", 6), "big") + lite(() => line("M-176 -700H176M-170 -668V-730M-100 -668V-730M100 -668V-730M170 -668V-730", 9, "#4a5260"))
  + cut(box(-84, -820, 168, 154, "#ffe9a0", 6)) + line("M-28 -820V-668M28 -820V-668", 8, "#4a5260") + cut(p("M-110 -816Q-90 -900 0 -910Q90 -900 110 -816Z", "#4a5260")) + el(0, -922, 14, 18, "#4a5260")
  + (o.face === 0 ? box(-34, -480, 68, 90, "#4a5260", 6) + box(-34, -260, 68, 90, "#4a5260", 6) : (o.blink ? line("M-108 -440H-28M28 -440H108", 12) : cut(el(-66, -440, 48, 56, "#fff") + el(66, -440, 48, 56, "#fff")) + el(-66 + 16 * L, -434, 22, 27, INK) + el(66 + 16 * L, -434, 22, 27, INK) + el(-58 + 16 * L, -446, 7, 8, "#fff") + el(74 + 16 * L, -446, 7, 8, "#fff"))
    + (o.lid ? p("M-118 -444A52 60 0 0 1 -14 -444Z", "#d8d0be") + p("M14 -444A52 60 0 0 1 118 -444Z", "#d8d0be") : "") + (o.scared ? line("M-104 -528L-40 -548M104 -528L40 -548", 12, "#4a5260") : "") + el(-104, -350, 22, 14, PINK) + el(104, -350, 22, 14, PINK)
    + (m > .06 ? cut(el(0, -300, 42 + 8 * m, 9 + 40 * m, "#6d1f2c")) : line(o.scared ? "M-40 -286Q0 -318 40 -286" : "M-44 -308Q0 -274 44 -308", 12, "#4a5260")))); };
const mason = (o = {}) => person({ who: "P", skin: "#f0bd98", shirt: "#3f7fa8", trousers: "#4a4f5e", hat: "cap", hatColor: "#c9403a", beard: "#c98a4a", brows: "#a86a34", deco: line("M-70 -490V-190M70 -490V-190", 22, "#4a4f5e") + box(-84, -330, 168, 160, "#4a4f5e", 10) + el(-70, -330, 10, 10, MUST) + el(70, -330, 10, 10, MUST), ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), mason({ look: .6, armL: 14, ...o }));
const rail = (y, a = 420) => cut(box(a, y, 720, 22, "#7a808c", 4)) + lite(() => Array.from({ length: 9 }, (_, i) => box(a + 20 + i * 78, y + 22, 40, 22, "#8a5a34", 3)).join(""));
const tort = (x, y, s) => g(x, y, s, 0, [-50, 40].map((q, i) => cut(box(q - 14, -26 + 5 * Math.sin(T * 9 + i * 2), 30, 40, "#8fb86a", 10))).join("") + cut(el(104, -56 + 4 * Math.sin(T * 5), 40, 32, "#a5cc7c")) + el(116, -64, 6, 7, INK) + line("M112 -44Q124 -38 134 -46", 5) + cut(p("M-96 -20Q-90 -130 0 -136Q90 -130 96 -20Z", "#b5813f"), "big") + lite(() => p("M-30 -110L10 -116L34 -70L0 -40L-40 -62Z", "#8f6230")));
const K = (o) => light(540, 1500, 1.24, { who: "C", ...o });
const B1 = () => skyb() + field(-40, 1430);
episode({ no: "161", scenes: [
  [0, (t) => skyb() + field(-40, 1330) + rail(1330) + light(mix(700, 780, t / 2.6), 1262, .98, { wheels: 1, roll: t * 90, face: 1, look: .8 }) + tag(410, 330, go(t, .9, .2, back), -4, 500, RED, "ON SKATES!", 88) + M({ mood: 1, armR: 100, blink: blinkAt(1.6) })],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => { const f = t > E.fall, k = f ? (t - E.fall) : 0; return skyb() + field(470, 1200) + light(700, 1214, .76, { scared: 1, look: -.8 }) + (f ? [0, 1, 2, 3].map((i) => { const a = k - i * .22; return a > 0 && a < 1.1 ? g(440 - 30 * i - 40 * a, 1220 + 700 * a * a, .8, a * 160 + i * 50, cut(p("M-50 20L-40 -34L20 -46L52 0L24 40Z", i % 2 ? SN : GRD))) : ""; }).join("") : "") + tag(790, 330, go(t, t > E.few ? E.few : E.fall, .2, back), -4, t > E.few ? 440 : 420, t > E.few ? RED : "#5a6f8a", t > E.few ? "6 METRES!" : "HELP!", t > E.few ? 88 : 104) + M({ armR: 88, blink: blinkAt(at("p2", 2.4)) }); }],
  [at("c1", -.35), (t) => skyb() + waves(1330) + field(210, 1500) + light(620, 1530, 1.2, { who: "C", look: -.9, scared: 1, r: 1.2 * Math.sin(t * 9), blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .1, brow: 1 }),
  [at("p3", -.2), (t) => { const k = clamp((t - E.push) / 1.6); return skyb() + field(-40, 1300) + rail(1300) + light(730 + 50 * k, 1236, .78, { wheels: 1, roll: k * 200, look: .8 }) + [0, 1].map((i) => g(i ? 1010 : 470 + 60 * k, 1345, .46, i ? -8 : 8, person({ who: "", skin: ["#e8b08a", "#c98a62"][i], shirt: [MUST, TEAL][i], hat: "cap", hatColor: ["#3f7fa8", RED][i], armL: i ? 88 : 20, armR: i ? 20 : 88, look: i ? -1 : 1 }))).join("") + tag(740, 330, go(t, t > E.push ? E.push : E.ton, .2, back), -4, t > E.push ? 440 : 480, t > E.push ? "#3f9a55" : "#c98a24", t > E.push ? "IN 1 PIECE" : "700+ TONS", 80) + M({ armR: 60, mood: 1, blink: blinkAt(at("p3", 2.2)) }); }],
  [at("c2", -.3), (t) => B1() + K({ look: 0, lid: 1, blink: blinkAt(end("c2", .1)) }) + g(540, 1395, 1, 0, cut(el(0, 0, 150, 34, "#fff"), "big") + el(0, 0, 100, 20, "#e3e8ea") + line("M-190 -40V30M190 -40V30", 12, "#8d93a5"))],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const w = clamp((t - E.tort + .3) / 1.4); return skyb() + field(-40, 1290) + rail(1290) + light(600 + 14 * (t - at("p4")), 1226, .72, { wheels: 1, roll: t * 30, look: w > .3 ? .9 : 0 }) + (w > 0 ? tort(mix(320, 980, w), 1410, 1.05) : "") + tag(770, 360, go(t, w > .1 ? E.tort : E.spd, .2, back), -4, w > .1 ? 440 : 500, w > .1 ? "#3f9a55" : "#5a6f8a", w > .1 ? "FASTER!" : "12 m / HOUR", w > .1 ? 104 : 78) + M({ mood: 1, armR: 60, blink: blinkAt(at("p4", 1.5)) }); }],
  [at("c3", -.3), (t) => skyb() + g(-((t * 60) % 300), 0, 1, 0, cloud(300, 900, .8) + cloud(1200, 760, .7)) + field(-40, 1430) + K({ look: 0, blink: 1, wheels: 1, roll: t * 60, r: -2 }) + line(`M${380} 370Q300 ${330 + 14 * Math.sin(t * 7)} 210 ${370 + 16 * Math.sin(t * 6)}M385 410Q300 ${390 + 14 * Math.sin(t * 7 + 1)} 230 ${430 + 12 * Math.sin(t * 6)}`, 18, MUST)],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const s = t > E.safe; return skyb() + field(400, 1290) + light(800, 1300, .84, { look: 0 }) + (s ? "" : line("M440 1370H740M700 1340L744 1370L700 1400M480 1340L436 1370L480 1400", 12, INK)) + tag(740, 340, go(t, s ? E.safe : E.sev, .2, back), -4, 440, s ? "#3f9a55" : "#c98a24", s ? "TO ~2060" : "70 METRES", s ? 92 : 80) + M({ mood: 1, armR: 60, blink: blinkAt(at("p5", 1.4)) }); }],
  [at("c4", -.35), (t) => B1() + K({ look: 0, lid: 1, blink: blinkAt(end("c4", .1)) })],
  [at("a5", -.45), (t) => claimForm(t, { no: "161", rows: [["MOVED", "1 lighthouse"], ["WEIGHT", "700+ tons"], ["DISTANCE", "70 metres"], ["SPEED", "12 m an hour"]], verdict: "MOVING ON", ok: true, foot: ["True story.", "Denmark, 2019."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    if (a > .5) { const w = clamp((a - .5) / 1.3), f = clamp((a - 1.7) / .25); return skyb() + field(-40, 1360) + light(mix(960, 800, clamp((a - 2.4) / 3)), 1390, .8, { wheels: 1, roll: -a * 60, look: -.9 }) + g(mix(60, 300, w) - 90 * f, 1600 - 50 * f, .88, f ? 86 * back(f) : 9 * Math.sin(a * 16), adjuster({ look: f ? 0 : 1, lid: .05, brow: f ? .4 : 1.3, blink: blinkAt(E.last + 3.8) }) + [-60, 60].map((q) => cut(box(q - 52, -10, 104, 22, RED, 8)) + cut(el(q - 32, 26, 18, 18, "#3a3f4a")) + cut(el(q + 32, 26, 18, 18, "#3a3f4a"))).join("")) + note(t, "In 1900 the sea was", "200 metres away."); }
    return B1() + light(300, 1560, .98, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
