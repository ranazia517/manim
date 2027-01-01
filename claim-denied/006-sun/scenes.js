const SK = "#7cc7ea", GLASS = "#5b8fb8", GLASS2 = "#7fb0d2", ROAD = "#6b6a7c", PAVE = "#cfc6b8", YEL = "#ffd34d";
const CAR = "#d23b4b";
HATS.helmet = (c) => `<g transform="translate(0 -34)">${HATS.hard(c)}</g>`;
const driver = (o = {}) => person({ who: "D", skin: "#f0bd98", shirt: "#d9694a", trousers: "#3d4d74", shoes: "#2a2230", hat: "short", hatColor: "#8a4a2a", brows: "#8a4a2a", deco: p("M-40 -495L0 -440L40 -495L26 -170H-26Z", "#fff6e3") + line("M0 -440V-180", 5, "#c9bfae"), ...o });
const boss = (o = {}) => person({ who: "B", skin: "#e0a37c", shirt: "#2f4a7c", trousers: "#2f4a7c", shoes: "#17161f", hat: "helmet", hatColor: "#fff", glasses: true, brows: "#3a2418", deco: p("M-46 -500L0 -430L46 -500L30 -170H-30Z", "#fff") + p("M-14 -470H14L20 -300L0 -270L-20 -300Z", TEAL), ...o });
// The other party.
function sunMan({ look = 0, lid = .35, r = 200, mood = 0, blink = false } = {}) {
  const m = talk("S"), L = blink ? 1 : lid, s = r / 200, spin = Math.floor(T * 6) * 1.5;
  const eye = (x) => { const id = `sl${x + 200}`; return `<clipPath id="${id}"><circle cx="${x}" cy="-30" r="42"/></clipPath>` + el(x, -30, 42, 42, "#fff") + el(x + look * 14, -22, 16, 17, INK) + `<g clip-path="url(#${id})">${box(x - 44, -74, 88, 86 * L, "#f0a818", 0)}</g>` + line(`M${x - 41} ${-74 + 86 * L}H${x + 41}`, 7, "#a8590c") + p(`M${x - 34} 22Q${x} 44 ${x + 34} 22Q${x} 34 ${x - 34} 22Z`, "#e08a12"); };
  return g(0, 0, s, 0, `<g transform="rotate(${spin})">` + cut(Array.from({ length: 14 }, (_, i) => p("M-42 -190L0 -330L42 -190Z", i % 2 ? "#ffb02e" : YEL, `transform="rotate(${i * 360 / 14})"`)).join(""), "big") + "</g>" + cut(el(0, 0, 205, 205, "#ffc531"), "big") + el(-120, 50, 34, 24, "#ff9a3c") + el(120, 50, 34, 24, "#ff9a3c")
    + eye(-66) + eye(66) + line("M-112 -98L-30 -92M112 -98L30 -92", 13, "#a8590c") + p("M-16 10Q0 46 20 14", "none", 'stroke="#d98212" stroke-width="9" stroke-linecap="round"')
    + (m > .12 ? el(0, 96, 40 + 16 * m, 9 + 34 * m, "#8a2f1a") : line(`M-46 96Q0 ${96 + mood * 40} 46 96`, 10, "#8a2f1a")));
}
// The skyscraper: wider at the top, hollow like a mirror on the side facing the street.
const tower = (net = false) => cut(p("M-150 0Q-60 -520 -250 -1000Q0 -1075 250 -1000Q130 -520 160 0Z", "#e9eef2"), "big") + cut(p("M-128 -10Q-40 -520 -222 -975Q0 -1035 90 -1010Q20 -520 50 -10Z", GLASS) + p("M80 -10Q48 -520 118 -1004Q190 -998 222 -978Q108 -520 136 -10Z", "#3f6d94")) + Array.from({ length: 11 }, (_, i) => { const y = -90 - i * 84, k = -y / 1000, b = Math.sin(k * 3.14) * 62 - k * 92; return line(`M${-122 + b + k * 5} ${y}Q-20 ${y - 14} ${46 + k * 34} ${y - 6}`, 7, GLASS2); }).join("") + line("M-40 -30Q30 -520 -90 -990M10 -30Q50 -520 20 -1000", 7, GLASS2) + p("M-150 -900Q-40 -640 -58 -420Q-90 -640 -190 -880Z", "#d9f1ff", 'opacity=".75"');
const beam = (x1, y1, x2, y2, w = 90, o = .5) => { const f = .85 + .15 * Math.sin(T * 30); return `<g opacity="${(o * f).toFixed(2)}">` + p(`M${x1 - 90} ${y1 - 260}L${x1 + 30} ${y1 + 260}L${x2 + w} ${y2 + 30}L${x2 - w} ${y2 - 30}Z`, "#fff3a0") + "</g>" + `<g opacity="${(.7 * f).toFixed(2)}">${el(x2, y2, w * 1.3, w * .5, "#fff7c2")}</g>`; };
const skyline = () => layer("M-200 1000V820H-40V760H70V860H170V700Q210 620 250 700V860H360V790H470V880H600V740H700V850H820V780H930V860H1040V720H1130V850H1300V1100H-200Z", "#5fa3c8");
const street = () => layer("M-200 1000H1300V1500H-200Z", "#a5c3cf") + layer("M-200 1330H1300V1560H-200Z", PAVE) + layer("M-200 1540H1300V2200H-200Z", ROAD) + [0, 1, 2, 3, 4].map((i) => line(`M${i * 270 - 60} 1860h140`, 18, "#e8e2d0")).join("");
const day = () => box(-200, -200, 1500, 2400, SK, 0) + cloud(860, 330, .9) + skyline();
// The poor car. droop 0..1; wheel: it has fallen off.
function melted(k = 1, wheel = 0) {
  const d = (x, y, h, w = 26, c = CAR) => { const q = h * k * (1 + .08 * Math.sin(T * 5 + x)); return p(`M${x - w} ${y}Q${x - w * .6} ${y + q * .5} ${x - w * .55} ${y + q}Q${x} ${y + q + w} ${x + w * .55} ${y + q}Q${x + w * .6} ${y + q * .5} ${x + w} ${y}Z`, c); };
  const wh = (x, r = 0, dx = 0) => g(x + dx, -44, 1, r, cut(el(0, 0, 58, 56, INK) + el(0, 0, 32, 30, "#d8dde6") + line("M-28 0H28M0 -28V28", 7, "#8d93a5")));
  return cut(p("M-200 -165Q-170 -270 -110 -282Q-40 -268 0 -290Q70 -268 130 -276Q190 -230 220 -165Z", CAR) + p("M-162 -168Q-140 -240 -100 -256L-14 -262V-168ZM12 -168V-262Q80 -248 118 -252Q160 -220 178 -168Z", "#bfe8ee"))
    + cut(p("M-405 -150Q-390 -182 -300 -172Q-220 -196 -120 -176Q0 -160 100 -178Q220 -190 300 -170Q400 -176 410 -128L402 -62H-396Z", CAR) + d(-335, -90, 96, 24) + d(-140, -90, 120, 32) + d(-30, -90, 84) + d(90, -90, 128, 30) + d(345, -90, 100, 24) + p("M-398 -112Q-200 -92 0 -112T404 -108V-92Q200 -76 0 -96T-398 -96Z", "#8d93a5") + el(380, -128, 20, 18, "#fff3a8") + d(382, -120, 60, 13, "#fff3a8") + box(-398, -146, 24, 30, "#ffb13c", 3))
    + cut(p("M150 -186Q190 -210 214 -186Q206 -168 160 -168Z", CAR) + d(190, -178, 70, 15)) + wh(-245) + (wheel ? wh(250, wheel * 400, wheel * 270) : wh(250));
}
const smokeLite = (x, y) => g(x, y, .8, 0, smoke(4, "#d8d4dc"));
const E = EV;
const close = (t, a, b, o) => plain(a, b) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const wide = (t, sx, sy, o = {}) => day() + g(sx, sy, .78, 0, sunMan(o)) + g(800, 1420, 1.02, 0, tower()) + street();
const carShot = (t, wheel = 0) => day() + g(170, 480, .72, 0, sunMan({ look: .8, lid: .3 })) + street() + g(230, 1640, .98, sway(.5), driver({ look: t < at("a1", -.1) ? .4 : .8, armR: t < end("d1", .4) ? 70 : 20, mood: t > at("d4", -.1) ? .3 : 0, blink: blinkAt(1.9, end("d4", .5)) })) + g(830, 1650, .9, -sway(.5), adjuster({ look: -.7, blink: blinkAt(1.5, end("d4", .3)) })) + g(520, 1815, 1.12, 0, melted(1, wheel)) + smokeLite(500, 1600);
function egg(t) { const k = go(t, E.egg, .3, back), jig = Math.sin(t * 40) * 4;
  return box(-200, -200, 1500, 2400, PAVE, 0) + lite(() => [0, 1, 2, 3].map((r) => line(`M-60 ${280 + r * 520}H1160`, 12, "#b5ab9b") + line(`M${200 + (r % 2) * 420} ${280 + r * 520}V${800 + r * 520}`, 12, "#b5ab9b")).join(""), "flat") + `<g opacity=".55">${el(540, 960, 560, 470, "#fff3a0")}</g>` + g(540, 960, 1, 0, cut(box(330, -46, 420, 92, "#3a3734", 40) + el(0, 0, 370, 350, "#3a3734") + el(0, 0, 315, 296, "#55514c"), "big") + (k > .01 ? g(jig, 0, k * 1.15, 12, cut(p(poly(17, 200, 9, 1.05, .95), "#fff")) + cut(el(10, -10, 82, 78, "#ffb62e")) + el(-14, -36, 20, 14, "#ffe39a")) : "") + [0, 1, 2, 3, 4, 5].map((i) => { const q = (t * 1.7 + i / 6) % 1; return k > .3 ? el(Math.cos(i * 1.9) * 235, Math.sin(i * 1.9) * 215 - q * 26, 13 * (1 - q) + 3, 13 * (1 - q) + 3, "#fff6d8") : ""; }).join("")) + sign(540, 420, -3, 560, 130, RED, [["CITY STREET", 24, 74, "#fff"]]); }
const bossShot = (t) => day() + g(180, 470, .74, 0, sunMan({ look: .6, lid: t > at("b3", -.1) ? .55 : .35 })) + g(850, 1480, 1.02, 0, tower()) + street() + g(330, 1830, 1.12, sway(.5), boss({ look: t > at("b1", -.1) && t < at("a3") || t > at("b3") ? -.6 : .6, armL: t > at("b1", -.05) && t < at("a3") || t > at("b3", .4) ? 150 : 20, armR: t > at("b2") && t < end("b2", .1) ? 100 : 20, blink: blinkAt(at("b2", 1.9), at("b3", 1.0)) }));
episode({ no: "006", scenes: [
  [0, (t) => { const z = mix(1.13, 1, go(t, 0, .5)); return g(540, 1300, z, 0, g(-540, -1300, 1, 0, carShot(t))); }],
  [at("d2", -.1), (t) => { const b = go(t, E.beam, .25), z = mix(1, 1.05, go(t, at("d2"), 2)); return g(540, 1000, z, 0, g(-540, -1000, 1, 0, wide(t, 190, 480, { look: .7 }) + g(360, 1780, .8, 0, melted(b)) + (b > 0 ? line("M330 540L640 700", 34 * b, "#fff3a0", 'opacity=".75"') + beam(700, 800, 360, 1660, 120, .55 * b) + smokeLite(360, 1560) : ""))); }],
  [at("a2", -.12), (t) => close(t, "#2f4a7c", "#38558b", { look: 0, brow: t > at("a2", .8) ? 1 : 0, blink: blinkAt(end("a2", .1)) })],
  [at("b1", -.1), bossShot],
  [at("a3", -.12), (t) => close(t, "#1fa39a", "#28b3a9", { lid: .15, brow: 1, look: -.3 })],
  [at("s1", -.4), (t) => plain("#4fb0de", "#63bce5") + cloud(140, 1500, 1.5) + cloud(960, 420, 1.1) + g(540, 940, mix(1.5, 1.9, go(t, at("s1", -.4), .5, back)), sway(1), sunMan({ lid: .42, blink: blinkAt(at("s1", 1.6), end("s1", .15)) }))],
  [E.mirror - .1, (t) => { const b = go(t, E.mirror, .2); return wide(t, 190, 480, { look: .9, lid: .2 }) + g(360, 1780, .8, 0, melted(1)) + line("M330 540L640 700", 34 * b, "#fff3a0", 'opacity=".75"') + beam(700, 800, 360, 1660, 120, .55 * b) + sign(330, 1130, -5, 480, 130, CREAM, [["GIANT MIRROR", 24, 70, INK]]); }],
  [at("b2", -.1), (t) => { const s = t > C.b2.words[8]; return bossShot(t) + (s ? [0, 1, 2, 3].map((i) => g(720 + (i % 2) * 190, 640 + i * 150, (.5 + .5 * Math.abs(Math.sin(t * 7 + i * 2))) * 1.2, 0, cut(p("M0 -60L14 -14L60 0L14 14L0 60L-14 14L-60 0L-14 -14Z", "#fffbe0")))).join("") : ""); }],
  [at("a4", -.12), (t) => close(t, "#d9694a", "#e27a5c", { arm: Math.floor(t * 8) % 2 })],
  [at("d3", -.05), egg],
  [at("d4", -.1), (t) => carShot(t, go(t, E.wheel, .55))],
  [at("b3", -.12), bossShot],
  [at("s3", -.1), (t) => { const P = [[190, 480], [540, 380], [230, 1020], [190, 560]], m = t < E.move ? 0 : Math.min(2.999, (t - E.move) / .4), i = Math.floor(m), k = io(clamp((m - i) / .7)), [a, b] = [P[i], P[i + 1]]; return wide(t, mix(a[0], b[0], k), mix(a[1], b[1], k), { look: t < E.move ? .4 : [1, -1, .6][i], lid: .2 }) + g(330, 1900, .72, 0, melted(1)) + (t > E.move ? g(870, 1890, .66, 0, boss({ who: "", look: -.8, armL: i === 1 ? 60 : 150, armR: 20 })) : ""); }],
  [at("a6", -.12), (t) => close(t, "#2f4a7c", "#38558b", { lid: .5, blink: blinkAt(end("a6", .1)) })],
  [at("b4", -.1), (t) => { const n = go(t, E.net, .55, back), pay = go(t, C.b4.words[1], .3, back) * (1 - go(t, E.net - .25, .2)); // it cost £946 and a net
    return wide(t, 190, 480, { look: .8, lid: .4 }) + g(280, 1870, .92, 0, melted(1)) + g(830, 1880, .92, sway(.5), boss({ look: -.4, armL: pay > .3 ? 80 : 20 })) + (pay > .02 ? sign(420, 1130, -5, 560 * pay, 260 * pay, CREAM, [["PAY THE DRIVER", -40 * pay, 54 * pay, INK], ["£946", 80 * pay, 120 * pay, "#1f9e58"]]) : "")
      + (n > .01 ? g(0, mix(-900, 0, n), 1, 0, cut(line("M20 1330V1960M600 1270V1960", 24, "#8a5a3c")) + lite(() => Array.from({ length: 13 }, (_, i) => line(`M${10 + i * 50} ${1310 - i * 5}V${1690 + Math.sin(i + t * 3) * 14}`, 8, "#2f7d57")).join("") + Array.from({ length: 8 }, (_, i) => line(`M10 ${1318 + i * 50}Q310 ${1330 + i * 50 + Math.sin(t * 3 + i) * 10} 610 ${1262 + i * 54}`, 8, "#2f7d57")).join(""), "flat")) : ""); }],
  [at("a7", -.12), (t) => close(t, "#f2b21b", "#f7c546", { look: 0, arm: Math.floor(t * 8) % 2, blink: blinkAt(end("a7", .02)) })],
  [E.stamp - .2, (t) => { const u = go(t, at("s4", -.35), .5, back); return `<g>${claimForm(t, { no: "006", rows: [["ITEM", "Half a car"], ["CAUSE", "Shiny building"], ["PAID", "£946"], ["EGG", "Cooked"]], verdict: "SUN: INNOCENT", ok: true, foot: ["True story. London, 2013.", "They added sunshades later."], bg: ["#4fb0de", "#63bce5"] })}</g>` + (u > .01 ? g(870, mix(-300, 235, u), .82, sway(1), sunMan({ look: -.4, mood: 1, lid: .3, blink: blinkAt(end("s4", .4)) })) : ""); }],
] });
