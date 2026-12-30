const BG = ["#2f6a5c", "#3a7768"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const PI = "#1f1a24", SH = "#4a4258";
// The glass funnel with pitch. d is how far the drop hangs down, f is how far it has fallen.
const rig = (x, y, s, d = .6, f = 0, o = {}) => g(x, y, s, 0, cut(box(-260, 330, 520, 46, "#8a5a34", 8), "big") + `<path d="M-230 330V-330Q-230 -520 0 -520Q230 -520 230 -330V330Z" fill="#d9f0f0" fill-opacity=".45" stroke="#fff" stroke-width="9"/>` + line("M-190 330V-120H-120M190 330V-120H120", 13, "#9aa2ad")
  + p("M-130 -330L-34 -90V-20H34V-90L130 -330Z", "#eef8f8") + p("M-108 -270L-24 -84V-20H24V-84L108 -270Z", PI) + `<path d="M-130 -330L-34 -90V-20H34V-90L130 -330" fill="none" stroke="#9cc4c8" stroke-width="9"/>`
  + (f ? "" : p(`M-16 -22L-${10 - 4 * d} ${-20 + 90 * d}H${10 - 4 * d}L16 -22Z`, PI)) + g(0, 60 * d + 190 * f, 1, 0, el(0, 0, 30 + 16 * d, 38 + 18 * d, PI) + el(-13, -12, 8, 12, SH))
  + p("M-100 190L-84 326H84L100 190Z", "#eef8f8aa") + p("M-92 268L-84 324H84L92 268Q40 236 0 262Q-50 230 -92 268Z", PI) + `<path d="M-100 190L-84 326H84L100 190" fill="none" stroke="#9cc4c8" stroke-width="8"/>`);
// The drop with a face, hanging on a thread.
const drop = (x, y, s, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, cut(p("M-60 -1500L-26 -330Q-40 -240 -180 -90Q-330 110 -200 280Q0 420 200 280Q330 110 180 -90Q40 -240 26 -330L60 -1500Z", PI), "big") + line("M-200 60Q-210 140 -160 210", 18, SH)
  + (o.blink ? line("M-130 20H-50M50 20H130", 12, "#fff") : cut(el(-88, 20, 56, 60, "#fff") + el(88, 20, 56, 60, "#fff")) + el(-88 + 22 * L, 28, 22, 26, INK) + el(88 + 22 * L, 28, 22, 26, INK) + (o.lid ? p("M-146 14A58 62 0 0 1 -30 14Z", SH) + p("M30 14A58 62 0 0 1 146 14Z", SH) : "")) + (m > .06 ? cut(el(0, 170, 58, 10 + 42 * m, "#8a3a4a")) : line("M-54 166Q0 206 60 158", 12, "#fff"))); };
const lab = () => box(-20, -20, 1120, 1960, "#cfe3dc", 0) + cut(box(60, 330, 300, 240, "#fff", 8)) + line("M100 510L170 440L240 470L320 380", 10, TEAL) + layer("M-20 1420H1100V1960H-20Z", "#9c7a54");
const man = (o = {}) => person({ who: "P", skin: "#8a5a3c", shirt: "#f4f4f6", trousers: "#38466a", hat: "short", hatColor: "#2a1b16", deco: cut(p("M-46 -350L0 -250L46 -350Z", "#4a7fc0")) + line("M0 -250V-60", 6, "#c9ccd4"), ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), man({ look: .6, armL: 14, ...o }));
const B1 = () => plain("#c9a04a", "#d2ab58");
const cam = (x, y, s, on) => g(x, y, s, 0, line("M0 60L-90 330M0 60L90 330M0 60V330", 12, INK) + cut(box(-120, -80, 240, 150, "#3a3f4c", 16), "big") + cut(box(-190, -46, 80, 84, INK, 8)) + el(76, -44, 14, 14, on ? RED : "#666"));
episode({ no: "134", scenes: [
  [0, (t) => { const f = clamp((t - E.fell) / .22); return lab() + rig(740, 1070, 1, 1, f * f) + M({ mood: f >= 1 && t > E.fell + .3 ? -.6 : .6, look: t > E.fell - .5 && t < E.fell + .3 ? -1 : .6, armR: 100, blink: t > E.fell - .5 && t < E.fell + .3 }); }],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => lab() + rig(740, 1070, 1, .3 + .1 * (t - at("p2"))) + tag(720, 460, go(t, E.year, .2, back), -4, 480, INK, "1927", 124) + M({ mood: 1, armR: 112, blink: blinkAt(at("p2", 1.8)) })],
  [at("c1", -.35), (t) => B1() + drop(540, 900 + 5 * (t - at("c1")), 1.2, { who: "C", lid: 1, look: .1, r: 1.5 * Math.sin(t * 1.5), blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .4, brow: .5 }),
  [at("p3", -.2), (t) => { const n = Math.floor(clamp((t - at("p3", -.15)) * 6, 0, 9)); return lab() + Array.from({ length: n }, (_, i) => g(500 + (i % 3) * 200, 760 + Math.floor(i / 3) * 230, go(t, at("p3", -.15) + (i + 1) / 6, .2, back) + .001, 0, cut(p("M0 -100Q14 -50 46 -10Q78 60 0 74Q-78 60 -46 -10Q-14 -50 0 -100Z", PI), "big") + txt(String(i + 1), 0, 44, 62, "#fff"))).join("") + tag(720, 500, go(t, E.hund, .2, back), -4, 540, "#2f6a5c", "100 YEARS", 104) + M({ mood: .8, armR: 100, blink: blinkAt(at("p3", 1.2)) }); }],
  [at("c2", -.3), (t) => B1() + drop(540, 910, 1.2, { who: "C", lid: 1, look: Math.sin(t * 1.4), r: 1.5 * Math.sin(t * 1.5), blink: blinkAt(end("c2", .1)) })],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const c = t > E.cam - .4; return lab() + rig(790, 1070, .9, 1, c ? clamp((t - E.cam - .7) / .22) : clamp((t - E.drink - .1) / .22)) + (c ? cam(470, 1170, .8, t < E.cam + .5) + tag(700, 460, go(t, E.cam + .5, .2, back), -4, 520, RED, "NO SIGNAL", 100) : g(400, 1200, 1.1, 10 * Math.sin(t * 5), cut(box(-40, -60, 80, 110, "#fff", 10), "big") + `<path d="M40 -36q40 4 0 60" fill="none" stroke="#fff" stroke-width="13"/>` + box(-32, -52, 64, 16, "#6d4527", 4))) + M({ mood: -.3, look: c ? .6 : -.9, armR: c ? 60 : 124, blink: blinkAt(at("p4", .6)) }); }],
  [at("c3", -.3), (t) => B1() + drop(540, 910, 1.2, { who: "C", look: -.6, r: 1.5 * Math.sin(t * 1.5), blink: blinkAt(end("c3", .1)) })],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => lab() + cam(470, 1170, .8, Math.sin(t * 9) > 0) + rig(790, 1070, .9, .55) + tag(720, 460, go(t, E.ten, .2, back), -4, 480, "#c98a24", "No. 10?", 118) + M({ mood: 1, armR: 100, blink: 0 })],
  [at("c4", -.35), (t) => B1() + drop(540, 930, 1.2, { who: "C", look: t > at("c4", .3) ? 1 : 0, lid: 1, r: 1.5 * Math.sin(t * 1.5), blink: 0 })],
  [at("a5", -.45), (t) => claimForm(t, { no: "134", rows: [["DROPS", "9"], ["YEARS", "Nearly 100"], ["WITNESSES", "0"], ["HURRY", "None"]], verdict: "PERFECT PITCH", ok: true, foot: ["True story.", "Brisbane, Australia."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    const room = box(-20, -20, 1120, 1960, "#e8dcc0", 0) + layer("M-20 1360H1100V1960H-20Z", "#a8885e");
    if (a > .5) { const f = clamp((a - 3.9) / .2), up = a > 3.5; return room + rig(760, 1250, .9, 1, f * f) + g(280, 1700, 1.0, 0, adjuster({ look: up ? -.9 : .9, lid: 0, brow: .9, arm: up ? 110 : 30, blink: up && a < 3.75 ? T : 0 })) + note(t, "Nine drops since 1927.", "Nobody saw one fall."); }
    return room + drop(300, 1010, .76, { who: "C", look: .8, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: z ? blinkAt(at("a6", .3)) : 0 })); }],
] });
