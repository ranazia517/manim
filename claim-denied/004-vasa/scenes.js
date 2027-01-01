const WALL = "#2f5d62", WALL2 = "#28514f", WOOD = "#8b5a34", GOLD = "#e9b13a", SEA4 = "#3f86a6", SKY4 = "#b9d6dd";
const ruff = (y = -478) => p(poly(18, 118, 4, 1.05, .34).replace(/M/, "M"), "#fff", `transform="translate(0 ${y})"`) + [-70, -35, 0, 35, 70].map((x) => line(`M${x * .5} ${y - 18}L${x} ${y + 24}`, 4, "#d5d3de")).join("");
const buttons = (c) => [-400, -350, -300, -250].map((y) => el(0, y, 9, 9, c)).join("");
const captain = (o = {}) => person({ who: "C", skin: "#f0bd98", shirt: "#a8323a", trousers: "#5a2436", shoes: "#2a1c22", hat: "brim", hatColor: "#3a2330", moustache: "#8a4a22", brows: "#8a4a22", deco: ruff() + buttons(GOLD) + line("M-120 -420L130 -200", 26, "#3a2330"), ...o });
const master = (o = {}) => person({ who: "S", skin: "#d79a72", shirt: "#e9e2cf", trousers: "#3b6ea0", shoes: "#4a3022", hat: "cap", hatColor: "#c8543a", beard: "#b98a4a", brows: "#8a6230", wide: 1.08, deco: [-430, -370, -310, -250].map((y) => line(`M-140 ${y}Q0 ${y - 24} 140 ${y}`, 16, "#3b6ea0")).join(""), ...o });
const builder = (o = {}) => person({ who: "B", skin: "#eeb594", shirt: "#7a5a9a", trousers: "#4c4a5e", shoes: "#2a1c22", hat: "bald", brows: "#d9d4cc", glasses: true, moustache: "#d9d4cc", deco: ruff() + p("M-90 -400H90L104 -175Q0 -155 -104 -175Z", "#b98650") + box(-34, -330, 68, 66, "#9a6c3c", 4) + line("M-10 -330V-370M14 -330V-360", 8, CREAM), ...o });
const merchant = (o = {}) => person({ who: "M", skin: "#e8b08c", shirt: "#2b2a3e", trousers: "#2b2a3e", shoes: "#14121c", hat: "brim", hatColor: "#17161f", beard: "#5a3a28", brows: "#3a2418", wide: 1.12, deco: ruff() + buttons(GOLD) + line("M-80 -440Q0 -290 80 -440", 10, GOLD) + el(0, -350, 24, 24, GOLD), ...o });
// The harbour through a window: two masts are all that is left.
const masts = (k = 1) => line("M-60 60V-150M50 60V-210", 13, "#5a3b24") + line("M-105 -90H-15M0 -140H100", 9, "#5a3b24") + p(`M50 -210L${120 + Math.sin(T * 6) * 8} -192L50 -170Z`, GOLD) + [0, 1, 2].map((i) => { const q = (T * .8 + i / 3) % 1; return el(-10 + i * 16, 60 - q * 26, 9 * (1 - q) + 3, 9 * (1 - q) + 3, "#dff2f5"); }).join("");
const window4 = (x) => g(x, 0, 1, 0, cut(p("M-230 880V430Q-230 270 0 270Q230 270 230 430V880Z", WOOD) + p("M-200 855V440Q-200 300 0 300Q200 300 200 440V855Z", SKY4) + p("M-200 640Q-100 628 0 640T200 640V855H-200Z", SEA4) + p("M-200 740Q-100 726 0 740T200 740V855H-200Z", "#357592"), "big") + g(0, 640, 1, 0, masts()) + p("M-200 700Q-100 690 0 700T200 700V740H-200Z", SEA4) + line("M0 300V855M-200 560H200", 14, WOOD));
const king = (s = 1) => cut(box(-200, -250, 400, 500, GOLD, 10) + box(-165, -215, 330, 430, "#5a2436", 4), "big") + cut(p("M-130 215Q-120 60 0 50Q120 60 130 215Z", "#a8323a") + el(0, -30, 70, 84, "#f0bd98") + p("M-64 -10Q-50 90 0 100Q50 90 64 -10Q30 20 0 14Q-30 20 -64 -10Z", "#c98a3a") + p("M-74 -80L-84 -170L-38 -130L0 -184L38 -130L84 -170L74 -80Z", "#ffd25c") + el(-26, -38, 9, 10, INK) + el(26, -38, 9, 10, INK) + line("M-44 -62L-12 -54M44 -62L12 -54", 8, "#8a5a22"));
const oldMan = () => line("M-120 420L-60 -240M120 420L60 -240M0 420V200", 18, WOOD) + cut(box(-190, -260, 380, 470, "#17161f", 8) + box(-155, -225, 310, 400, "#cdbf9f", 4), "big") + cut(p("M-120 175Q-110 60 0 55Q110 60 120 175Z", "#4c4a5e") + el(0, -30, 72, 88, "#e8c1a4") + p("M-70 0Q-60 130 0 140Q60 130 70 0Q30 30 0 24Q-30 30 -70 0Z", "#f2efe8") + p("M-74 -60Q-70 -128 0 -128Q70 -128 74 -60Q40 -92 0 -92Q-40 -92 -74 -60Z", "#f2efe8") + line("M-38 -40Q-26 -30 -14 -40M14 -40Q26 -30 38 -40", 7)) + p("M60 -270L200 -130V-190L120 -270Z", INK);
const STOPS = [["c1", 0], ["s1", 900], ["b1", 1800], ["b2", 2440], ["m1", 3080]];
function cam(t) { let x = 0; for (const [id, to] of STOPS.slice(1)) x = mix(x, to, go(t, at(id, id === "b2" ? .05 : -.6), .6)); return x; }
function hall(cx) {
  const tiles = lite(() => Array.from({ length: 14 }, (_, i) => { const x = i * 180 - (cx % 360) - 360; return p(`M${x} 1500H${x + 90}L${x + 90 - 60 + (x - 540) * .35} 2000H${x - 90 + (x - 540) * .35}Z`, "#c9b48c"); }).join(""), "flat");
  return box(-200, -200, 1500, 2400, WALL, 0) + g(-cx * 1, 0, 1, 0, [510, 1410, 2310].map((x) => window4(x)).join("") + [60, 960, 1860, 3400].map((x) => line(`M${x} 620V700`, 12, GOLD) + cut(box(x - 13, 540, 26, 84, CREAM, 4)) + p(`M${x - 13} 536Q${x} ${480 - (Math.floor(T * 8 + x) % 3) * 8} ${x + 13} 536Q${x} 552 ${x - 13} 536Z`, "#ffb13c")).join("")) + layer("M-200 1010H1300V1520H-200Z", WALL2) + layer("M-200 1000H1300V1035H-200Z", WOOD) + layer("M-200 1500H1300V2200H-200Z", "#a98f63") + tiles;
}
// The ship seen from the front, at the dock. a = lean in degrees.
function shipFront(a, men) {
  return g(0, 0, 1, a, cut(line("M0 -640V-1150", 26, WOOD) + p("M-190 -1010Q0 -960 190 -1010L170 -830Q0 -780 -170 -830Z", CREAM) + line("M-210 -1015H210", 16, WOOD) + p("M0 -1150L110 -1125L0 -1095Z", GOLD)) + men
    + cut(p("M-215 -640H215L190 -250Q150 60 0 130Q-150 60 -190 -250Z", "#9a5b32") + p("M-228 -670H228V-620H-228Z", GOLD) + [-520, -360].map((y) => [-130, 0, 130].map((x) => box(x - 34, y - 32, 68, 64, "#7d2233", 4) + el(x, y, 20, 20, "#17161f")).join("")).join("") + line("M-204 -440H204M-196 -280H196M-180 -180H180", 9, "#7a4323") + p("M-40 -230L0 -300L40 -230L24 -170H-24Z", GOLD), "big"));
}
const tiny = (i, dir) => { const s = Math.sin(T * 22 + i * 2); return el(0, -74, 19, 20, ["#f0bd98", "#d79a72", "#e8b08c"][i % 3]) + p("M-22 -8V-42Q0 -66 22 -42V-8Z", ["#c8543a", "#3b6ea0", "#e9e2cf", "#7a5a9a", GOLD][i % 5]) + line(`M-8 -8L${-8 + s * 14} 16M8 -8L${8 - s * 14} 16`, 9, INK) + p("M-20 -78Q-16 -100 0 -100Q16 -100 20 -78Z", ["#5a2436", "#2b2a3e", "#c8543a"][i % 3]) + el(dir * 7, -74, 3.5, 4, INK); };
function test(t) {
  const u = t - EV.run, amp = clamp(.35 + u / 4.4), w = 4.2, side = Math.sin(u * w - .4), tip = t > EV.tip ? back(clamp((t - EV.tip) / .5)) : 0, a = mix(Math.sin(u * w - 1.2) * 17 * amp, 21, clamp(tip)), dir = Math.cos(u * w - .4) > 0 ? 1 : -1;
  const men = u < -.1 ? "" : lite(() => Array.from({ length: 30 }, (_, i) => { const x = clamp(mix(side, 1.05, clamp(tip)) * 150 + (rnd(i) - .5) * 190, -205, 205); return g(x, -668 - (i % 3) * 34 - Math.abs(Math.sin(t * 12 + i)) * 12, 1.05, -a * .4, tiny(i, dir)); }).join(""));
  const wv = Math.sin(t * 3) * 16;
  return box(-200, -200, 1500, 2400, SKY4, 0) + cloud(240, 420, 1) + cloud(880, 330, .8) + layer("M-200 980L40 900L120 760L200 900L420 930L520 860L700 940L900 820L980 930L1300 880V1400H-200Z", "#7fa9a4") + layer("M-200 1180H1300V2200H-200Z", SEA4)
    + g(540, 1330, 1.08, 0, shipFront(a, men)) + g(wv, 0, 1, 0, layer("M-300 1300Q-200 1268 -100 1300T100 1300T300 1300T500 1300T700 1300T900 1300T1100 1300T1300 1300T1500 1300V2200H-300Z", "#357592")) + g(-wv, 0, 1, 0, layer("M-300 1440Q-200 1410 -100 1440T100 1440T300 1440T500 1440T700 1440T900 1440T1100 1440T1300 1440T1500 1440V2200H-300Z", "#2b6480"))
    + layer("M-200 1640H1300V2200H-200Z", "#8f8a80") + [0, 1, 2, 3, 4, 5].map((i) => line(`M${i * 210 - 20} 1650V1900`, 7, "#767066")).join("") + g(215, 1910, .62, 0, adjusterNope(t)) + (u > 0 && t < EV.tip - .3 ? sign(820, 1700, 3, 420, 130, CREAM, [["TEST: 30 MEN", 20, 58, INK]]) : t >= EV.tip - .3 ? sign(820, 1700, -4, 420, 130, RED, [["TEST OVER", 22, 68, "#fff"]]) : "");
}
const adjusterNope = (t) => master({ who: "", armL: t > EV.tip - .2 ? 150 : 25, armR: t > EV.tip - .2 ? 150 : 70, mood: 0, look: .5 });
function shipSide() {
  return cut(line("M-250 -190V-700M20 -190V-820M270 -190V-640", 22, WOOD) + [[-250, -650, 210, 170], [-250, -450, 260, 190], [20, -770, 230, 190], [20, -540, 290, 260], [270, -590, 190, 180]].map(([x, y, w, h]) => p(`M${x - w / 2} ${y}H${x + w / 2}Q${x + w / 2 + 46} ${y + h / 2} ${x + w / 2} ${y + h}H${x - w / 2}Q${x - w / 2 + 40} ${y + h / 2} ${x - w / 2} ${y}Z`, CREAM)).join("") + [[-250, -700], [20, -820], [270, -640]].map(([x, y]) => p(`M${x} ${y}L${x + 110} ${y + 22 + Math.sin(T * 8) * 6}L${x} ${y + 46}Z`, GOLD)).join(""), "big")
    + cut(p("M-470 -400L-330 -390L-310 -200H330L520 -290L430 -20Q380 80 300 80H-330Q-430 60 -450 -100Z", "#9a5b32") + p("M-474 -404L-326 -394V-350L-468 -356ZM-312 -204H340V-172H-312Z", GOLD) + [-120, -20].map((y) => [-260, -160, -60, 40, 140, 240].map((x) => box(x - 24, y - 24, 48, 48, "#7d2233", 3) + el(x, y, 14, 14, INK)).join("")).join("") + line("M-450 -70H400", 7, "#7a4323") + [-430, -390, -350].map((x) => box(x - 12, -330, 24, 40, "#ffe08a", 3)).join(""), "big");
}
const E = EV, inHall = (t) => {
  const cx = cam(t), pt = (id, d = 0) => t > at(id, d), moving = STOPS.slice(1).some(([id]) => t > at(id, id === "b2" ? .05 : -.6) && t < at(id, id === "b2" ? .65 : 0));
  const slot = (x, inner) => Math.abs(x - cx - 540) < 900 ? g(x - cx, 1800, 1, sway(.5), inner) : "";
  const lookR = pt("c3") && t < at("s1", -.6);
  return hall(cx) + slot(770, captain({ look: pt("c3") ? .8 : -.8, armR: pt("c3") ? 92 : 18, armL: pt("c1", -.1) && t < end("c1", .3) ? 70 : 18, blink: blinkAt(1.0, 4.9) }))
    + slot(1670, master({ look: pt("s5") ? .8 : -.8, armR: pt("s5") ? 92 : 20, armL: pt("s1", -.2) && t < end("s1") ? 95 : 20, blink: blinkAt(9.4, 20.3) }))
    + slot(2540, builder({ look: pt("a6", .4) ? .8 : -.8, armR: pt("b2", -.1) ? 92 : 20, armL: pt("b1") && t < end("b1") ? 60 : 20, blink: blinkAt(24.7) }))
    + slot(3110, g(0, -420, 1, 0, oldMan())) + slot(3850, merchant({ look: -.8, armR: pt("m1") ? 150 : 20, holdR: "", blink: blinkAt(30.6) }))
    + (cx > 2700 ? g(3850 + 60 - cx - 60, 560, .95, 2, king()) : "")
    + (t > at("b2", .05) && t < at("m1", -.1) ? g(mix(260, -400, go(t, at("b2", .05), .5)), 1830, .92, 0, adjuster({ look: .8 })) : g(cx > 3000 ? mix(-400, 235, go(t, at("m1", -.3), .5)) : 235, 1830 - (moving ? Math.abs(Math.sin(t * 14)) * 26 : 0), .92, moving ? Math.sin(t * 14) * 3 : -sway(.5), adjuster({ look: .8, brow: pt("a2") && t < at("c2", .4) ? 1 : 0, blink: blinkAt(3.9, 7.4, 21.9) })));
};
episode({ no: "004", scenes: [
  [0, (t) => { const z = mix(1.12, 1, go(t, 0, .6)); return g(540, 1000, z, 0, g(-540, -1000, 1, 0, inHall(t))); }],
  [at("s2", -.1), test],
  [at("a4", -.1), test],
  [at("a5", -.1), (t) => plain("#c8543a", "#d3634a") + g(540, 2010, 1.72, sway(.5), adjuster({ lid: .4, arm: Math.floor(t * 8) % 2, blink: blinkAt(end("a5", .1)) }))],
  [at("s4", -.1), (t) => { const k = clamp((t - at("s4", -.1)) / 1.2), w = Math.sin(t * 3) * 18;
    return box(-200, -200, 1500, 2400, "#f2c46b", 0) + sun(840, 420) + cloud(230, 360, 1) + layer("M-200 1000L100 930L300 980L560 900L800 970L1300 920V1500H-200Z", "#7fa9a4") + g(mix(300, 640, k), 1290, 1.02, Math.sin(t * 5) * 3 + k * 7, shipSide()) + g(w, 0, 1, 0, layer("M-300 1310Q-200 1278 -100 1310T100 1310T300 1310T500 1310T700 1310T900 1310T1100 1310T1300 1310T1500 1310V2200H-300Z", SEA4)) + g(-w, 0, 1, 0, layer("M-300 1440Q-200 1410 -100 1440T100 1440T300 1440T500 1440T700 1440T900 1440T1100 1440T1300 1440T1500 1440V2200H-300Z", "#357592")); }],
  [at("s5", -.1), inHall],
  [at("a7", -.1), (t) => plain("#e9b13a", "#efbd52") + g(540, 2010, 1.72, sway(.5), adjuster({ lid: .3, brow: t > at("a7", .7) ? 1 : 0 }))],
  [end("a7", .08), (t) => { const L = t > E.look + .3, up = t > at("m2", -.1), w = [-1, 1, -1]; // nobody saw anything
    return box(-200, -200, 1500, 2400, WALL, 0) + g(540, 560, 1.25, sway(.4), king()) + layer("M-200 1010H1300V1520H-200Z", WALL2) + layer("M-200 1000H1300V1035H-200Z", WOOD) + layer("M-200 1500H1300V2200H-200Z", "#a98f63")
      + [[150, captain], [400, master], [650, builder]].map(([x, f], i) => g(x, 1760, .68, sway(.4 + i * .2), f({ who: "", look: L ? [-1, 1, -1][i] : 0, armL: 14, armR: 14, mood: L ? .55 : 0, blink: blinkAt(E.look + .35 + i * .2) }))).join("") + g(910, 1760, .68, sway(.5), merchant({ look: up ? 0 : L ? 1 : 0, armR: up ? 165 : 14, armL: 14, mood: 0, blink: blinkAt(E.look + .7) })); }],
  [at("a8", -.1), (t) => plain("#3f86a6", "#4b93b3") + g(540, 2010, 1.72, sway(.5), adjuster({ lid: t > C.a8.words[3] - .1 ? .62 : .42, look: 0, arm: Math.floor(t * 8) % 2 }))],
  [E.stamp - .2, (t) => claimForm(t, { no: "004", rows: [["ITEM", "One warship"], ["TEST", "Failed"], ["SAILED", "Yes"], ["FAULT", "The next man"]], verdict: "NOBODY DID IT", ok: false, foot: ["True story. Stockholm, 1628.", "No one was ever punished."], bg: ["#5a2436", "#66304a"] })],
] });
