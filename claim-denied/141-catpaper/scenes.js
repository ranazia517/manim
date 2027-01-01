const BG = ["#7a3f5a", "#874a66"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];


const CR = "#efe0c6", CB = "#5a3f34", CP = "#e9a3a0";
const paw = (x, y, s, r = 0, c = INK) => g(x, y, s, r, el(0, 20, 40, 34, c) + el(-46, -18, 17, 22, c) + el(-17, -42, 17, 23, c) + el(17, -42, 17, 23, c) + el(46, -18, 17, 22, c));
// Chester: a Siamese cat, sitting, from the front.
const cat = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, line(`M170 560Q340 560 330 ${400 + 14 * Math.sin(T * 3)}Q330 300 390 280`, 44, CB) + cut(p("M-190 600Q-250 280 -120 120H120Q250 280 190 600Z", CR), "big") + cut(p("M-120 600Q-130 420 -70 400Q-30 420 -36 600ZM120 600Q130 420 70 400Q30 420 36 600Z", CB))
  + cut(p("M-200 -90L-216 -320L-60 -220ZM200 -90L216 -320L60 -220Z", CB), "big") + p("M-178 -150L-186 -262L-96 -204ZM178 -150L186 -262L96 -204Z", CP) + cut(p("M-220 -40Q-220 -230 0 -236Q220 -230 220 -40Q200 130 0 140Q-200 130 -220 -40Z", CR), "big") + p("M-120 40Q-130 -90 0 -120Q130 -90 120 40Q90 134 0 136Q-90 134 -120 40Z", CB)
  + (o.blink ? line("M-150 -60H-62M62 -60H150", 12) : cut(el(-104, -62, 58, 50, "#8fd3f0") + el(104, -62, 58, 50, "#8fd3f0")) + el(-104 + 16 * L, -60, 15, 38, INK) + el(104 + 16 * L, -60, 15, 38, INK) + el(-94 + 16 * L, -78, 8, 9, "#fff") + el(114 + 16 * L, -78, 8, 9, "#fff")) + (o.lid ? p("M-166 -66A62 54 0 0 1 -42 -66Z", "#d9c6a6") + p("M42 -66A62 54 0 0 1 166 -66Z", "#d9c6a6") : "")
  + (o.glasses ? `<circle cx="-104" cy="-60" r="74" fill="none" stroke="${INK}" stroke-width="12"/><circle cx="104" cy="-60" r="74" fill="none" stroke="${INK}" stroke-width="12"/>` + line("M-30 -60H30", 12) : "")
  + cut(p("M-24 14H24L0 42Z", CP)) + (m > .06 ? cut(el(0, 84, 28, 6 + 26 * m, "#8a2f3a")) : line("M0 42V62M-40 62Q-20 84 0 62Q20 84 40 62", 8, "#2b1a14")) + lite(() => [-1, 1].map((q) => [0, 1, 2].map((i) => line(`M${q * 90} ${34 + i * 18}L${q * 260} ${6 + i * 34}`, 5, "#fff")).join("")).join(""))
  + (o.hat ? g(0, -236, 1, -6, cut(box(-90, -40, 180, 60, INK, 6)) + cut(p("M-170 -46L0 -110L170 -46L0 14Z", INK), "big") + line("M0 -46L120 -20V50", 8, MUST)) : "")); };
const study = () => box(-20, -20, 1120, 1960, "#b9826a", 0) + lite(() => Array.from({ length: 9 }, (_, i) => box(-10 + i * 130, 0, 26, 1960, "#c08a72", 0)).join("")) + cut(box(470, 380, 560, 26, "#6d4527", 4)) + lite(() => [0, 1, 2, 3, 4, 5, 6, 7].map((i) => box(500 + i * 58, 270 + (i % 3) * 14, 46, 110 - (i % 3) * 14, [RED, TEAL, MUST, "#3b5fa0", "#7a5ac0"][i % 5], 4)).join("")) + cut(box(420, 1290, 700, 60, "#6d4527", 8), "big") + box(460, 1350, 40, 500, "#54341d", 0) + box(1010, 1350, 40, 500, "#54341d", 0);
const typer = (x, y, s, t, busy, inner = "") => g(x, y, s, 0, g(busy ? 24 * Math.sin(t * 9) : 0, 0, 1, 0, cut(box(-130, -430, 260, 240, "#fff", 4), "big") + inner + cut(box(-210, -200, 420, 36, "#3a3f4c", 16))) + cut(p("M-230 0L-190 -170H190L230 0Z", "#4d5f7a"), "big") + lite(() => [0, 1, 2].map((r) => Array.from({ length: 7 }, (_, i) => el(-150 + i * 50 + r * 6 - 6, -122 + r * 44, 17, busy && (Math.floor(t * 12) + i + r) % 5 === 0 ? 10 : 15, "#f4f2ea")).join("")).join("")));
const rows = (n) => lite(() => Array.from({ length: n }, (_, i) => box(-100, -400 + i * 30, [200, 180, 196, 150, 190][i % 5], 10, "#b9b0c4", 3)).join(""));
const prof = (o = {}) => person({ who: "P", skin: "#f0c4a0", shirt: "#4f7a52", trousers: "#5a4a3a", hat: "short", hatColor: "#7a5a3a", beard: "#7a5a3a", glasses: true, ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), prof({ look: .6, armL: 14, ...o }));
const B1 = () => plain("#5a7a9a", "#6686a6");
const K = (o) => cat(520, 930, 1.12, { who: "C", ...o });
episode({ no: "141", scenes: [
  [0, (t) => study() + cat(760, 860, .74, { look: -.2, glasses: 1, blink: blinkAt(1.4) }) + typer(720, 1300, .82, t, t < .9) + tag(720, 560, go(t, .8, .2, back), -4, 500, RED, "AUTHOR", 118) + M({ mood: 1, armR: 60, blink: blinkAt(1.7) })],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => study() + g(740, 930, 1.05, 2, cut(box(-250, -330, 500, 640, "#fff", 6), "big") + lite(() => Array.from({ length: 11 }, (_, i) => box(-200, -260 + i * 50, [400, 360, 390, 300, 380][i % 5], 14, "#c9c2d2", 4)).join("")) + [[-120, -190], [90, -90], [-60, 10], [130, 110], [-130, 210]].map(([x, y], i) => { const k = go(t, E.we + i * .1, .18, back); return k > .01 ? g(x, y, k, -6 + i * 4, cut(box(-70, -44, 140, 84, "#ffe06a", 6)) + txt("WE", 0, 22, 70, RED)) : ""; }).join("")) + M({ mood: -.3, armR: 100, blink: blinkAt(at("p2", 1.6)) })],
  [at("c1", -.35), (t) => B1() + g(540, 1610, 1, -3, cut(box(-380, -60, 760, 260, "#fff", 6), "big") + lite(() => [0, 1, 2].map((i) => box(-330, 60 + i * 40, 640 - i * 60, 14, "#c9c2d2", 4)).join(""))) + K({ lid: 1, look: .3, blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .1, brow: 1 }),
  [at("p3", -.2), (t) => { const k = t > E.again - .4; return study() + typer(740, 1296, 1.25, t, k, rows(k ? Math.min(7, Math.floor((t - E.again + .4) * 6)) : 0)) + tag(720, 580, go(t, at("p3") + .1, .2, back), -4, 380, "#3b5fa0", "1975", 140) + M({ mood: -.7, armR: 60, blink: blinkAt(at("p3", 1.2)) }); }],
  [at("c2", -.3), (t) => B1() + K({ look: 0, hat: 1, blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => study() + cat(740, 1010, .84, { look: 0, glasses: t > E.name, hat: t > E.name, blink: blinkAt(at("p4", 1)) }) + tag(720, 570, go(t, E.name, .2, back), -4, 640, "#3f7a55", "F.D.C. WILLARD", 80) + M({ mood: 1, armR: 100, blink: blinkAt(at("p4", 1.7)) })],
  [at("c3", -.3), (t) => B1() + K({ look: -.6, glasses: 1, blink: blinkAt(end("c3", .1)) })],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const u = clamp((E.paw - t) / .3), v = clamp((t - E.paw - .1) / .4), d = t < E.paw ? u : v; return study() + g(740, 960, 1.05, 2, cut(box(-250, -330, 500, 620, "#fff", 6), "big") + txt("PHYSICS", 0, -230, 84) + box(-200, -190, 400, 10, INK, 3) + lite(() => Array.from({ length: 5 }, (_, i) => box(-200, -140 + i * 48, [400, 360, 390, 300, 380][i % 5], 14, "#c9c2d2", 4)).join("")) + line("M-200 250H200", 6, "#8d93a5") + (t > E.paw ? paw(60, 186, 1.15, 10, "#3b5fa0") : "")) + (d < 1 && t > E.paw - .5 ? g(mix(800, 1200, d), mix(1150, 900, d), 1, 60, cut(box(-50, -400, 100, 420, CR, 50), "big") + cut(el(0, 0, 66, 60, CB))) : "") + M({ mood: 1, armR: 60, blink: blinkAt(at("p5", 1.6)) }); }],
  [at("c4", -.35), (t) => plain("#8a5a3a", "#966544") + g(540, 1560, 1, 0, cut(box(-480, -560, 960, 420, "#c0496a", 60), "big") + cut(box(-520, -200, 1040, 330, "#a83c5a", 40), "big") + lite(() => [-300, -240, -180, 230, 290, 350].map((x) => line(`M${x} -440l-24 210`, 12, "#ffe3ea")).join(""))) + cat(540, 960, .96, { who: "C", look: 0, lid: 1, blink: blinkAt(end("c4", .1)) })],
  [at("a5", -.45), (t) => claimForm(t, { no: "141", rows: [["AUTHOR", "A cat"], ["SUBJECT", "Cold helium"], ["SIGNED", "One paw"], ["PAID IN", "Fish"]], verdict: "FUR REAL", ok: true, foot: ["True story.", "Michigan, USA, 1975."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    if (a > .5) { const n = clamp((a - 1.2) / .35) * .5 + clamp((a - 1.9) / .35) * .5, f = clamp((a - 2.35) / .5), brk = a > 2.85;
      return study() + cat(700, 960, .78, { look: a > 2.9 ? 0 : -1, lid: a > 3.2, blink: blinkAt(E.last + 4) }) + (brk ? lite(() => [0, 1, 2, 3, 4].map((i) => p(poly(5, 34, i * 7), "#3b8fb0", `transform="translate(${290 + i * 46} ${1625 - (i % 2) * 20})"`)).join("")) + el(380, 1650, 150, 20, "#5a3422") : g(mix(520, 400, n) - 20 * f, 1290 + 330 * f * f, 1, -100 * f, cut(box(-56, -120, 112, 120, "#3b8fb0", 12), "big") + `<path d="M-56 -96q-54 8 0 66" fill="none" stroke="#3b8fb0" stroke-width="17"/>` + txt("A", 0, -34, 66, "#fff"))) + (a < 2.45 && a > 1.0 ? g(mix(620, 480, n), 1220, 1, 78, cut(box(-34, -30, 68, 210, CR, 34)) + cut(el(0, 176, 44, 40, CB))) : "") + note(t, "Next experiment:", "gravity."); }
    return study() + cat(290, 1060, .74, { who: "C", look: .8, glasses: 1, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
