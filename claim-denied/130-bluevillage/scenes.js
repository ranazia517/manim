const BG = ["#2f6f9f", "#3a7cad"];
const E = EV;
const tag = (x, y, k, r, w, c, s, size, f = "#fff") => k > .01 ? g(x, y, k, r, cut(box(-w / 2, -size * .85, w, size * 1.7, c, 12), "big") + txt(s, 0, size * .36, size, f)) : "";
const note = (t, a, b) => { const k = go(t, E.last + 1.9, .3, back); return k > .01 ? g(540, mix(2100, 1760, k), 1, 1, cut(box(-460, -120, 920, 240, INK, 10) + txt(a, 0, -28, 54, "#fff") + txt(b, 0, 56, 54, MUST), "big")) : ""; };
const close = (t, o, c = BG) => plain(...c) + g(540, 2010, 1.72, sway(.5), adjuster(o));
const ask = (id, o) => [at(id, -.12), (t) => close(t, { ...o, blink: blinkAt(end(id, .06)) })];

const WH = "#fbf6ea", BL = "#4fa6e0", RF = "#c8683f";
// One house. b is how much of it is blue (0 to 1), from the top down.
const house = (x, y, s, w, h, b, i = 0) => g(x, y, s, 0, cut(box(-w / 2, -h, w, h, b >= 1 ? BL : WH, 4), "big") + (b > 0 && b < 1 ? box(-w / 2 + 4, -h, w - 8, h * b, BL, 4) : "") + cut(p(`M${-w / 2 - 18} ${-h}L0 ${-h - 66}L${w / 2 + 18} ${-h}Z`, RF)) + box(-w / 4 - 20, -h + 34, 40, 50, "#3c4a5c", 4) + box(w / 4 - 20, -h + 34, 40, 50, "#3c4a5c", 4) + box(-22, -76, 44, 76, i % 2 ? "#7a4a2c" : "#2f6f6a", 4));
const church = (x, y, b) => g(x, y, 1, 0, cut(box(-56, -330, 112, 330, b >= 1 ? BL : WH, 4), "big") + (b > 0 && b < 1 ? box(-52, -330, 104, 330 * b, BL, 4) : "") + cut(p("M-72 -330L0 -430L72 -330Z", RF)) + line("M0 -430V-492M-20 -470H20", 9, INK) + el(0, -262, 26, 30, "#3c4a5c") + box(-24, -90, 48, 90, "#7a4a2c", 20));
const HS = [[470, 1130, .8, 200, 190], [980, 1110, .8, 210, 200], [640, 1190, .9, 190, 180], [860, 1210, .95, 220, 200], [500, 1330, 1, 210, 200], [740, 1360, 1.05, 200, 190], [980, 1380, 1, 210, 220]];
const village = (f) => church(750, 1080, f(0)) + HS.map((a, i) => house(...a, f(i + 1), i)).join("");
const land = (c = "#c3e0e8") => box(-20, -20, 1120, 1960, c, 0) + sun(160, 440, .8) + cloud(620 + 8 * T, 420, .8) + layer("M-20 1000L260 720L520 900L800 680L1100 940V1960H-20Z", "#6f9a72") + layer("M-20 1230Q540 1150 1100 1230V1960H-20Z", "#a5b86a");
const mayor = (o = {}) => person({ who: "P", skin: "#d9a27c", shirt: "#c8433a", trousers: "#2f2a3c", hat: "long", hatColor: "#2a1b16", ...o });
const M = (o = {}) => g(200, 1990, 1.14, sway(1.3), mayor({ look: .6, armL: 14, ...o }));
const face = (o = {}) => { const m = o.who ? talk(o.who) : 0, L = o.look || 0, c = o.white ? WH : BL; return cut(box(-330, -330, 660, 760, c, 8), "big") + cut(p("M-390 -330L0 -570L390 -330Z", RF)) + lite(() => [-200, -100, 0, 100, 200].map((a) => line(`M${a} -350l${a * .1} -${120 - Math.abs(a) * .5}`, 8, "#a8502c")).join(""))
  + [-160, 160].map((a) => cut(box(a - 100, -220, 200, 200, "#fff", 6)) + (o.blink ? box(a - 92, -212, 184, 184, "#8a5a34", 2) + line(`M${a - 80} -160H${a + 80}M${a - 80} -120H${a + 80}M${a - 80} -80H${a + 80}`, 8, "#6d4527") : el(a + 34 * L, -112, 42, 50, INK) + el(a + 34 * L + 14, -130, 12, 14, "#fff")) + cut(box(a - 112, -22, 224, 26, "#8a5a34", 4)) + [-60, 0, 60].map((q) => el(a + q, -34, 20, 20, [RED, MUST, PINK][(q + 60) / 60])).join("")).join("")
  + (m > .06 ? cut(box(-70, 90, 140, 60 + 110 * m, "#7a4a2c", 60)) + box(-50, 106, 100, 30 + 90 * m, "#3a2018", 40) : line(`M-70 ${o.sad ? 160 : 120}Q0 ${o.sad ? 100 : 176} 70 ${o.sad ? 160 : 120}`, 14, INK)); };
const F = (o) => g(540, 1010, 1, 0, face({ who: "C", ...o }));
const back1 = () => plain("#e8b85a", "#eec26c");
const folk = (n, y, s = .5) => Array.from({ length: n }, (_, i) => g(420 + i * 125 + (i % 2) * 18, y - 14 * Math.abs(Math.sin(T * 5 + i)), s, 0, person({ who: "", shirt: [MUST, TEAL, "#7a4a9a", "#e8553f", "#3f9a55", "#fff"][i % 6], hat: ["cap", "sailor", "short", "brim", "bun", "cap"][i % 6], hatColor: ["#2a4a8a", "#fff", "#5a3a28", "#c98a3c", "#2a1b16", RED][i % 6], skin: ["#edc09a", "#8a5a3c", "#d9a27c"][i % 3], look: -.4, mood: 1, armL: 60, armR: 120 }))).join("");
episode({ no: "130", scenes: [
  [0, (t) => land() + village((i) => clamp((t - .15 - i * .1) / .45)) + M({ mood: 1, armR: 116, blink: blinkAt(1.3) })],
  ask("a1", { look: .2, lid: .2, brow: .9 }),
  [at("p2", -.2), (t) => land() + village(() => 1) + g(650, 1690, 1.1, 0, cut(box(-80, -110, 160, 150, "#d8d8d8", 14), "big") + el(0, -110, 80, 22, BL) + line("M-80 -110Q0 -230 80 -110", 9, INK)) + g(870, 1690, 1.1, 0, cut(box(-80, -110, 160, 150, "#d8d8d8", 14), "big") + el(0, -110, 80, 22, BL) + line("M-80 -110Q0 -230 80 -110", 9, INK)) + tag(700, 480, go(t, E.film, .2, back), -4, 540, INK, "FILM TEAM", 100) + g(750, 890, 1, 0, t > E.church ? `<circle r="${230 * go(t, E.church, .3, back)}" fill="none" stroke="${RED}" stroke-width="18"/>` : "") + M({ mood: 1, armR: 112, blink: blinkAt(at("p2", 1.8)) })],
  [at("c1", -.35), (t) => back1() + F({ sad: 1, look: .2, blink: blinkAt(end("c1", .1)) })],
  ask("a2", { look: -.3, lid: .4, brow: .5 }),
  [at("p3", -.2), (t) => { const n = Math.min(3, Math.floor((t - at("p3")) / .55)); return land() + village(() => 1) + g(730, 660, 1, 3, cut(box(-210, -190, 420, 400, "#fff", 6), "big") + box(-210, -190, 420, 90, RED, 6) + txt(["JUNE", "JULY", "AUGUST", "SEPTEMBER"][Math.max(0, n)], 0, -122, 64, "#fff") + lite(() => Array.from({ length: 20 }, (_, i) => box(-180 + (i % 5) * 76, -70 + Math.floor(i / 5) * 64, 52, 44, "#dfe6ea", 4)).join(""))) + M({ mood: .6, armR: 100, armL: 60, blink: blinkAt(at("p3", 1.2)) }); }],
  [at("c2", -.3), (t) => back1() + F({ sad: 1, look: Math.sin(t * 5), blink: blinkAt(end("c2", .1)) }) + el(380, 900 + 180 * ((t * .6) % 1), 13, 22, "#2f86c0") + el(700, 890 + 200 * ((t * .6 + .5) % 1), 13, 22, "#2f86c0")],
  ask("a3", { look: 0, lid: .4, brow: .4 }),
  [at("p4", -.2), (t) => { const k = t > E.come - 1.6; return land() + village(() => 1) + (k ? folk(5, mix(1750, 1660, go(t, E.come - 1.6, .4, back)), .56) : g(760, 1560, 1, 0, cut(box(-80, -110, 160, 150, "#d8d8d8", 14), "big") + el(0, -110, 80, 22, "#fff") + line("M-80 -110Q0 -230 80 -110", 9, INK))) + tag(720, 500, go(t, E.many, .2, back), -4, 480, "#2a4a8a", "80,000", 124) + M({ mood: 1, armR: 118, blink: blinkAt(at("p4", 1.7)) }); }],
  [at("c3", -.3), (t) => { const f = [.5, 1.1, 1.6].some((d) => Math.abs(t - at("c3") - d) < .06); return back1() + F({ look: -.3, blink: t > at("c3", 1.5) && t < end("c3", .3) }) + (f ? box(-20, -20, 1120, 1960, "#ffffffb0", 0) : ""); }],
  ask("a4", { look: .3, lid: .4, brow: .4 }),
  [at("p5", -.2), (t) => land() + village(() => 1) + g(740, 1740, 1.1, 0, cut(box(-150, -170, 300, 210, "#c99a5c", 8), "big") + box(-70, -150, 140, 18, INK, 8) + txt("VOTE", 0, -30, 84, INK)) + g(740, mix(1300, 1570, clamp((t - at("p5")) / .7)), t < at("p5", .7) ? 1 : 0, 0, cut(box(-60, -80, 120, 100, BL, 4))) + tag(720, 500, go(t, E.blue, .2, back), -4, 480, "#2f86c0", "BLUE!", 124) + M({ mood: 1, armR: 116, blink: blinkAt(at("p5", 1.6)) })],
  [at("c4", -.35), (t) => box(-20, -20, 1120, 1960, "#5fb2e6", 0) + cloud(240 + 10 * t % 60, 400, .8) + cloud(860, 460, .6) + F({ look: .5, blink: blinkAt(end("c4", .1)) })],
  [at("a5", -.45), (t) => claimForm(t, { no: "130", rows: [["BEFORE", "White"], ["AFTER", "Blue"], ["TOURISTS", "80,000"], ["REPAINT", "No thanks"]], verdict: "TRUE BLUE", ok: true, foot: ["True story.", "Juzcar, Spain, 2011."], bg: BG })],
  [E.ring - .1, (t) => { const a = t - E.last, z = t > at("a6", -.1);
    const room = box(-20, -20, 1120, 1960, "#f1dcae", 0) + cloud(300 + 8 * t, 420, .8) + cloud(840, 560, .5) + layer("M-20 1360H1100V1960H-20Z", "#a5b86a");
    if (a > .5) { const q = clamp((a - 1.2) / 3); return room + house(730, 1590, 1.7, 230, 240, q >= 1 ? 1 : q, 1) + (q > 0 && q < 1 ? g(560 + 60 * Math.sin(t * 9), 1590 - 408 + 408 * q, 1, -20, cut(box(-50, -26, 100, 52, "#3f8fca", 14)) + box(-170, -8, 130, 16, "#8a5a34", 4)) : "") + g(270, 1700, 1.0, 0, adjuster({ look: .8, lid: .1, brow: .9, arm: q > 0 && q < 1 ? 80 + 20 * Math.sin(t * 9) : 110, blink: blinkAt(E.last + 3.6) })) + note(t, "They used 4,000 litres", "of blue paint."); }
    return room + g(300, 1130, .74, 0, face({ who: "C", look: .8, blink: blinkAt(at("c5", 1)) })) + g(820, 1990, 1.14, sway(.7), adjuster({ look: -.7, lid: z ? .5 : .2, brow: z ? .3 : .6, blink: blinkAt(at("c5", .7)) })); }],
] });
