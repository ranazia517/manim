"""Age 3: the pictures of lessons 3.6 to 3.10."""
from kidkit import page

page("3.6-same-and-different", r"""
const R = room(); op(R.window, 0); const A = G(), basket = put(G(A), 470, 985), noor = kid("noor"), BK = G(A);
const socks = [[C.red, ""], [C.blue, "dots"], [C.green, "stripes"], [C.gold, "star", C.red], [C.red, ""], [C.blue, "dots"]].map(([c, m, i]) => P.sock(BK, c, m, i)); const front = put(G(A), 470, 985);
shape("M-110 -150H110L90 0H-90Z", "#a9743c", basket); shape("M-118 -120H118L95 0H-95Z", "#d9a55c", front, { stroke: C.dark, "stroke-width": 7 }); for (const y of [-85, -50]) ln(`M${-112 - y * 0.02} ${y}H${112}`, C.dark, 5, front);
const B = G(), pp = pip(B), s1 = P.sock(B, C.green, "stripes"), s2 = P.sock(B, C.gold, "star", C.red), D = G(), four = [C.red, C.red, C.blue, C.red].map((c) => P.sock(D, c)), rg = ring(), F = G(), feet = [-190, 190].map((x) => { const f = G(F); box(x - 46, -400, 92, 880, "#c98f63", f, 40); return put(P.sock(F, C.blue, "dots"), x + 12, 560, 1.7); }), st = stars();
film("Same and different", (t) => {
  R.go(); const a = t < at("pip") - 0.4, b = !a && t < at("odd") - 0.4, d = !a && !b && t < at("you") - 0.4; op(A, a ? 1 : 0); op(B, b ? 1 : 0); op(D, d ? 1 : 0);
  const e = t >= at("you") - 0.4; op(F, e ? 1 : 0); if (e) put(F, 1050, -600 * (1 - go("you-0.4", 0.6)));
  noor.pose({ x: b ? 330 : 250, y: 1000, s: 1.6, look: [0.8, b ? 0 : -0.4], rh: t > at("bye") ? wave(1) : during("red:find", 0, 2) || during("dots:where", 0, 2) || during("odd") ? [104, -180] : undefined, mood: during("found") || during("found2") || during("odd2") || t > at("bye") ? "open" : during("red") || during("dots") || during("odd") ? "hmm" : "smile", up: hop("found", 40) + hop("found2", 40) + hop("odd2", 50) });
  // Each sock lies on the rug, comes up when it is its turn, and goes into the basket.
  if (a) socks.forEach((s, i) => {
    const up = ["red-0.2", "dots-0.2", "two:one-0.2", "two:one#2-0.2", "found-0.1", "found2-0.1"][i], right = i > 2, down = ["dots-0.6", "two-0.6", null, null, "dots-0.6", "two-0.6"][i];
    const k = go(up, 0.6), q = down ? go(down, 0.7) : 0, p = pop("bask+" + 0.1 * i, 0.5), x0 = 700 + 205 * i, y0 = 885 + (i % 2) * 40; let x = x0 + ((right ? 1230 : 880) - x0) * k, y = y0 + (390 - y0) * k, z = 1 + 0.9 * k;
    x += (470 - x) * q; y += (880 - y) * q - 500 * q * (1 - q); z += (0.7 - z) * q; const no = i === 2 || i === 3 ? shake("diff:not", 24, 1, 4) : 0, yes = (i === 0 || i === 4 ? hop("found+0.6", 40) + hop("found:same", 40) : 0) + (i === 1 || i === 5 ? hop("found2+0.6", 40) + hop("found2:same", 40) : 0);
    put(s, x + no, y + yes * (1 - q), z * p + 0.001, (1 - k) * [-14, 10, -6, 12, -10, 8][i]); op(s, q > 0.97 ? 0 : 1); });
  st.burst("found+0.5", 1060, 390, 420); if (t > at("found2")) st.burst("found2+0.5", 1060, 390, 420);
  if (b) { const j = hop("pip", 80) + hop("like", 80), h = t > at("pip:socks") - 0.2 ? 0 : 0; pp.pose({ x: 1060, y: 800 + j, s: 4.6, talk: during("pip") || during("like"), look: [during("pipd") || during("no") ? 0 : 0.2, during("pipd") || during("no") ? 0.9 : 0], flap: during("like", 0, 0.4) }); const w = during("no:green", 0, 0) ? 0 : 0; put(s1, 1060 - 56, 876 + j, 1.2 + 0.15 * show("no:green", "no:yellow", 0.2)); put(s2, 1060 + 100, 876 + j, 1.2 + 0.15 * show("no:yellow", "no:they", 0.2)); }
  if (d) { four.forEach((s, i) => put(s, 640 + 300 * i, 480 + (i === 2 ? hop("odd2", 90) + hop("odd2+0.6", 60) : 0), 1.8 * pop("odd-0.3", 0.4) + 0.001)); rg.show(1240, 495, 165, 235, go("odd2", 0.6)); if (t > at("odd2")) st.burst("odd2", 1240, 480, 420); } else rg.show(0, 0, 0, 0, 0);
});
""")

page("3.7-round-and-pointy", r"""
const R = room(); op(R.window, 0); const sheet = box(520, 60, 980, 800, C.cream, "art", 26, { stroke: C.wood, "stroke-width": 16 });
const CX = 1010, CY = 450, CIR = "M1010 240a210 210 0 1 1 -.1 0Z", SQ = "M815 255H1205V645H815Z", TR = "M1010 230L1250 640H770Z", cor = { s: [[815, 255], [1205, 255], [1205, 645], [815, 645]], t: [[1010, 230], [1250, 640], [770, 640]] };
const fills = [["#f6b6a8", C.red, CIR], ["#a9c8ea", C.blue, SQ], ["#f9dc95", "#d9930f", TR]].map(([f, c, d]) => { const g = G(); g.f = shape(d, f, g); g.o = shape(d, "none", g, { stroke: c, "stroke-width": 16, pathLength: 1, "stroke-dasharray": "1.001" }); return g; });
fills[2].after(fills[0]); const obj = [P.ball(undefined, C.blue, 200), G(), G()]; box(-186, -186, 372, 372, "#b9783a", obj[1], 16); box(-160, -160, 320, 320, "#f0cf96", obj[1], 14); for (let i = 0; i < 9; i++) dot(-110 + ((i * 97) % 230), -110 + ((i * 61) % 220), 7, "#ddb273", obj[1]);
shape("M0 -208L226 184H-226Z", "#c4452f", obj[2]); for (let i = 1; i < 6; i++) { const y = -208 + i * 65, w = (i * 65) * 0.576; ln(`M${-w} ${y}H${w}`, "#9c3220", 7, obj[2]); for (let x = -Math.floor(w / 60) * 60 + (i % 2) * 30; x < w - 10; x += 60) ln(`M${x} ${y}V${Math.min(184, y + 65)}`, "#9c3220", 5, obj[2]); }
const pen = G(); shape("M0 0L16 -40L46 -24Z", "#f3d3a5", pen); shape("M0 0L6 -15L17 -9Z", C.ink, pen); shape("M16 -40L46 -24L122 -166L92 -182Z", C.green, pen); shape("M92 -182L122 -166L132 -186L102 -202Z", C.pink, pen);
const marks = Array.from({ length: 4 }, () => badge(0, 0, 40)), air = ln("", C.red, 18), plate = G(); dot(0, 0, 190, C.white, plate, { stroke: C.blue, "stroke-width": 16 }); dot(0, 0, 120, "none", plate, { stroke: "#cfd8e2", "stroke-width": 8 }); const q1 = dot(0, 0, 80, "#f6b6a8", "art", { stroke: C.red, "stroke-width": 12 }), q2 = shape("M0 -85L95 75H-95Z", "#f9dc95", "art", { stroke: "#d9930f", "stroke-width": 12 }), rg = ring(), noor = kid("noor"), pp = pip(), st = stars();
film("Round things, pointy things", (t) => {
  R.go(); const airing = during("air", 0.4, 1.9), poke = t > at("pip") - 0.5 && t < at("quiz") - 0.4, quiz = t >= at("quiz") - 0.4 && t < at("house") - 0.4, house = t >= at("house") - 0.4;
  const ST = [["ball", "circle"], ["toast", "square"], ["roof", "tri"]], cur = t < at("toast") - 0.4 ? 0 : t < at("roof") - 0.4 ? 1 : 2, early = t < at("air") - 0.4; let pk = 0;
  fills.forEach((g, i) => { const [o, w] = ST[i], on = early && cur === i, k = clamp((t - at(o + ".end") + 0.5) / 1.8), here = on || (poke && (i === 2 || (i === 0 && t > at("poke:circle") - 0.3))); let x = 0, y = 0, z = 1;
    if (house) { const m = ["house:circle", "house:square", "house:triangle"][i], p = pop(m, 0.4); [x, y, z] = i === 1 ? [CX, 660, 0.85] : i === 2 ? [CX, 299, 0.95] : [CX, 660, 0.32]; op(g, p > 0 ? 1 : 0); z *= Math.max(p, 0.001); put(g, x - CX * z, y - (i === 2 ? 435 : 450) * z, z); set(g.o, { "stroke-dashoffset": 0 }); op(g.f, 1); return; }
    if (poke) { const z2 = 0.8; put(g, (i === 2 ? 790 : 1260) - CX * z2, 500 - CY * z2, z2); set(g.o, { "stroke-dashoffset": 0 }); op(g.f, 1); op(g, here ? (i === 0 ? go("poke:circle-0.3", 0.3) : 1) : 0); return; }
    op(g, here ? 1 : 0); put(g, 0, 0); if (!on) return; set(g.o, { "stroke-dashoffset": 1 - k }); op(g.f, go(w, 0.4)); pk = k; const pt = g.o.getPointAtLength(g.o.getTotalLength() * k); put(pen, pt.x, pt.y); });
  op(pen, early && pk > 0 && pk < 1 ? 1 : 0); obj.forEach((o, i) => { const k = pop(ST[i][0] + "-0.1", 0.4), off = go(ST[i][1], 0.6); op(o, early && cur === i && off < 1 ? 1 : 0); put(o, CX, (i === 2 ? 440 : CY) - 800 * off, Math.max(0.001, k)); });
  // Corners are counted one by one, and pointed out again when Pip has met one.
  marks.forEach((m, i) => { const sq = cur === 1, ws = ["one", "two", "three", "four"][i], c = sq ? cor.s[i] : cor.t[i]; let k = 0, x = 0, y = 0; if (early && cur > 0 && c && t > at(sq ? "square" : "tri")) { k = pop((sq ? "square:" : "tri:") + ws, 0.35); [x, y] = c; } m.show(i + 1, k, sq ? C.blue : "#d9930f"); put(m, x, y, Math.max(0.001, k)); });
  const u = clamp((t - at("air:round")) / 0.9) ; const ph = Math.max(0, t - at("air")) * 3.2 - 1.57, rh = [92 + 46 * Math.cos(ph), -262 + 46 * Math.sin(ph)];
  if (airing) { noor.pose({ x: 930, y: 1010, s: 2.3, look: [0.6 + 0.3 * Math.cos(ph), -0.5 + 0.3 * Math.sin(ph)], rh, mood: "open" }); const n = 40, sw = Math.min(6.28, Math.max(0, t - at("air")) * 3.2), pts = Array.from({ length: n + 1 }, (_, i) => noor.out([92 + 46 * Math.cos(ph - sw * (i / n)), -262 + 46 * Math.sin(ph - sw * (i / n))])); set(air, { d: "M" + pts.map((p) => p.join(" ")).join("L") }); }
  else noor.pose({ x: 270, y: 1000, s: 1.6, look: [0.8, -0.4], rh: t > at("bye") ? wave(1) : during("ball") || during("toast") || during("roof") ? [100, -190] : undefined, mood: during("circle") || during("square") || during("tri") || during("ans") || during("home") || t > at("bye") ? "open" : during("pip", 0, 0.5) ? "oh" : "smile", up: hop("home", 60) + hop("ans", 40) });
  op(air, airing && t > at("air") ? 1 : 0);
  if (poke) { const h = hop("pip", 170, 0.7) + hop("pip+0.8", 50); pp.pose({ x: 790, y: 330 + h, s: 1.6, talk: during("pip"), flap: during("pip", 0, 0.3), look: [0.2, 0.8] }); } else pp.pose({ x: 1690, y: 1000, s: 1.7, look: [-0.8, -0.4], up: hop("home", 90) + hop("circle", 50) + hop("ans", 60) });
  op(plate, quiz ? pop("quiz-0.3", 0.4) : 0); put(plate, CX, 310, Math.max(0.001, pop("quiz-0.3", 0.4))); for (const [e, m, x] of [[q1, "quiz:circle", 800], [q2, "quiz:triangle", 1220]]) { op(e, quiz && t > at(m) ? 1 : 0); put(e, x, 700, Math.max(0.001, pop(m, 0.4)) * (e === q2 && t > at("ans") ? 0.85 : 1)); }
  if (poke) { const k = show("poke", "poke:a", 0.2) * (0.5 + 0.5 * Math.sin(t * 9)); rg.show(790, 322, 46 + 14 * k, 46 + 14 * k, t > at("poke") && t < at("poke:a") ? 1 : 0); } else rg.show(800, 700, 118, 118, quiz ? go("ans", 0.6) : 0);
  st.burst("home", CX, 460, 480); if (t < at("home") && t > at("ans")) st.burst("ans", 800, 700, 300);
});
""")

page("3.8-rolls-or-slides", r"""
const M = meadow(), A = G(), TX = 520, TY = 500, BX = 1250, BY = 890, ang = Math.atan2(BY - TY, BX - TX), LEN = Math.hypot(BX - TX, BY - TY); shape(`M${TX - 90} ${TY}H${TX}L${BX} ${BY}H${TX - 90}Z`, C.wood, A, { stroke: C.dark, "stroke-width": 10 }); ln(`M${TX - 30} ${TY + 90}V${BY - 50}M${TX + 100} ${TY + 160}V${BY - 50}M${TX + 240} ${TY + 230}V${BY - 50}`, "#b67a30", 12, A);
const crate = (p) => { const g = G(p); box(-60, -112, 120, 112, "#e2b06a", g, 8, { stroke: C.dark, "stroke-width": 7 }); box(-60, -72, 120, 20, C.red, g, 0); box(-11, -112, 22, 112, C.red, g, 0); return g; }, book = (p) => { const g = G(p); box(-85, -46, 170, 46, C.blue, g, 6); box(-78, -36, 163, 26, C.cream, g, 3); ln("M-78 -23H80", "#cdbf9f", 3, g); return g; };
const it = [P.ball(A, C.blue, 58), crate(A), P.orange(A, 56), book(A)], sh = [P.ball(A, C.blue, 95), G(A)], cr2 = put(crate(sh[1]), 0, 0, 1.5), arr = ln("", C.red, 14, A), arr2 = shape("", C.red, A), sami = kid("sami"), noor = kid("noor"), pp = pip(), st = stars();
// Where a thing is after it has gone d along the ramp and the grass; h is the height of its middle above the ground it touches.
const on = (d, h) => { const k = clamp((d - LEN + 60) / 120), a = ang * (1 - k), [x, y] = d < LEN ? [TX + d * Math.cos(ang), TY + d * Math.sin(ang)] : [BX + d - LEN, BY]; return [x + h * Math.sin(a), y - h * Math.cos(a), (a * 180) / Math.PI]; };
const run = (ref, acc, far) => { const T0 = at(ref), s = LEN - 60, t1 = Math.sqrt((2 * s) / acc), v = acc * t1, q = T - T0; if (q <= 0) return 60; if (q < t1) return 60 + 0.5 * acc * q * q; const t2 = (2 * far) / v, u = Math.min(1, (q - t1) / t2); return LEN + far * (2 * u - u * u); }; let T = 0;
film("It rolls or it slides", (t) => {
  T = t; M.go(); const arms = t > at("arms") - 0.4 && t < at("pip") - 0.4, end = t > at("you") - 0.4; op(A, arms ? 0 : 1);
  const S = [["ball-0.2", "roll", 620, 240, "box-0.4"], ["box-0.2", "slide", 330, 150, "why-0.3"], ["pip:orange-0.3", "orange", 620, 230, "book-0.4"], ["book-0.2", "bslide", 330, 140, "bye+9"]];
  it.forEach((e, i) => { const [a, g, acc, far, z] = S[i], d = run(g, acc, far), k = pop(a, 0.4) * (1 - go(z, 0.3)), round = i % 2 === 0, [x, y, q] = on(d, round ? 58 : 0); op(e, k > 0.01 ? 1 : 0); put(e, x, y, Math.max(0.001, k), round ? ((d - 60) / 58) * 57.3 : q); });
  const w = show("why-0.1", "why.end+0.8", 0.3); op(sh[0], w); op(sh[1], w * go("why:box-0.3", 0.3)); put(sh[0], 1080, 300, 1, during("why") ? (t - at("why")) * 160 : 0); const sl = 60 * Math.sin((t - at("why:box")) * 2.4); put(sh[1], 1530 + sl, 400);
  op(arr, w); set(arr, { d: "M950 210A160 160 0 0 1 1220 230M1220 230L1226 176M1220 230L1168 218" }); op(arr2, w * go("why:slides", 0.2)); set(arr2, { d: "M1440 440H1580V424L1630 452L1580 480V464H1440Z" });
  if (arms) { const s = go("arms:slide-0.1", 0.7), f = (t - at("arms")) * 9, L = (o) => { const q = f + o; return [16 * Math.cos(q), -128 + 20 * Math.sin(q)]; }, l = L(0), r = L(3.14); const lh = [l[0] + s * 88, l[1] * (1 - s) - 105 * s], rh = [r[0] + s * 108, r[1] * (1 - s) - 92 * s]; for (const [k, x] of [[noor, 660], [sami, 1260]]) k.pose({ x, y: 990, s: 2.2, lh, rh, mood: "open", lean: 7 * s }); pp.pose({ x: 960, y: 990, s: 1.5, up: hop("arms", 60) }); }
  else { const let_ = ["roll", "slide", "orange", "bslide"].some((r) => t > at(r) - 0.6 && t < at(r) + 0.3), hold = ["ball", "box", "guess", "book"].some((r) => t > at(r) - 0.2 && t < at(r + ".end") + 1.4);
    sami.pose({ x: 310, y: 990, s: 1.75, look: [0.9, 0.2], rh: t > at("bye") ? wave(1) : hold && !let_ ? [110, -262] : let_ ? [132, -240] : undefined, mood: ["roll", "slide", "orange", "bslide"].some((r) => during(r)) || end ? "open" : during("ball") || during("box") || during("guess") || during("book") ? "hmm" : "smile", up: hop("roll:rolls", 40) + hop("orange", 40) }); noor.pose({ x: 1790, y: 990, s: 1.4, look: [-0.9, 0], lh: t > at("bye") ? wave(-1) : undefined, mood: ["roll", "slide", "orange", "bslide"].some((r) => during(r)) ? "open" : "smile" });
    pp.pose({ x: 1640, y: 1030, s: 1.35, look: [-0.8, -0.2], talk: during("pip"), up: hop("pip", 60) + hop("orange", 90), flap: during("pip", 0, 0.2) }); }
  st.burst("roll:rolls", 1100, 420, 420); if (t > at("orange")) st.burst("orange+1.2", 1100, 420, 420); if (t > at("you")) st.burst("you", 1100, 420, 420);
});
""")

page("3.9-up-down-in-under", r"""
const R = room(), A = G(), back = G(A), cat = P.kitten(A), tail = ln("", "#e8913a", 26, A), bx = G(A), lid = G(A), sami = kid("sami", A);
shape("M-196 -190H196L180 -130H-180Z", "#8f5f2c", back); shape("M-210 -200H210V0H-210Z", "#d9a55c", bx, { stroke: "#a9743c", "stroke-width": 8 }); box(-34, -200, 68, 200, "#e9c48a", bx, 0); box(-232, -26, 464, 30, "#c98f45", lid, 6);
const B = G(), noor2 = kid("noor", B), sami2 = kid("sami", B);
const D = G(); box(330, 560, 26, 380, C.dark, D, 6); shape("M270 560L300 420H386L416 560Z", C.gold, D); const pp = pip(D); box(760, 560, 620, 34, C.wood, D, 10); box(790, 594, 34, 380, C.dark, D, 6); box(1316, 594, 34, 380, C.dark, D, 6); const cup = put(P.cup(D, C.red), 900, 560, 1.1), bk = G(D); box(1060, 516, 190, 44, C.blue, bk, 6); box(1090, 476, 150, 40, C.green, bk, 6); const ball = put(P.ball(D, C.red, 54), 560, 930); const rg = ring(D);
const E = G(), chair = G(E), ted = P.teddy(E), seat = G(E); box(770, 250, 34, 660, C.dark, chair, 10); box(1130, 250, 34, 660, C.dark, chair, 10); box(770, 270, 394, 60, C.wood, chair, 14); box(770, 380, 394, 60, C.wood, chair, 14); box(740, 620, 454, 44, C.wood, seat, 14); const noor = kid("noor", E), st = stars();
film("Up, down, in, under", (t) => {
  R.go(); const b = t > at("arms") - 0.4 && t < at("where") - 0.4, d = t >= at("pip") - 0.4 && t < at("you") - 0.4, e = t >= at("you") - 0.4, a = !b && !d && !e; op(A, a ? 1 : 0); op(B, b ? 1 : 0); op(D, d ? 1 : 0); op(E, e ? 1 : 0); op(R.window, d ? 0 : 1);
  if (a) { const S = 1.45, FX = 1040, FY = 960, u = go("up:jumps", 0.6), dn = go("down:jumps", 0.6), inn = go("in", 0.6), un = go("under-0.3", 0.7), w = t > at("where") - 0.4, tl = go("tail:in-0.1", 0.35), open = go("down.end", 0.5);
    const arc = (k, h) => -4 * h * k * (1 - k); let x = 640, y = FY, z = S; x += (FX - x) * u; y += (FY - 218 - y) * u + arc(u, 130); x += (1430 - x) * dn; y += (FY - y) * dn + arc(dn, 90); x += (FX - x) * inn; y += (FY - 80 - y) * inn + arc(inn, 330); x += (FX + 30 - x) * un; y += (FY - y) * un; if (w) { x = FX; y = FY + 110 - 190 * tl; z = S; }
    const behind = w || (inn > 0.55 && un < 0.4); A.insertBefore(cat, behind ? bx : sami); put(cat, x, y, z); op(cat, w && tl <= 0 ? 0 : 1); cat.go(during("where") ? 0 : 0.3 * Math.sin(t)); put(back, FX, FY); op(back, open > 0 && (un < 0.5 || w) ? 1 : 0);
    // For "under" Sami holds one side of the box up, turned over.
    if (un > 0 && !w) { const q = 42 * un; const r = (q * Math.PI) / 180; put(bx, FX + 210 - 210 * Math.cos(r) + 0, FY - 210 * Math.sin(r), 1, q); } else put(bx, FX, FY);
    put(lid, FX + 330 * open, FY - 196 + 190 * open - 300 * open * (1 - open), 1, 0); op(lid, 1 - open);
    op(tail, w && t < at("tail:in") ? 1 : 0); const s = 26 * Math.sin(t * 5); set(tail, { d: `M${FX - 40} ${FY - 180}Q${FX - 70} ${FY - 270} ${FX - 30 + s} ${FY - 330}` });
    const lift = un > 0 && !w; sami.pose({ x: 340 + 420 * (lift ? un : 0), y: 985, s: 1.65, look: [0.9, 0], rh: lift && un > 0.6 ? [104, -226] : during("where") ? [66, -250] : undefined, mood: during("where") ? "hmm" : during("tail") || during("up") || during("in") ? "open" : "smile" }); }
  if (b) { const up = go("arms:up-0.1", 0.4) * (1 - go("arms2-0.1", 0.6)), lo = go("arms2-0.1", 0.7), f = 14 * Math.sin(t * 8) * up, H = (s) => [s * (70 - 4 * up), -84 - 180 * up + 40 * lo + s * f * 0.4]; for (const [k, x] of [[noor2, 660], [sami2, 1260]]) k.pose({ x, y: 1000 - 40 * up * Math.abs(Math.sin(t * 4)), s: 2.1 - 0.3 * lo, lh: H(-1), rh: H(1), mood: up > 0.3 ? "open" : "smile", look: [0, up ? -0.8 : 0.8 * lo] }); }
  if (d) { const talk = during("pip") || during("pip2"), hid = go("pip.end", 0.6), out = go("pip2", 0.5); pp.pose({ x: 640 + 480 * hid, y: 1010 - 50 * hid - 260 * hid * (1 - hid), s: 1.8 - 0.2 * hid, talk, flap: (hid > 0 && hid < 1) || during("pip2", 0, 0.4), look: [0.2, 0], up: hop("pip", 60) + hop("pip2", 50) }); rg.show(1120, 890, 175, 165, go("found", 0.6)); }
  if (e) { const c = go("you:chair-0.2", 0.6), un = go("you:under-0.2", 0.8), x = 1500 - 533 * c, y = 960 - 340 * c - 260 * c * (1 - c); ted.go({ up: during("you", 0, 1) ? 0.4 : 0 }); put(ted, x + 520 * un * (1 - un) * 2, y + 330 * un, 0.98); noor.pose({ x: 420, y: 985, s: 1.8, look: [0.8, 0], rh: t > at("bye") ? wave(1) : undefined, mood: "open" }); }
  st.burst("tail:in", 1040, 620, 420); if (t > at("found")) st.burst("found", 1120, 800, 420);
});
""")

page("3.10-float-or-sink", r"""
const M = meadow(), A = G(); box(420, 930, 1080, 36, C.wood, A, 10); box(480, 960, 40, 120, C.dark, A, 0); box(1400, 960, 40, 120, C.dark, A, 0);
const top = 520, L0 = 600, R0 = 1320, bot = 915; shape(`M${L0} ${top}H${R0}V${bot}H${L0}Z`, "#8fcbe6", A); const things = [P.leaf(A), P.stone(A), P.spoon(A), P.apple(A)], water = shape("", "#6db6da", A, { opacity: 0.38 }); ln(`M${L0} ${top - 90}V${bot - 20}Q${L0} ${bot} ${L0 + 20} ${bot}H${R0 - 20}Q${R0} ${bot} ${R0} ${bot - 20}V${top - 90}`, C.white, 16, A); ln(`M${L0 + 34} ${top + 40}V${bot - 90}`, C.white, 9, A, { opacity: 0.6 });
const drops = Array.from({ length: 12 }, () => dot(0, 0, 11, "#8fcbe6", A)), bub = Array.from({ length: 6 }, () => dot(0, 0, 10, "none", A, { stroke: C.white, "stroke-width": 4 })), rg = ring(A), noor = kid("noor", A), pp = pip(A);
const B = G(), wl = ln("", C.blue, 14, B, { opacity: 0.5 }), n2 = kid("noor", B), s2 = kid("sami", B), D = G(), mum = kid("mum", D), n3 = kid("sami", D), tb = G(D); box(-300, 0, 600, 30, C.wood, tb, 8); box(-260, 30, 34, 300, C.dark, tb, 0); box(226, 30, 34, 300, C.dark, tb, 0); shape("M-150 -110H150L110 0H-110Z", C.blue, tb); oval(0, -110, 150, 26, "#8fcbe6", tb); const lf = P.leaf(tb), st = stars();
film("Splash: float or sink?", (t) => {
  M.go(); const b = t > at("hands") - 0.4 && t < at("apple") - 0.4, d = t > at("you") - 0.4; op(A, b || d ? 0 : 1); op(B, b ? 1 : 0); op(D, d ? 1 : 0); let hit = -9, hx = 0, sinkAt = -9;
  // [comes in, let go, how low it ends, seconds to get there]
  const Q = [["leaf:leaf-0.2", "fl-0.45", 0, 740, 1.5], ["stone:stone-0.2", "sk-0.45", 1, 820, 1.6], ["spoon:spoon-0.2", "sk2-0.45", 1, 1060, 1.5], ["apple:apple-0.2", "sur-0.45", 0, 1210, 1.7]];
  things.forEach((e, i) => { const [a, g, sink, x1, z] = Q[i], k = pop(a, 0.4), go1 = at(g), q = t - go1, S = [top - 6, bot - 52, bot - 44, top + 26][i]; op(e, k > 0 ? 1 : 0); let x = 960 + (x1 - 960) * clamp(q / 0.3), y = 270, r = 0; const f = q / 0.45;
    if (f >= 1) { const u = q - 0.45; if (sink) { const s = clamp(u / 1.5); y = top + (S - top) * s; x = x1 + 24 * Math.sin(u * 4) * (1 - s); r = i === 2 ? -36 * (1 - s) * Math.cos(u * 3) : 20 * (1 - s) * Math.sin(u * 4); if (u < 1.5) { sinkAt = u; hx = x1; } } else { y = S + 95 * Math.exp(-2.2 * u) * Math.sin(u * 7) + 5 * Math.sin(t * 2.2 + i); r = 5 * Math.sin(t * 1.7 + i); } if (u < 0.9) { hit = u; hx = x1; } } else if (f > 0) y = 270 + (top - 270) * f * f;
    put(e, x, y, Math.max(0.001, k) * (1.9 - (1.9 - z * 0.85) * clamp(f)), r); });
  const wv = hit >= 0 ? 16 * (1 - hit / 0.9) : 0, pts = Array.from({ length: 25 }, (_, i) => { const x = L0 + (i * (R0 - L0)) / 24; return `${x} ${(top + (3 + wv) * Math.sin(i * 0.9 - t * (wv ? 12 : 2))).toFixed(1)}`; }); set(water, { d: `M${pts.join("L")}L${R0} ${bot}H${L0}Z` });
  drops.forEach((e, i) => { const q = hit / 0.8, s = (i - 5.5) / 5.5; op(e, q >= 0 && q < 1 ? 1 : 0); if (q >= 0) set(e, { cx: hx + s * 210 * q, cy: top - (260 + 160 * (1 - Math.abs(s))) * 4 * q * (1 - q) * 0.45 }); }); bub.forEach((e, i) => { const q = (sinkAt * 0.9 + i / 6) % 1; op(e, sinkAt >= 0.15 ? 1 - q : 0); if (sinkAt > 0) set(e, { cx: hx + 30 * Math.sin(i * 2 + q * 6), cy: bot - 80 - (bot - top - 90) * q, r: 5 + 7 * q }); });
  rg.show(1210, top + 26, 105, 100, go("big", 0.6) * (d ? 0 : 1)); const ask = during("leaf", 0, 1.2) || during("stone", 0, 1.2) || during("spoon", 0, 1.8);
  noor.pose({ x: 330, y: 1000, s: 1.65, look: [0.9, ask ? -0.5 : 0.2], rh: ask ? [104, -200] : undefined, mood: ask ? "hmm" : during("fl") || during("sk") || during("sk2") || during("sur") ? "open" : "smile", up: hop("sur:floats", 50) }); pp.pose({ x: 1640, y: 1000, s: 1.8, look: [-0.9, during("apple") || during("pip") ? -0.6 : 0], talk: during("pip") || during("pip2"), up: hop("pip", 50) + hop("pip2", 90), flap: during("pip2", 0, 0.3) });
  if (b) { const dn = go("hands2:down-0.1", 2.2), y = 430; set(wl, { d: "M0 660" + Array.from({ length: 20 }, (_, i) => `Q${i * 100 + 25} ${640 + 6 * Math.sin(t * 3)} ${i * 100 + 50} 660T${i * 100 + 100} 660`).join("") }); for (const [k, x] of [[n2, 660], [s2, 1260]]) k.pose({ x, y: 1000, s: 2.2, rh: [84, -172 + 6 * Math.sin(t * 3) * (1 - dn) + 130 * dn], lh: undefined, look: [0.7, -0.2 + dn], mood: during("hands") || during("hands2") ? "open" : "smile" }); }
  if (d) { put(tb, 1000, 760); put(lf, 0, -112 + 4 * Math.sin(t * 2), 0.8); mum.pose({ x: 560, y: 1010, s: 2.5, look: [0.9, 0.4], rh: t > at("bye") ? wave(1) : [80, -120], mood: "smile" }); n3.pose({ x: 1400, y: 1010, s: 1.6, look: [-0.9, 0], lh: t > at("bye") ? wave(-1) : [-86, -175], mood: "open" }); }
  st.burst("sur:floats", 1210, 480, 420);
});
""")
