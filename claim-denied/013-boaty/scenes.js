const AIR = "#cfe6ee", ICE = "#eef6f8", ICE2 = "#cfe0ea", HULL = "#d9382f", HULLD = "#a82822", YEL = "#f6c62b", YELD = "#d99f12", WALL = "#d95f43", WALL2 = "#e27056", GREEN = "#2f6f66", GREEN2 = "#37796f", NAVYB = "#3f6f9e", NAVYB2 = "#4a7cab";
// The ship, seen from the front. Windows for eyes, a mouth on the bow. Origin at the waterline.
const ship = ({ look = 0, brow = 0, blink = false, blush = false, sad = 0 } = {}) => { const m = talk("S"), eye = (x) => cut(box(x - 78, -610, 156, 128, "#23334a", 12)) + (blink ? line(`M${x - 50} -546H${x + 50}`, 10, "#fff") : el(x, -546, 58, 52, "#fff") + el(x + look * 26, -540, 20, 22, INK)) + line(`M${x - 62} ${-632 + (x < 0 ? 1 : -1) * -14 * sad - brow * 16}L${x + 62} ${-632 + (x < 0 ? 1 : -1) * 14 * sad * -1 - brow * 16}`, 14, HULLD);
  return cut(box(-26, -900, 52, 190, "#e6e2da", 4) + box(-120, -850, 240, 26, "#c9c4bb", 4) + el(0, -910, 24, 24, RED), "big") + cut(p("M-250 -720H250L290 -440H-290Z", "#fbf7ee") + box(-270, -470, 540, 30, "#d9d2c6", 0), "big") + eye(-110) + eye(110)
    + cut(p("M-360 -450Q0 -400 360 -450Q330 -120 60 60H-60Q-330 -120 -360 -450Z", HULL) + p("M0 -424V60H60Q330 -120 360 -450Q180 -424 0 -424Z", "#c8322a"), "big") + line("M-352 -400Q0 -350 352 -400", 10, CREAM)
    + (blush ? el(-210, -300, 52, 30, "#ff8f84") + el(210, -300, 52, 30, "#ff8f84") : "")
    + (m > .12 ? el(0, -240, 60 + 26 * m, 12 + 48 * m, "#5e1518") : line(`M-64 ${-240 + 18 * sad}Q0 ${-240 - 22 * sad + 26 * (1 - sad)} 64 ${-240 + 18 * sad}`, 14, "#5e1518")); };
const waves = (y, ph = 0, c) => { const w = Math.sin(Math.floor(T * 6) / 6 * 1.8 + ph) * 16; return g(w, 0, 1, 0, layer(`M-200 ${y}Q-120 ${y - 34} -40 ${y}T120 ${y}T280 ${y}T440 ${y}T600 ${y}T760 ${y}T920 ${y}T1080 ${y}T1300 ${y}V2200H-200Z`, c || (ph ? "#58b8b4" : SEA))); };
const bob = (t, ph = 0) => Math.sin(Math.floor(t * 6) / 6 * 2.2 + ph) * 12;
const berg = (x, y, s) => g(x, y, s, 0, cut(p("M-200 40L-150 -110L-60 -90L0 -230L90 -120L150 -140L210 40Z", ICE) + p("M0 -230L-20 -90L60 40H210L150 -140L90 -120Z", ICE2), "big"));
const polar = (t, inner, y = 1330) => box(-200, -200, 1500, 2400, AIR, 0) + sun(170, 420) + cloud(800, 330, 1) + berg(130, 940, 1) + berg(960, 950, 1.2) + waves(960) + inner + waves(y, 1) + waves(y + 230, 0, "#1d7f8c");
const ask = (t, o = {}, s = 1.12) => polar(t, g(540, 1330 + bob(t), s, sway(.6), ship(o)));
const nameplate = (s, y, k = 1, c = CREAM) => g(540, y, k, -2, cut(box(-470, -90, 940, 180, "#27496d", 10) + line("M-440 -66H440M-440 66H440", 5, MUST) + txt(s, 0, 34, Math.min(120, 1560 / s.length), c), "big"));
// Boaty: a long yellow submarine with a face.
const boaty = ({ blink = false, look = 0 } = {}) => { const m = talk("B"), spin = Math.floor(T * 12) % 2 ? 1 : .35; return g(-300, 0, [1, spin], 0, cut(p("M0 0L-26 -74L-54 -60L-16 0L-54 60L-26 74Z", "#8d93a5"))) + cut(p("M-150 -70L-190 -160H-110L-60 -80Z", YELD) + p("M-300 -20Q-240 -92 -60 -98H140Q300 -90 312 0Q300 92 140 98H-60Q-240 92 -300 20Z", YEL) + p("M-296 24Q-240 92 -60 98H140Q270 94 306 30Q180 60 0 58Q-180 56 -296 24Z", YELD) + box(-20, -170, 16, 80, "#8d93a5", 3) + el(-12, -176, 18, 18, RED), "big") + txt("BOATY", -70, 26, 78, INK)
  + (blink ? line("M126 -26H170M206 -26H250", 9) : el(148, -26, 34, 36, "#fff") + el(226, -26, 34, 36, "#fff") + el(156 + look * 10, -24, 15, 17, INK) + el(234 + look * 10, -24, 15, 17, INK)) + (m > .12 ? el(192, 40, 24 + 10 * m, 8 + 20 * m, "#6d1f2c") : line("M158 32Q192 62 226 32", 9, "#6d1f2c")); };
const bubbles = (t, x, y, n = 8) => lite(() => Array.from({ length: n }, (_, i) => { const u = (t * .7 + i / n) % 1; return el(x - 90 * u + 40 * Math.sin(i * 7 + t * 4), y - 420 * u, 10 + 16 * rnd(i), 10 + 16 * rnd(i), "#bfe8ee"); }).join(""));
const close = (t, a, b, o, extra = "") => plain(a, b) + g(540, 2010, 1.72, sway(.5), adjuster(o)) + extra;
const E = EV;
// Two piles of votes: 124,109 against 10,284.
const votes = (t) => { const k = go(t, at("s4", .4), 1.9), pile = (x, h, c) => cut(Array.from({ length: Math.round(h / 34) }, (_, i) => g(x + (rnd(i) - .5) * 26, 1290 - i * 34, 1, (rnd(i + 4) - .5) * 9, box(-150, -28, 300, 30, i % 2 ? c : CREAM, 3))).join(""), "big"); return plain(NAVYB, NAVYB2) + g(0, -75, 1, 0, pile(330, 782 * k, "#ffd98a") + pile(770, 72 * k, "#ffd98a") + g(330, 1375, 1, -2, cut(box(-130, -56, 260, 110, RED, 6) + txt("?????", 0, 26, 84, "#fff"))) + g(770, 1375, 1, 2, cut(box(-190, -56, 380, 110, "#27496d", 6) + txt("SIR DAVID", 0, 24, 74, "#fff"))) + (k > .97 ? g(330, 442, 1, -4, cut(box(-190, -52, 380, 104, MUST, 6) + txt("124,109", 0, 32, 90, INK))) + g(770, 1130, 1, 3, cut(box(-160, -48, 320, 96, MUST, 6) + txt("10,284", 0, 30, 82, INK))) : "")); };
const inventor = (t) => person({ who: "z", skin: "#eec2a0", shirt: "#5aa68c", trousers: "#3b3f63", hat: "short", hatColor: "#6b4226", brows: "#6b4226", look: .5, mood: 1, armR: 70, holdR: g(10, 0, 1, 10, cut(box(-70, -110, 140, 100, CREAM, 3) + txt("SIR DAVID", 0, -46, 28, INK))), blink: blinkAt(at("s8", 1)) });
const booth = (t) => plain("#5a4468", "#665075") + g(330, 1880, 1.3, sway(.5), inventor(t)) + g(790, 1900, 1, 0, cut(box(-190, -540, 380, 540, "#c9a06a", 8) + box(-150, -320, 300, 150, CREAM, 6) + txt("VOTE", 0, -212, 118, RED) + box(-90, -555, 180, 26, INK, 6), "big"));
const dock = (t, o, x, y, s = 1) => polar(t, g(360, 1300 + bob(t), .92, sway(.6), ship(o)) + g(x, y + bob(t, 2), s, sway(1.2) * 2, boaty({ blink: blinkAt(at("b1", 1)), look: -.4 })), 1390);
const under = (t) => { const dark = t > E.dark; return box(-200, -200, 1500, 2400, dark ? "#0d1b2e" : "#2a7fa0", 0) + (dark ? "" : g(0, 0, 1, 0, layer("M-200 1000H1300V2200H-200Z", "#1f6a8c"))) + layer("M-200 -200H1300V470L1120 560L960 500L800 640L620 540L450 660L290 560L120 650L-200 520Z", dark ? "#1d3047" : ICE) + (dark ? cut(p("M560 930L1500 640V1330L560 980Z", "#e9d98a"), "flat") + el(790, 960, 62, 26, "#7fb0b8") + el(822, 952, 7, 7, INK) : "") + (dark ? "" : bubbles(t, 240, 1080)) + layer("M-200 1720Q200 1650 560 1710T1300 1680V2200H-200Z", dark ? "#091422" : "#17556f") + (dark ? g(330, 960 + bob(t), .95, sway(1) * 2, g(0, 0, 1, 0, boaty({ look: .5 }))) : g(mix(-100, 540, go(t, E.dive, 1.1)), 960 + bob(t), 1.25, sway(1) * 2, boaty({ look: .3 }))); };
episode({ no: "013", scenes: [
  [0, (t) => ask(t, { look: 0, sad: .7, blink: blinkAt(.35) })],
  [at("a1", -.12), (t) => close(t, WALL, WALL2, { arm: Math.floor(t * 8) % 2, blink: blinkAt(end("a1", .1)) })],
  [at("s1", -.12), (t) => ask(t, { look: -.6, sad: .8, blink: blinkAt(at("s1", .8)) }) + (t > at("s1", .15) ? nameplate("SIR DAVID ATTENBOROUGH", 1640) : "")],
  [at("a2", -.12), (t) => close(t, WALL, WALL2, { look: 0, brow: 1, blink: blinkAt(end("a2", .1)) })],
  [at("s2", -.12), (t) => ask(t, { look: 0, sad: 1, brow: 1, blink: blinkAt(at("s2", .9)) }, 1.35)],
  [at("s3", -.12), votes],
  [at("a3", -.12), (t) => close(t, GREEN, GREEN2, { look: 0, lid: .3, brow: 1, blink: blinkAt(end("a3", .1)) })],
  [at("s5", -.12), (t) => ask(t, { look: t > at("s5", .6) ? .9 : -.9, sad: .8, blush: true }, 1.35)],
  [at("a4", -.12), (t) => close(t, GREEN, GREEN2, { arm: 1, lid: .5, blink: blinkAt(end("a4", .1)) })],
  [end("a4", .2), (t) => t < E.show ? ask(t, { look: Math.floor(t * 3) % 2 ? .9 : -.9, sad: .8, blush: true }, 1.35) : ask(t, { look: 0, sad: t > end("s6", .1) ? 1 : .6, blush: true, blink: blinkAt(end("s6", .4)) }, 1.35) + nameplate("BOATY McBOATFACE", 1660, go(t, E.show, .2, back), "#ffd23c")],
  [end("s6", .7), (t) => close(t, WALL, WALL2, { look: 0, lid: .42, blink: blinkAt(end("s6", .95)) })],
  [at("s8", -.12), booth],
  [at("s7", -.12), (t) => dock(t, { look: .8, sad: .9, blink: blinkAt(at("s7", .8)) }, 1500, 1400)],
  [end("s7", .12), (t) => dock(t, { look: .8, sad: .5 }, mix(1500, 735, go(t, end("s7", .12), .5, back)), 1300 - 120 * Math.sin(3.14 * clamp((t - end("s7", .12)) / .5)), .92)],
  [at("a6", -.12), (t) => close(t, WALL, WALL2, { look: .4, brow: 1, blink: blinkAt(end("a6", .1)) })],
  [E.dive, under],
  [at("a7", -.4), (t) => close(t, "#e0a03a", "#e8ad4c", { look: t < at("a7", .3) ? -.7 : .7, lid: .3, arm: Math.floor(t * 8) % 2 })],
  [end("a7", .1), (t) => dock(t, { look: .8, sad: 0, blink: blinkAt(end("a7", .3)) }, 735, 1300, .92)],
  [E.stamp - .2, (t) => { const u = clamp((t - E.last) / .5); return claimForm(t, { no: "013", rows: [["CLAIMANT", "One large ship"], ["VOTES", "124,109"], ["NAMESAKE", "A small submarine"], ["ICE", "Swims under it"]], verdict: "SHE EARNED IT", ok: true, foot: ["True story. Britain, 2016.", "What would you name a ship?"], bg: ["#3f6f9e", "#4a7cab"] }) + (t > E.last ? g(mix(-300, 700, back(u)), 1720 + bob(t), .8, 0, boaty({})) : ""); }],
] });
