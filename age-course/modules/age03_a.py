"""Age 3: the pictures of lessons 3.1 to 3.5."""
from kidkit import page

page("3.1-one-two-three", r"""
const M = meadow(); oval(960, 850, 660, 175, "#7fc4e0"); oval(960, 845, 620, 155, "#9ad5ea");
const rip = [0, 1, 2].map(() => [0, 1].map(() => oval(0, 0, 10, 4, "none", "art", { stroke: C.white, "stroke-width": 6 })));
const ducks = [0, 1, 2].map(() => P.duck()), drops = [0, 1, 2].map(() => Array.from({ length: 9 }, () => dot(0, 0, 9, "#d9f1fa")));
const noor = kid("noor"), pp = pip(), nums = [0, 1, 2].map(() => badge(0, 0, 78)), st = stars(), hand = palm();
const X = [560, 960, 1360], Y = [870, 805, 870], land = ["one:one-0.15", "two:one-0.2", "three:one#2-0.2"], from = ["look.end-0.2", "two-0.5", "three-0.4"], first = ["one:one", "two:two", "three:three"];
op(M.flowers[4], 0); op(M.flowers[5], 0);
film("One, two, three", (t) => {
  M.go();
  ducks.forEach((d, i) => {
    const a = at(from[i]), b = at(land[i]), k = clamp((t - a) / (b - a)), jump = clamp((k - 0.7) / 0.3), away = go("bye", 2.2) * 1900;
    const y = 770 + (Y[i] - 770) * jump - (k < 0.7 ? 14 * Math.abs(Math.sin(k * 30)) : 260 * jump * (1 - jump));
    const mine = ["c", "d"].map((c) => c + (i + 1)).concat([["pip:one"], ["pip:two", "pip:four-0.1"], ["pip:three"]][i]);
    put(d, -300 + (X[i] + 300) * k + away, y + (k >= 1 ? 6 * Math.sin(t * 2 + i) : 0) + hops(mine, 55, 0.45), 1.45, k > 0 && k < 1 ? -10 * Math.sin(jump * 3.14) : 0); d.go(k > 0 && k < 1 ? 1 : 0);
    rip[i].forEach((r, j) => { const q = (t * 0.5 + j / 2 + i / 3) % 1; set(r, { cx: X[i], cy: Y[i] + 4, rx: 90 + 110 * q, ry: 22 + 26 * q }); op(r, k >= 1 && away < 1 ? (1 - q) * 0.8 : 0); });
    drops[i].forEach((e, j) => { const q = (t - b) / 0.8, u = (j / 8) * 3.14; op(e, q > 0 && q < 1 ? 1 - q : 0); set(e, { cx: X[i] + Math.cos(u) * 230 * q, cy: Y[i] - Math.sin(u) * 840 * q * (1 - q) - 20 }); });
    // The number above each duck. Pip says two for the second duck, then comes back to it and says four.
    let n = i + 1, k2 = Math.max(pop(first[i], 0.4) * (1 - go("lets", 0.3)), pop("c" + n, 0.4) * (1 - go("pip-0.3", 0.3)), pop("d" + n, 0.4) * (1 - go("fingers-0.2", 0.3)));
    const w = pop("pip:" + ["one", "two", "three"][i], 0.4) * (1 - go("rule", 0.3)); if (w > k2) { k2 = w; if (i === 1 && t > at("pip:four")) n = 4; }
    nums[i].show(n, k2, n === 4 ? C.blue : C.red); put(nums[i], X[i] + 20 + (n === 4 ? shake("oops", 26, 1.4, 4) : 0), Y[i] - 275, Math.max(0.001, k2));
  });
  st.burst("all", 960, 560, 420); if (t > at("yes")) st.burst("yes", 960, 560, 420); if (t > at("great")) st.burst("great", 960, 480, 420);
  const c = ["c1", "c2", "c3", "d1", "d2", "d3"].findIndex((m) => t >= at(m) - 0.1 && t < at(m) + 0.8), up = during("all", 0, 0.8);
  noor.pose({ x: 190, y: 985, s: 1.5, look: [t < at("fingers") ? 0.9 : 0.2, 0], rh: t > at("bye") ? wave(1) : c >= 0 ? [96 + 8 * (c % 3), -165] : up ? [70, -255] : undefined, lh: up ? [-70, -255] : undefined, mood: during("oops", 0, 0.5) ? "oh" : during("one", 0, 1) || during("two", 0, 1) || during("three", 0, 1) || up || t > at("fingers") ? "open" : "smile", up: hop("all", 40) + hop("yes", 40) });
  pp.pose({ x: 1720, y: 985, s: 1.55, look: [-0.9, 0], talk: during("pip") || during("yes"), up: hop("pip", 60) + hop("yes", 80) + hop("yes+0.6", 60), flap: during("yes", 0, 0.5), tilt: during("oops", 0, 0.8) ? 10 : 0 });
  const F = go("fingers", 0.5) * (1 - go("bye-0.3", 0.4)); op(hand, F); put(hand, 960, 330 + 200 * (1 - F), 1.15); hand.show([0, 1, 2].map((i) => clamp(pop("fingers+" + (0.8 + i * 0.7), 0.4))).concat(0, 0));
});
""")

page("3.2-one-for-you", r"""
const R = room(); op(R.window, 0); const A = G(), noor = kid("noor", A), sami = kid("sami", A); box(230, 790, 1460, 46, C.wood, A, 16); box(300, 836, 46, 260, C.dark, A, 0); box(1574, 836, 46, 260, C.dark, A, 0); const pp = pip(A);
const tray = G(A); box(-260, -10, 520, 24, C.dark, tray, 10);
const cups = [C.red, C.blue, C.green].map((c) => P.cup(A, c)), bis = [0, 1, 2, 3].map(() => P.biscuit(A)), crumbs = [0, 1, 2].map((i) => { const g = G(A); shape(["M0 0L0 -38A38 38 0 0 1 33 19Z", "M0 0L33 19A38 38 0 0 1 -33 19Z", "M0 0L-33 19A38 38 0 0 1 0 -38Z"][i], "#e6b574", g, { stroke: "#d9a05b", "stroke-width": 6 }); dot([13, 0, -13][i], [-10, 22, -10][i], 6, "#6d3f22", g); return g; });
const F = G(), socks = [], feet = [0, 1].map((i) => { const f = G(F); box(-60, -960, 120, 1000, "#b97f55", f, 50); oval(50, 20, 100, 52, "#b97f55", f); return put(f, i ? 1200 : 700, 780); }); for (const i of [0, 1]) socks.push(P.sock(F, C.red, "stripes")); const st = stars();
const X = [480, 910, 1330];
film("One for you, one for me", (t) => {
  R.go(); const gone = go("bis-0.4", 0.5), feetOn = t > at("you:can") - 0.1 && t < at("bye") - 0.3; op(A, feetOn ? 0 : 1); op(F, feetOn ? 1 : 0); put(F, 0, -900 * (1 - go("you:can-0.1", 0.6)));
  const who = (id) => t >= at(id) - 0.2 && t < at(id) + 1.4, yay = during("every", 0, 1);
  noor.pose({ x: 440, y: 1010, s: 1.95, lh: t > at("bye") - 0.3 ? wave(-1) : undefined, look: [0.3, 0.4], mood: who("n") || yay || during("half", 0, 1) ? "open" : during("none") ? "oh" : "smile", up: hop("every", 40) });
  sami.pose({ x: 870, y: 1010, s: 1.95, look: [during("none") || during("need") ? 0.8 : 0, 0.4], mood: during("none") || during("need") ? "oh" : who("s") || yay || during("half", 0, 1) ? "open" : "smile", up: hop("every+0.15", 40) });
  pp.pose({ x: 1290, y: 794, s: 1.9, look: [-0.4, 0.2], talk: during("none") || during("pipe"), up: hop("got", 60) + hop("every+0.3", 70) + hop("pipe", 80), tilt: during("none", 0, 0.8) ? -6 : 0, flap: during("got", 0, 0.4) || during("pipe") });
  const T1 = go("cups-0.2", 0.4) * (1 - go("p", 0.4)); op(tray, T1); put(tray, 960, 300, Math.max(0.001, T1));
  // Two cups come first; the third arrives when Pip has none.
  cups.forEach((c, i) => { const a = i < 2 ? go("cups-0.2", 0.4) : go("got-0.6", 0.4), k = go(["n:noor-0.2", "s:sami-0.2", "got"][i], 0.7), x0 = [850, 1040, 1750][i], y0 = [290, 290, 420][i], x1 = X[i] + 150; put(c, x0 + (x1 - x0) * k, y0 + (796 - y0) * k - 200 * k * (1 - k), 1.6 * Math.max(0.001, a * (1 - gone))); op(c, a * (1 - gone)); });
  st.burst("every", 910, 420, 520);
  bis.forEach((b, i) => { const a = pop(["bis", "bis+0.15", "bis+0.3", "bis+0.45"][i], 0.4), k = i < 3 ? go(["bis:noor-0.1", "bis:sami-0.1", "bis:pip-0.1"][i], 0.6) : 0, left = i === 3 ? go("left", 0.6) : 0, x0 = 720 + 160 * i, x1 = i < 3 ? X[i] + 150 : x0, cut = i === 3 ? go("half:share", 0.25) : 0;
    put(b, x0 + (x1 - x0) * k + (960 - x0) * left + (i === 3 ? shake("left", 18, 1.2, 3) : 0), 240 + 490 * k - 100 * k * (1 - k) + 10 * left, 1.55 * (1 + 0.4 * left) * Math.max(0.001, a)); op(b, a > 0 && cut < 0.5 ? 1 : 0); });
  // The biscuit that is left is cut into three equal pieces.
  crumbs.forEach((b, i) => { const a = go("half:share", 0.25), k = go("half:share+0.6", 0.8); put(b, 960 + (X[i] + 150 - 960) * k, 250 + 385 * k - 100 * k * (1 - k), 2.17 - 0.75 * k); op(b, a >= 0.5 ? 1 : 0); });
  socks.forEach((s, i) => { const k = go(i ? "yes:that-0.2" : "yes:this-0.2", 0.6), x = i ? 1226 : 726; put(s, x + (1 - k) * (i ? 380 : -400), 700 + 90 * (1 - k), 1.75); }); if (t > at("yes")) st.burst("yes:that+0.4", 970, 600, 520);
});
""")

page("3.3-push-and-pull", r"""
const M = meadow(); const rope = ln("", C.red, 9), cart = P.cart(), bear = P.teddy(cart); put(bear, 0, -118, 0.62);
const noor = kid("noor"), A = G(), arr = shape("", C.gold, A, { stroke: C.white, "stroke-width": 8 });
// Sami and the drawer.
const S2 = G(), R = room(S2), chest = G(S2); box(980, 420, 560, 520, C.wood, chest, 20); box(1010, 450, 500, 130, "#b67a30", chest, 10); box(1010, 770, 500, 130, "#b67a30", chest, 10); dot(1260, 515, 18, C.gold, chest); dot(1260, 835, 18, C.gold, chest); box(1010, 610, 500, 130, "#6d4320", chest, 10); const drawer = G(S2), dback = box(1010, 598, 500, 60, "#8a5a33", drawer, 8), toy = P.ball(drawer, C.blue, 48), dfront = box(995, 610, 530, 132, "#d9a550", drawer, 12), knob = dot(1260, 676, 20, C.gold, drawer); const sami = kid("sami", S2);
// The swing.
const S3 = G(), M3 = meadow(S3); ln("M620 960L760 210L1420 210L1560 960M760 210L700 960M1420 210L1480 960", C.dark, 26, S3); const sw = G(S3); ln("M-90 0V470M90 0V470", C.cream, 9, sw); box(-120, 462, 240, 24, C.red, sw, 10); const pp = pip(sw), noor3 = kid("noor", S3);
const st = stars();
film("Push and pull", (t) => {
  M.go(); const p = clamp((t - at("push:push#2")) / 2.6), out = 1 - (1 - p) ** 3, q = clamp((t - at("rope:pull")) / 2.4), x = 640 + 900 * out - 900 * go("rope:pull", 2.4);
  put(cart, x, 905, 1.5); cart.go((x - 640) / 1.5); bear.go({ up: during("near", 0, 1) ? 1 : 0 });
  const inA = t < at("sami") - 0.4, inB = t >= at("sami") - 0.4 && t < at("swing") - 0.4; op(S2, inB ? 1 : 0); op(S3, t >= at("swing") - 0.4 ? 1 : 0);
  const pushing = show("push-0.2", "push:push#2+0.5", 0.3), pulling = show("rope:there", "near.end", 0.3), a1 = during("say", 0, 0.8), a2 = during("say2", 0, 0.9), k1 = go("say:push", 0.35), k2 = go("say2:pull", 0.5);
  let rh = [70 + 26 * pushing, -84 - 40 * pushing], lh; if (pulling) { const tug = 12 * Math.sin(t * 7) * (q > 0 && q < 1 ? 1 : 0); rh = [84 - 20 * go("rope:pull", 0.5) + tug, -120]; lh = [50 + tug, -112]; }
  if (t > at("say") - 0.2) { const r = a2 || t > at("say2") ? 1 - k2 : k1; rh = [52 + 60 * r, -130]; lh = [22 + 60 * r, -120]; }
  noor.pose({ x: 330, y: 960, s: 1.6, look: [0.9, 0.1], rh, lh, lean: pulling && q > 0 && q < 1 ? -9 : pushing * 6, mood: during("back", 0, 1.5) ? "hmm" : during("near", 0, 1) || a1 || a2 ? "open" : "smile" });
  // The string lies on the grass until Noor picks it up.
  const [hx, hy] = noor.out(rh), hold = show("rope:there", "near.end", 0.3), ex = x - 180, ey = 790, sx = hold ? hx : ex - 210 * go("push:push#2", 1.5) - 40, sy = hold ? hy : 962; set(rope, { d: `M${ex} ${ey}Q${(ex + sx) / 2} ${hold ? (ey + sy) / 2 + 70 * (1 - (q > 0 ? 1 : 0)) : 985} ${sx} ${sy}` });
  // The arrow that shows the way of the push or the pull.
  const big = (id, w) => show(id, id + "+1.6", 0.25), ap = Math.max(big("push:push#2"), big("say:push")), aq = Math.max(big("rope:pull"), big("say2:pull")); op(A, inA ? Math.max(ap, aq) : 0); const wob = 20 * Math.sin(t * 8); set(arr, { d: aq > ap ? arrow(1060 - wob, 420, 720 - wob, 420, 60) : arrow(720 + wob, 420, 1060 + wob, 420, 60) });
  // Sami pulls the drawer toward us, then shuts it.
  if (inB) { R.go(); const o = go("pull:pulls", 1.1) * (1 - go("close:pushes", 1)); put(drawer, -190 * o, 26 * o); put(toy, 1140, 660 - 60 * o, 1); op(toy, o > 0.15 ? 1 : 0); op(dback, o > 0.02 ? 1 : 0); set(dback, { width: 500 }); sami.pose({ x: 760 - 170 * o, y: 960, s: 1.7, look: [0.9, 0], rh: t > at("pull") - 0.3 ? [Math.min(150, (1010 - 760) / 1.7), -150] : [66, -90], lean: during("pull:pulls".slice(0, 4), 0, 0) ? -6 : 0, mood: t > at("pull") ? "open" : "hmm" }); }
  if (t >= at("swing") - 0.4) { M3.go(); const T1 = at("wee"), T2 = at("wee:push#2"), w = 2.1, amp = (u) => (t > u ? 1 : 0); const ang = t < T1 ? 0 : t < T2 ? -17 * Math.sin(w * (t - T1)) : -(17 * Math.sin(w * (T2 - T1)) * Math.cos(w * (t - T2)) + 27 * Math.sin(w * (t - T2)) * Math.min(1, (t - T2) * 2)) * Math.exp(-0.05 * (t - T2));
    put(sw, 1090, 210, 1, ang); pp.pose({ x: 0, y: 462, s: 1.5, look: [-0.3, 0], talk: during("pip"), flap: during("wee", 0, 1), mood: "smile" }); const hit = Math.max(show("wee-0.15", "wee+0.3", 0.15), show("wee:push#2-0.15", "wee:push#2+0.3", 0.15)); noor3.pose({ x: 670, y: 980, s: 1.6, look: [0.9, -0.2], rh: t > at("bye") ? wave(1) : [70 + 80 * hit, -90 - 70 * hit], lh: [-50 + 170 * hit, -90 - 60 * hit], lean: 8 * hit, mood: t > at("wee") ? "open" : "smile" }); }
  st.burst("you", 960, 420, 420);
});
""")

page("3.4-big-and-small", r"""
const M = meadow(), A = G(), big = P.bear(A), cub = P.bear(A, "#b98149"), hb = P.hat(A, C.red), hs = P.hat(A, C.blue);
const B = G(), pp = pip(B), ant = P.ant(B), big2 = P.bear(B), D = G(), noor = kid("noor", D), s1 = G(D), s2 = G(D), st = stars(); for (const s of [s1, s2]) P.spoon(s);
film("Big and small", (t) => {
  M.go(); const a = t < at("pip") - 0.4, b = !a && t < at("say") - 0.4; op(A, a ? 1 : 0); op(B, b ? 1 : 0); op(D, t >= at("say") - 0.4 ? 1 : 0);
  if (a) {
    const kb = go("bear-0.3", 0.7), ks = go("cub-0.3", 0.7), up = show("hats", "good.end", 0.3), S = 2.1, s = 1.05, sad = t > at("oh") && t < at("fix");
    put(big, 620, 960 + 700 * (1 - kb) + hop("good", 50), S); big.go({ up: during("good", 0, 1) ? 1 : 0, mood: sad ? "sad" : "smile", tilt: during("oh") ? 5 * Math.sin(t * 5) : 0 }); put(cub, 1330, 960 + 700 * (1 - ks) + hop("good+0.1", 70), s); cub.go({ up: during("good", 0, 1) ? 1 : 0, mood: sad ? "sad" : "smile" });
    // Hats: on show, on the wrong heads, then swapped.
    const w = go("wrong:put", 0.8), f1 = go("fix:big", 0.9), f2 = go("fix2:small", 0.9), topB = 960 - 292 * S + 30, topS = 960 - 292 * s + 14, lift = go("fix", 0.4);
    const mixp = (...k) => { let [x, y] = k[0]; for (let i = 1; i < k.length; i += 2) { x += (k[i][0] - x) * k[i + 1]; y += (k[i][1] - y) * k[i + 1]; } return [x, y]; }, good = hop("good", 50), good2 = hop("good+0.1", 70);
    let [x, y] = mixp([840, 330], [1330, topS + 130], w, [1000, 250], lift, [620, topB], f1); put(hb, x, y + good, 1.75 * pop("hats:big", 0.4) + 0.0001, during("oh") ? 3 * Math.sin(t * 5) : 0);
    [x, y] = mixp([1090, 330], [620, topB - 8], w, [1250, 330], lift, [1330, topS], f2); put(hs, x, y + good2, 0.86 * pop("hats:small", 0.4) + 0.0001, during("oh") ? -4 * Math.sin(t * 6) : 0);
    st.burst("good", 960, 430, 460);
  }
  if (b) { const k = go("ant-0.2", 0.8), z = go("next-0.1", 1); put(big2, 620 - 1300 * (1 - z), 975, 2.6); big2.go(); pp.pose({ x: 960 + 230 * z, y: 960, s: 2.6 - 1.3 * z, talk: during("pip") || during("pip2"), look: z > 0.5 ? [-0.8, -0.8] : k ? [0.8, 0.8] : [0.2, 0], up: hop("pip", 60) + hop("pip2", 50), flap: during("pip", 0, 0.2) }); put(ant, 1500 + 500 * (1 - k), 965, 1.5 + 0.8 * (1 - z)); }
  else if (!a) { const u = show("say:high-0.8", "say2-0.2", 0.5), d = show("say2:small-0.2", "you-0.2", 0.5), y = go("you-0.2", 0.6); noor.pose({ x: 960 - 480 * y, y: 975, s: (1.9 + 0.75 * u - 0.95 * d) * (1 - 0.12 * y), lh: u > 0.3 ? [-74, -262] : d > 0.3 ? [-34, -96] : undefined, rh: t > at("bye") ? wave(1) : u > 0.3 ? [74, -262] : d > 0.3 ? [34, -96] : undefined, mood: u > 0.3 || y ? "open" : d > 0.3 ? "shut" : "smile", up: 0 }); put(s1, 1250, 480, 3 * pop("you:big", 0.5) + 0.0001, -20); put(s2, 1290, 800, 1.1 * pop("you:small", 0.5) + 0.0001, -20); }
});
""")

page("3.5-fast-and-slow", r"""
const M = meadow(); shape("M0 750Q900 690 1920 750V985Q900 925 0 985Z", "#e8cf9a"); const goal = P.carrot(), rab = P.rabbit(), sn = P.snail(), puff = [0, 1, 2, 3].map(() => dot(0, 0, 16, C.white));
const H = G(), veil = box(0, 0, 1920, 1080, "#ffe3a8", H, 0), noor = kid("noor", H), sami = kid("sami", H), bang = Array.from({ length: 6 }, (_, i) => ln(`M${70 * Math.cos(i * 1.047)} ${70 * Math.sin(i * 1.047)}L${110 * Math.cos(i * 1.047)} ${110 * Math.sin(i * 1.047)}`, C.red, 12, G(H)));
const Q = G(), M2 = meadow(Q); shape("M0 800H1920V980H0Z", "#cfd3d8", Q); const pp = pip(Q), car = P.car(Q), tur = P.turtle(Q), n3 = kid("noor", Q), st = stars();
film("Fast and slow", (t) => {
  const g = at("go:go"), rx = 230 + 1290 * clamp((t - g) / 1.6), t2 = at("there:comes") + 0.6, sx = 230 + 1290 * clamp((t - g) / (t2 - g)), run = t > g && t < g + 1.6;
  for (const f of M2.flowers) op(f, 0); const race = t < at("clap") - 0.4, claps = !race && t < at("pip") - 0.4; op(H, claps ? 1 : 0); op(Q, t >= at("pip") - 0.4 ? 1 : 0);
  if (race) { M.go(); put(goal, 1700, 870, 1.8, 5 * Math.sin(t * 2)); put(rab, rx + 40 * go("rab-0.2", 0.5) - 40 - 300 * (1 - go("rab-0.4", 0.6)), 805 + (during("fast", 0, 1.4) ? hops(["fast", "fast+0.6", "fast+1.2"], 60) : 0), 1.35); rab.go(run ? (t - g) * 3.4 : 0); put(sn, sx - 300 * (1 - go("snail-0.4", 0.6)), 950 + hop("there:done", 20), 1.25); sn.go(t > g ? sx : 0);
    puff.forEach((e, i) => { const q = (((t - g) * 2.5 + i / 4) % 1); set(e, { cx: rx - 110 - 120 * q, cy: 815 - 20 * q, r: 8 + 18 * q }); op(e, run ? 0.9 - q * 0.9 : 0); }); st.burst("there:done", 1520, 620, 340); }
  if (claps) { const f0 = at("clap.end") + 0.15, s0 = at("clap2.end") + 0.3, F = Array.from({ length: 7 }, (_, i) => f0 + 0.22 * i), S = [0, 1, 2].map((i) => s0 + i), all = [...F, ...S], slow = t > at("clap2") - 0.1, w = slow ? 0.42 : 0.1, near = Math.min(...all.map((c) => (t < c ? (c - t) / w : (t - c) / (slow ? 0.5 : 0.11)))), open = clamp(near), hit = all.some((c) => t >= c && t < c + 0.16);
    set(veil, { fill: slow ? "#cfe3c0" : "#ffd9a8" }); const h = (s) => [[-8 - 62 * open, -150 - 12 * open], [8 + 62 * open, -150 - 12 * open]]; const [lh, rh] = h(); noor.pose({ x: 660, y: 960, s: 2, lh, rh, mood: "open", tilt: slow ? 5 * Math.sin(t * 1.5) : 0, up: slow ? 0 : hit ? -12 : 0 }); sami.pose({ x: 1260, y: 960, s: 2, lh, rh, mood: "open", up: slow ? 0 : hit ? -12 : 0 });
    bang.forEach((b, i) => { op(b.parentNode, hit ? 1 : 0); put(b.parentNode, i < 3 ? 660 : 1260, 640, 1); }); bang.forEach((b, i) => put(b.parentNode, i % 2 ? 660 : 1260, 650, 1.1, i * 7)); }
  if (t >= at("pip") - 0.4) { M2.go(); const f = go("fly", 1.3), z = go("quiz-0.3", 0.5), wk = clamp((t - at("walk")) / 3.4), back = t > at("walk") - 0.15;
    pp.pose({ x: back ? 520 + 330 * wk : 520 + 1700 * f, y: 960, s: 1.9, look: [0.6, 0], talk: during("pip"), flap: t > at("fly") - 0.2 && f < 1, up: back ? 0 : -330 * Math.sin(f * 2.6), tilt: f > 0 && f < 1 ? -14 : 0, walk: back ? wk * 7 : 0 }); op(pp, z ? 1 - z : 1);
    const c = clamp((t - at("car")) / 1.4), d = clamp((t - at("car")) / 9); op(car, z); op(tur, z); put(car, 460 + 1800 * c * c, 860, 1.7); car.go((1800 * c * c) / 1.7); put(tur, 460 + 330 * d, 968, 1.15);
    // Noor walks like a snail, then runs like a rabbit.
    const w = t > at("you") - 0.2, sl = Math.max(0, Math.min(t, at("you:then")) - at("you")), ru = Math.max(0, t - at("you:then")), nx = Math.min(1250, 300 + 90 * sl + 620 * ru), run = ru > 0 && nx < 1250; op(n3, w ? 1 : 0); op(tur, z * (w ? 0 : 1)); op(car, z * (w ? 0 : 1));
    if (w) n3.pose({ x: nx, y: 975, s: 1.9, look: [0.8, 0], walk: nx >= 1250 ? 0 : sl * 0.9 + ru * 4.5, lean: run ? 9 : 0, up: run ? -14 * Math.abs(Math.sin(ru * 14)) : 0, rh: t > at("bye") ? wave(1) : undefined, mood: run || t > at("bye") ? "open" : "smile" }); st.burst("you", 960, 420, 420); }
});
""")
