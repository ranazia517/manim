const BG = ["#3a5a8a", "#456798"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const GR = "#35b35f", YE = "#f2b21b", RE = "#e23d3d", HS = "#e8b923", GD = "#24703f";
const house = (x, w, h, c, r) => cut(p(`M${x} 1200V${1200 - h}L${x + w / 2} ${1200 - h - 90}L${x + w} ${1200 - h}V1200Z`, c)) + [0, 1].map((i) => box(x + 26 + i * (w - 104), 1200 - h + 40, 52, 70, "#fff3c4", 4)).join("") + box(x + w / 2 - 28, 1090, 56, 110, r, 4);
const street = (x = 740) => box(-20, -20, 1120, 1960, "#a8d0e0", 0) + cloud(250 + 8 * T, 330, .9) + layer("M-20 1010Q300 860 560 900T1100 820V1960H-20Z", "#6fae72") + lite(() => house(-10, 210, 290, "#c9705a", "#5a3422") + house(210, 200, 250, "#e8cf9a", GD) + house(430, 200, 300, "#8fa6c4", RED) + house(870, 220, 270, "#d9a06a", GD)) + box(-20, 1200, 1120, 760, "#8a8f9c", 0) + box(-20, 1200, 1120, 34, "#c9c6bc", 0) + lite(() => [0, 1, 2, 3, 4].map((i) => box(40 + i * 230, 1560, 120, 18, "#fff", 0)).join("")) + box(x - 14, 480, 28, 780, "#4a5268", 4);
// The traffic light. order: which lamps from the top; on: which one shines; broken: cracked lamps.
const light = (x, y, s, r, order, on, o = {}) => g(x, y, s, r, cut(box(-110, -300, 220, 600, HS, 30), "big") + order.map((c, i) => { const yy = -190 + i * 190, lit = c === on, col = { G: GR, Y: YE, R: RE }[c]; return el(0, yy, 82, 82, "#2b2b38") + (lit ? el(0, yy, 108, 108, col, 'opacity=".28"') : "") + el(0, yy, 70, 70, lit ? col : { G: "#1f5a35", Y: "#7a5a18", R: "#7a2426" }[c]) + (lit ? el(-22, yy - 24, 16, 12, "#fff", 'opacity=".7"') : "") + (o.broken && i === 0 ? line(`M-60 ${yy - 20}L-10 ${yy + 4}L-30 ${yy + 50}M-10 ${yy + 4}L20 ${yy - 60}M-10 ${yy + 4}L62 ${yy + 24}`, 8, "#fff") + p(`M-26 ${yy - 30}L22 ${yy - 14}L10 ${yy + 30}L-20 ${yy + 18}Z`, "#15151e") : ""); }).join(""));
const G3 = ["G", "Y", "R"], R3 = ["R", "Y", "G"];
const shamrock = (x, y, s, r = 0) => g(x, y, s, r, line("M0 20Q10 90 -20 140", 18, GD) + cut([0, 120, 240].map((a) => p("M0 10Q-90 -20 -70 -90Q-40 -130 0 -84Q40 -130 70 -90Q90 -20 0 10Z", GR, `transform="rotate(${a})"`)).join(""), "big"));
// The green lamp talks.
const lamp = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, cut(box(-330, -360, 660, 1700, HS, 60), "big") + el(0, 0, 280, 280, "#2b2b38") + el(0, 0, 330, 330, GR, 'opacity=".25"') + cut(el(0, 0, 246, 246, GR), "big") + el(-110, -140, 44, 28, "#fff", 'opacity=".55"') + el(0, 620, 280, 280, "#2b2b38") + el(0, 620, 246, 246, "#7a5a18") + cut(p("M-300 -110Q-280 -380 0 -384Q280 -380 300 -110Q160 -250 0 -250Q-160 -250 -300 -110Z", "#d6a51a"))
  + (o.blink ? line("M-140 -40H-52M52 -40H140", 13) : cut(el(-96, -40, 56, 62, "#fff") + el(96, -40, 56, 62, "#fff")) + el(-96 + 18 * L, -32, 25, 30, INK) + el(96 + 18 * L, -32, 25, 30, INK) + el(-86 + 18 * L, -46, 8, 10, "#fff") + el(106 + 18 * L, -46, 8, 10, "#fff")) + (o.lid ? p("M-156 -44A60 66 0 0 1 -36 -44Z", "#258a48") + p("M36 -44A60 66 0 0 1 156 -44Z", "#258a48") : "") + (m > .06 ? cut(el(0, 112, 50 + 8 * m, 9 + 40 * m, "#6d1f2c")) : line("M-56 100Q0 140 56 100", 12))
  + (o.hat === "helmet" ? cut(p("M-250 -180Q-250 -430 0 -440Q250 -430 250 -180Q0 -120 -250 -180Z", "#3f74c4"), "big") + p("M-60 -434Q0 -300 -60 -166H60Q0 -300 60 -434Z", "#fff") + line("M-236 -160Q-240 150 0 244M236 -160Q240 150 0 244", 13, INK) : "")
  + (o.hat === "shoes" ? [-1, 1].map((q) => line(`M${q * 100} -350V-450`, 36, "#d6a51a") + g(q * 100, -470, [q, -1], 0, cut(p("M-34 -30H34V20L130 40Q140 84 120 84H-44Q-50 20 -34 -30Z", RED), "big") + box(-46, 74, 172, 16, "#fff", 4))).join("") : "")); };
const work = (o = {}) => person({ who: "P", skin: "#c98a62", shirt: "#f26a2e", trousers: "#3a4a6a", hat: "cap", hatColor: "#f26a2e", moustache: "#3a2418", deco: line("M-70 -500L-60 -170M70 -500L60 -170", 26, "#f3f0b0") + line("M-146 -290H146", 26, "#f3f0b0"), ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), work({ look: .6, armL: 14, ...o }));
const K = (o) => lamp(540, 800, 1.06, { who: "C", ...o });
const B1 = () => plain("#8fc4dc", "#9dcee3");
const stone = (t, a, x0) => { const k = (t - a + .45) / .45; return k > 0 && k < 1 ? g(mix(x0, 740, k), mix(1300, 710, k) - 160 * Math.sin(Math.PI * k), 1, 500 * k, cut(p(poly(8, 40, 4), "#7a7f8c"))) : ""; };
const BZ = "#a8743a", BD = "#7f5426";
const br = (x, y, s, o) => g(x, y, s, 0, person({ who: "", skin: BZ, shirt: BD, trousers: BD, shoes: BD, hatColor: BD, brows: BD, ...o }));
episode({ no: "154", scenes: [
  [0, (t) => { const k = back((t - .55) / .55); return street() + light(740, 860, 1.0, 180 * k * (t > .55), R3, t > .85 ? "G" : "R") + tag(740, 420, go(t, 1.15, .2, back), -4, 620, RED, "UPSIDE DOWN", 88) + M({ mood: 1, armR: 100, blink: blinkAt(1.6) }); }],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => street() + light(740, 860, 1.0, 0, G3, "G") + [[500, 640], [960, 560], [500, 1090], [965, 1060]].map(([x, y], i) => shamrock(x, y, .82 * go(t, E.irish + i * .13, .25, back) + .001, i % 2 ? 14 : -12)).join("") + tag(740, 420, go(t, E.irish, .2, back), -4, 440, GD, "IRELAND", 104) + M({ mood: 1, armR: 100, blink: blinkAt(at("p2", 1.2)) })],
  [at("c1", -.35), (t) => B1() + K({ look: .6 * Math.sin(t * 3), blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .1, brow: 1 }),
  [at("p3", -.2), (t) => { const b = (t > E.s1 && t < E.nw) || t > E.s2, h = Math.min(Math.abs(t - E.s1), Math.abs(t - E.s2)); const sh = t > E.s1 && h < .3 ? 14 * Math.sin(t * 60) : 0; return street() + light(740 + sh, 860, 1.0, 0, R3, b ? "" : "R", { broken: b }) + stone(t, E.s1, 1100) + stone(t, E.s2, 1100) + [E.s1, E.s2].map((q) => { const k = (t - q) / .7; return k > 0 && k < 1 ? lite(() => Array.from({ length: 9 }, (_, i) => p("M-14 12L0 -18L16 10Z", RE, `transform="translate(${740 + (i - 4) * 50 * k} ${670 + 700 * k * k - (i % 3) * 60}) rotate(${i * 50 + 300 * k})"`)).join("")) : ""; }).join("") + (t > E.nw && t < E.s2 ? tag(740, 420, go(t, E.nw, .2, back), -4, 520, "#3f9a55", "NEW LIGHT", 88) : tag(740, 420, go(t, t > E.s2 ? E.s2 : E.s1, .18, back), 4, 440, RED, "SMASH!", 112)) + M({ mood: -1, armR: 100, blink: blinkAt(at("p3", 1.4)) }); }],
  [at("c2", -.3), (t) => B1() + K({ look: 0, lid: 1, hat: "helmet", blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const k = io((t - E.turn) / .8); return street() + light(740, 860, 1.0, 180 * k, R3, k > .5 ? "G" : "R") + tag(740, 420, go(t, E.year, .2, back), -4, 320, "#c98a24", "1928", 120) + M({ mood: 1, armR: mix(80, 110, k), blink: blinkAt(at("p4", 1.0)) }); }],
  [at("c3", -.3), (t) => B1() + g(0, 90, 1, 0, K({ look: 0, hat: "shoes", blink: blinkAt(end("c3", .1)) }))],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const k = go(t, E.statue, .3, back); return street(940) + light(940, 700, .74, 0, G3, "G") + g(610, 1300, [1, k + .001], 0, br(-70, -90, .5, { hat: "brim", hatColor: BD, armR: 128, look: .8 }) + br(70, -90, .46, { hat: "bun", armR: 128, look: .8 }) + br(180, -90, .3, { hat: "cap", armR: 128, look: .8 }) + cut(box(-200, -96, 460, 170, "#c3bfb4", 6), "big") + txt("STATUE", 30, 18, 76, "#7a766c")) + tag(600, 640, go(t, E.point, .2, back), -4, 380, GD, "LOOK!", 116) + M({ mood: 1, armR: 60, blink: blinkAt(at("p5", 1.4)) }); }],
  [at("c4", -.35), (t) => B1() + K({ look: -.8, lid: 1, blink: blinkAt(end("c4", .1)) })],
  [at("a5", -.45), (t) => claimForm(t, { no: "154", rows: [["ON TOP", "Green"], ["BROKEN", "Many times"], ["TURNED", "In 1928"], ["STATUE", "Yes"]], verdict: "GREEN LIGHT", ok: true, foot: ["True story, partly legend.", "Syracuse, New York."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    if (a > .5) { const c = ["G", "Y", "G", "Y"][Math.min(3, Math.floor((a - .5) / .75))], q = clamp((a - .8) / 2.4), st = Math.sin(q * Math.PI * 4) * 110 * (1 - q), mv = q > 0 && q < 1; return street(860) + light(860, 760, 1.0, 0, G3, c) + g(400 + st, 1690 - (mv ? 14 * Math.abs(Math.sin(a * 16)) : 0), 1.0, 0, adjuster({ look: a > 3.2 ? 0 : .8, lid: a > 3.2 ? .5 : .15, brow: a > 3.2 ? 0 : 1, blink: blinkAt(E.last + 3.9) })) + note(t, "In 2026 the city held", "Stone Throwers Day."); }
    return B1() + lamp(290, 860, .74, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
