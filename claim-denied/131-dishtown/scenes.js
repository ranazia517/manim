const BG = ["#7a4a86", "#865693"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const GN = "#2f7d5a";
const land = () => box(-20, -20, 1120, 1960, "#c9e2ea", 0) + sun(170, 440, .8) + cloud(640 + 8 * T, 400, .8) + layer("M-20 1180Q540 1120 1100 1180V1960H-20Z", "#d9b56a") + layer("M-20 1420Q540 1380 1100 1420V1960H-20Z", "#c79a4e");
const sat = (x, y, s, r = 0) => g(x, y, s, r, cut(p("M-90 -60A96 96 0 0 0 60 90Z", "#e8e8ee"), "big") + line("M-14 16L60 -60", 10, "#7a8090") + el(64, -64, 14, 14, RED) + box(-8, 20, 18, 90, "#7a8090", 2));
const home = (x, y, s, i, k = 1) => g(x, y, s, 0, cut(box(-110, -130, 220, 130, ["#f2e6cc", "#e6b0a0", "#b9d3c0", "#f0d58a"][i % 4], 4), "big") + cut(p("M-134 -130L0 -220L134 -130Z", ["#8a4a3a", "#4a5a78"][i % 2])) + box(-86, -96, 54, 48, "#5a87a8", 4) + box(20, -86, 52, 86, "#6d4527", 4) + (k > .01 ? sat(74, -214, .62 * k, 0) : ""));
const HS = [[480, 1160, .8], [720, 1150, .8], [960, 1170, .8], [560, 1330, 1], [860, 1350, 1]];
const homes = (f = () => 1) => HS.map((a, i) => home(...a, i, f(i))).join("");
// The road sign, with a face when it is a character.
const road = (x, y, s, w, o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0; return g(x, y, s, o.r || 0, cut(box(-190, 100, 26, 700, "#8a8f98", 4)) + cut(box(164, 100, 26, 700, "#8a8f98", 4)) + cut(box(-330, -190, 660, o.who ? 400 : 330, o.c || GN, 26), "big") + `<rect x="-308" y="-168" width="616" height="${o.who ? 356 : 286}" rx="18" fill="none" stroke="#fff" stroke-width="9"/>` + txt(w, 0, o.who ? -62 : 34, o.who ? 104 : 170, "#fff")
  + (o.who ? (o.blink ? line("M-150 20H-60M60 20H150", 12, "#fff") : cut(el(-105, 20, 50, 52, "#fff") + el(105, 20, 50, 52, "#fff")) + el(-105 + 18 * L, 26, 20, 23, INK) + el(105 + 18 * L, 26, 20, 23, INK) + (o.lid ? p("M-157 14A52 54 0 0 1 -53 14Z", o.c || GN) + p("M53 14A52 54 0 0 1 157 14Z", o.c || GN) : "")) + (o.mad ? line("M-160 -50L-60 -24M160 -50L60 -24", 14, INK) : "") + (m > .06 ? cut(el(0, 130, 50, 8 + 36 * m, "#17402e")) : line(`M-46 134Q0 ${o.mad ? 104 : 160} 46 134`, 11, "#fff")) : "")); };
const lady = (o = {}) => person({ who: "P", skin: "#8a5a3c", shirt: "#e8843f", trousers: "#38466a", hat: "bun", hatColor: "#2a1b16", ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), lady({ look: .6, armL: 14, ...o }));
const tv = (x, y, s, on, w = "") => g(x, y, s, 0, line("M-60 -170L-110 -270M60 -170L110 -270", 10, INK) + cut(box(-230, -180, 460, 340, "#6d4527", 26), "big") + box(-196, -148, 392, 270, on ? "#8fd6ec" : "#22242c", 20) + (on ? txt(w, 0, 20, 110, INK) : lite(() => Array.from({ length: 26 }, (_, i) => box(-186 + (i * 67) % 350, -138 + ((i * 97 + Math.floor(T * 20) * 31) % 240), 26, 8, "#767b88", 0)).join(""))));
const side = () => box(-20, -20, 1120, 1960, "#bcd9d2", 0) + cloud(260 + 8 * T, 440, .8) + layer("M-20 1300H1100V1960H-20Z", "#9fb56c");
episode({ no: "131", scenes: [
  [0, (t) => { const f = t > .75; return land() + homes((i) => go(t, .8 + i * .1, .25, back)) + g(740, 700, 1, 0, f ? g(0, 0, [Math.max(.05, go(t, .75, .2, back)) * .84, .84], 0, road(0, 0, 1, "DISH", { c: RED })) : road(0, 0, .84, "CLARK")) + M({ mood: 1, armR: 116, blink: blinkAt(1.5) }); }],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => { const f = t > E.dish; return land() + homes() + g(740, 700, 1, 0, f ? g(0, 0, [Math.max(.05, go(t, E.dish, .2, back)) * .84, .84], 0, road(0, 0, 1, "DISH", { c: RED })) : road(0, 0, .84, "CLARK")) + M({ mood: 1, armR: 112, blink: blinkAt(at("p2", 1.8)) }); }],
  [at("c1", -.35), (t) => side() + road(540, 960, 1.25, "CLARK", { who: "C", mad: 1, r: -4, look: .2, blink: blinkAt(end("c1", .1)) }) + el(230, 640, 26, 18, "#8a6a4a")],
  ask("a2", { look: -.3, lid: .4, brow: .5 }),
  [at("p3", -.2), (t) => land() + homes() + tv(720, 860, .95, 1, "FREE") + tag(740, 500, go(t, E.ten, .2, back), -4, 520, "#3f9a55", "10 YEARS", 112) + M({ mood: 1, armR: 118, blink: blinkAt(at("p3", 1.2)) })],
  [at("c2", -.3), (t) => { const q = ((t - at("c2")) * .55) % 1; return side() + box(-20, 1640, 1120, 150, "#4a4d57", 0) + lite(() => Array.from({ length: 7 }, (_, i) => box(i * 180 - 20, 1708, 100, 14, MUST, 0)).join("")) + road(540, 960, 1.25, "CLARK", { who: "C", lid: 1, r: -4, look: mix(-1, 1, q), blink: 0 }) + g(mix(-200, 1280, q), 1700, .9, 0, car(TEAL)); }],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const v = t > E.two; return land() + homes() + (v ? [0, 1].map((i) => g(610 + i * 290, 1640, .72, 0, person({ who: "", shirt: [TEAL, "#7a4a9a"][i], hat: ["brim", "short"][i], hatColor: ["#5a3a28", "#5a3a28"][i], skin: ["#edc09a", "#d9a27c"][i], mood: 1, armR: i ? 60 : 160, armL: i ? 160 : 60 }))).join("") : "") + tag(740, 560, go(t, E.homes, .2, back), -4, 480, INK, v ? "2 VOTES" : "55 HOMES", v ? 112 : 96) + M({ mood: 1, armR: 104, blink: blinkAt(at("p4", 1.7)) }); }],
  [at("c3", -.3), (t) => side() + road(540, 960, 1.25, "CLARK", { who: "C", mad: 1, r: -6, look: 0, blink: blinkAt(end("c3", .1)) })],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => { const n = t > E.stay; return land() + homes() + (n ? road(740, 700, .84 * go(t, E.stay, .25, back) + .001, "DISH", { c: RED }) : tv(720, 860, .95, t < E.stop, "FREE")) + M({ mood: n ? 1 : -.3, armR: 100, blink: blinkAt(at("p5", 1.6)) }); }],
  [at("c4", -.35), (t) => side() + road(540, 960, 1.25, "CLARK", { who: "C", lid: 1, r: -4, look: .6, blink: blinkAt(end("c4", .1)) }) + g(800, 1690, 1, 40, cut(box(-34, -100, 68, 200, INK, 16), "big") + el(0, -70, 12, 12, RED) + lite(() => [0, 1, 2, 3, 4, 5].map((i) => el(-14 + (i % 2) * 28, -30 + Math.floor(i / 2) * 32, 9, 9, "#fff")).join("")))],
  [at("a5", -.45), (t) => claimForm(t, { no: "131", rows: [["OLD NAME", "Clark"], ["NEW NAME", "Dish"], ["PAID IN", "TV"], ["ENDED", "2015"]], verdict: "WHAT A DISH", ok: true, foot: ["True story.", "Texas, USA, 2005."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    if (a > .5) { const f = t > E.last + 2.6; return side() + g(730, 1240, 1, 0, g(0, 0, [f ? Math.max(.05, go(t, E.last + 2.6, .25, back)) * .82 : .82, .82], 0, road(0, 0, 1, f ? "LUNCH" : "TOWN", { c: f ? "#c98a24" : GN }))) + g(270, 1700, 1.0, 0, adjuster({ look: .8, lid: .1, brow: .9, arm: a > 1.6 && a < 2.9 ? 110 + 20 * Math.sin(t * 14) : 60, blink: blinkAt(E.last + 3.6) })) + note(t, "The free TV ended in 2015.", "It is still called Dish."); }
    return side() + road(340, 1060, .82, "CLARK", { who: "C", look: .8, r: -3, blink: blinkAt(at("c5", 1)) }) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
