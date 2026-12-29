// Module 1: thinking with data
lesson({
  id: "1.1", yt: "What Is Statistics Really For? Signal, Noise and Luck", thumb: { scene: 1, at: "f+1.3", words: "Real, or just luck?", c: "r", view: [150, 100, 1620] },
  about: "Fourteen of twenty people feel better with a new tablet, ten of twenty with the old one. Is the new one better, or was it luck? This first lesson of the course answers the question by shuffling, and shows what statistics is for: telling a signal from noise. No earlier knowledge is needed.",
  learn: ["What signal and noise mean", "How shuffling shows what luck alone can do", "Why more people make a clearer answer", "The three jobs of statistics: describe, infer, decide", "Why children were split by lot in the 1954 polio vaccine trial"],
  refs: ["os", "ims", "Paul Meier, The Biggest Public Health Experiment Ever, on the 1954 polio vaccine trial (PDF): https://webpages.math.luc.edu/~mgb/courses/s335/MeierPolio.pdf", "University of Pennsylvania, Salk polio vaccine trials, the table of results: https://www2.math.upenn.edu/~deturck/m170/wk4/lecture/case4.html"],
  tags: ["what is statistics", "signal and noise", "randomization test", "statistics introduction"],
  scenes: [
    { name: "A small question", say: [
      "Welcome. We start with a small question, with invented numbers. A company has made a [a]new headache tablet. Is it better than the [b]old one?",
      "To find out, they invite [c]forty people with a headache. Twenty of them, chosen by lot, get the [d]new tablet. The other twenty get the [e]old one.",
      "An hour later, they ask everyone: is your headache gone? With the new tablet, [f]fourteen people say yes. With the old one, [g]ten people say yes.",
      ["Fourteen is more than ten. So the new tablet is better. [h]Or is it? What would you say?", 2.5]],
      draw: (s) => {
        s.t(960, 230, "Real, or just luck?", 130, { c: "o" }).in(0.1).out("a-0.7", 0.4); const luck = s.pick(s.rng(12), 40, 24); s.people(s.rows(960, 620, 10, 4, 150, 140), 104, "q").in(0.2, 1.2).color(1.5, (i) => (luck.includes(i) ? "e" : "q"), 1.8).out("a-0.7", 0.4);
        s.pill(620, 420, 1.9, "r").in("a-0.3").mv("d-0.4", 385, 185).sc("d-0.4", 0.5); s.pill(1300, 420, 1.9, "b").in("b-0.3").mv("d-0.4", 1320, 185).sc("d-0.4", 0.5);
        s.t(620, 610, "new", 80, { c: "r" }).in("a").mv("d-0.4", 535, 183); s.t(1300, 610, "old", 80, { c: "b" }).in("b").mv("d-0.4", 1465, 183);
        const A = s.rows(480, 525, 5, 4, 132, 140), B = s.rows(1440, 525, 5, 4, 132, 140), sh = s.pick(s.rng(4), 40, 40), good = (i) => i % 20 < (i < 20 ? 14 : 10);
        s.people(s.rows(960, 810, 20, 2, 84, 130), 104, "q").in("c-0.2", 1.2).move("d-0.4", (i) => (sh[i] < 20 ? A[sh[i]] : B[sh[i] - 20]), 1.2, 1).color("f-0.3", (i) => (sh[i] < 20 && good(sh[i]) ? "e" : "q"), 0.8).color("g-0.3", (i) => (good(sh[i]) ? "e" : "q"), 0.8);
        s.t(480, 890, "{e:14} of 20", 110).in("f"); s.t(1440, 890, "{e:10} of 20", 110).in("g"); s.t(960, 1000, "{e:green}: headache gone", 46, { c: "q" }).in("f+0.8");
        s.t(960, 530, "better?", 120, { c: "r", i: true }).in("h", "pop");
      } },
    { name: "What luck can do", say: [
      "Let us play the doubter. Suppose both tablets are [a]equally good. Then each person would have got better, or not, whichever tablet they took.",
      "[b]Twenty-four people got better. In the doubter's world, the same twenty-four would have got better [c]anyway. Only one thing was left to chance: who was sent to which [d]side.",
      "So let us send them again. We [e]shuffle all forty people, and split them. This time it is eleven against [f]thirteen. The old tablet looks better. Shuffle [g]again. Thirteen against [h]eleven. And [i]again. Fourteen against [j]ten, exactly what the company saw.",
      "Nothing about the tablets has changed, and still the numbers move. Differences that come from luck alone have a name. We call them [k]noise. A difference with a real cause behind it is a [l]signal."],
      draw: (s) => {
        const A = s.rows(480, 430, 5, 4, 132, 126), B = s.rows(1440, 430, 5, 4, 132, 126), u = s.rng(64), good = (i) => i % 20 < (i < 20 ? 14 : 10), at = (i) => (i < 20 ? A[i] : B[i - 20]);
        const p = s.people(Array.from({ length: 40 }, (_, i) => at(i)), 98, (i) => (good(i) ? "e" : "q")).in(0.1, 0.4);
        const mid = s.rows(960, 430, 8, 5, 66, 104), W = ["e", "g", "i"], N = ["f", "h", "j"]; let x = [14];
        W.forEach((m, k) => { const first = new Set(s.pick(u, 40, 20)), place = []; let a = 0, b = 0; for (let i = 0; i < 40; i++) place[i] = first.has(i) ? A[a++] : B[b++]; const ord = s.pick(s.rng(k + 1), 40, 40); p.move(`${m}-0.4`, (i) => mid[ord[i]], 0.7, 0.2).move(`${m}+0.75`, (i) => place[i], 0.7, 0.2); x.push([...first].filter(good).length); });
        const show = (t) => { let k = 0; N.forEach((m, j) => { if (t >= s.R(m) - 0.7) k = j + 1; }); return x[k]; };
        s.num(480, 760, () => `{e:${show(s.now())}} of 20`, 100).in(0.2); s.num(1440, 760, () => `{e:${24 - show(s.now())}} of 20`, 100).in(0.2);
        s.t(480, 160, "new", 74, { c: "r" }).in(0.2); s.t(1440, 160, "old", 74, { c: "b" }).in(0.2); s.t(960, 740, "new = old ?", 88, { c: "p" }).in("a").out("4-0.2");
        s.t(960, 900, "24 get better, whichever tablet they take", 62, { i: true, c: "q" }).in("b").out("4-0.2");
        s.t(620, 920, "{r:noise}: differences from luck", 62).in("k-0.3"); s.t(1400, 920, "{b:signal}: a real cause", 62).in("l-0.3");
      } },
    { name: "How far can luck go?", say: [
      "How far can luck go? Let a computer shuffle [a]ten thousand times. For each shuffle we write down the difference, new minus old, and pile the results [b]up.",
      "In the middle stands zero: no [c]difference. Most shuffles land near it. But a difference of plus four, or more, is not [d]rare at all. It happens in about one of [e]six shuffles. As often as rolling a [f]six with a die.",
      "So what did our forty people tell us? The new tablet may be better. But plain luck explains the result as well. The honest answer is: we cannot tell [g]yet."],
      draw: (s) => {
        const P = s.plane({ x: [-14, 14], y: [0, 0.28], box: [140, 150, 1080, 740], step: [4, 0], ticks: true, grid: false, names: ["new minus old", ""], nx: -200, size: 46 }).in(0.1), D = s.shuffles(11, 40, 24, 20, 10000), n = s.track(1, ["a-0.2", 3.2, 40], ["b-0.4", 3, 10000]);
        s.drops(P, D.slice(0, 40), { from: -15, w: 2, r: 15, at: "a-0.4", d: 3 }).out("b-0.6", 0.6); s.hist(P, D, n, { from: -15, w: 2, bins: 15, c: "b", hot: (x) => x > 3, hotAt: "d-0.4" }).in("b-0.7");
        s.num(1560, 230, () => `${Math.round(n()).toLocaleString("en-US")} shuffles`, 70, { c: "b" }).in("a-0.4");
        s.ln([[P.X(0), 160], [P.X(0), 890]], "k", 4, { dash: "10 12" }).in("c-0.6", "fade");
        s.ln([[P.X(3), 300], [P.X(3), 890]], "r", 6).in("d-0.5"); s.t(P.X(3) + 24, 330, "+4 or more", 58, { c: "r", a: "l" }).in("d-0.3");
        s.t(1560, 440, "1 in 6", 150, { c: "r" }).in("e-0.4", "pop"); const X = 1560, Y = 650; s.box(X, Y, 150, 150, "k", { fill: "w", r: 26 }).in("f-0.3"); [[-1, -1], [-1, 0], [-1, 1], [1, -1], [1, 0], [1, 1]].forEach(([a, b]) => s.dot(X + a * 36, Y + b * 42, 13, "k").in("f-0.2"));
        s.t(1560, 850, "we cannot tell yet", 66, { i: true, c: "p" }).in("g-0.8");
      } },
    { name: "More people", say: [
      "What if they ask more people? Now there are two [a]hundred in each group. And suppose the shares stay the same. Seventy percent get better with the new tablet, that is one hundred and [b]forty people. Fifty percent with the old one, one [c]hundred people.",
      "Shuffle again, ten [d]thousand times. In such a big crowd, lucky and unlucky people balance out. The pile gets narrow, compared with the size of the groups. Hardly any shuffle goes past [e]thirty.",
      "And our real difference? It is [f]forty. It stands far outside. Luck alone would do that about once in thirty [g]thousand shuffles. Now we may say it: the new tablet really is [h]better. The signal has come out of the noise."],
      draw: (s) => {
        const L = s.rows(480, 480, 20, 10, 40, 60), Q = s.rows(1440, 480, 20, 10, 40, 60);
        s.people([...s.rows(480, 480, 5, 4, 132, 126), ...s.rows(1440, 480, 5, 4, 132, 126)], 98, (i) => (i < 14 || (i >= 20 && i < 30) ? "e" : "q")).in(0.05, 0.2).out("a-0.95", 0.3);
        s.people([...L, ...Q], 44, "q").in("a-0.6", 0.9).color("b-0.8", (i) => (i < 140 ? "e" : "q"), 0.5).color("c-0.8", (i) => (i < 140 || (i >= 200 && i < 300) ? "e" : "q"), 0.5).out("2-0.1");
        s.t(480, 890, "{e:140} of 200", 92).in("b-0.2").out("2-0.1"); s.t(1440, 890, "{e:100} of 200", 92).in("c-0.2").out("2-0.1"); s.t(480, 130, "new", 70, { c: "r" }).in("a-0.4").out("2-0.1"); s.t(1440, 130, "old", 70, { c: "b" }).in("a-0.4").out("2-0.1");
        const P = s.plane({ x: [-55, 55], y: [0, 0.19], box: [140, 150, 1080, 740], step: [10, 0], ticks: true, grid: false, names: ["new minus old", ""], nx: -200, size: 42 }).in("2+0.2"), D = s.shuffles(5, 400, 240, 200, 10000), n = s.track(1, ["2+0.4", 1, 60], ["d-0.6", 3.4, 10000]);
        s.hist(P, D, n, { from: -57, w: 4, bins: 28, c: "b" }).in("2+0.4"); s.num(1560, 230, () => `${Math.round(n()).toLocaleString("en-US")} shuffles`, 70, { c: "b" }).in("2+0.4");
        [-30, 30].forEach((x) => s.ln([[P.X(x), 560], [P.X(x), 890]], "q", 4, { dash: "10 12" }).in("e-0.4", "fade"));
        s.arr(P.X(40), 560, P.X(40), 870, "r", 14).in("f-0.4"); s.t(P.X(40), 510, "+40", 76, { c: "r" }).in("f-0.4", "pop");
        s.t(1560, 450, "1 in 30,000", 104, { c: "r" }).in("g-0.6", "pop"); s.t(1560, 680, "a signal", 100, { c: "e" }).in("h-0.4");
      } },
    { name: "Three jobs", say: [
      "This is what statistics is for, and it has three jobs. The first is to [a]describe. We turn a heap of numbers into a few that a person can understand. Fourteen of twenty. Ten of twenty.",
      "The second is to [b]infer. We asked a few people, but we want to know about everyone. So we go from the few to the many, and we say how far off we may [c]be.",
      "The third is to [d]decide. What will happen next, and what should we do, although nobody can be [e]sure?",
      "This course follows that road. We begin with counting and drawing, and we end with the methods and the proofs that expert statisticians use. You need [f]nothing but some patience."],
      draw: (s) => {
        const X = [360, 960, 1560], T = [["Describe", "e", "a"], ["Infer", "b", "b"], ["Decide", "r", "d"]];
        s.t(960, 420, "What is statistics for?", 130, { c: "o" }).in(0.1).out("a-0.9", 0.3); s.t(960, 580, "three jobs", 90, { i: true, c: "q" }).in(1.2).out("a-0.9", 0.3);
        T.forEach(([w, c, m], i) => { s.box(X[i], 480, 520, 600, "l", { fill: "w", r: 26, sw: 4 }).in(`${m}-0.6`, "fade"); s.t(X[i], 245, w, 84, { c }).in(`${m}-0.4`); if (i) s.arr(X[i] - 334, 480, X[i] - 266, 480, "q", 10).in(`${m}-0.6`); });
        s.bars(270, 700, [0.7, 0.5], { w: 120, gap: 60, h: 440, c: ["e", "q"], labels: ["new", "old"], ls: 46, ly: 38, f: (v) => `${Math.round(v * 20)} of 20`, size: 42 }).in("a+0.8");
        const u = s.rng(9), pts = [], few = []; while (pts.length < 130) { const x = 735 + u() * 450, y = 340 + u() * 390; if (pts.every(([a, b]) => Math.hypot(a - x, b - y) > 25)) pts.push([x, y]); } pts.forEach((q, i) => { if (Math.hypot(q[0] - 905, q[1] - 560) < 78) few.push(i); }); const S = new Set(few);
        s.people(pts, 34, "l").in("b-0.2", 0.8).color("b+1.2", (i) => (S.has(i) ? "o" : "l")).color("c-2.6", (i) => (S.has(i) ? "o" : "b"), 1.4); s.ln(ring(905, 560, 104), "o", 7).in("b+1.2");
        const g = (t) => 600 - 95 * Math.sin(t / 58) - t * 0.32, pth = []; for (let t = 0; t <= 250; t += 10) pth.push([1340 + t, g(t)]); s.ln(pth, "k", 8).in("d-0.1"); const x0 = 1590, y0 = g(250); s.ln([[x0, y0], [1785, y0 - 200], [1785, y0 + 90]], "n", 0, { fill: "r", o: 0.22, close: true }).in("d+1.2", "fade"); s.ln([[x0, y0], [1785, y0 - 55]], "r", 7, { dash: "14 12" }).in("d+1.2", "fade"); s.t(1690, 700, "next?", 50, { c: "r", i: true }).in("d+1.4");
        s.t(960, 900, "326 lessons, from counting to proofs", 66, { i: true, c: "q" }).in("4+0.6");
      } },
    { name: "A real trial", say: [
      "Here is a real case. In the nineteen fifties, polio paralysed thousands of children every [a]summer. Jonas Salk had made a vaccine. Did it work?",
      "Most children never got the disease, so a small test would have shown only noise. In nineteen fifty-four, one large trial took in about four hundred [b]thousand children. By lot, half of them got the [c]vaccine. The other half got an injection that looked the same, but had no vaccine [d]in it.",
      "Among the children without the vaccine, one hundred and [e]fifteen were paralysed by polio. Among the children with the vaccine, [f]thirty-three.",
      "Could a lucky shuffle do that? Less than once in a [g]billion. The vaccine worked, and parents could finally trust [h]it."],
      draw: (s) => {
        s.t(960, 210, "Polio, USA, 1954", 100, { c: "k" }).in(0.1); s.t(960, 330, "Does Salk's vaccine work?", 70, { i: true, c: "q" }).in("a").out("b-0.8");
        const ill = new Set(s.pick(s.rng(8), 60, 9)); s.people(s.rows(960, 660, 20, 3, 84, 150), 104, "b").in(0.3, 1.6).color("a-1.6", (i) => (ill.has(i) ? "r" : "b"), 1).out("2-0.3", 0.4);
        s.cloud(s.rows(960, 640, 70, 25, 22, 17), "b", 5, 0.7).in("2+0.2").out("b-0.8", 0.4); s.dot(960 + 8.5 * 22, 640 - 3 * 17, 13, "r").in("2+2.2", "pop").out("b-0.8", 0.4); s.t(960, 930, "without the vaccine, polio paralysed about {r:1 child in 1,750}", 62).in("2+2.4").out("b-0.8", 0.4);
        s.t(960, 330, "about 400,000 children, split by lot", 66, { c: "q" }).in("b-0.5");
        s.box(500, 640, 760, 480, "l", { fill: "w", r: 26, sw: 4 }).in("c-0.6", "fade"); s.box(1420, 640, 760, 480, "l", { fill: "w", r: 26, sw: 4 }).in("d-2.4", "fade");
        s.t(500, 445, "vaccine: 200,745", 58, { c: "b" }).in("c-0.4"); s.t(1420, 445, "no vaccine: 201,229", 58, { c: "r" }).in("d-2.2");
        s.cloud(s.rows(500, 615, 50, 17, 14, 15.5), "b", 4, 0.55).in("c-0.4").fd("e-1.4", 0.12, 0.8); s.cloud(s.rows(1420, 615, 50, 17, 14, 15.5), "r", 4, 0.55).in("d-2.2").fd("e-1.4", 0.12, 0.8);
        s.people(s.rows(500, 615, 23, 5, 31, 49).slice(0, 33), 40, "b").in("f-0.8", 1); s.people(s.rows(1420, 615, 23, 5, 31, 49), 40, "r").in("e-1", 1.6);
        s.t(500, 815, "33 paralysed", 74, { c: "b" }).in("f-0.2"); s.t(1420, 815, "115 paralysed", 74, { c: "r" }).in("e-0.2");
        s.t(960, 975, "by luck alone: less than 1 in 1,000,000,000", 66, { c: "e" }).in("g-0.8");
      } },
    { name: "Two warnings", say: [
      "Two warnings before you go. First, statistics does not give [a]proof. It tells us how badly luck explains what we saw. A small doubt always [b]stays.",
      "Second, it cannot save an unfair [c]comparison. Imagine that people had picked their tablet themselves, and those with a light headache had liked the [d]new one. Then the groups were different from the start, and even a million people would not [e]help. That is why the lot decides."],
      draw: (s) => {
        const P = s.plane({ x: [-4, 4], y: [0, 0.45], box: [180, 190, 700, 480], grid: false, bare: true }).in(0.1); s.ln([[160, 670], [900, 670]], "k", 5).in(0.1, "fade"); P.area((x) => s.bell(x), -4, 4, "b", 0.3).in(0.1); P.area((x) => s.bell(x), 2.2, 4, "r", 0.8).in("b-1.2"); s.arr(P.X(3.1), 480, P.X(2.75), 630, "r", 12).in("b-1"); s.t(P.X(2.9), 430, "a small doubt", 54, { c: "r" }).in("b-0.8");
        s.t(530, 780, "strong evidence,", 66).in("a"); s.t(530, 860, "not proof", 66).in("a+0.2");
        s.ln([[960, 190], [960, 900]], "l", 5).in("2-0.2", "fade");
        const u = s.rng(3), A = s.rows(1200, 440, 5, 4, 72, 92), B = s.rows(1660, 440, 5, 4, 72, 92); s.t(1200, 200, "new", 64, { c: "r" }).in("2"); s.t(1660, 200, "old", 64, { c: "b" }).in("2");
        s.people([...A, ...B], 62, "l").in("2+0.2", 0.6).color("d-1.4", (i) => (i < 20 ? (i % 7 === 3 ? "p" : "o") : i % 6 === 2 ? "o" : "p"), 0.8);
        s.t(1200, 700, "light headache", 52, { c: "g" }).in("d-1"); s.t(1660, 700, "bad headache", 52, { c: "p" }).in("d-0.7"); s.t(1430, 860, "unfair, at any size", 66, { c: "r" }).in("e-0.6");
      } },
  ],
  turn: [
    ["One. A coin shows heads six times in ten throws. Is the coin unfair?", "A coin shows heads 6 times in 10 throws. Is it unfair?", "One: we cannot tell. A fair coin gives six or more heads in thirty-eight of a hundred such tries.", "Cannot tell: a fair coin does this 38% of the time"],
    ["Two. Another coin shows heads six hundred times in a thousand throws. And this one?", "Another shows heads 600 times in 1,000 throws. And this one?", "Two: almost certainly unfair. The share is the same, but with a thousand throws, luck has very little room.", "Almost surely unfair: luck has little room"],
    ["Three. A shop says: nine of ten customers who wrote a review are happy. What would you ask?", "“9 of 10 customers who wrote a review are happy.” What would you ask?", "Three: who wrote a review? The others may think differently, and more reviews would not repair that.", "Who wrote a review, and who did not?"],
  ],
  keep: ["Statistics tells a signal from noise, and it says how sure we can be.", "Statistics tells a {b:signal} from {r:noise},\nand says how sure we can be"],
});
