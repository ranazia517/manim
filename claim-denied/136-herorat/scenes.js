const BG = ["#3f6f8f", "#4a7c9d"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const FU = "#a98a6c", FD = "#8a6d52", PK = "#eab0a4";
const medal = (x, y, s, r = 0) => g(x, y, s, r, cut(p("M-60 -190L-10 -40H40L-10 -190Z", "#3b5fa0")) + cut(p("M60 -190L10 -40H-40L10 -190Z", "#fff")) + cut(el(0, 30, 84, 84, "#f0b93a"), "big") + `<circle cy="30" r="62" fill="none" stroke="#c98a24" stroke-width="9"/>` + txt("1", 0, 66, 100, "#8a5a14"));
// The rat from the front, sitting up.
const rat = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0, n = 5 * Math.sin(T * 16) * (o.sniff ? 1 : .25); return g(x, y, s, o.r || 0, line("M150 560Q420 560 400 330Q390 230 460 200", 26, PK) + cut(p("M-210 600Q-290 260 -120 110H120Q290 260 210 600Z", FU), "big") + el(0, 440, 120, 170, "#d8c0a4") + cut(el(-110, 596, 86, 34, PK)) + cut(el(110, 596, 86, 34, PK))
  + (o.medal ? line("M-120 130Q0 260 120 130", 24, "#3b5fa0") + cut(el(0, 300, 74, 74, "#f0b93a"), "big") + txt("1", 0, 336, 96, "#8a5a14") : "")
  + cut(el(-190, -210, 104, 108, FU), "big") + cut(el(190, -210, 104, 108, FU), "big") + el(-190, -204, 66, 72, PK) + el(190, -204, 66, 72, PK)
  + cut(p("M-220 -60Q-220 -250 0 -260Q220 -250 220 -60Q230 60 110 110Q60 170 0 170Q-60 170 -110 110Q-230 60 -220 -60Z", FU), "big") + el(-96, 60, 84, 62, "#c9ab8a") + el(96, 60, 84, 62, "#c9ab8a")
  + (o.blink ? line("M-140 -80H-60M60 -80H140", 13, INK) : cut(el(-100, -80, 50, 56, "#fff") + el(100, -80, 50, 56, "#fff")) + el(-100 + 18 * L, -72, 26, 31, INK) + el(100 + 18 * L, -72, 26, 31, INK) + el(-90 + 18 * L, -84, 8, 9, "#fff") + el(110 + 18 * L, -84, 8, 9, "#fff") + (o.lid ? p("M-152 -86A52 58 0 0 1 -48 -86Z", FD) + p("M48 -86A52 58 0 0 1 152 -86Z", FD) : "")) + (o.mad ? line("M-160 -160L-56 -130M160 -160L56 -130", 13, INK) : "")
  + lite(() => [-1, 1].map((q) => [0, 1, 2].map((i) => line(`M${q * 110} ${50 + i * 22}L${q * 300} ${20 + i * 44 + n * 2}`, 5, "#fff8")).join("")).join("")) + cut(el(n * .6, 20 + n * .4, 36, 27, "#d97a72")) + (m > .06 ? cut(el(0, 104, 34, 8 + 32 * m, "#7a2a2a")) : line("M-40 88Q-18 112 0 90Q18 112 40 88", 9, "#5a3a28")) + (m > .06 ? box(-14, 88, 28, 22, "#fff", 4) : "")
  + (o.arms === undefined ? cut(el(-60, 330, 40, 30, PK)) + cut(el(60, 330, 40, 30, PK)) : "")); };
const R = (o) => rat(540, 900, 1.12, { who: "C", medal: 1, ...o });
// The rat from the side, nose down, running.
const run = (x, y, s, t, go1 = 1) => g(x, y - 5 * Math.abs(Math.sin(t * 14)) * go1, s, 0, line("M-150 -20Q-300 -40 -340 30", 15, PK) + cut(p("M-170 0Q-160 -150 10 -140Q90 -140 150 -80Q220 -50 236 4Q180 30 120 10H-150Q-170 10 -170 0Z", FU), "big") + cut(el(86, -138, 42, 44, FU)) + el(86, -136, 25, 28, PK) + el(150, -56, 13, 15, INK) + el(236, 0, 15, 13, "#d97a72") + [-110, -60, 60, 110].map((a, i) => el(a + 18 * Math.sin(t * 14 + i * 1.6) * go1, 18, 26, 13, PK)).join("") + cut(box(-60, -146, 100, 26, "#3b5fa0", 8)));
const field = () => box(-20, -20, 1120, 1960, "#cfe6e6", 0) + sun(900, 430, .8) + cloud(280 + 8 * T, 420, .8) + layer("M-20 960Q300 860 560 950Q820 860 1100 960V1960H-20Z", "#7fa86a") + layer("M-20 1160H1100V1960H-20Z", "#c79a62") + lite(() => Array.from({ length: 14 }, (_, i) => el((i * 173) % 1080, 1220 + (i * 97) % 600, 26, 9, "#b08550")).join(""));
const sgn = (x, y, s) => g(x, y, s, 0, box(-8, 0, 16, 170, "#6d4527", 2) + cut(p("M0 -150L100 20H-100Z", RED), "big") + txt("!", 0, 0, 120, "#fff"));
const lady = (o = {}) => person({ who: "P", skin: "#8a5a3c", shirt: "#c9b98a", trousers: "#5a5a40", hat: "brim", hatColor: "#8a7a4a", ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), lady({ look: .6, armL: 14, ...o }));
const B1 = () => plain("#5f9f78", "#6bab84");
const peanut = (x, y, s, r) => g(x, y, s, r, cut(p("M-60 -34Q-20 -46 0 -26Q20 -46 60 -34Q92 0 60 34Q20 46 0 26Q-20 46 -60 34Q-92 0 -60 -34Z", "#d9a860"), "big") + lite(() => line("M-60 -10H-20M20 -10H60M-54 14H-24M24 14H54", 5, "#b0823e")));
const banana = (x, y, s, r) => g(x, y, s, r, cut(p("M-120 -50Q-60 90 110 30L120 0Q0 20 -84 -70Z", "#f3cf3a"), "big") + el(114, 14, 14, 18, "#6d4527") + el(-100, -62, 16, 12, "#6d4527"));
episode({ no: "136", scenes: [
  [0, (t) => field() + rat(740, 1010, .82, { medal: t > .75, look: -.3, sniff: 1 }) + (t < .75 ? medal(740, mix(400, 1200, clamp(t / .75) ** 2), .8, 0) : tag(740, 470, go(t, .8, .2, back), -4, 430, "#c98a24", "GOLD!", 118)) + M({ mood: 1, armR: 112, blink: blinkAt(1.5) })],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => field() + sgn(960, 1130, .9) + run(mix(480, 800, clamp((t - at("p2")) / 2.6)), 1390, .95, t) + tag(720, 520, go(t, at("p2"), .2, back), -4, 480, "#3b5fa0", "BRAVERY", 104) + M({ mood: 1, armR: 100, blink: blinkAt(at("p2", 1.8)) })],
  [at("c1", -.35), (t) => B1() + R({ look: .3, lid: 1, sniff: 1, blink: blinkAt(end("c1", .1)) }) + banana(850, 1640, 1.2, -14 + sway(3)) + banana(220, 1660, 1.1, 20)],
  ask("a2", { look: -.3, lid: .1, brow: 1 }),
  [at("p3", -.2), (t) => field() + g(740, 1130, 1, 0, line("M0 -170V120", 16, "#5a5a68") + line("M-210 -90L210 -230", 14, "#5a5a68") + cut(el(-210, 0, 100, 22, "#c9ced8")) + line("M-210 -90L-290 0M-210 -90L-130 0M210 -230L290 -140M210 -230L130 -140", 6, "#5a5a68") + cut(el(210, -140, 100, 22, "#c9ced8")) + run(214, -166, .36, t, 0) + g(-210, -60, .9, 0, cut(box(-60, -56, 120, 104, "#3a3f4c", 12), "big") + txt("BIG", 0, 14, 50, "#fff"))) + tag(720, 520, go(t, E.light, .2, back), -4, 520, "#3f9a55", "TOO LIGHT", 104) + M({ mood: 1, armR: 100, blink: blinkAt(at("p3", 1.2)) })],
  [at("c2", -.3), (t) => B1() + R({ mad: 1, lid: 1, look: 0, blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const h = t > E.human; return field() + g(720, 1020, 1, 0, cut(box(-260, -200, 520, 380, "#3f7fb0", 6), "big") + `<path d="M-230 -170H230V150H-230ZM0 -170V150M-230 -10H230" fill="none" stroke="#fff" stroke-width="9"/>`) + (h ? g(820, 1240, .56, 0, person({ who: "", shirt: "#4a7fc0", hat: "hard", hatColor: MUST, look: -.5, mood: -.5, armL: 60, armR: 20 })) : run(mix(500, 860, ((t - at("p4")) * .8) % 1), 1010, .6, t)) + tag(720, 560, go(t, h ? E.human : E.half, .2, back), -4, 500, h ? RED : "#3f9a55", h ? "4 DAYS" : "30 MINUTES", h ? 118 : 80) + M({ mood: 1, armR: 118, blink: blinkAt(at("p4", 1.7)) }); }],
  [at("c3", -.3), (t) => B1() + R({ lid: 1, look: -.6, blink: blinkAt(end("c3", .1)) }) + g(860, 1640, 1.2, 0, cut(box(-60, -70, 120, 120, "#fff", 14), "big") + `<path d="M60 -44q56 6 0 66" fill="none" stroke="#fff" stroke-width="15"/>` + line(`M-20 -96q${10 * Math.sin(t * 4)} -26 0 -50M20 -96q${-10 * Math.sin(t * 4)} -26 0 -50`, 7, "#fff"))],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const k = t > E.ret; return field() + (k ? g(740, 1240, 1, 0, line("M-230 -330L-160 100M230 -330L160 100", 14, "#6d4527") + cut(p("M-240 -200Q0 170 240 -200Q0 60 -240 -200Z", TEAL), "big")) + run(740, 1186, .8, t, 0) : Array.from({ length: 12 }, (_, i) => g(520 + (i % 4) * 150, 860 + Math.floor(i / 4) * 170, go(t, at("p5", -.1) + i * .07, .15, back) + .001, 0, cut(p("M-6 0V-120L70 -90L-6 -60Z", RED), "big") + box(-10, -120, 9, 130, "#6d4527", 2))).join("")) + tag(720, 520, go(t, k ? E.ret : at("p5"), .2, back), -4, k ? 500 : 340, k ? "#3b5fa0" : INK, k ? "RETIRED" : "71", k ? 112 : 150) + M({ mood: 1, armR: 100, blink: blinkAt(at("p5", 1.6)) }); }],
  [at("c4", -.35), (t) => B1() + R({ look: Math.sin(t * 3), sniff: 1, blink: blinkAt(end("c4", .1)) }) + [0, 1, 2, 3].map((i) => peanut(170 + i * 250, 1660 + (i % 2) * 60, .95, i * 40)).join("")],
  [at("a5", -.45), (t) => claimForm(t, { no: "136", rows: [["HERO", "A rat"], ["MINES", "71"], ["SPEED", "30 minutes"], ["PAID IN", "Bananas"]], verdict: "BY A NOSE", ok: true, foot: ["True story.", "Magawa, Cambodia."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    const room = box(-20, -20, 1120, 1960, "#e6dcc0", 0) + cloud(300 + 8 * t, 420, .8) + cloud(840, 560, .5) + layer("M-20 1360H1100V1960H-20Z", "#a9b07a");
    if (a > .5) { const q = clamp((a - 1.1) / 1.0), b = clamp((a - 2.6) / 1.2); return room + g(280, 1700, 1.0, 0, adjuster({ look: b > 0 ? .9 : .4, lid: .1, brow: b > 0 ? 1 : .5, arm: b > 0 ? 110 : 40, blink: blinkAt(E.last + 3.6) })) + (b > 0 ? g(mix(420, 1500, b), 1590, [1, 1], 0, run(0, 0, .8, t)) + peanut(mix(420, 1500, b) + 196, 1600, .5, 20) : g(mix(1300, 480, q), 1590, [-1, 1], 0, run(0, 0, .8, t, q < 1 ? 1 : 0)) + peanut(400, 1604, .5, 20)) + note(t, "The first rat to win", "this medal, in 2020."); }
    return room + rat(300, 1110, .72, { who: "C", medal: 1, look: .8, sniff: 1, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
