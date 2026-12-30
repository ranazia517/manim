const BG = ["#b0563a", "#bc6346"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const be = (x, y, s, r = 0) => g(x, y, s, r, cut(box(-90, -60, 180, 120, "#f0c23a", 4), "big") + box(-90, -60, 60, 120, INK, 2) + box(30, -60, 60, 120, "#d8343a", 2));
const nl = (x, y, s, r = 0) => g(x, y, s, r, cut(box(-90, -60, 180, 120, "#fff", 4), "big") + box(-90, -60, 180, 40, "#c8323a", 2) + box(-90, 20, 180, 40, "#2a4a9a", 2));
const crosses = (x, y0, y1, st = 74) => lite(() => Array.from({ length: Math.max(0, Math.floor((y1 - y0) / st)) }, (_, i) => line(`M${x - 18} ${y0 + i * st}h36M${x} ${y0 - 18 + i * st}v36`, 11, "#fff")).join(""));
const sky = () => box(-20, -20, 1120, 1960, "#c3dfe6", 0) + cloud(260 + 8 * T, 400, .8) + cloud(860, 460, .5);
const ground = () => layer("M-20 1390H1100V1960H-20Z", "#8f8a86");
// The house: the border runs down the middle of the door.
const front = (x, dx = 0) => cut(box(x - 330, 680, 660, 720, "#b0563a", 4), "big") + lite(() => Array.from({ length: 30 }, (_, i) => box(x - 310 + (i % 5) * 128 + (Math.floor(i / 5) % 2 ? 40 : 0), 710 + Math.floor(i / 5) * 112, 74, 26, "#9a4830", 3)).join("")) + cut(p(`M${x - 370} 690L${x} 520L${x + 370} 690Z`, "#5a3a34")) + [-215, 215].map((a) => cut(box(x + a - 75, 860, 150, 190, "#bfe0ea", 6)) + line(`M${x + a} 860V1050M${x + a - 75} 955H${x + a + 75}`, 8, "#fff")).join("") + cut(box(x + dx - 95, 1040, 190, 360, "#2f6f6a", 6), "big") + box(x + dx - 70, 1070, 140, 110, "#a9d8d8", 4) + el(x + dx + 66, 1240, 12, 12, MUST);
const door = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, cut(box(-300, -520, 600, 1040, "#e9dcc4", 6), "big") + cut(box(-260, -480, 520, 1000, "#2f6f6a", 6)) + box(0, -480, 260, 1000, "#3a7f7a", 0)
  + lite(() => box(-220, 270, 190, 200, "#285f5a", 6) + box(30, 270, 190, 200, "#336f6a", 6)) + el(214, 110, 24, 24, MUST) + cut(box(-90, 200, 180, 36, MUST, 10)) + be(-150, -400, .8) + nl(150, -400, .8)
  + (o.blink ? line("M-160 -170H-70M70 -170H160", 13, INK) : cut(el(-115, -170, 60, 64, "#fff") + el(115, -170, 60, 64, "#fff")) + el(-115 + 24 * L, -162, 23, 27, INK) + el(115 + 24 * L, -162, 23, 27, INK) + (o.lid ? p("M-177 -176A62 66 0 0 1 -53 -176Z", "#285f5a") + p("M53 -176A62 66 0 0 1 177 -176Z", "#285f5a") : "")) + (o.mad ? line("M-180 -262L-64 -228M180 -262L64 -228", 15, INK) : "")
  + (m > .06 ? cut(el(0, 40, 62, 10 + 46 * m, "#173c39")) : line(`M-56 ${o.mad ? 54 : 30}Q0 ${o.mad ? 20 : 74} 56 ${o.mad ? 54 : 30}`, 13, "#fff"))); };
const D = (o) => door(540, 850, 1.05, { who: "C", ...o });
const B1 = () => plain("#c9a04a", "#d2ab58");
const man = (o = {}) => person({ who: "P", skin: "#d9a27c", shirt: "#e8843f", trousers: "#38466a", hat: "cap", hatColor: "#2a4a8a", ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), man({ look: .6, armL: 14, ...o }));
const table = (x, y) => g(x, y, 1, 0, cut(box(-120, -20, 240, 26, "#8a5a34", 6), "big") + box(-14, 0, 28, 160, "#6d4527", 2) + cut(p("M-56 -60H56Q50 -20 0 -20Q-50 -20 -56 -60Z", "#fff")) + el(0, -60, 56, 12, "#e8843f"));
const diner = (x, y, i) => g(x, y, .5, 0, person({ who: "", shirt: [TEAL, "#7a4a9a"][i], hat: ["bun", "bald"][i], hatColor: "#2a1b16", skin: ["#8a5a3c", "#edc09a"][i], look: i ? -.6 : .6, mood: 1, armL: 30, armR: 30 }));
episode({ no: "135", scenes: [
  [0, (t) => sky() + ground() + front(740) + be(600, 780, .8 * go(t, .5, .25, back) + .001, -4) + nl(880, 780, .8 * go(t, .8, .25, back) + .001, 4) + crosses(740, 1090, 1960) + M({ mood: 1, armR: 112, blink: blinkAt(1.3) })],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => { const q = go(t, at("p2", .1), 1.4); return box(-20, -20, 1120, 1960, "#d9b84a", 0) + box(740, -20, 400, 1960, "#d98a4a", 0) + (t > E.bel ? be(570, 520, 1.3 * go(t, E.bel, .2, back), -4) + txt("BELGIUM", 570, 690, 66, INK) : "") + (t > E.ned ? nl(910, 760, 1.3 * go(t, E.ned, .2, back), 4) + txt("NETHERLANDS", 918, 925, 42, INK) : "") + crosses(740, 280, mix(280, 1960, q)) + M({ mood: 1, armR: 112, blink: blinkAt(at("p2", 1.8)) }); }],
  [at("c1", -.35), (t) => B1() + D({ look: .1, blink: blinkAt(end("c1", .1)) }) + [0, 1].map((i) => t > E.pass ? g(200 + i * 680, 1610, go(t, E.pass + i * .15, .2, back) + .001, i ? 8 : -8, cut(box(-90, -120, 180, 240, i ? "#2a3f86" : "#8a2430", 12), "big") + el(0, -20, 42, 42, "none") + `<circle cy="-20" r="40" fill="none" stroke="${MUST}" stroke-width="8"/>` + txt("PASS", 0, 80, 44, MUST)) : "").join("")],
  ask("a2", { look: -.3, lid: .4, brow: .5 }),
  [at("p3", -.2), (t) => sky() + ground() + front(740) + crosses(740, 1090, 1960) + (t > E.two ? g(560, 960, go(t, E.two, .2, back) + .001, -4, cut(box(-120, -84, 240, 168, "#fff", 12), "big") + txt("2", 0, 50, 140, INK)) + g(920, 960, go(t, E.two + .2, .2, back) + .001, 4, cut(box(-120, -84, 240, 168, "#fff", 12), "big") + txt("19", 0, 50, 140, "#c8323a")) : t > E.look ? `<rect x="620" y="1015" width="240" height="410" rx="20" fill="none" stroke="${RED}" stroke-width="16"/>` : "") + M({ mood: 1, armR: 112, blink: blinkAt(at("p3", 1.2)) })],
  [at("c2", -.3), (t) => B1() + D({ lid: 1, look: 0, blink: blinkAt(end("c2", .1)) }) + g(540, 1640, 1, 0, cut(box(-290, -60, 580, 120, "#8a5a34", 14), "big") + txt("WELCOME x 2", 0, 26, 76, CREAM))],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const q = go(t, at("p4", .5), .7); return sky() + ground() + front(740, mix(0, -190, q)) + crosses(740, 1440, 1960) + tag(740, 440, go(t, E.tax, .2, back), -4, 500, "#3f9a55", "LESS TAX", 104) + M({ mood: 1, armR: 118, blink: blinkAt(at("p4", 1.7)) }); }],
  [at("c3", -.3), (t) => B1() + D({ mad: 1, look: -.2, blink: blinkAt(end("c3", .1)) })],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const q = go(t, E.move - .1, .6), h = -40 * Math.sin(q * 3.14), x = mix(890, 560, q); return box(-20, -20, 1120, 1960, "#efdcb8", 0) + box(740, -20, 400, 1420, q > 0 ? "#6d6a78" : "#e8c79a", 0) + be(570, 420, .9, -4) + nl(920, 420, .9, 4) + (t > E.early ? tag(920, 620, go(t, E.early, .2, back), 4, 290, RED, "CLOSED", 66) : "") + layer("M-20 1390H1100V1960H-20Z", "#a8744a") + crosses(740, 300, 1960) + diner(x - 90, 1370 + h, 0) + diner(x + 130, 1370 + h, 1) + table(x + 20, 1250) + M({ mood: 1, armR: q > 0 ? 60 : 100, blink: blinkAt(at("p5", 1.6)) }); }],
  [at("c4", -.35), (t) => B1() + D({ lid: 1, look: .7, blink: blinkAt(end("c4", .1)) }) + g(mix(-160, 1240, clamp((t - at("c4", -.3)) / 2.4)), 1660, 1.3, 0, cut(p("M-90 -40H90Q80 60 0 60Q-80 60 -90 -40Z", "#fff"), "big") + el(0, -40, 90, 20, "#e8843f"))],
  [at("a5", -.45), (t) => claimForm(t, { no: "135", rows: [["DOORS", "One"], ["COUNTRIES", "Two"], ["ADDRESSES", "Two"], ["SOUP", "Abroad"]], verdict: "OPEN AND SHUT", ok: true, foot: ["True story.", "Baarle, the border."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    const room = box(-20, -20, 1120, 1960, "#dfe6c8", 0) + cloud(300 + 8 * t, 420, .8) + cloud(840, 560, .5) + layer("M-20 1360H1100V1960H-20Z", "#a5a08c");
    if (a > .5) { const k = Math.floor((a - .9) / .7), odd = a > .9 && k % 2 === 0; return room + be(270, 560, 1, -4) + nl(810, 560, 1, 4) + crosses(540, 480, 1650) + g(odd ? 780 : 300, 1660 - 50 * Math.abs(Math.sin(clamp(((a - .9) / .7) % 1 * 3) * 3.14)) * (a > .9 ? 1 : 0), 1.0, 0, adjuster({ look: odd ? -.8 : .8, lid: .1, brow: .9, arm: 60, blink: blinkAt(E.last + 3.6) })) + note(t, "22 pieces of Belgium", "inside the Netherlands."); }
    return room + door(290, 1080, .62, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
