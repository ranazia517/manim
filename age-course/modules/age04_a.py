"""Age 4: the pictures of lessons 4.1 to 4.5."""
from kidkit import page

page("4.1-count-to-ten", r"""
const A = G(), M = meadow(A); box(0, 420, 1920, 450, "#8fcbe6", A, 0); for (let i = 0; i < 9; i++) ln(`M${(i * 473) % 1800} ${470 + ((i * 137) % 360)}q22 -14 44 0t44 0`, C.white, 6, A, { opacity: 0.6 }); box(0, 850, 1920, 230, C.grass, A, 0); ln("M0 852H1920", C.leaf, 12, A);
const X = [270, 615, 960, 1305, 1650], pads = [], frogs = [], nums = []; for (let i = 0; i < 10; i++) pads.push(put(P.pad(A), X[i % 5], i < 5 ? 590 : 800)); const drops = Array.from({ length: 8 }, () => dot(0, 0, 9, C.white, A)); for (let i = 0; i < 10; i++) frogs.push(P.frog(A, i % 2 ? "#7dba4f" : C.green)); for (let i = 0; i < 10; i++) nums.push(badge(0, 0, 38, A)); const pp = pip(A);
const B = G(), M2 = meadow(B), noor = kid("noor", B), sami = kid("sami", B), big = badge(960, 330, 170, B), st = stars();
film("Count to ten", (t) => {
  scenes([[A], [B, "you-0.4"], [A, "bye-0.4"]]); M.go(); M2.go(); const ask = t > at("oops:what") && t < at("nine");
  drops.forEach((e) => op(e, 0));
  frogs.forEach((f, i) => { const r = `a${i + 1}-0.42`, k = clamp((t - at(r)) / 0.5), x0 = 130 + 150 * i, y0 = 1000, x1 = X[i % 5], y1 = (i < 5 ? 590 : 800) - 4, h = hop("all", 40) + (i > 5 ? hop(["", "", "", "", "", "", "pip:seven", "pip:eight", "nine", "pip:ten"][i], 50) : 0) + (i > 6 ? hop(["nine:eight", "nine:nine#2", "nine:ten"][i - 7], 50) : 0), away = go("bye:frogs", 0.8) * 260;
    put(f, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k - 640 * k * (1 - k) + h - (k < 1 ? 5 * Math.abs(Math.sin(t * 3 + i)) : 0) - (i % 2 ? 0 : hop("bye", 60) * -1), 0.92, 0, 0.92 * (1 - 0.14 * (k >= 1 ? shake(r.replace("-0.42", "+0.08"), 1, 0.4, 3) : 0))); f.go(i * 0.7);
    if (k >= 1 && t - at(`a${i + 1}+0.08`) < 0.5) drops.forEach((e, j) => { const q = (t - at(`a${i + 1}+0.08`)) / 0.5, u = (j / 7) * 3.14; op(e, 1 - q); set(e, { cx: x1 + Math.cos(u) * 150 * q, cy: y1 - Math.sin(u) * 330 * q * (1 - q) }); });
    const v = ask && i === 8 ? "?" : i + 1, n = nums[i]; n.show(v, pop(`a${i + 1}+0.05`, 0.35) * (i === 8 && ask ? 1.35 : 1), i === 8 && ask ? C.blue : C.red); put(n, x1 + 86, y1 - 84, Math.max(0.001, pop(`a${i + 1}+0.05`, 0.35) * (i === 8 && ask ? 1.4 + 0.1 * Math.sin(t * 6) : 1))); });
  pp.pose({ x: 1780, y: 1040, s: 1.4, look: [-0.9, -0.5], talk: during("pip"), up: hop("pip", 60) + hop("nine:nine", 60), tilt: during("oops") ? 10 : 0 });
  const c = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].findLast((i) => t >= at(`b${i}`)), j = hops(UPB, 130, 0.42), hands = j < -5 ? [[-88, -230], [88, -230]] : [undefined, undefined], yay = t > at("wow");
  noor.pose({ x: 470, y: 1000, s: 1.8, up: j, lh: yay ? [-80, -250] : hands[0], rh: yay ? [80, -250] : hands[1], mood: "open", look: [0.4, -0.2] }); sami.pose({ x: 1450, y: 1000, s: 1.8, up: j, lh: yay ? [-80, -250] : hands[0], rh: yay ? [80, -250] : hands[1], mood: "open", look: [-0.4, -0.2] });
  counter(big, UPB.map((b, i) => [b, i + 1])); if (!c) big.show("", 0); st.burst(t > at("you") ? "wow" : "all", 960, 480, 700);
});
""".replace("const A = G(), M = meadow(A);", "const UPB = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => `b${i}`); const A = G(), M = meadow(A);"))

page("4.2-the-last-number", r"""
const A = G(), R = room(A); op(R.window, 0); box(420, 250, 1080, 520, "#cfe3c4", A, 40, { stroke: C.leaf, "stroke-width": 12 });
const ap = [0, 1, 2, 3, 4].map((i) => P.apple(A, i % 2 ? "#e0892e" : C.red)), nums = ap.map(() => badge(0, 0, 46, A)), noor = kid("noor", A), pp = pip(A), tot = badge(960, 140, 95, A);
const B = G(); box(0, 0, 1920, 1080, "#bfe0ee", B, 0); const foot = G(B); shape("M-170 460V120Q-190 -40 -120 -90Q0 -130 130 -90Q200 -40 170 120V460Z", "#c98f63", foot); const toes = [[-128, -140, 58], [-36, -166, 44], [40, -160, 40], [106, -136, 36], [160, -96, 32]].map(([x, y, r]) => { const g = G(foot); dot(0, 0, r, "#c98f63", g); oval(0, -r * 0.36, r * 0.5, r * 0.4, "#ecc3a0", g); g.p = [x, y]; return g; }); put(foot, 960, 620, 1.15); const st = stars();
const X0 = [560, 760, 960, 1160, 1360], P1 = [[1010, 670], [600, 450], [1330, 480], [960, 430], [700, 660]], ord = [1, 4, 3, 0, 2]; // left to right after mixing
film("The last number tells how many", (t) => {
  R.go(); scenes([[A], [B, "you:toes-0.7"], [A, "bye-0.3"]]); const m = go("pip.end-0.1", 1.3), ate = go("four-0.3", 0.5), eaten = t > at("four:crunch");
  ap.forEach((e, i) => { const x = X0[i] + (P1[i][0] - X0[i]) * m, y = 510 + (P1[i][1] - 510) * m - Math.sin(m * 3.14) * 70 * (i % 2 ? 1 : -1), rank = ord.indexOf(i), last = i === 2, q = last ? ate : 0;
    const list = [[`a${i + 1}`, i + 1, "pip.end-0.1"], [`b${rank + 1}`, rank + 1, "side-0.2"], [`c${5 - rank}`, 5 - rank, "eat-0.2"]], cur = list.findLast(([r]) => t >= at(r)), on = cur && t < at(cur[2]) ? pop(cur[0], 0.3) : 0;
    put(e, x + (1560 - x) * q, y + (770 - y) * q + hops(list.map(([r]) => r), 45, 0.4), 1.35, m * 40 * (i - 2) * (m < 1 ? 1 : 1)); op(e, last && eaten ? 0 : 1); nums[i].show(cur ? cur[1] : "", on, cur && cur[1] === 5 ? C.blue : C.red); put(nums[i], x, y - 100, Math.max(0.001, on * (cur && cur[1] === 5 ? 1.3 : 1))); });
  const five = t < at("pip.end-0.1") ? pop("how:five", 0.4) : t < at("side-0.2") ? pop("still", 0.4) : t < at("four") ? pop("same", 0.4) : pop("four:four", 0.4); tot.show(t < at("four") ? 5 : 4, five, C.blue);
  noor.pose({ x: 220, y: 1010, s: 1.75, look: [0.9, 0], rh: t > at("bye") ? wave(1) : /a|b|c/ && [1, 2, 3, 4, 5].some((i) => during(`a${i}`, 0, 0.5) || during(`b${i}`, 0, 0.5) || during(`c${i}`, 0, 0.5)) ? [104, -190] : undefined, mood: during("ask", 0, 2) ? "hmm" : during("still") || during("same") || t > at("bye") ? "open" : "smile", up: hop("still", 50) });
  pp.pose({ x: 1690, y: 1010, s: 1.75, look: [-0.9, -0.2], talk: during("pip") || during("eat"), flap: t > at("pip.end-0.1") && t < at("pip.end+1.2"), up: hop("pip", 60) + hop("eat", 60) + (t > at("pip.end-0.1") && t < at("pip.end+1.2") ? -40 : 0) });
  toes.forEach((g, i) => put(g, g.p[0], g.p[1] + (t > at("you:toes") ? 9 * Math.max(0, Math.sin(t * 5 - i * 0.9)) : 0) * -1)); if (t > at("still") && t < at("side")) st.burst("still", 960, 420, 600);
});
""".replace("/a|b|c/ && ", ""))

page("4.3-see-it-without-counting", r"""
const R = room(); op(R.window, 0); box(560, 110, 800, 560, C.cream, "art", 40, { stroke: C.blue, "stroke-width": 16 }); const D = Array.from({ length: 5 }, () => dot(0, 0, 58, C.blue)), lid = G(), dice = P.dice(), noor = kid("noor"), pp = pip(), n = badge(1500, 200, 105), hand = palm(), st = stars();
box(-392, 0, 784, 544, C.gold, lid, 30); say(0, 350, "?", 260, C.white, lid);
const L2 = { q1: [[760, 390], [1160, 390]], q2: [[720, 480], [960, 270], [1200, 480]], q4: [[760, 250], [1160, 250], [960, 390], [760, 530], [1160, 530]] };
film("See it without counting", (t) => {
  R.go(); const q = t >= at("q4") - 0.3 ? "q4" : t >= at("q2") - 0.3 ? "q2" : "q1", ans = { q1: "two", q2: "three", q4: "five" }[q], f = q + ".end+0.35", on = t >= at(f) && t < at(f) + 1.15, rev = t >= at(ans), inD = t > at("dice") - 0.3 && t < at("q4") - 0.4, pts = L2[q];
  D.forEach((e, i) => { const s = pts[i] && !inD && t < at("you") - 0.3 ? 1 : 0; op(e, s); if (pts[i]) set(e, { cx: pts[i][0], cy: pts[i][1] + (rev ? hop(ans, 24) : 0), fill: { q1: C.blue, q2: C.red, q4: C.leaf }[q] }); });
  // The lid slides up for a moment, then covers the dots until the answer.
  const up = on ? Math.min(1, (t - at(f)) / 0.14, (at(f) + 1.15 - t) / 0.14) : rev ? go(ans + "-0.1", 0.3) : 0, last = t > at("you") - 0.3; put(lid, 960, 118, 1, 0, Math.max(0.001, 1 - up)); op(lid, inD || last || up > 0.99 || t < at("quick") - 0.4 ? 0 : 1); if (t < at("quick") - 0.4) D.forEach((e, i) => op(e, t > at("game:dots") && t < at("game:hide") && pts[i] ? pop("game:dots", 0.3) : 0));
  const roll = clamp((t - at("pip.end+0.1")) / 1.2), face = t < at("d1") ? 1 : t < at("pip.end+0.1") ? [1, 2, 3, 4, 5].findLast((i) => t >= at(`d${i}`)) : roll < 1 ? 1 + (Math.floor(roll * 11) * 5) % 6 : 4;
  op(dice, inD ? 1 : 0); dice.show(face); const thr = t > at("pip") - 0.3 && roll <= 0; put(dice, 960 + (thr ? 400 * go("pip-0.3", 0.5) : roll > 0 ? 400 * (1 - roll) : 0), 390 + (roll > 0 && roll < 1 ? -110 * Math.abs(Math.sin(roll * 9.4)) * (1 - roll) : 0) + hops(["d1", "d2", "d3", "d4", "d5"], 26, 0.35), 1.75 * pop("dice", 0.4), roll > 0 && roll < 1 ? -720 * (1 - roll) ** 1.4 : 0);
  const num = [["two", 2, "q2"], ["three", 3, "dice"], ["d1", 1, "d2"], ["d2", 2, "d3"], ["d3", 3, "d4"], ["d4", 4, "d5"], ["d5", 5, "pip"], ["four", 4, "q4"], ["five", 5, "you"]].findLast(([r]) => t >= at(r)); n.show(num ? num[1] : "", num && t < at(num[2]) - 0.2 ? pop(num[0], 0.35) : 0);
  op(hand, last ? go("you", 0.4) * (1 - go("bye-0.2", 0.3)) : 0); put(hand, 960, 470, 0.95); const h3 = go("you:three-0.2", 0.25); hand.show([h3, h3, h3, 0, 0]);
  const hm = [["q1", "two"], ["q2", "three"], ["q3", "four"], ["q4", "five"]].some(([a, b]) => t > at(a) && t < at(b)), yes = ["two", "three", "four", "five"].some((i) => during(i));
  noor.pose({ x: 270, y: 1015, s: 1.75, look: [0.9, -0.5], mood: yes ? "open" : hm ? "oh" : "smile", rh: t > at("bye") ? wave(1) : yes ? [80, -245] : undefined, up: hops(["two", "three", "four", "five"], 40) }); pp.pose({ x: 1640, y: 1015, s: 1.75, look: [-0.9, -0.5], talk: during("pip"), up: hops(["pip", "five"], 60), flap: roll > 0 && roll < 0.3 });
  st.burst("five", 960, 390, 640);
});
""")

page("4.4-zero-means-none", r"""
const A = G(), R = room(A); op(R.window, 0); const noor = kid("noor", A), sami = kid("sami", A); box(230, 790, 1460, 46, C.wood, A, 16); box(300, 836, 46, 260, C.dark, A, 0); box(1574, 836, 46, 260, C.dark, A, 0); const pp = pip(A), plate = P.plate(A, 420), bis = [0, 1, 2].map(() => P.biscuit(A)), n = badge(960, 210, 125, A);
const B = G(); box(0, 0, 1920, 1080, "#ffd88a", B, 0); const egg = ln("M960 190C1180 190 1230 420 1230 560C1230 760 1120 890 960 890C800 890 690 760 690 560C690 420 740 190 960 190Z", C.red, 70, B, { pathLength: 1, "stroke-dasharray": 1 }), ghost = ln("M960 190C1180 190 1230 420 1230 560C1230 760 1120 890 960 890C800 890 690 760 690 560C690 420 740 190 960 190Z", C.cream, 90, B); B.insertBefore(ghost, egg); const tip = dot(0, 0, 60, C.blue, B, { stroke: C.white, "stroke-width": 14 });
const S = G(), R2 = room(S, "#d7e8f0", "#6fa8d6"), n2 = kid("noor", S), p2 = pip(S), z = badge(960, 300, 170, S);
const K2 = G(); box(0, 0, 1920, 1080, "#26345c", K2, 0); for (let i = 0; i < 40; i++) dot((i * 397) % 1920, (i * 233) % 860, 3 + (i % 3) * 2, C.white, K2); oval(960, 1100, 1300, 190, "#5b6f9e", K2); const flame = shape("", "#ff9d3b", K2), roc = G(K2); shape("M-60 0L-110 60V-60L-60 -110ZM60 0L110 60V-60L60 -110Z", C.blue, roc); shape("M-70 10V-190Q-60 -300 0 -350Q60 -300 70 -190V10Z", C.cream, roc); shape("M-58 -238Q-40 -316 0 -350Q40 -316 58 -238Z", C.red, roc); dot(0, -150, 42, C.blue, roc); dot(0, -150, 30, C.sky, roc); box(-46, 4, 92, 26, C.dark, roc, 8); const cd = say(1460, 560, "", 420, C.gold, K2), st = stars();
film("Zero means none", (t) => {
  R.go(); R2.go(); scenes([[A], [B, "draw-0.3"], [S, "funny-0.3"], [K2, "down-0.3"], [S, "you-0.3"]]);
  put(plate, 960, 776, 1.1); bis.forEach((b, i) => { const r = ["n:one-0.3", "s:one-0.3", "p:me-0.3"][i], k = go(r, 0.55), x1 = [560, 1130, 1480][i], y1 = [560, 560, 700][i]; const x0 = [800, 960, 1120][i]; put(b, x0 + (x1 - x0) * k, 728 + (y1 - 728) * k - 200 * k * (1 - k), 1.6 * (1 - 0.35 * k)); op(b, t > at(r) + 1 ? 0 : 1); });
  counter(n, [["plate:three", 3], ["n:two", 2], ["s:one#2", 1], ["zero:zero", 0]]); if (t > at("p:me") && t < at("zero:zero")) n.show("?", during("how", 0, 3) ? 1 : 0, C.blue);
  noor.pose({ x: 400, y: 1010, s: 1.9, look: [0.8, 0.2], mood: during("n", 0, 0.8) || during("zero") ? "open" : during("none") ? "oh" : "smile", rh: during("n:one", 0.3, 0.4) ? [90, -190] : undefined }); sami.pose({ x: 1330, y: 1010, s: 1.9, look: [-0.8, 0.2], mood: during("s", 0, 0.8) || during("zero") ? "open" : during("none") ? "oh" : "smile", lh: during("s:one", 0.3, 0.4) ? [-90, -190] : undefined }); pp.pose({ x: 1590, y: 794, s: 1.7, look: [-0.8, 0.2], talk: during("p"), up: hop("p", 60) });
  const d = line("draw:draw", 3.4), e = d <= 0 ? 0 : d; set(egg, { "stroke-dashoffset": 1 - e }); op(egg, e > 0 ? 1 : 0); const pt = egg.getPointAtLength((egg.L ??= egg.getTotalLength()) * Math.min(1, e)); set(tip, { cx: pt.x, cy: pt.y });
  const fun = t < at("hats") - 0.3, end = t > at("you") - 0.3, ln1 = end || fun; n2.pose({ x: ln1 ? 420 : 250, y: 1000, s: 1.9, look: [Math.sin(t * 2.2) * (during("funny", 0, 2.6) || during("you", 0, 2.6) ? 1 : 0.1), 0], mood: during("ele") || during("hat0") || during("yes") || t > at("bye") ? "open" : during("funny", 0, 2.6) || during("you", 0, 2.6) ? "hmm" : "smile", rh: t > at("bye") ? wave(1) : undefined }); p2.pose({ x: ln1 ? 1530 : 1100, y: 1000, s: ln1 ? 1.8 : 3, look: [during("hats", 0, 2.6) ? 0 : -0.7, during("hats", 0, 2.6) ? -0.9 : 0], up: hop("hat0", 60) + hop("yes", 60), flap: during("yes", 0, 0.3) });
  const zz = end ? pop("yes", 0.4) : fun ? pop("ele", 0.4) : pop("hat0", 0.4); z.show(0, zz); if (!ln1) put(z, 660, 280, Math.max(0.001, zz * 0.9));
  const up = clamp((t - at("r0+0.35")) / 2.2) ** 2 * 1500, w = t > at("r0") ? 1 : 0; put(roc, 960 + (t > at("r1") && up < 40 ? 5 * Math.sin(t * 60) : 0), 930 - up, 1.7); const fl = 130 + 40 * Math.sin(t * 40); set(flame, { d: `M${900} ${985 - up}Q960 ${985 - up + fl * 2.4} 1020 ${985 - up}Z` }); op(flame, w);
  const c = [["r3", 3], ["r2", 2], ["r1", 1], ["r0", 0]].findLast(([r]) => t >= at(r)); set(cd, { text: c ? c[1] : "" }); if (t > at("zero") && t < at("draw") - 0.3) st.burst("zero:zero", 960, 210, 420);
});
""")

page("4.5-pushing-harder", r"""
const A = G(), M = meadow(A); box(0, 800, 1920, 190, "#e4cb94", A, 0); const l1 = (M.flowers.forEach((f) => op(f, 0)), ln("", C.blue, 18, A)), l2 = ln("", C.red, 18, A), f1 = P.flag(A, C.blue), f2 = P.flag(A, C.red), goal = G(A); ln("M0 0V-330H230V-30", C.white, 20, goal); for (let i = 1; i < 6; i++) ln(`M${i * 38} -326V-20M0 ${-i * 55}H228`, C.white, 4, goal, { opacity: 0.7 });
const ball = P.ball(A, C.red, 62), noor = kid("noor", A), sami = kid("sami", A), pp = pip(A), st = stars();
const B = G(), R = room(B); op(R.window, 0); const n2 = kid("noor", B), pu = Array.from({ length: 10 }, () => ln("", C.blue, 11, B));
const ez = (r, d) => { const p = clamp((window.L.line(r, d))); return 1 - (1 - p) ** 2.6; };
film("Pushing harder", (t) => {
  M.go(); R.go(); scenes([[A], [B, "you-0.3"]]); const x0 = 520, y = 880, a = ez("small:push", 1.9), b = ez("big:push", 2.6), c = ez("tiny-0.3", 1), d = ez("help:push+0.1", 1.5);
  // The ball comes back to Sami before each push.
  const r1 = go("big-0.1", 0.5), r2 = go("pip-0.4", 0.6), r3 = go("help-0.1", 0.5), pos = x0 + 260 * a * (1 - r1) + 980 * b * (1 - r2) + 90 * c * (1 - r3) + 1210 * d; put(ball, pos, y - 62 + 4, 1, ((pos - x0) / 62) * 57.3);
  const F1 = pop("stop:flag", 0.4), F2 = pop("far", 0.4), cl = 1 - go("pip-0.3", 0.5); put(f1, x0 + 260, 800, 1.2 * Math.max(0.001, F1 * cl)); put(f2, x0 + 980, 800, 1.2 * Math.max(0.001, F2 * cl)); op(f1, F1 * cl); op(f2, F2 * cl);
  const k1 = go("look:small", 0.6) * cl, k2 = go("look:big", 0.9) * cl; set(l1, { d: `M${x0} 915h${Math.max(1, 260 * k1)}` }); set(l2, { d: `M${x0} 955h${Math.max(1, 980 * k2)}` }); op(l1, k1 > 0 ? 1 : 0); op(l2, k2 > 0 ? 1 : 0);
  const G1 = go("help-0.2", 0.5); put(goal, 1600 + 400 * (1 - G1), 905, 1.1); op(goal, G1); const push = (r, f) => { const q = t - at(r); return q > -0.5 && q < 0.5 ? f * (q < 0 ? -0.7 * (q + 0.5) * 2 : 1 - q * 2 * 0.6) : 0; }, h = push("small:push", 20) + push("big:push", 48) + push("help:push", 48), pipOn = t > at("pip") - 0.4, together = t > at("help") - 0.2;
  sami.pose({ x: together ? 330 : 330 - 110 * go("pip-0.4", 0.5), y: 930, s: 1.6, look: [0.9, 0.2], lean: h * 0.25, rh: [78 + h * 0.9, -92 + Math.abs(h) * 0.3], lh: h ? [40 + h * 0.9, -96] : undefined, mood: h > 5 || during("far") || during("goal") ? "open" : "smile", up: hop("goal", 60) });
  const N = go("help-0.3", 0.5); op(noor, N); noor.pose({ x: 105 - 300 * (1 - N), y: 965, s: 1.6, look: [0.9, 0], lean: h * 0.2, rh: [78 + h * 0.8, -100], mood: "open", up: hop("goal+0.15", 60) });
  const P0 = go("pip-0.4", 0.5); op(pp, P0); const tn = push("tiny-0.3", 40); pp.pose({ x: 424 + tn * 0.7 - (together ? -10 : 0), y: together ? 1040 : 885, s: 1.25, look: [0.9, 0], talk: during("pip"), flap: during("pip2", 0, 2) || (t > at("tiny") - 0.4 && t < at("tiny") + 0.4), up: hop("pip", 40) + hop("goal+0.3", 70) }); st.burst("goal", 1700, 640, 420);
  const s = during("you:softly", 0, 1.2), H = during("you:hard", 0, 1.3), end = t > at("bye"); n2.pose({ x: 700, y: 1010, s: 2.5, look: [0.8, 0.3], mood: s || H ? "oh" : "smile", rh: end ? wave(1) : [132, -184], front: !end }); pu.forEach((e, i) => { const q = (t * (H ? 2.6 : 1) + i / 10) % 1, L0 = H ? 90 : 36; op(e, (s || H) && !end ? (H ? 1 : i % 3 ? 0 : 0.8) * Math.sin(q * 3.14) : 0); set(e, { d: `M${790 + q * 150} ${545 + ((i * 37) % 60) - 20}h${L0 * 0.6}` }); });
});
""")
