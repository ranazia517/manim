const BG = ["#8a5a3c", "#966646"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const BR = "#b5523a", BD = "#8f3d2a";
const brick = (x, y, s, r = 0) => g(x, y, s, r, cut(box(-70, -34, 140, 68, BR, 6), "big") + lite(() => line("M-50 -14H20M-10 14H46", 6, BD)));
const crate2 = (x, y, s, r = 0) => g(x, y, s, r, cut(box(-120, -90, 240, 180, "#d3a568", 8), "big") + lite(() => line("M-120 -30H120M-120 30H120", 6, "#a97c44")) + box(-62, -58, 124, 70, CREAM, 4) + box(34, -50, 22, 26, RED, 2) + line("M-50 -30H16M-50 -8H4", 6, INK));
const wall = (n, x, y, w = 6) => lite(() => Array.from({ length: n }, (_, i) => { const r = Math.floor(i / w), c = i % w; return box(x + c * 96 + (r % 2 ? 48 : 0), y - r * 52, 92, 48, (i * 7) % 3 ? BR : "#a5472f", 4); }).join(""));
const bank = (x, y, s, k = 1) => g(x, y, [s, s * k], 0, cut(box(-300, -560, 600, 560, BR, 6), "big") + lite(() => Array.from({ length: 40 }, (_, i) => box(-284 + (i % 5) * 118 + (Math.floor(i / 5) % 2 ? 40 : 0), -540 + Math.floor(i / 5) * 68, 66, 12, BD, 3)).join("")) + cut(box(-330, -610, 660, 64, CREAM, 6)) + cut(box(-170, -500, 340, 104, CREAM, 6)) + txt("BANK", 0, -418, 84, INK) + [-200, 200].map((a) => cut(box(a - 60, -340, 120, 150, "#bfe0ea", 6)) + line(`M${a} -340V-190M${a - 60} -265H${a + 60}`, 8, CREAM)).join("") + cut(box(-70, -230, 140, 230, "#4a2f24", 8)) + el(44, -110, 10, 10, MUST));
const town = (c = "#e8d3a8") => box(-20, -20, 1120, 1960, "#bfdbe0", 0) + sun(900, 420, .8) + cloud(260 + 8 * T, 420, .8) + layer("M-20 1010L240 830L460 980L720 800L1100 1000V1960H-20Z", "#d08a5c") + layer("M-20 1400H1100V1960H-20Z", c);
HATS.post = (c) => box(-92, -84, 184, 46, c, 10) + box(-104, -46, 208, 16, INK, 6);
const boss = (o = {}) => person({ who: "P", skin: "#d9a27c", shirt: "#3f7a5c", trousers: "#38302c", hat: "brim", hatColor: "#5a3a28", ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), boss({ look: .6, armL: 14, ...o }));
const po = (o = {}) => person({ who: "C", skin: "#edc09a", shirt: "#3b5fa0", trousers: "#2a3a5c", hat: "cap", hatColor: "#2a3a5c", mood: -1, ...o });
const office = () => plain("#5b7ea8", "#6688b2") + g(540, 420, 1, 0, cut(box(-330, -80, 660, 160, CREAM, 10), "big") + txt("POST OFFICE", 0, 28, 88, INK));
const pile = (n, x, y, s = .8) => Array.from({ length: n }, (_, i) => crate2(x + (i % 3) * 205 * s * 1.2 + (Math.floor(i / 3) % 2 ? 40 : 0), y - Math.floor(i / 3) * 186 * s, s, ((i * 37) % 7) - 3)).join("");
episode({ no: "129", scenes: [
  [0, (t) => { const k = go(t, .15, .4, back); return town() + g(740, 1420, 1, 3 * Math.sin(t * 5), bank(0, 0, .82 * (.4 + .6 * k)) + g(150, -430, k + .001, 8, cut(box(-80, -96, 160, 192, CREAM, 4), "big") + box(-62, -78, 124, 156, RED, 2) + txt("7c", 0, 28, 80, "#fff"))) + M({ mood: 1, armR: 116, blink: blinkAt(1.3) }); }],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => { const n = clamp((t - at("p2", -.1)) * 2.6, 0, 5); return town() + g(780, 1330, 1, 0, cut(box(-130, -330, 260, 420, RED, 40), "big") + box(-90, -230, 180, 34, INK, 8) + txt("POST", 0, -110, 74, "#fff")) + Array.from({ length: 5 }, (_, i) => { const q = clamp(n - i); return q > 0 && q < 1 ? brick(mix(420, 780, q), 1110 - 260 * Math.sin(q * 3), .9 - .3 * q, q * 200) : ""; }).join("") + tag(740, 560, go(t, E.cheap, .2, back), -4, 480, "#3f9a55", "CHEAPER!", 104) + M({ mood: 1, armR: 112, blink: blinkAt(at("p2", 1.8)) }); }],
  [at("c1", -.35), (t) => office() + g(540, 1950, 1.2, 3 + sway(1), po({ look: 0, armL: 60, armR: 60, blink: blinkAt(end("c1", .1)) })) + crate2(540, 1690, 1.25, sway(2))],
  ask("a2", { look: -.3, lid: .4, brow: .5 }),
  [at("p3", -.2), (t) => town() + wall(Math.floor(clamp((t - at("p3", -.1)) * 26, 0, 72)), 440, 1380, 6) + tag(740, 560, go(t, E.many, .2, back), -4, 480, "#8f3d2a", "80,000", 124) + M({ mood: 1, armR: 118, blink: blinkAt(at("p3", 1.2)) }) + (t > E.ten ? crate2(860, 1690, go(t, E.ten, .2, back) * .9 + .001, -3) : "")],
  [at("c2", -.3), (t) => office() + pile(9, 160, 1400, 1.1) + g(540, 1930, 1.12, sway(.8), po({ look: .2, armR: 118, blink: blinkAt(end("c2", .1)) })) + g(850, 1210, 1, 8 + sway(3), cut(box(-90, -60, 180, 120, "#fff", 4), "big") + box(-76, -46, 80, 92, "#8fd0e0", 2) + line("M20 -20H76M20 4H76M20 28H60", 7, INK))],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const k = t > E.late, q = go(t, E.late, .5); return town() + bank(760, 1440, .62 * (k ? go(t, E.late, .3, back) : 0) + .001) + g(720, mix(900, 720, q), mix(1, .72, q), -3, cut(box(-250, -230, 500, 460, CREAM, 6), "big") + txt("NEW RULE", 0, -120, 84, RED) + txt("200 pounds", 0, 10, 76, INK) + txt("a day", 0, 110, 76, INK)) + (k ? tag(720, 720, go(t, E.late, .2, back), -10, 480, RED, "TOO LATE", 100) : "") + M({ mood: 1, armR: k ? 118 : 60, blink: blinkAt(at("p4", 1.7)) }); }],
  [at("c3", -.3), (t) => office() + pile(12, 150, 1480, 1.1) + g(540, 1930, 1.12, sway(.8), po({ look: 0, armL: 90, armR: 90, blink: blinkAt(end("c3", .1)) }))],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => town() + bank(740, 1420, .92) + tag(720, 560, go(t, E.utah, .2, back), -4, 380, "#2a4a8a", "UTAH", 118) + M({ mood: 1, armR: 100, blink: blinkAt(at("p5", 1.6)) })],
  [at("c4", -.35), (t) => town() + bank(700, 1440, .95) + g(700, 640, 1, -6, cut(box(-190, -60, 380, 120, "#fff", 8), "big") + txt("RETURN", 0, 32, 90, RED)) + g(290, 1930, 1.12, sway(1), po({ look: .5, armL: 14, armR: 30, blink: blinkAt(end("c4", .1)) }))],
  [at("a5", -.45), (t) => claimForm(t, { no: "129", rows: [["PARCEL", "A bank"], ["PIECES", "80,000"], ["ROUTE", "400 miles"], ["POSTMAN", "Tired"]], verdict: "HEAVY MAIL", ok: true, foot: ["True story.", "Vernal, Utah, 1916."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    const room = box(-20, -20, 1120, 1960, "#cfe0c8", 0) + cloud(300 + 8 * t, 420, .8) + cloud(840, 560, .5) + layer("M-20 1360H1100V1960H-20Z", "#8fb56a");
    if (a > .5) { const n = clamp((a - .9) * 1.6, 0, 6); return room + g(700, 1560, 1, 0, Array.from({ length: Math.floor(n) }, (_, i) => box(-120 + (i % 2) * 124, -56 - Math.floor(i / 2) * 60, 120, 56, BR, 5)).join("") + (n > 5.9 ? g(0, -176, go(t, E.last + 4.7, .25, back) + .001, 0, cut(p("M-160 0L0 -130L160 0Z", TEAL), "big")) + box(-26, -70, 52, 70, "#4a2f24", 4) : "")) + g(290, 1700, 1.0, 0, adjuster({ look: .8, lid: .1, brow: .9, arm: n < 5.9 ? 60 + 40 * Math.sin(t * 9) : 110, blink: blinkAt(E.last + 3.6) })) + note(t, "It is called the", "Parcel Post Bank."); }
    return room + g(290, 1930, 1.12, sway(1), po({ look: .7, mood: 0, armL: 14, armR: 40, blink: blinkAt(at("c5", 1)) })) + crate2(560, 1330, .95, sway(2)) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
