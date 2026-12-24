// The whole Short is a pure function of time: draw(t) returns the SVG for that moment.
// Movement is held for two or three frames (12 pictures a second), like paper moved by hand.
const C = {}; for (const c of CUES) C[c.id] = c;
const at = (id, d = 0) => C[id].at + d, end = (id, d = 0) => C[id].end + d;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, k) => a + (b - a) * k;
const io = (k) => { k = clamp(k); return k * k * (3 - 2 * k); };
const back = (k) => { k = clamp(k) - 1; return 1 + 2.7 * k * k * k + 1.7 * k * k; };       // overshoots, then settles
const go = (t, a, d, f = io) => f((t - a) / d);
const rnd = (n) => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const INK = "#2b2338", CREAM = "#fff6e3", SAND = "#f3cf8e", SKY = "#ff9d7e", SEA = "#2b9aa0", RED = "#e23d3d", MUST = "#f2b21b", TEAL = "#1fa39a", PINK = "#f58fa6", SLATE = "#4d5f7a";
let T = 0, BOIL = 0;
const g = (x, y, s, r, inner) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${Array.isArray(s) ? s.join(" ") : s})">${inner}</g>`;
const cut = (inner, f = "cut") => `<g filter="url(#${f})">${inner}</g>`;
const p = (d, fill, more = "") => `<path d="${d}" fill="${fill}" ${more}/>`;
const line = (d, w = 8, c = INK, more = "") => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${more}/>`;
const el = (x, y, a, b, fill, more = "") => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${fill}" ${more}/>`;
const box = (x, y, w, h, fill, r = 6) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}"/>`;
const txt = (s, x, y, size, fill = INK, more = "") => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="middle" ${more}>${s}</text>`;
const poly = (n, r, seed, sx = 1, sy = 1) => "M" + Array.from({ length: n }, (_, i) => { const a = i / n * 6.283, q = r * (.75 + .5 * rnd(seed + i)); return `${(Math.cos(a) * q * sx).toFixed(1)} ${(Math.sin(a) * q * sy).toFixed(1)}`; }).join("L") + "Z";
const talk = (who) => ENV[who][Math.min(ENV[who].length - 1, Math.round(T * 12))] || 0;

function defs() {
  const f = (id, scale, edge, dx, dy, blur, seed) => `<filter id="${id}" x="-15%" y="-15%" width="130%" height="135%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="${seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="${scale}" xChannelSelector="R" yChannelSelector="G" result="d"/><feMorphology in="d" operator="dilate" radius="${edge}" result="m"/><feColorMatrix in="m" values="0 0 0 0 1  0 0 0 0 .985  0 0 0 0 .95  0 0 0 1 0" result="e"/><feGaussianBlur in="e" stdDeviation="${blur}"/><feOffset dx="${dx}" dy="${dy}"/><feColorMatrix values="0 0 0 0 .13  0 0 0 0 .07  0 0 0 0 .2  0 0 0 .42 0" result="s"/><feMerge><feMergeNode in="s"/><feMergeNode in="e"/><feMergeNode in="d"/></feMerge></filter>`;
  return `<defs>${f("cut", 9, 3, 7, 11, 6, 3 + BOIL)}${f("flat", 13, 0, 0, -7, 7, 8)}${f("big", 6, 5, 9, 14, 8, 5 + BOIL)}</defs>`;
}

// ---------- characters ----------
function adjuster({ look = 0, lid = .42, brow = 0, arm = 0, blink = false } = {}) {
  const m = talk("A"), L = blink ? 1 : lid;
  const eye = (x) => { const id = `lid${x + 100}`; return `<circle cx="${x}" cy="-770" r="60" fill="#fff"/><circle cx="${x + look * 20}" cy="-758" r="15" fill="${INK}"/><clipPath id="${id}"><circle cx="${x}" cy="-770" r="60"/></clipPath><rect x="${x - 60}" y="-832" width="120" height="${122 * L}" fill="#e9b48f" clip-path="url(#${id})"/>${line(`M${x - 58} ${-832 + 122 * L}H${x + 58}`, 6, INK, `clip-path="url(#${id})"`)}<circle cx="${x}" cy="-770" r="60" fill="none" stroke="${RED}" stroke-width="15"/>`; };
  return cut(p("M-70 -100H-20V0H-95Q-95 -30 -70 -35ZM20 -100H70V-35Q95 -30 95 0H20Z", INK))
    + cut(p("M-150 -745Q-165 -930 0 -930Q165 -930 150 -745L168 -610H-168Z", "#4a2545"))
    + cut(p("M-165 -80L-120 -560Q0 -640 120 -560L165 -80Z", MUST) + line("M0 -590V-90", 5, "#b97e07") + [-480, -380, -280].map((y) => el(28, y, 12, 12, "#8a5a00")).join(""))
    + cut(p("M-34 -680H34V-560H-34Z", "#dba380"))
    + cut(p("M-90 -590L-8 -520L-60 -455ZM90 -590L8 -520L60 -455Z", "#ffd25c"))
    + cut(p("M-112 -840Q0 -880 112 -840L104 -700Q70 -625 0 -622Q-70 -625 -104 -700Z", "#f0bd98") + p("M-10 -745L-20 -700H12Z", "#d99a72")
      + (m > .12 ? el(0, -660, 24 + 8 * m, 5 + 20 * m, "#7d2233") : line("M-28 -660H30", 8, "#7d2233")))
    + eye(-62) + eye(62) + line("M-8 -775H8", 12, RED)
    + cut(p(`M-130 ${-838}Q-120 -935 0 -935Q120 -935 130 -838L60 -860L0 -846L-60 -860Z`, "#5b2e55"))
    + line(`M-100 ${-852 - brow * 26}L-30 ${-846 - brow * 34}`, 12, "#2f1530") + line("M30 -846L100 -850", 12, "#2f1530")
    + g(0, 0, 1, 0, cut(p("M-118 -540L-172 -330L-40 -300L-40 -355L-108 -375L-70 -500Z", "#dc9c0d")))
    + g(10, -330, 1, -7 + arm * 5, cut(box(-105, -130, 210, 270, "#8a5a3c", 10) + box(-88, -100, 176, 225, CREAM, 3) + [-60, -30, 0, 30, 60].map((y, i) => line(`M-66 ${y}H${[60, 40, 62, 20, 50][i]}`, 7, "#b9b0c4")).join("") + box(-38, -146, 76, 34, "#8d93a5", 6)) + cut(el(-98, 40, 30, 24, "#f0bd98")))
    + cut(p("M118 -540L172 -330L90 -250L55 -290L112 -345L72 -500Z", "#dc9c0d")) + g(68, -268, 1, -30 + arm * 22, cut(el(0, 0, 28, 24, "#f0bd98") + p("M-60 -22L30 -8L30 6L-60 -8Z", TEAL)));
}
function owner({ look = 0, armL = 18, armR = 18, mood = 0, blink = false } = {}) {
  const m = talk("O"), skin = "#c98a62";
  const arm = (side, a) => g(side * 118, -455, [side, 1], -a * side, cut(p("M-34 -26Q30 -40 46 10L64 130L-6 140Z", TEAL)) + cut(p("M4 128L56 122L62 236L20 240Z", skin) + el(42, 250, 32, 30, skin)));
  const flower = (x, y, s) => g(x, y, s, x, [0, 72, 144, 216, 288].map((a) => `<ellipse cx="0" cy="-15" rx="10" ry="16" fill="#ffd3dc" transform="rotate(${a})"/>`).join("") + el(0, 0, 7, 7, MUST));
  return arm(-1, armL)
    + cut(p("M-112 -190H112L104 -30H18L0 -140L-18 -30H-104Z", "#3f5fa8")) + cut(p("M-108 -36H-14V0H-134Q-134 -30 -108 -36ZM14 -36H108Q134 -30 134 0H14Z", "#8a4a2d"))
    + cut(p("M-128 -470Q0 -530 128 -470L160 -180Q0 -140 -160 -180Z", TEAL) + flower(-80, -390, 1.2) + flower(70, -420, 1) + flower(-20, -300, 1.1) + flower(95, -270, 1.25) + flower(-105, -235, .95) + line("M0 -480V-165", 5, "#127068"))
    + cut(p("M-108 -650Q-112 -730 0 -735Q112 -730 108 -650L96 -540Q60 -475 0 -475Q-60 -475 -96 -540Z", skin) + el(-110, -610, 20, 28, skin) + el(110, -610, 20, 28, skin)
      + p("M-96 -560Q-60 -478 0 -476Q60 -478 96 -560Q60 -548 0 -556Q-60 -548 -96 -560Z", "#a8704b")
      + (blink ? line("M-62 -630H-22M22 -630H62", 8) : el(-42, -632, 26, 29, "#fff") + el(42, -632, 26, 29, "#fff") + el(-42 + look * 12, -628, 11, 12, INK) + el(42 + look * 12, -628, 11, 12, INK))
      + el(0, -590, 26, 22, "#b8764f") + (m > .12 ? el(0, -528, 24 + 14 * m, 6 + 24 * m, "#6d1f2c") : line(`M-30 -526Q0 ${-526 - 16 + mood * 34} 30 -526`, 8, "#6d1f2c"))
      + line(`M-66 ${-672 + mood * 4}L-22 ${-684 - (1 - mood) * 8}M66 ${-672 + mood * 4}L22 ${-684 - (1 - mood) * 8}`, 11, "#4b2a18"))
    + cut(p("M-118 -675Q-118 -800 0 -805Q118 -800 118 -675Q0 -715 -118 -675Z", "#f26a2e") + p("M-20 -700Q80 -720 170 -668Q90 -662 -8 -668Z", "#c94f18"))
    + arm(1, armR);
}
function engineer({ shrug = 0 } = {}) {
  const m = talk("O") > .12 && T < at("a5") ? talk("O") : 0, skin = "#e8b08c";
  const arm = (s) => g(s * 122, -470, [s, 1], -s * (20 + shrug * 25), cut(p("M-30 -20Q36 -30 44 20L80 150L10 160Z", "#f4f0ff")) + g(46, 150, 1, -75 * shrug - 10, cut(p("M-32 -4L30 -8L26 120L-14 122Z", "#e4dcf7") + p("M-18 116L28 112L46 166L6 190L-24 160Z", skin))));
  return arm(-1) + arm(1) + cut(p("M-112 -190H112L100 0H18L0 -140L-18 0H-100Z", "#6a5b4a"))
    + cut(p("M-128 -480Q0 -540 128 -480L132 -170H-132Z", "#f4f0ff") + p("M-20 -505H20L34 -260L0 -215L-34 -260Z", "#b5405c"))
    + cut(p("M-98 -690H98L92 -560Q60 -495 0 -495Q-60 -495 -92 -560Z", skin) + el(0, -610, 22, 30, "#d4926b") + (m ? el(0, -545, 22 + 14 * m, 6 + 20 * m, "#7d2233") : line("M-26 -540Q0 -556 28 -540", 8, "#7d2233")))
    + cut(p("M-150 -650Q-140 -664 -118 -668Q-120 -815 0 -820Q120 -815 118 -668Q140 -664 150 -650Q0 -615 -150 -650Z", "#ffd23c") + line("M-40 -806Q-50 -740 -46 -664M40 -806Q50 -740 46 -664", 8, "#d9a300"));
}
function whale({ blink = false, puff = 1 } = {}) {
  return cut(p("M330 -120Q440 -160 470 -290Q520 -240 590 -250Q560 -140 450 -60Q400 -20 330 -20Z", "#42526c"))
    + g(0, 0, [1, puff], 0, cut(p("M-480 -40Q-520 -330 -300 -350Q0 -375 180 -270Q340 -190 460 -110L430 -30Q200 0 -100 0H-400Q-470 0 -480 -40Z", SLATE)
      + p("M-486 -80Q-300 -110 -190 -92L-200 -62Q-320 -70 -480 -44Z", "#c7cfdd") + p("M-440 -20Q-100 -40 330 -40Q200 0 -100 0H-400Z", "#8794ab")
      + line("M-120 -300Q-90 -286 -60 -296M30 -262Q60 -246 96 -252M-20 -210Q10 -196 40 -206", 7, "#3c4a62")
      + (blink ? line("M-190 -150H-140", 9) : line("M-186 -172L-146 -132M-146 -172L-186 -132", 10))) + cut(p("M-80 -60L20 -70L-10 20Q-50 30 -80 -60Z", "#42526c")));
}
function stink(n = 4) { return Array.from({ length: n }, (_, i) => { const x = -330 + i * 190, k = (T * .5 + i * .37) % 1; return `<g opacity="${(Math.sin(k * 3.14) * .95).toFixed(2)}">${cut(line(`M${x} ${-380 - k * 130}q40 -40 0 -80t0 -80t0 -70`, 22, "#8fbf3f"))}</g>`; }).join(""); }
function flies(n, w, h) { return Array.from({ length: n }, (_, i) => el(Math.sin(T * (3 + rnd(i)) + i * 9) * w, h + Math.cos(T * (4 + rnd(i + 5)) + i * 5) * 90, 8, 6, INK)).join(""); }
function car({ crush = 0, color = RED } = {}) {
  const top = mix(-290, -168, crush), mid = mix(-296, -128, crush);
  const wheel = (x) => g(x, -44, 1, crush ? (x < 0 ? -12 : 14) : 0, cut(el(0, 0, 58, crush ? 50 : 58, INK) + el(0, 0, 32, crush ? 27 : 32, "#d8dde6") + el(0, 0, 10, 10, "#8d93a5")));
  return cut(p(`M-190 -165L-120 ${top}Q0 ${mid} 125 ${top + crush * 22}L215 -165Z`, color) + p(`M-158 -165L-106 ${top + 24}L-10 ${mid + 22}V-165ZM12 -165V${mid + 22}L112 ${top + 26 + crush * 18}L176 -165Z`, "#bfe8ee") + (crush ? line("M-120 -165L-70 -185L-84 -160M60 -165L86 -190L120 -170", 5, "#fff") : ""))
    + cut(p(`M-400 -150Q-390 -176 -200 -178L0 ${-178 + crush * 14}L220 -178Q400 -172 408 -130L402 -62H-396Z`, color) + p("M-398 -100H404V-84H-398Z", "#ffd9d0") + box(-404, -84, 60, 26, "#d8dde6") + box(346, -84, 66, 26, "#d8dde6") + el(386, -130, 18, 18, "#fff3a8") + box(-398, -146, 24, 30, "#ffb13c", 3) + line("M0 -165V-70M-20 -132H-50M150 -132H120", 5, "#9c1f2a"))
    + wheel(-245) + wheel(250);
}
const blubber = () => cut(p("M-300 -10Q-330 -120 -190 -150Q-60 -200 90 -170Q280 -160 300 -50Q310 10 210 14Q170 60 130 14Q40 26 -60 14Q-100 74 -140 12Q-270 30 -300 -10Z", "#f7a3b2") + p("M-296 -60Q-300 -128 -190 -150Q-60 -200 90 -170Q270 -160 298 -66Q100 -120 -80 -100Q-210 -96 -296 -60Z", SLATE) + el(-120, -40, 34, 14, "#ffd3da") + el(100, -50, 44, 16, "#ffd3da"));
function gull({ look = 0, up = 0, bob = 0 } = {}) {
  return cut(line("M-20 -60V0M20 -60V0", 10, "#f08a24") + p("M-44 0H0L-20 -14ZM0 0H46L20 -14Z", "#f08a24"))
    + cut(p("M-90 -90Q-100 -200 -10 -220Q90 -210 92 -120Q90 -50 0 -46Q-70 -46 -90 -90Z", "#fff") + p("M-100 -110Q-140 -190 -70 -190Q-20 -170 -30 -90Q-60 -70 -100 -110Z", "#a9b4c6"))
    + g(20, -210, 1, -up * 38 + bob, cut(p("M-62 0Q-70 -120 6 -122Q80 -118 66 0Z", "#fff") + p("M56 -72L138 -52L56 -34Z", MUST)) + el(24 + look, -76, 17, 19, "#fff", `stroke="${INK}" stroke-width="5"`) + el(28 + look, -76, 8, 9, INK))
    + cut(p("M-46 -206Q14 -186 78 -206L62 -110Q14 -86 -30 -110Z", RED) + el(16, -150, 14, 14, "#fff"))
    + g(108, -120, 1, 8, cut(line("M0 60V-60M-20 -110V-76Q-20 -60 0 -60Q20 -60 20 -76V-110M0 -110V-60", 9, "#8d93a5")));
}
const crate = () => cut(box(-62, -84, 124, 84, "#c98645", 4) + line("M-60 -56H60M-60 -28H60", 4, "#8e5724") + box(-56, -66, 112, 46, RED, 4) + txt("DYNAMITE", 0, -35, 24, "#fff"));

// ---------- backdrops ----------
const layer = (d, c) => cut(p(d, c), "flat");
const sun = (x, y) => cut(p(poly(26, 120, 3), "#ffe08a"), "big").replace(/^/, `<g transform="translate(${x} ${y}) rotate(${Math.floor(T * 3) * 2})">`) + "</g>";
const cloud = (x, y, s) => g(x + Math.floor(T * 6) * 1.2, y, s, 0, cut(p("M-140 30Q-170 -30 -100 -40Q-80 -100 -10 -80Q50 -120 90 -50Q160 -50 150 30Z", CREAM)));
function beach({ sky = SKY } = {}) {
  const w = Math.sin(Math.floor(T * 6) / 6 * 1.8) * 14;
  return box(-200, -200, 1500, 2400, sky, 0) + layer("M-200 520Q200 430 540 520T1300 480V2200H-200Z", "#ffbd94") + sun(830, 420) + cloud(230, 330, 1.05)
    + layer("M-200 770H1300V2200H-200Z", "#1d7f8c") + g(w, 0, 1, 0, layer("M-200 850Q-100 820 0 850T200 850T400 850T600 850T800 850T1000 850T1300 850V2200H-200Z", SEA)) + g(-w, 0, 1, 0, layer("M-200 935Q-120 905 -40 935T120 935T280 935T440 935T600 935T760 935T920 935T1080 935T1300 935V2200H-200Z", "#7ad0c8"))
    + layer("M-200 1010Q200 970 560 1015T1300 985V2200H-200Z", SAND) + layer("M-200 1400Q300 1340 700 1400T1300 1370V2200H-200Z", "#e9bd74");
}
function carpark() {
  return box(-200, -200, 1500, 2400, "#ffc36b", 0) + sun(210, 400) + cloud(800, 330, 1)
    + layer("M-200 760L60 640L300 740L560 600L820 730L1300 620V2200H-200Z", "#4f9f7a") + layer("M-200 850Q300 790 700 850T1300 820V2200H-200Z", "#2f7f68")
    + layer("M-200 960H1300V2200H-200Z", "#6f6a86") + [60, 400, 740, 1080].map((x) => line(`M${x} 1010L${x - 150 + (x - 540) * .7} 1600`, 16, "#f6efe0")).join("") + layer("M-200 1560H1300V2200H-200Z", "#5b5672");
}
const plain = (c, c2) => box(-200, -200, 1500, 2400, c, 0) + g(540, 900, 1, Math.floor(T * 6) * .5, Array.from({ length: 14 }, (_, i) => `<path d="M0 0L${-190} -1700L190 -1700Z" fill="${c2}" transform="rotate(${i * 360 / 14})"/>`).join(""));
const sign = (x, y, r, w, h, c, rows, post = 0) => g(x, y, 1, r, (post ? cut(box(-12, 0, 24, post, "#8a5a3c")) : "") + cut(box(-w / 2, -h / 2, w, h, c, 10) + rows.map(([s, dy, size, f]) => txt(s, 0, dy, size, f)).join(""), "big"));

// ---------- scenes: [start, picture] ----------
const blinkAt = (...ts) => ts.some((b) => T >= b && T < b + .17);
const sway = (n = 1) => Math.sin(Math.floor(T * 6) / 6 * 2.4 * n) * 1.2;
const B = EV.boom, D = EV.thud, S = EV.stamp;
const pile = (n) => { const spots = []; for (let r = 0; r < 5; r++) for (let i = 0; i < 6 - r; i++) spots.push([210 + i * 132 + r * 66, 1450 - r * 88]); return spots.slice(0, n).map(([x, y], i) => g(x, y, 1.02, (rnd(i) - .5) * 7, crate())).join(""); };
const SCENES = [
  [0, (t) => { // the claim
    const z = mix(1.12, 1, go(t, 0, .5)), a = go(t, at("a2", -.1), .3, back), w = go(t, .0, .01);
    return g(540, 1100, z, 0, g(-540, -1100, 1, 0, carpark() + g(540, 1190, 1.2, sway(.3) * .3, car({ crush: 1 })) + g(535, 1022, 1.16, 1.5 * Math.sin(t * 5) * Math.exp(-t * 2), blubber()) + g(535, 960, 1, 0, flies(6, 320, -140))
      + g(230, 1790, .92, sway(), owner({ look: .6, armR: t > at("o1") && t < end("o1", .2) ? 118 : 24, blink: blinkAt(2.7) }))
      + g(mix(880, 850, a), 1840, .92, -sway() * .6, adjuster({ look: -.8, brow: t > at("a2") ? 1 : 0, lid: .42, blink: blinkAt(1.6) })))); }],
  [at("o2", -.1), (t) => { // the whale, and what a sensible person would do
    const bury = go(t, at("a3"), .35, back) * (1 - go(t, at("o3", -.05), .2)), tnt = go(t, C.o3.words[2] - .2, .3, back);
    return g(540, 1100, mix(1.02, 1.1, go(t, at("o2"), 6.5)), 0, g(-540, -1100, 1, 0, beach() + g(530, 1270, .86, 0, stink(t > C.o2.words[9] ? 5 : 3) + whale() + flies(9, 420, -330))
      + (t > C.o2.words[8] - .1 && t < at("a3") ? sign(800, 640, 8, 330, 150, CREAM, [["8 TONS", 28, 80, INK]]) : "")
      + (bury > .01 ? g(530, 1270 + 700 * (1 - bury), 1, 0, cut(p("M-640 60Q-420 -420 0 -430Q420 -420 640 60V420H-640Z", "#e9bd74") + p("M-360 -170Q-200 -290 -40 -310Q-190 -250 -300 -120Z", "#f8dfae"), "big") + sign(0, -470, -3, 260, 130, "#8a5a3c", [["R.I.P.", 25, 72, CREAM]], 150)) : "")
      + (tnt > .01 ? g(540, mix(-300, 1290, tnt), 2.1, -4, crate()) : ""))); }],
  [at("a4", -.12), (t) => plain("#1fa39a", "#28b3a9") + g(540, 2010, 1.72, sway(.5), adjuster({ brow: go(t, at("a4", .5), .15), lid: .46, arm: Math.floor(t * 8) % 2 }))],
  [at("o4", -.12), (t) => { const s = go(t, C.o4.words[6] - .1, .3, back); return beach({ sky: "#ffb48a" }) + g(820, 1180, .6, 0, whale()) + g(500, 1560, 1.22, sway(.6), engineer({ shrug: s }))
      + g(540, 1570, 1, 0, cut(line("M0 60V-420", 16, "#3a3550")) + cut(el(0, -455, 44, 58, "#3a3550") + line("M-40 -455H40M-36 -478H36M-36 -432H36", 5, "#8d93a5")) + cut(box(-66, -412, 132, 56, RED, 6) + txt("NEWS", 0, -370, 46, "#fff")))
      + line("M90 330V240H200M880 240H990V330M90 1290V1380H200M880 1380H990V1290", 12, "#fff") + (Math.floor(t * 2) % 2 ? "" : el(130, 300, 0, 0, RED)) + g(255, 305, 1, 0, el(-85, -16, 16, 16, Math.floor(t * 2) % 2 ? RED : "#ff9d7e") + txt("ON CAMERA", 55, 2, 50, INK)); }],
  [at("a5", -.1), (t) => plain("#1fa39a", "#28b3a9") + g(540, 2010, 1.72, sway(.5), adjuster({ brow: 0, lid: .5, blink: blinkAt(end("a5", -.35)) }))],
  [at("o5", -.05), (t) => { // the warning
    const wave = Math.floor(t * 8) % 2, step = Math.abs(Math.sin(t * 9)) * 16, sad = t > C.o5.words[11] - .1;
    return beach() + g(800, 1160, .62, 0, stink(3) + whale())
      + g(330, 1570, 1.05, wave && !sad ? 2 : -1, owner({ look: .8, mood: 0, armL: sad ? 14 : 130 + wave * 22, armR: sad ? 14 : 140 - wave * 22 }))
      + (sad ? "" : sign(330, 520 + wave * 8, -4 + wave * 5, 500, 170, RED, [["TOO MUCH!", 26, 84, "#fff"]]))
      + g(mix(1300, 790, go(t, at("o5", .3), 1.3)) + (sad ? go(t, C.o5.words[11] + .1, 1.4, clamp) * 520 : 0), 1590 - step, .95, 0, engineer({ shrug: 0 }) + g(0, -300, 1.55, 0, crate())); }],
  [at("a6", -.1), (t) => { // twenty cases
    const n = Math.round(20 * clamp((t - at("a6", .35)) / (at("o6") - at("a6") - .25))), big = go(t, at("o6"), .25, back);
    return beach() + g(540, 1240, .86, 0, whale()) + pile(n)
      + (n ? sign(540, 560, -3 + sway(), mix(300, 430, big), mix(230, 300, big), CREAM, [[String(n), 62 + 25 * big, 200 + 70 * big, RED]]) : "") + (big > .5 ? sign(540, 770, 2, 460, 90, INK, [["HALF A TON", 24, 66, MUST]]) : ""); }],
  [B - .72, (t) => { // the pause
    const k = clamp((t - B + .72) / .72);
    return g(540, 1150, 1.25 + k * .25, 0, g(-540, -1150, 1, 0, beach() + g(540, 1240, .86, 0, whale({ blink: blinkAt(B - .4) })) + pile(20)
      + line(`M${mix(850, 610, k)} ${mix(900, 1000, k)}Q640 900 590 1040`, 9, "#3a3550") + g(mix(850, 610, k), mix(900, 1000, k), 1, Math.floor(t * 12) * 40, cut(p(poly(10, 40, 9), "#ffe08a") + p(poly(8, 20, 4), "#ff7a2e"))))); }],
  [B, (t) => { // the bang
    const k = t - B, e = 1 - Math.exp(-k * 4), sh = 46 * Math.exp(-k * 3), dx = (rnd(Math.floor(t * 12)) - .5) * sh, dy = (rnd(Math.floor(t * 12) + 40) - .5) * sh;
    if (k < .13) return box(0, 0, 1080, 1920, "#fff", 0) + g(540, 1000, 4.2, 9, cut(p(poly(18, 160, 5), INK)));
    const ring = (r, c, s) => g(540, 1130, e * r, s * 13 + k * 9, cut(p("M" + Array.from({ length: 36 }, (_, i) => { const a = i / 36 * 6.283, q = i % 2 ? 300 : 430 + 120 * rnd(i + s); return `${Math.cos(a) * q} ${Math.sin(a) * q}`; }).join("L") + "Z", c), "big"));
    const plume = clamp(1.25 - k * .35, .2, 1), bits = Array.from({ length: 34 }, (_, i) => { const a = -Math.PI * (.08 + .84 * rnd(i)), v = 900 + 1100 * rnd(i + 50), x = 540 + Math.cos(a) * v * k, y = 1130 + Math.sin(a) * v * k * 1.25 + 900 * k * k; return g(x, y, .5 + rnd(i + 9) * 1.2 + k * .25, k * 300 * (rnd(i + 3) - .5), cut(p(poly(9, 52, i * 7), i % 3 ? "#f7a3b2" : SLATE) + p(poly(6, 22, i * 3), i % 3 ? "#ffd3da" : "#6d7f9a"))); }).join("");
    return g(dx, dy, 1, dx * .05, beach({ sky: k < .5 ? "#ffd25c" : SKY }) + `<g opacity="${clamp(2.9 - k * 1.3).toFixed(2)}">` + ring(1.55 * plume, "#ff7a2e", 1) + ring(1.12 * plume, MUST, 2) + ring(.72 * plume, CREAM, 3) + "</g>" + layer("M-200 1330Q300 1270 700 1330T1300 1300V2200H-200Z", "#e9bd74") + bits
      + (k < 1.3 ? g(540, 700, mix(.4, 1.25, go(t, B + .13, .2, back)), -7, cut(txt("BOOM", 0, 0, 285, RED), "big")) : "")); }],
  [at("o7", -.12), (t) => { // the seagulls' plan
    const sh = go(t, at("a8", .3), 1.1, (k) => clamp(k) ** 2), up = go(t, at("a8", .6), .25);
    return beach() + sign(540, 560, -2 + sway(.6), 560, 330, CREAM, [["TODAY'S MENU", -75, 66, RED], ["Whale,", 18, 78, INK], ["tiny pieces", 104, 78, INK]], 640)
      + [[190, 1300, 1.25], [530, 1420, 1.45], [860, 1310, 1.3]].map(([x, y, s], i) => g(x, y, s, 0, gull({ up, bob: up ? 0 : Math.sin(t * 6 + i * 2) * 7 }))).join("")
      + `<ellipse cx="540" cy="1330" rx="${900 * sh}" ry="${520 * sh}" fill="#23163a" opacity="${(.62 * Math.min(1, sh * 1.6)).toFixed(2)}"/>`; }],
  [at("o8", -.12), (t) => { // the car
    const hit = t >= D, k = t - D, drop = clamp((t - D + .28) / .28), sh = hit ? 30 * Math.exp(-k * 5) * (Math.floor(t * 12) % 2 ? 1 : -1) : 0, sq = hit ? 1 - .22 * Math.exp(-k * 9) : 1;
    return g(0, sh, 1.0, 0, carpark() + `<ellipse cx="540" cy="1350" rx="${mix(120, 430, clamp((t - at("o8")) / (D - at("o8"))))}" ry="50" fill="#1c1230" opacity=".45"/>`
      + g(540, 1350, [1.2 / Math.sqrt(sq), 1.2 * sq], 0, car({ crush: hit ? 1 : 0 })) + (hit ? "" : [[250, 1010], [820, 1050], [560, 950]].map(([x, y], i) => (Math.floor(t * 5) + i) % 3 ? "" : g(x, y, 1.3, 0, cut(p("M0 -46L11 -11L46 0L11 11L0 46L-11 11L-46 0L-11 -11Z", "#fff")))).join("") + sign(540, 800, sway(), 400, 140, MUST, [["BRAND NEW", 22, 64, INK]]))
      + (drop > 0 ? g(540, mix(-300, 1186, drop * drop), [1.18 / sq, 1.18 * sq], hit ? 0 : -10, blubber()) : "")
      + (hit && k < .5 ? Array.from({ length: 10 }, (_, i) => { const a = -3.14 * i / 9; return g(540 + Math.cos(a) * (430 + k * 420), 1330 + Math.sin(a) * (170 + k * 420), 1 - k, i * 40, cut(p(poly(8, 44, i), CREAM))); }).join("") : "")
      ); }],
  [at("a9", -.1), (t) => { // how far away
    const k = go(t, at("a9", .3), 1.2), q = (u) => [mix(190, 850, u), mix(1230, 1190, u) - Math.sin(u * 3.14) * 480], pts = Array.from({ length: 15 }, (_, i) => i / 14).filter((u) => u <= k);
    return box(-200, -200, 1500, 2400, "#8fd3cf", 0) + layer("M-200 700Q100 760 170 1000T330 1500T260 2200H-200Z", SEA) + g(0, 0, 1, 0, layer("M170 640Q420 700 400 1000T560 1500T500 2200H1300V600Z", "#4f9f7a")) + layer("M20 640Q150 760 170 1000Q200 1240 330 1500Q380 1800 300 2200H520Q600 1800 545 1500Q400 1240 400 1000Q380 760 230 640Z", SAND) + cloud(700, 400, 1)
      + g(225, 1290, .28, 0, whale()) + g(850, 1290, .34, 0, car({ crush: 1 })) + g(850, 1242, .33, 0, blubber()) + pts.map((u, i) => g(...q(u), 1, i * 11, cut(p("M-17 -9H17V9H-17Z", RED)))).join("")
      + sign(540, 470, -3, 640, 200, CREAM, [["¼ MILE", 45, 140, INK]]) + (t > at("o9", -.05) ? g(660, 1310, .4, 0, owner({ mood: 1 })) : ""); }],
  [at("a10", -.12), (t) => { // the sale
    const b = go(t, at("o11", .05), .3, back), ask = t > at("a11", -.05) && t < at("o11", -.05), stare = t > end("o11");
    return g(540, 1200, mix(1, 1.06, go(t, end("o11"), 1)), 0, g(-540, -1200, 1, 0, carpark() + g(560, 1270, .8, 0, car({ crush: 1 })) + g(556, 1158, .78, 0, blubber()) + g(556, 1110, .8, 0, flies(6, 260, -120))
      + (b > .01 ? g(540, mix(150, 590, b), 1, -2 + sway(.5), cut(p("M-470 -165H470L440 -60L470 165H-470L-440 60Z", RED) + txt("GET A WHALE", 0, -18, 124, "#fff") + txt("OF A DEAL!", 0, 112, 124, "#ffe08a"), "big")) : "")
      + g(230, 1580, .95, sway(), owner({ look: ask ? -.9 : stare ? 0 : .7, mood: 0, armR: t > at("o10") && t < end("o10") ? 60 : 16, armL: 16, blink: blinkAt(end("o11", .2), end("o11", .45)) }))
      + g(850, 1580, .95, -sway() * .5, adjuster({ look: stare ? 0 : -.8, lid: stare ? .55 : .42, brow: ask ? 1 : 0, blink: blinkAt(end("o11", .35)) })))); }],
  [S - .2, (t) => { // the verdict
    const k = clamp((t - S + .2) / .2), hit = t >= S, sh = hit ? 16 * Math.exp(-(t - S) * 8) * (Math.floor(t * 12) % 2 ? 1 : -1) : 0, tag = go(t, S + .75, .35, back);
    const row = (y, a, b) => txt(a, -350, y, 40, "#8d86a0", 'style="text-anchor:start"') + txt(b, -90, y, 52, INK, 'style="text-anchor:start"') + line(`M-350 ${y + 24}H350`, 4, "#d9cfe0");
    return plain("#1fa39a", "#28b3a9") + g(540 + sh, 790, 1, -2, cut(box(-420, -500, 840, 1000, CREAM, 8) + txt("CLAIM No. 001", 0, -385, 88, INK) + line("M-350 -345H350", 8) + row(-250, "ITEM", "Car, nearly new") + row(-150, "CAUSE", "Whale") + row(-50, "DISTANCE", "¼ mile") + row(50, "FAULT", "Twenty cases"), "big"))
      + (hit || k > .3 ? g(540, 1040, hit ? 1 : mix(2.4, 1, k), -9, `<g opacity="${hit ? 1 : .5}">` + cut(p("M-370 -110H370V110H-370Z", "#1f9e58") + p("M-350 -90H350V90H-350Z", "#fffaf0") + txt("APPROVED", 0, 50, 134, "#1f9e58"), "big") + "</g>") : "")
      + (tag > .01 ? g(540, mix(1900, 1440, tag), 1, 1, cut(box(-430, -120, 860, 240, INK, 10) + txt("True story. Florence, Oregon, 1970.", 0, -28, 50, "#fff") + txt("The state paid for the car.", 0, 56, 62, MUST), "big")) : ""); }],
];

// ---------- captions: short groups, the spoken word lit up ----------
function groups(c) {
  const ws = c.text.split(" "), out = []; let cur = [];
  ws.forEach((w, i) => { cur.push(i); const len = cur.map((j) => ws[j]).join(" ").length; if (/[.!?,]$/.test(w) || len >= 15 || (len >= 11 && i < ws.length - 2)) { out.push(cur); cur = []; } });
  if (cur.length) out.push(cur); return out.map((ix) => ({ ix, ws, from: c.words[ix[0]] }));
}
const CAP = CUES.flatMap((c, n) => groups(c).map((q) => ({ ...q, c }))); CAP.forEach((q, i) => { q.to = Math.min(q.c.end + .35, CAP[i + 1] ? CAP[i + 1].from : 1e9); });
function caption(t) {
  const q = CAP.find((q) => t >= q.from - .04 && t < q.to - .04); if (!q || q.c.id === "a12") return "";
  const color = q.c.who === "A" ? "#ffd23c" : "#6ff0dc", s = q.ix.map((i) => q.ws[i]).join(" "), size = Math.min(112, 1700 / s.length);
  const spans = q.ix.map((i) => `<tspan fill="${t >= q.c.words[i] - .04 ? color : "#fff"}">${q.ws[i]}</tspan>`).join(" ");
  return g(540, 1500, mix(.86, 1, go(t, q.from - .04, .12)), 0, `<text text-anchor="middle" font-size="${size}" stroke="#1d1429" stroke-width="24" stroke-linejoin="round" paint-order="stroke" xml:space="preserve">${spans}</text>`);
}
const chip = (t) => t < S - .2 && !(t >= B - .72 && t < at("o7", -.12)) ? g(540, 175, 1, -1.5, cut(box(-215, -44, 430, 88, CREAM, 6) + txt("CLAIM No. 001", 0, 19, 56, INK))) : "";

function draw(time) {
  T = Math.floor(time * 12 + 1e-6) / 12; BOIL = Math.floor(T * 4) % 3;
  let k = 0; while (k + 1 < SCENES.length && SCENES[k + 1][0] <= T + .042) k++;
  return defs() + `<g>${SCENES[k][1](T)}</g>` + chip(T) + caption(T);
}
window.__timelines = { main: { time(t) { document.getElementById("stage").innerHTML = draw(t); } } };
if (!navigator.webdriver) { const a = new Audio("assets/voice.wav"); const f = () => { __timelines.main.time(a.currentTime); requestAnimationFrame(f); }; f(); document.body.onclick = () => a.paused ? a.play() : a.pause(); }
