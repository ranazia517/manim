"""Age 4: the pictures of lessons 4.6 to 4.10."""
from kidkit import page

page("4.6-everything-falls-down", r"""
const A = G(), M = meadow(A), noor = kid("noor", A), th = [P.ball(A, C.red, 52), P.spoon(A), P.feather(A)], pf = Array.from({ length: 6 }, () => dot(0, 0, 14, C.cream, A));
const B = G(), M2 = meadow(B), n2 = kid("noor", B), barL = box(0, -14, 500, 28, C.wood, B, 12), barR = box(0, -14, 500, 28, C.wood, B, 12), posts = [ln("M720 950V400", C.dark, 26, B), ln("M1765 950V400", C.dark, 26, B)], t3 = [P.ball(B, C.red, 60), P.spoon(B), P.feather(B)], air = [0, 1, 2].map(() => P.arrowUp(B, C.blue));
const D = G(), M3 = meadow(D), dn = [0, 1, 2].map(() => P.arrowUp(D, C.red)), pp = pip(D), n3 = kid("noor", D), s3 = kid("sami", D);
film("Everything falls down", (t) => {
  M.go(); M2.go(); M3.go(); const sc = scenes([[A], [B, "all-0.4"], [D, "up-0.4"]]), hx = 860, hy = 545, fl = 955;
  const F = [["hold-0.2", "drop-0.45", "spoon-0.4"], ["spoon-0.1", "drop2-0.45", "fea-0.4"], ["fea-0.1", "float-0.2", "all"]]; let holding = 0;
  th.forEach((e, i) => { const a = pop(F[i][0], 0.4), q = t - at(F[i][1]); let x = hx + 44, y = hy - 30, r = 0; if (q < 0 && a > 0) holding = 1; const G0 = fl - [52, 24, 26][i]; if (i < 2) { const f = clamp(q / 0.5); y += (G0 - y) * f * f; if (q > 0.5 && i === 0) y -= 110 * Math.abs(Math.sin((q - 0.5) * 6)) * Math.exp(-(q - 0.5) * 2.4); r = i === 1 ? f * 180 : 0; } else { const f = clamp(q / 4.2); y += (G0 - y) * f; x += 150 * Math.sin(f * 15) * (q > 0 ? 1 - f * 0.4 : 0); r = q > 0 ? -28 * Math.cos(f * 15) * (1 - f) : 0; } put(e, x, y, 1.35 * Math.max(0.001, a), r); op(e, a > 0 && t < at(F[i][2]) + (i < 2 ? 0 : 9) ? 1 : 0); });
  const land = ["drop+0.05", "drop2+0.05"].find((r) => t > at(r) && t < at(r) + 0.5); pf.forEach((e, i) => { const q = land ? (t - at(land)) / 0.5 : 1; op(e, 1 - q); set(e, { cx: 904 + (i - 2.5) * 60 * (0.6 + q), cy: fl - 10 - 40 * q * (1 - q) * 4 * 0.4 }); });
  const wait = during("hold", 0, 1.4) || during("spoon", 0, 1) || during("fea", 0, 1); noor.pose({ x: 600, y: 975, s: 2.1, look: [0.8, wait ? -0.1 : 0.7], rh: holding ? [124, -204] : t < at("hold") - 0.2 ? undefined : [118, -196], mood: wait ? "hmm" : "open" });
  // Two trap doors open, and everything on them drops.
  const g0 = t - at("all:go"), o = clamp(g0 / 0.16); barL.setAttribute("transform", `translate(735 400) rotate(${95 * o})`); barR.setAttribute("transform", `translate(1750 400) rotate(${180 - 95 * o})`);
  t3.forEach((e, i) => { const x0 = [890, 1190, 1480][i], y0 = [340, 372, 366][i], a = pop(["all-0.2", "all", "all+0.2"][i], 0.4), G0 = fl - [60, 26, 30][i]; let y = y0, x = x0, r = 0; if (g0 > 0) { if (i < 2) { const f = clamp(g0 / 0.55); y = y0 + (G0 - y0) * f * f; if (g0 > 0.55 && !i) y -= 90 * Math.abs(Math.sin((g0 - 0.55) * 6)) * Math.exp(-(g0 - 0.55) * 2.6); } else { const T0 = Math.min(3.4, at("down:last") - at("all:go")), f = clamp(g0 / T0); y = y0 + (G0 - y0) * f; x = x0 + 70 * Math.sin(f * 14); r = -25 * Math.cos(f * 14) * (1 - f); } }
    if (i === 2) { const u = show("air-0.1", "up-0.5", 0.6); y -= 300 * u - 16 * u * Math.sin(t * 2.5); r += 12 * u * Math.sin(t * 2); air.forEach((w, j) => { op(w, u * (0.5 + 0.5 * Math.sin(t * 5 - j))); put(w, x + (j - 1) * 90, y + 130 + 12 * Math.sin(t * 5), 0.8 + 0.001); }); } put(e, x, y, 1.45 * Math.max(0.001, a), r); });
  n2.pose({ x: 330, y: 980, s: 1.9, look: [0.9, g0 > 0 && g0 < 3 ? 0.3 : -0.4], mood: g0 > 0 ? "open" : "smile", rh: t < at("all.end") + 0.5 ? [104, -200] : undefined });
  const q = t - at("plop-0.45"), f = clamp(q / 0.45), end = t > at("you") - 0.3, py = 430 + 24 * Math.sin(t * 5); pp.pose({ x: 960, y: q > 0 ? py + (985 - py) * f * f : t > at("pip") - 0.5 ? py + 560 * (1 - go("pip-0.5", 0.6)) : 985, s: 2, talk: during("pip") || during("plop"), flap: t > at("pip") - 0.5 && q < 0, mood: q > 0 && q < 1.4 ? "shut" : "smile", look: [0, q > 0 ? 0.4 : -0.2], tilt: f >= 1 ? shake("plop", 10, 0.8, 4) : 0 });
  const nk = show("no", "pip-0.5", 0.4); dn.forEach((e, i) => { put(e, [560, 960, 1360][i], 420 + 30 * Math.sin(t * 5 + i), 2.1 * Math.max(0.001, nk), 180); op(e, nk); });
  const jm = end ? -190 * Math.abs(Math.sin((t - at("you:jump")) * 3.6)) * (t > at("you:jump") && t < at("bye") ? 1 : 0) : 0, hi = jm < -10; n3.pose({ x: 400, y: 985, s: 1.7, look: [0.5, during("up", 0, 1.5) ? -0.9 : 0], up: jm, lh: hi ? [-88, -235] : undefined, rh: t > at("bye") ? wave(1) : hi ? [88, -235] : undefined, mood: during("up", 0, 1.5) ? "hmm" : during("no") || end ? "open" : "smile" }); s3.pose({ x: 1520, y: 985, s: 1.7, look: [-0.5, during("up", 0, 1.5) ? -0.9 : 0], up: jm * 0.9, lh: t > at("bye") ? wave(-1) : hi ? [-88, -235] : undefined, rh: hi ? [88, -235] : undefined, mood: during("up", 0, 1.5) ? "hmm" : during("no") || end ? "open" : "smile" });
});
""")

page("4.7-one-more-one-less", r"""
const A = G(), M = meadow(A); box(0, 850, 1920, 230, "#8b8f98", A, 0); const dash = ln("M-200 975H2200", C.cream, 14, A, { "stroke-dasharray": "110 90" }), sign = G(A); ln("M0 0V-330", C.dark, 14, sign); box(-58, -400, 116, 100, C.blue, sign, 16); say(0, -326, "BUS", 50, C.white, sign);
const bus = P.bus(A), who = { rabbit: [P.rabbit, 0.86, 0.95], frog: [P.frog, 1.1, 1.25], duck: [P.duck, 0.92, 1.15], bear: [P.bear, 0.58, 0.95], kitten: [P.kitten, 0.86, 1.25], pip: [pip, 1, 1.4] }, seat = { rabbit: 0, frog: 1, duck: 2, bear: 3, kitten: 4, pip: 2 };
const inn = {}, out = {}; for (const k in who) { inn[k] = who[k][0](bus.seat[seat[k]]); out[k] = who[k][0](A); } const n = badge(960, 200, 120, A), strip = G(A); const nb = [1, 2, 3, 4, 5, 6].map((v) => badge(0, 0, 66, strip)), mk = shape("M0 0L-26 -44H26Z", C.red, strip);
const B = G(); box(0, 0, 1920, 1080, "#ffd88a", B, 0); const hand = palm(B), nh = badge(1480, 330, 130, B), st = stars();
const list = [["bus:three", 3], ["four:four", 4], ["five", 5], ["four2:four", 4], ["five2", 5]];
film("One more, one less", (t) => {
  M.go(); scenes([[A], [B, "you-0.3"], [A, "bye-0.3"]]); const move = (r1, r2) => { const a = at(r1), b = at(r2); return 1700 * window.L.clamp((t - a) / (b - a)) - (t > a && t < b ? 0 : 0); };
  const inX = -1500 * (1 - go("bus-0.2", 1.8)), d = inX + move("four.end+0.2", "stop2:gets-0.9") + move("five.end+0.3", "off:gets-0.9") + move("four2.end+0.2", "line.end"), rolling = (t < at("bus") + 1.6) || (t > at("four.end+0.2") && t < at("stop2:gets-0.9")) || (t > at("five.end+0.3") && t < at("off:gets-0.9")) || (t > at("four2.end+0.2") && t < at("line.end")), bye = go("bye-0.1", 2.4) * 2200;
  const bx = 800 + inX + bye; put(bus, bx, 940 + (rolling || bye ? 4 * Math.sin(t * 22) : 0), 1); bus.go(d + bye); set(dash, { "stroke-dashoffset": d }); const off = d - inX, sx = ((1660 - off + 170000) % 1700); put(sign, sx < 1500 && rolling ? -400 : 1810 - (rolling && t > at("bus") + 1.6 ? 0 : 0), 850); op(sign, rolling && t > at("bus") + 1.6 ? 0 : 1);
  const on = { rabbit: [-9, 1e9], frog: [-9, 1e9], duck: [-9, at("off:gets")], bear: [at("stop:gets+0.8"), 1e9], kitten: [at("stop2:gets+0.8"), 1e9], pip: [at("run:gets+0.8"), 1e9] };
  for (const k in who) { const [, s1, s2] = who[k], [a, b] = on[k], h = Math.min(1, a < 0 ? 1 : clamp((t - a) / 0.35)) * (1 - clamp((t - b) / 0.3)), e = inn[k], o = out[k], hopc = t > at("four:four") && t < at("four") + 1.5 ? 10 * Math.abs(Math.sin(t * 8)) : 0;
    if (k === "pip") e.pose({ x: 0, y: 14 + 180 * (1 - h) - hopc, s: s1, look: [0.3, 0] }); else { put(e, { rabbit: -42, duck: -30 }[k] ?? 0, (k === "bear" ? 44 : k === "rabbit" ? 4 : 14) + 200 * (1 - h) - hopc, s1); e.go && e.go(0); }
    // At the stop: friends hop to the door, or out of it.
    const from = { bear: "stop-0.3", kitten: "stop2-0.1", pip: "pip-0.3", duck: "off:gets" }[k]; let vis = 0, x = 1640, y = 900, sc = s2; if (from) { const q = k === "duck" ? clamp((t - at(from) - 0.2) / 0.7) : 1 - clamp((t - a + 0.8) / 0.8); vis = k === "duck" ? (t > at(from) + 0.2 && t < at("four2.end+0.2") ? 1 : 0) : t > at(from) && t < a ? 1 : 0; const come = k === "duck" ? 1 : go(from, 0.5); x = 1270 + 370 * q + 420 * (1 - come); y = 890 + 20 * q - 150 * 4 * q * (1 - q) * (q < 1 ? 1 : 0) * 0.5; }
    op(o, vis); if (k === "pip") o.pose({ x, y, s: sc, look: [-0.8, 0], talk: during("pip"), flap: during("pip") }); else { put(o, x, y, sc); o.go && o.go(0); } }
  counter(n, list); const L = show("line-0.2", "pip-0.3", 0.4), Lb = t > at("line") - 0.2 && t < at("pip") - 0.3; if (Lb) n.show("", 0); op(strip, L); const p = 4 + go("line:up-0.2", 0.5) - go("line:down-0.2", 0.5); nb.forEach((b, i) => { const v = i + 1; b.show(v, L * (Math.abs(p - v) < 0.4 ? 1.25 : 1), Math.abs(p - v) < 0.4 ? C.red : C.blue); put(b, 460 + 200 * i, 260, Math.max(0.001, L * (Math.abs(p - v) < 0.4 ? 1.25 : 1))); }); const ju = Math.sin((p % 1) * 3.14); put(mk, 460 + 200 * (p - 1), 150 - 60 * ju, 1);
  const f = (i) => pop("you:four" + ["-0.1", "", "+0.1", "+0.2"][i], 0.3); put(hand, 860, 600, 1.35); hand.show([f(0), f(1), f(2), f(3), pop("you:more-0.1", 0.3)]); counter(nh, [["you:four", 4], ["yes:five", 5]]); st.burst(t > at("you") ? "yes:five" : "five2", 960, 380, 560);
});
""")

page("4.8-longer-shorter-taller", r"""
const A = G(), R = room(A); op(R.window, 0); box(200, 150, 1520, 700, "#cfe3c4", A, 40, { stroke: C.leaf, "stroke-width": 12 }); const wall = ln("M420 210V800", C.red, 14, A), sn = [C.red, C.blue, C.green].map((c) => P.snake(A, c)), LEN = [520, 760, 980], pa = pip(A);
const B = G(), M = meadow(B), hl = [0, 1, 2].map((i) => ln("", [C.red, C.dark, C.blue][i], 9, B, { "stroke-dasharray": "22 18" })), crate = G(B); box(-130, -400, 260, 400, C.wood, crate, 14); ln("M-130 -400L130 0M130 -400L-130 0", C.dark, 14, crate); box(-130, -400, 260, 400, "none", crate, 14, { stroke: C.dark, "stroke-width": 14 }); const noor = kid("noor", B), bear = P.bear(B), pp = pip(B);
const D = G(), R2 = room(D, "#d7e8f0", "#6fa8d6"), n2 = kid("noor", D), mum = kid("mum", D), st = stars();
film("Longer, shorter, taller", (t) => {
  R.go(); M.go(); R2.go(); scenes([[A], [B, "tall-0.4"], [D, "you-0.4"]]); const k = go("line:line-0.1", 1.3), X0 = [1080, 700, 500];
  op(wall, go("line-0.1", 0.4)); sn.forEach((s, i) => { const mine = during(["ord:short", "ord:longer", "ord:longest"][i], 0, 0.3) || (i === 2 && during("green:green", 0, 0.6)) || (i === 0 && during("green:red", 0, 0.8)), x = X0[i] + (440 - X0[i]) * k; put(s, x - 1500 * (1 - go(["sn-0.3", "sn", "sn+0.3"][i], 1)), 320 + 185 * i, mine ? 1.04 : 1); s.go(LEN[i]); });
  pa.pose({ x: 1790, y: 1040, s: 1.3, look: [-0.9, -0.5], up: hop("green", 40) });
  const T2 = go("tall-0.2", 0.5); noor.pose({ x: 420, y: 985, s: 1.55, look: [0.9, -0.5], mood: during("tall", 0, 2) ? "hmm" : "open" }); put(bear, 860, 990, 2.15); bear.go({ up: during("bear") ? 1 : 0 });
  const pk = go("pip-0.4", 0.6), slide = go("fair-0.1", 0.7), py = 985 - 400 * 1.02 * (1 - clamp((slide - 0.45) / 0.35) ** 2) ; put(crate, 1420 + 800 * (1 - pk) + 700 * slide, 985); pp.pose({ x: 1420 + 800 * (1 - pk), y: slide > 0 ? py : 985 - 408, s: 1.8, look: [-0.8, slide ? -0.6 : 0.3], talk: during("pip"), flap: slide > 0.4 && slide < 0.95, up: hop("pip", 60), mood: "smile" });
  // Dashed lines at the top of each head.
  const H = [985 - 1.55 * 294, 990 - 2.15 * 308, slide > 0.9 ? 985 - 1.8 * 140 : 577 - 1.8 * 140], sh = [go("bear-0.3", 0.5), go("bear-0.3", 0.5), slide > 0 && slide < 1 ? 0 : go("pip.end-0.3", 0.4)]; hl.forEach((e, i) => { const x = [420, 860, 1420][i]; set(e, { d: `M${x - 190} ${H[i]}H${x + 190}` }); op(e, sh[i]); });
  const e = t > at("bye"); n2.pose({ x: 800, y: 1000, s: 1.7, look: [0.6, -0.7], mood: "open", lh: e ? wave(-1) : undefined }); mum.pose({ x: 1160, y: 1000, s: 2.35, look: [-0.7, 0.6], rh: e ? wave(1) : undefined }); st.burst("green", 1330, 690, 420);
});
""")

page("4.9-heavy-and-light", r"""
const A = G(), M = meadow(A); const sami = kid("sami", A), noor = kid("noor", A), pl = G(A); box(-560, -18, 1120, 36, C.red, pl, 16); box(-560, -30, 130, 14, C.cream, pl, 7); box(430, -30, 130, 14, C.cream, pl, 7); shape("M960 700L1060 960H860Z", C.blue, A, { stroke: C.blue, "stroke-width": 14 }); dot(960, 712, 26, C.gold, A);
const it = { melon: P.melon(A), bal: P.balloon(A, C.red), bal2: P.balloon(A, C.blue), stone: P.stone(A), a1: P.apple(A), a2: P.apple(A), bear: P.bear(A) }, pp = pip(A);
const B = G(), R = room(B, "#d7e8f0", "#6fa8d6"), n2 = kid("noor", B);
// [side, height of its middle over the plank, size, appears, let go, gone]
const I = { melon: [-1, 78 * 1.35, 1.35, "see:melon-0.2", "tip-0.3", "next-0.4"], bal: [1, 215 * 1.1, 1.1, "see:balloon-0.2", "tip-0.3", "next-0.4"], bal2: [-1, 215 * 1.7, 1.7, "next:balloon-0.2", "stone-0.3", "two-0.4"], stone: [1, 36, 1.15, "next:stone-0.2", "stone-0.3", "two-0.4"], a1: [-1, 62, 1.3, "two:apples-0.3", "bal-0.3", "pip-0.5"], a2: [1, 62, 1.3, "two:apples-0.1", "bal-0.3", "pip-0.5"] };
film("Heavy and light", (t) => {
  M.go(); R.go(); scenes([[A], [B, "arms-0.4"]]); const jb = (r) => shake(r, 4, 1.1, 2.4);
  // Turning anticlockwise puts the left side down.
  const a = track(0, ["tip-0.1", 0.5, -13], ["next-0.3", 0.5, 0], ["stone-0.1", 0.5, 13], ["two-0.3", 0.5, 0], ["pip:me+0.2", 0.5, 13], ["whee-0.15", 0.35, -13]) + jb("tip+0.4") + jb("stone+0.4") + shake("bal", 3, 1.4, 1.6) + jb("whee+0.2"); put(pl, 960, 700, 1, a); const r = a / 57.3, end = (s) => [960 + s * 495 * Math.cos(r), 684 + s * 495 * Math.sin(r)];
  for (const k in I) { const [s, h, z, b, c, d] = I[k], p = pop(b, 0.4) * (1 - go(d, 0.3)), [x, y] = end(s), up = 60 * (1 - clamp((t - at(c)) / 0.25) ** 2); put(it[k], x, y - h - up, z * Math.max(0.001, p), k.startsWith("bal") ? 3 * Math.sin(t * 2) : 0); op(it[k], p); }
  const bq = clamp((t - at("whee-0.6")) / 0.45), B1 = go("pip-0.4", 0.4), [bx, by] = end(-1); put(it.bear, bx, by - 420 * (1 - bq) ** 1 * (1 - bq * 0.2), 1.25); op(it.bear, t > at("whee") - 0.65 ? 1 : 0); it.bear.go({ up: during("whee", 0, 1) ? 1 : 0 });
  const [px, py] = end(1), fly = clamp((t - at("whee-0.1")) / 1.7); pp.pose({ x: px, y: py + 4 - 1250 * fly * (1 - fly) * 1.1 - 500 * (1 - B1), s: 1.35, look: [-0.8, 0], talk: during("pip") || during("whee"), flap: (fly > 0 && fly < 1) || (B1 > 0 && B1 < 1) }); op(pp, B1 > 0 ? 1 : 0);
  const hm = during("next", 0, 2.4) || during("two", 0, 1.4), hold = (b, c) => t > at(b) && t < at(c); const h = hold("see:melon-0.2", "tip-0.3") || hold("next:balloon-0.2", "stone-0.3") || hold("two:apples-0.3", "bal-0.3"); noor.pose({ x: 190, y: 965, s: 1.5, look: [0.9, 0], rh: h ? [108, -205] : undefined, mood: hm ? "hmm" : "open" }); sami.pose({ x: 1735, y: 965, s: 1.5, look: [-0.9, 0], lh: h ? [-108, -205] : undefined, mood: hm ? "hmm" : "open" });
  const w = track(0, ["arms:heavy-0.2", 0.7, 1], ["arms:heavy#2-0.2", 0.9, -1], ["you-0.3", 0.5, 0]), e = t > at("bye"); n2.pose({ x: 960, y: 1000, s: 2.5, look: [w * -0.6, w ? 0.3 : 0], tilt: -7 * w, lean: -3 * w, lh: [-116, -136 + 62 * w], rh: e ? wave(1) : [116, -136 - 62 * w], mood: "open" });
});
""")

page("4.10-making-five", r"""
const A = G(), R = room(A); op(R.window, 0); const str = ln("M250 370Q960 440 1670 370", C.dark, 12, A), nb = [badge(0, 0, 76, A), badge(0, 0, 76, A)], plus = say(960, 230, "", 130, C.ink, A), top = badge(960, 180, 115, A), b = [0, 1, 2, 3, 4].map((i) => P.bead(A, [C.red, C.blue, C.gold, C.green, "#b56fc0"][i], 74)); dot(250, 370, 20, C.dark, A); dot(1670, 370, 20, C.dark, A); const noor = kid("noor", A), pp = pip(A), hat = P.hat(A, C.leaf);
const B = G(); box(0, 0, 1920, 1080, "#ffd88a", B, 0); const hand = palm(B), hl = badge(420, 420, 120, B), hr = badge(1500, 420, 120, B), st = stars();
film("Making five", (t) => {
  R.go(); scenes([[A], [B, "fing-0.4"], [A, "pip-0.4"], [B, "you-0.4"]]); const late = t > at("pip") - 0.4, m1 = go("move:move-0.1", 0.7), m2 = go("move2:move-0.1", 0.7), bk = go("back:push-0.1", 0.7), hd = go("pip.end-0.3", 0.6), Y = (x) => 370 + 35 * (1 - ((x - 960) / 710) ** 2), W = ["cnt:one", "cnt:two", "cnt:three", "cnt:four", "cnt:five"];
  const xs = b.map((_, i) => 960 + (i - 2) * 152); const L0 = [400, 552], late_ = late ? go("pip-0.3", 0.01) * hd : 0; b.forEach((e, i) => { let x = xs[i]; if (!late) { if (i === 0) x += (L0[0] - x) * m1 * (1 - bk); if (i === 1) x += (L0[1] - x) * m2 * (1 - bk); if (i > 1) x += 150 * m1 * (1 - bk); if (i === 1) x += 150 * m1 * (1 - m2) * (1 - bk); } else if (i < 2) x += (L0[i] - x) * hd; else x += 150 * hd; put(e, x, Y(x) + hop(W[i], 60, 0.4) + (late ? 0 : hop("back:five", 40))); });
  const hl0 = late ? go("pip.end-0.5", 0.5) * (1 - go("show-0.1", 0.5)) : 0; put(hat, 476, 462 - 420 * (1 - hl0), 2.35, 0, 3.1); op(hat, late && hl0 > 0.01 ? 1 : 0); if (late) b.slice(0, 2).forEach((e) => op(e, hl0 > 0.97 ? 0 : 1)); else b.forEach((e) => op(e, 1));
  const p1 = t < at("move2") - 0.2 ? pop("one:one", 0.35) : t < at("back") - 0.2 ? pop("two:two", 0.35) : late ? pop(t > at("show") - 0.05 ? "show:two" : "hide:many", 0.35) : 0, p2 = t < at("move2") - 0.2 ? pop("one:four", 0.35) : t < at("back") - 0.2 ? pop("two:three", 0.35) : late ? pop("hide:three", 0.35) : 0, two = late || t > at("move2") - 0.2;
  nb[0].show(late && t < at("show") - 0.05 ? "?" : two ? 2 : 1, p1, C.red); put(nb[0], two ? 476 : 400, late ? 615 : 590, Math.max(0.001, p1 * 1.15)); nb[1].show(two ? 3 : 4, p2, C.blue); put(nb[1], two ? 1262 : 1186, 590, Math.max(0.001, p2 * 1.15)); const five = t < at("move") ? pop("cnt:five", 0.3) : late ? pop("show:five", 0.35) : t < at("move2") - 0.2 ? pop("one:five", 0.35) : t < at("back") - 0.2 ? pop("two:five", 0.35) : pop("back:five", 0.35); top.show(5, five, C.leaf);
  noor.pose({ x: 960, y: 1030, s: 1.45, look: [t > at("move") && t < at("back") ? -0.6 : late && t < at("show") ? -0.7 : 0, -0.7], mood: during("hide", 0, 2.6) ? "hmm" : "open", lh: during("move", 0, 0.8) || during("move2", 0, 0.8) ? [-90, -230] : undefined, rh: during("back", 0, 0.6) ? [90, -230] : undefined, up: hop("show", 40) }); pp.pose({ x: late ? 330 : 1640, y: 1020, s: 1.6, look: [late ? 0.6 : -0.8, -0.5], talk: during("pip") || during("pip2"), up: hop("pip", 60) + hop("pip2", 60) });
  put(hand, 960, 590, 1.35); const end = t > at("you") - 0.4; if (!end) { const f = go("hand:one", 0.4), two_ = pop("fing:two-0.1", 0.3); hand.show([two_, two_, f, f, f]); hl.show(2, pop("fing:two", 0.3), C.red); hr.show(t > at("hand:one") ? 5 : 3, t > at("hand:one") ? pop("hand:one", 0.3) : pop("fing:three", 0.3), t > at("hand:one") ? C.leaf : C.blue); if (t > at("hand:one")) hl.show("", 0); }
  else { const f = (d) => pop("four" + d, 0.3); hand.show([pop("you:one-0.1", 0.3), f("+0.0"), f("+0.15"), f("+0.3"), f("+0.45")]); hl.show(1, pop("you:one", 0.3), C.red); hr.show(t < at("four") ? "?" : 4, t < at("four") ? pop("you:many", 0.3) : pop("four", 0.3), C.blue); }
  st.burst(end ? "four" : t > at("pip") ? "show" : "hand", 960, 420, 620);
});
""")
