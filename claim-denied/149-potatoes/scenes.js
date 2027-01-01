const BG = ["#8a4a34", "#985641"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];


const HO = "#b5622e", HD = "#8f4a20", MA = "#5a2c14";
const barn = () => box(-20, -20, 1120, 1960, "#b98a55", 0) + lite(() => Array.from({ length: 9 }, (_, i) => box(i * 132 - 10, -20, 8, 1500, "#a67848", 0)).join("")) + box(-20, 420, 1120, 30, "#8a5f36", 0) + box(-20, 1400, 1120, 560, "#d9b45c", 0) + lite(() => Array.from({ length: 26 }, (_, i) => line(`M${(i * 97) % 1080} ${1430 + (i * 61) % 460}l${40 - (i % 5) * 20} ${-14 + (i % 3) * 12}`, 7, i % 2 ? "#c29a42" : "#ecd07e")).join(""));
const track = (t, v = 1) => box(-20, -20, 1120, 1960, "#a9d3e6", 0) + cloud(300 - 30 * t % 400, 420, .8) + layer("M-20 900Q260 820 560 880T1100 860V1960H-20Z", "#7fb06a") + lite(() => Array.from({ length: 5 }, (_, i) => { const x = ((i * 280 - t * 260 * v) % 1400 + 1400) % 1400 - 160; return box(x, 960, 16, 130, "#fff", 0) + box(x, 980, 284, 16, "#fff", 0); }).join("")) + layer("M-20 1080Q300 1070 560 1080T1100 1075V1960H-20Z", "#8fc074");
// The horse from the side, running to the right.
const run = (x, y, s, t, mv = 1) => { const b = Math.sin(t * 13) * mv; return g(x, y - 16 * Math.abs(b), s, 3 * b, line(`M-210 -190Q-300 -170 ${-330} ${-110 + 20 * b}`, 44, MA) + [[-150, 1], [-110, 1.7], [130, 2.6], [170, 3.4]].map(([a, q]) => { const k = Math.sin(t * 13 + q) * 60 * mv; return line(`M${a} -100L${a + k} 10L${a + k * 1.5 - 14} 110`, 34, HD) + line(`M${a + k * 1.5 - 22} 116H${a + k * 1.5 + 12}`, 26, INK); }).join("") + cut(p("M-240 -140Q-240 -270 -100 -260Q60 -250 150 -270L230 -420Q250 -470 300 -460L390 -390Q410 -350 370 -340L300 -350L240 -170Q220 -60 90 -70Q-60 -50 -180 -70Q-240 -80 -240 -140Z", HO), "big") + p("M140 -270L222 -430Q240 -470 268 -468L262 -440Q240 -330 180 -260Z", MA) + p("M262 -462L268 -516L294 -462Z", HO) + el(312, -412, 11, 12, INK) + box(-70, -262, 130, 70, MUST, 8)); };
const jock = (x, y, s, t) => g(x, y - 16 * Math.abs(Math.sin(t * 13)), s, 0, cut(p("M-40 -230Q-60 -330 20 -350L80 -330Q70 -260 30 -226Z", MUST)) + line("M50 -310L170 -300", 26, MUST) + cut(el(70, -384, 42, 44, "#e8b08a")) + cut(p("M26 -390Q30 -440 76 -440Q116 -436 116 -396L150 -386H26Z", INK)));
// The horse from the front.
const horse = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, cut(p("M-240 900Q-280 420 -130 240H130Q280 420 240 900Z", HD), "big") + [-1, 1].map((q) => cut(p(`M${q * 80} -330Q${q * 90} -470 ${q * 170} -500Q${q * 200} -390 ${q * 150} -290Z`, HO)) + p(`M${q * 112} -340Q${q * 116} -430 ${q * 160} -460Q${q * 172} -390 ${q * 140} -320Z`, "#e0a07a")).join("") + cut(p("M-170 -300Q-180 -390 0 -400Q180 -390 170 -300Q176 -120 130 40Q160 180 130 260Q80 340 0 340Q-80 340 -130 260Q-160 180 -130 40Q-176 -120 -170 -300Z", HO), "big") + p("M-34 -380Q0 -400 34 -380Q44 -120 22 60Q0 90 -22 60Q-44 -120 -34 -380Z", "#f3e4cf") + cut(p("M-126 80Q0 30 126 80Q160 180 130 256Q80 336 0 336Q-80 336 -130 256Q-160 180 -126 80Z", "#d9a07a")) + el(-58, 140, 22, 28, "#6a3a28") + el(58, 140, 22, 28, "#6a3a28")
  + (o.blink ? line("M-160 -190H-86M86 -190H160", 12) : cut(el(-122, -190, 50, 56, "#fff") + el(122, -190, 50, 56, "#fff")) + el(-122 + 17 * L, -184, 23, 27, INK) + el(122 + 17 * L, -184, 23, 27, INK) + el(-114 + 17 * L, -196, 7, 8, "#fff") + el(130 + 17 * L, -196, 7, 8, "#fff")) + (o.lid ? p("M-176 -194A54 60 0 0 1 -68 -194Z", HD) + p("M68 -194A54 60 0 0 1 176 -194Z", HD) : "") + (m > .06 ? cut(el(0, 244, 66, 9 + 40 * m, "#6d1f2c")) + (m > .3 ? box(-40, 244 - 36 * m, 80, 24, "#fff", 5) : "") : line("M-70 240Q0 276 70 240", 12, "#6a3a28")) + cut(p("M-70 -380Q-90 -470 0 -480Q90 -470 60 -360L30 -270L10 -350L-20 -280L-34 -360Z", MA))); };
// The food box. n: how many letters of the name are there.
const NAME = "POTOOOOOOOO";
const feed = (x, y, s, n) => g(x, y, s, 0, cut(p("M-330 -120H330L290 130H-290Z", "#8a5f36"), "big") + lite(() => line("M-316 -40H316M-302 50H302", 6, "#6d4926") + Array.from({ length: 12 }, (_, i) => line(`M${-290 + i * 52} -120l${i % 2 ? 20 : -16} -44`, 9, "#ecd07e")).join("")) + Array.from(NAME.slice(0, n), (c, i) => g(-268 + i * 54, 28 + (i % 2) * 6, 1, -6 + (i * 7) % 13, txt(c, 0, 0, i < 3 ? 88 : 82, "#fff"))).join(""));
const earl = (o = {}) => person({ who: "P", skin: "#f0c09c", shirt: "#3b4f8a", trousers: CREAM, hat: "top", hatColor: "#2c2a3e", beard: "", moustache: "#b9b2a6", brows: "#a39b8e", deco: p("M-40 -496Q-60 -430 0 -420Q60 -430 40 -496L0 -470Z", "#fff") + line("M0 -410V-170", 8, MUST) + el(-40, -340, 9, 9, MUST) + el(-40, -260, 9, 9, MUST), ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), earl({ look: .6, armL: 14, ...o }));
const boy = (o = {}) => person({ skin: "#e2a982", shirt: "#7a8a5a", trousers: "#5a4a3a", hat: "cap", hatColor: "#6a5a4a", ...o });
const K = (o) => horse(540, 900, 1.12, { who: "C", ...o });
const B1 = () => plain("#6f9a5a", "#7ba866");
episode({ no: "149", scenes: [
  [0, (t) => { const k = t > E.name; return (k ? barn() + feed(740, 1120, .94, 11) + tag(740, 700, go(t, E.name + .15, .2, back), -4, 460, RED, "POT + 8 O", 92) : track(t) + run(690, 1230, .84, t) + jock(690, 1230, .84, t)) + M({ mood: 1, armR: 100, blink: blinkAt(1.6) }); }],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => barn() + feed(690, 1160, .86, 0) + g(930, 1420, .8, 0, boy({ look: -.6, armL: 96, holdL: g(42, 250, 1, 90, box(-8, -10, 16, 110, "#c98a4a", 4) + cut(box(-16, 96, 32, 50, "#fff", 8))), blink: blinkAt(at("p2", 1.0)) })) + M({ armR: 100, blink: blinkAt(at("p2", 1.8)) })],
  [at("c1", -.35), (t) => B1() + K({ look: 0, blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .1, brow: 1 }),
  [at("p3", -.2), (t) => barn() + feed(740, 1120, .94, t < E.pot ? 0 : t < E.os ? 3 : Math.min(11, 4 + Math.floor((t - E.os) / .13))) + tag(740, 700, go(t, E.os, .2, back), -4, 420, RED, "8 TIMES", 104) + M({ armR: 100, blink: blinkAt(at("p3", 1.4)) })],
  [at("c2", -.3), (t) => B1() + K({ look: .6, lid: 1, blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => barn() + feed(740, 1120, .94, 11) + tag(740, 700, go(t, E.kept, .2, back), -4, 420, "#3f9a55", "KEEP IT!", 98) + M({ mood: 1, armR: t < E.kept ? 40 + 14 * Math.sin(t * 20) : 100, blink: t < E.kept && t > at("p4", .8) })],
  [at("c3", -.3), (t) => B1() + K({ look: 0, lid: 1, blink: blinkAt(end("c3", .1)) })],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const d = t > E.derby; return track(t) + run(690, 1230, .84, t) + jock(690, 1230, .84, t) + tag(740, 620, go(t, d ? E.derby : E.won, .2, back), -4, d ? 540 : 440, d ? "#3f9a55" : "#c98a24", d ? "DERBY x 3" : "25+ WINS", 96) + M({ mood: 1, armR: 100, blink: blinkAt(at("p5", 1.9)) }); }],
  [at("c4", -.35), (t) => B1() + K({ look: 0, blink: blinkAt(end("c4", .1)) }) + g(860, 1330, 1, 12, cut(p("M-130 0Q-140 -90 -40 -100Q90 -110 130 -30Q150 70 40 86Q-110 96 -130 0Z", "#c99a5a"), "big") + el(-50, -30, 9, 7, "#8a6434") + el(30, 20, 10, 7, "#8a6434") + el(60, -40, 8, 6, "#8a6434") + el(-30, 40, 8, 6, "#8a6434"))],
  [at("a5", -.45), (t) => claimForm(t, { no: "149", rows: [["HORSE", "Potoooooooo"], ["SAY IT", "Potatoes"], ["WINS", "25 or more"], ["BORN", "1773"]], verdict: "HOT POTATO", ok: true, foot: ["True story.", "England, 1773 to 1800."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    if (a > .5) { const h = clamp((a - 2.9) / .25); return barn() + g(760, 1650, 1, h > 0 ? 6 * Math.sin(a * 30) * (1 - clamp((a - 2.9) / .6)) : 0, adjuster({ look: a > 2.9 ? 0 : -.7, lid: a > 3.3 ? .55 : .1, brow: a > 3.3 ? 0 : 1, blink: blinkAt(E.last + 2.4) }))
      + Array.from({ length: 8 }, (_, i) => { const k = clamp((a - .8 - i * .22) / .3), bg = i === 7; const X = bg ? mix(-200, 470, io((a - 2.34) / .56)) : 100 + (i % 4) * 118, Y = bg ? 1500 : 1610 - Math.floor(i / 4) * 130; return k > 0 ? g(X, bg ? Y : mix(-100, Y, k * k), bg ? 2.1 : 1, bg ? X * .7 : (i * 23) % 40 - 20, cut(el(0, 0, 62, 66, i % 2 ? "#fff" : MUST), "big") + el(0, 0, 32, 36, "#b98a55")) : ""; }).join("") + note(t, "The horse is real.", "The boy is a legend."); }
    return barn() + horse(290, 1200, .8, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
