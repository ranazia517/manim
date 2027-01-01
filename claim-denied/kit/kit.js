// Shared drawing kit for every episode. draw(t) is a pure function of time, held 12 pictures a second.
// An episode's scenes.js draws its own characters and calls episode({ no, scenes, chipUntil, quiet }).
const C = {}; for (const c of CUES) C[c.id] = c;
const at = (id, d = 0) => C[id].at + d, end = (id, d = 0) => C[id].end + d;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, k) => a + (b - a) * k;
const io = (k) => { k = clamp(k); return k * k * (3 - 2 * k); };
const back = (k) => { k = clamp(k) - 1; return 1 + 2.7 * k * k * k + 1.7 * k * k; };       // overshoots, then settles
const go = (t, a, d, f = io) => f((t - a) / d);
const rnd = (n) => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const INK = "#2b2338", CREAM = "#fff6e3", SAND = "#f3cf8e", SKY = "#ff9d7e", SEA = "#2b9aa0", RED = "#e23d3d", MUST = "#f2b21b", TEAL = "#1fa39a", PINK = "#f58fa6", SLATE = "#4d5f7a";
var T = 0, BOIL = 0;
const g = (x, y, s, r, inner) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${Array.isArray(s) ? s.join(" ") : s})">${inner}</g>`;
let LITE = 0;
const cut = (inner, f = "cut") => LITE ? inner : `<g filter="url(#${f})">${inner}</g>`;
// Many small pieces: draw them plain, then cut the lot out once. A filter per piece makes frames very slow.
const lite = (fn, f = "cut") => { LITE++; const s = fn(); LITE--; return cut(s, f); };
const p = (d, fill, more = "") => `<path d="${d}" fill="${fill}" ${more}/>`;
const line = (d, w = 8, c = INK, more = "") => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${more}/>`;
const el = (x, y, a, b, fill, more = "") => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${fill}" ${more}/>`;
const box = (x, y, w, h, fill, r = 6) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}"/>`;
const txt = (s, x, y, size, fill = INK, more = "") => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="middle" ${more}>${s}</text>`;
const poly = (n, r, seed, sx = 1, sy = 1) => "M" + Array.from({ length: n }, (_, i) => { const a = i / n * 6.283, q = r * (.75 + .5 * rnd(seed + i)); return `${(Math.cos(a) * q * sx).toFixed(1)} ${(Math.sin(a) * q * sy).toFixed(1)}`; }).join("L") + "Z";
const talk = (who) => ENV[who]?.[Math.min((ENV[who]?.length ?? 1) - 1, Math.round(T * 12))] || 0;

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

// A person for any story. Origin at the feet, about 800 tall. arm angles: 18 hangs down, 140 is up in the air.
const HATS = {
  none: "", bald: "",
  cap: (c) => p("M-118 -675Q-118 -800 0 -805Q118 -800 118 -675Q0 -715 -118 -675Z", c) + p("M-20 -700Q80 -720 170 -668Q90 -662 -8 -668Z", INK),
  hard: (c) => p("M-150 -650Q-140 -664 -118 -668Q-120 -815 0 -820Q120 -815 118 -668Q140 -664 150 -650Q0 -615 -150 -650Z", c),
  officer: (c) => p("M-150 -745Q-160 -850 0 -860Q160 -850 150 -745L116 -700H-116Z", c) + p("M-118 -716H118V-676H-118Z", INK) + p("M-122 -680Q0 -640 122 -680Q90 -628 0 -628Q-90 -628 -122 -680Z", "#1b1626") + p("M0 -835L12 -806L44 -804L19 -784L28 -754L0 -771L-28 -754L-19 -784L-44 -804L-12 -806Z", MUST),
  crown: (c) => p("M-115 -680L-130 -840L-60 -770L0 -860L60 -770L130 -840L115 -680Z", c) + el(0, -720, 14, 14, RED) + el(-62, -716, 11, 11, TEAL) + el(62, -716, 11, 11, TEAL),
  top: (c) => p("M-100 -700L-92 -900H92L100 -700Z", c) + p("M-165 -712H165V-676H-165Z", c) + p("M-98 -752H98V-714H-98Z", RED),
  bun: (c) => el(0, -835, 56, 50, c) + p("M-122 -640Q-135 -800 0 -805Q135 -800 122 -640Q90 -720 0 -725Q-90 -720 -122 -640Z", c),
  short: (c) => p("M-120 -640Q-140 -790 -20 -800Q130 -800 122 -640L100 -700Q20 -690 -60 -735Q-90 -710 -120 -640Z", c),
  long: (c) => p("M-120 -480Q-165 -800 0 -805Q165 -800 120 -480L98 -640Q80 -720 0 -735Q-80 -720 -98 -640Z", c),
  brim: (c) => p("M-95 -700Q-100 -850 0 -855Q100 -850 95 -700Z", c) + p("M-215 -690Q0 -760 215 -690Q190 -655 0 -665Q-190 -655 -215 -690Z", c) + p("M-97 -735H97V-705H-97Z", MUST) + p("M80 -720Q190 -900 260 -820Q230 -740 110 -705Z", CREAM),
  sailor: (c) => p("M-105 -690Q-150 -800 0 -800Q150 -800 105 -690Z", c) + p("M-112 -720H112V-678H-112Z", "#2a4a8a"),
};
function person({ who = "O", skin = "#c98a62", shirt = TEAL, trousers = "#3f5fa8", shoes = "#5a3422", hat = "none", hatColor = "#f26a2e", deco = "", beard = "", moustache = "", glasses = false, brows = "#4b2a18", wide = 1, look = 0, armL = 18, armR = 18, holdR = "", holdL = "", mood = 0, blink = false, cape = "", legs = true } = {}) {
  const m = who ? talk(who) : 0;
  const arm = (side, a, hold) => g(side * 118 * wide, -455, [side, 1], -a * side, cut(p("M-34 -26Q30 -40 46 10L64 130L-6 140Z", shirt)) + (hold ? g(42, 250, [side, 1], a * 1, hold) : "") + cut(p("M4 128L56 122L62 236L20 240Z", shirt) + el(42, 250, 32, 30, skin)));
  return (cape ? cut(p("M-120 -500L-230 -40H230L120 -500Z", cape)) : "") + arm(-1, armL, holdL)
    + (legs ? g(0, 0, [wide, 1], 0, cut(p("M-112 -190H112L104 -30H18L0 -140L-18 -30H-104Z", trousers)) + cut(p("M-108 -36H-14V0H-134Q-134 -30 -108 -36ZM14 -36H108Q134 -30 134 0H14Z", shoes))) : "")
    + g(0, 0, [wide, 1], 0, cut(p("M-128 -470Q0 -530 128 -470L160 -180Q0 -140 -160 -180Z", shirt) + deco))
    + cut(p("M-108 -650Q-112 -730 0 -735Q112 -730 108 -650L96 -540Q60 -475 0 -475Q-60 -475 -96 -540Z", skin) + el(-110, -610, 20, 28, skin) + el(110, -610, 20, 28, skin)
      + (beard ? p("M-104 -590Q-90 -430 0 -420Q90 -430 104 -590Q60 -560 0 -570Q-60 -560 -104 -590Z", beard) : "")
      + (blink ? line("M-62 -630H-22M22 -630H62", 8) : el(-42, -632, 26, 29, "#fff") + el(42, -632, 26, 29, "#fff") + el(-42 + look * 12, -628, 11, 12, INK) + el(42 + look * 12, -628, 11, 12, INK))
      + (glasses ? `<circle cx="-42" cy="-632" r="36" fill="none" stroke="${INK}" stroke-width="8"/><circle cx="42" cy="-632" r="36" fill="none" stroke="${INK}" stroke-width="8"/>` : "")
      + el(0, -590, 24, 20, "rgba(120,50,20,.28)") + (m > .12 ? el(0, -528, 24 + 14 * m, 6 + 24 * m, "#6d1f2c") : line(`M-30 -526Q0 ${-526 - 16 + mood * 34} 30 -526`, 8, "#6d1f2c"))
      + (moustache ? p("M0 -566Q-60 -580 -78 -540Q-40 -548 0 -548Q40 -548 78 -540Q60 -580 0 -566Z", moustache) : "")
      + line(`M-66 ${-672 + mood * 4}L-22 ${-684 - (1 - mood) * 8 + Math.max(0, mood) * 16}M66 ${-672 + mood * 4}L22 ${-684 - (1 - mood) * 8 + Math.max(0, mood) * 16}`, 11, brows))
    + (HATS[hat] ? cut(HATS[hat](hatColor)) : "") + arm(1, armR, holdR);
}
// ---------- props ----------
function flies(n, w, h) { return Array.from({ length: n }, (_, i) => el(Math.sin(T * (3 + rnd(i)) + i * 9) * w, h + Math.cos(T * (4 + rnd(i + 5)) + i * 5) * 90, 8, 6, INK)).join(""); }
function car({ crush = 0, color = RED } = {}) {
  const top = mix(-290, -168, crush), mid = mix(-296, -128, crush);
  const wheel = (x) => g(x, -44, 1, crush ? (x < 0 ? -12 : 14) : 0, cut(el(0, 0, 58, crush ? 50 : 58, INK) + el(0, 0, 32, crush ? 27 : 32, "#d8dde6") + el(0, 0, 10, 10, "#8d93a5")));
  return cut(p(`M-190 -165L-120 ${top}Q0 ${mid} 125 ${top + crush * 22}L215 -165Z`, color) + p(`M-158 -165L-106 ${top + 24}L-10 ${mid + 22}V-165ZM12 -165V${mid + 22}L112 ${top + 26 + crush * 18}L176 -165Z`, "#bfe8ee") + (crush ? line("M-120 -165L-70 -185L-84 -160M60 -165L86 -190L120 -170", 5, "#fff") : ""))
    + cut(p(`M-400 -150Q-390 -176 -200 -178L0 ${-178 + crush * 14}L220 -178Q400 -172 408 -130L402 -62H-396Z`, color) + p("M-398 -100H404V-84H-398Z", "#ffd9d0") + box(-404, -84, 60, 26, "#d8dde6") + box(346, -84, 66, 26, "#d8dde6") + el(386, -130, 18, 18, "#fff3a8") + box(-398, -146, 24, 30, "#ffb13c", 3) + line("M0 -165V-70M-20 -132H-50M150 -132H120", 5, "#9c1f2a"))
    + wheel(-245) + wheel(250);
}
const crate = (label = "DYNAMITE") => cut(box(-62, -84, 124, 84, "#c98645", 4) + line("M-60 -56H60M-60 -28H60", 4, "#8e5724") + box(-56, -66, 112, 46, RED, 4) + txt(label, 0, -35, 24, "#fff"));


// Flames: standing at (0,0), about 300 tall at size 1.
function fire(seed = 0) {
  const f = Math.floor(T * 8), t = (w, h, c, s) => { const a = (rnd(f + s + seed) - .5) * 50, b = (rnd(f + s + seed + 7) - .5) * 40; return p(`M${-w} 0Q${-w * 1.25} ${-h * .45} ${-w * .45 + a * .4} ${-h * .62}Q${-w * .3} ${-h * .4} ${a} ${-h}Q${w * .35} ${-h * .5} ${w * .55 + b * .4} ${-h * .7}Q${w * 1.25} ${-h * .4} ${w} 0Z`, c); };
  return cut(t(120, 300, "#f2542d", 1) + t(82, 205, "#ff9a2e", 2) + t(46, 120, "#ffe08a", 3));
}
const smoke = (n = 5, c = "#5a5468") => lite(() => Array.from({ length: n }, (_, i) => { const k = (T * .35 + i / n) % 1; return `<g opacity="${(1 - k).toFixed(2)}">${g(Math.sin(i * 9 + k * 4) * 60, -k * 620, .5 + k, i * 50 + k * 60, p(poly(12, 90, i * 5), c))}</g>`; }).join(""));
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



const blinkAt = (...ts) => ts.some((b) => T >= b && T < b + .17);
const sway = (n = 1) => Math.sin(Math.floor(T * 6) / 6 * 2.4 * n) * 1.2;
// The closing form. rows: [[label, value], ...]; the stamp lands at EV.stamp.
function claimForm(t, { no, rows, verdict, ok, foot, bg = ["#1fa39a", "#28b3a9"] }) {
  const S = EV.stamp, c = ok ? "#1f9e58" : "#d2322d", hit = t >= S, k = clamp((t - S + .2) / .2), sh = hit ? 16 * Math.exp(-(t - S) * 8) * (Math.floor(t * 12) % 2 ? 1 : -1) : 0, tag = go(t, Math.max(S + .75, CAP[CAP.length - 1].to), .35, back);
  const row = ([a, b], i) => { const y = -250 + i * 100; return txt(a, -350, y, 40, "#8d86a0", 'style="text-anchor:start"') + txt(b, -90, y, Math.min(52, 900 / b.length), INK, 'style="text-anchor:start"') + line(`M-350 ${y + 24}H350`, 4, "#d9cfe0"); };
  return plain(...bg) + g(540 + sh, 790, 1, -2, cut(box(-420, -500, 840, 1000, CREAM, 8) + txt(`CLAIM No. ${no}`, 0, -385, 88, INK) + line("M-350 -345H350", 8) + rows.map(row).join(""), "big"))
    + (hit || k > .3 ? g(540, 1040, hit ? 1 : mix(2.4, 1, k), -9, `<g opacity="${hit ? 1 : .5}">` + cut(p("M-370 -110H370V110H-370Z", c) + p("M-350 -90H350V90H-350Z", "#fffaf0") + txt(verdict, 0, 50, Math.min(150, 1080 / verdict.length), c), "big") + "</g>") : "")
    + (tag > .01 ? g(540, mix(1900, 1440, tag), 1, 1, cut(box(-440, -120, 880, 240, INK, 10) + txt(foot[0], 0, -28, Math.min(54, 1700 / foot[0].length), "#fff") + txt(foot[1], 0, 56, Math.min(62, 1680 / foot[1].length), MUST), "big")) : "");
}
// ---------- captions: short groups, the spoken word lit up ----------
function groups(c) {
  const ws = c.text.split(" "), out = []; let cur = [];
  ws.forEach((w, i) => { cur.push(i); const len = cur.map((j) => ws[j]).join(" ").length; if (/[.!?,]$/.test(w) || len >= 15 || (len >= 11 && i < ws.length - 2)) { out.push(cur); cur = []; } });
  if (cur.length) out.push(cur); return out.map((ix) => ({ ix, ws, from: c.words[ix[0]] }));
}
const CAP = CUES.flatMap((c, n) => groups(c).map((q) => ({ ...q, c }))); CAP.forEach((q, i) => { q.to = Math.min(q.c.end + .35, CAP[i + 1] ? CAP[i + 1].from : 1e9); });
function caption(t) {
  const q = CAP.find((q) => t >= q.from - .04 && t < q.to - .04); if (!q || EP.quiet.includes(q.c.id)) return "";
  const color = q.c.who === "A" ? "#ffd23c" : "#6ff0dc", s = q.ix.map((i) => q.ws[i]).join(" "), size = Math.min(112, 1700 / s.length);
  const spans = q.ix.map((i) => `<tspan fill="${t >= q.c.words[i] - .04 ? color : "#fff"}">${q.ws[i]}</tspan>`).join(" ");
  return g(540, 1500, mix(.86, 1, go(t, q.from - .04, .12)), 0, `<text text-anchor="middle" font-size="${size}" stroke="#1d1429" stroke-width="24" stroke-linejoin="round" paint-order="stroke" xml:space="preserve">${spans}</text>`);
}

let EP;
function episode(ep) {
  EP = { quiet: [], chipOff: () => false, ...ep };
  const chip = (t) => t < EV.stamp - .2 && !EP.chipOff(t) ? g(540, 175, 1, -1.5, cut(box(-215, -44, 430, 88, CREAM, 6) + txt(`CLAIM No. ${EP.no}`, 0, 19, 56, INK))) : "";
  const draw = (time) => {
    T = Math.floor(time * 12 + 1e-6) / 12; BOIL = Math.floor(T * 4) % 3;
    let k = 0; while (k + 1 < EP.scenes.length && EP.scenes[k + 1][0] <= T + .042) k++;
    return defs() + `<g>${EP.scenes[k][1](T)}</g>` + chip(T) + caption(T);
  };
  window.__timelines = { main: { time(t) { document.getElementById("stage").innerHTML = draw(t); } } };
  if (!navigator.webdriver) { const a = new Audio("assets/voice.wav"); const f = () => { __timelines.main.time(a.currentTime); requestAnimationFrame(f); }; f(); document.body.onclick = () => a.paused ? a.play() : a.pause(); }
}
