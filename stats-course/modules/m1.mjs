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

lesson({
  id: "1.2", yt: "Rows, Columns and the 4 Kinds of Variable", thumb: { scene: 5, at: "c+0.8", words: "Table 7.6 ?", c: "b", view: [60, 70, 1800], keep: true },
  about: "A café writes down its orders. We turn the messy note into a table, ask what one row is, and sort the columns into four kinds: nominal, ordinal, discrete and continuous. The kind tells you what you may do with a column, and one column of numbers turns out not to be numbers at all.",
  learn: ["What a row, a column and a cell stand for", "Categorical against numerical variables", "Nominal, ordinal, discrete and continuous", "Which sums and pictures fit which kind", "What a tidy table is"],
  refs: ["os", "ims", "Hadley Wickham, Tidy Data, Journal of Statistical Software 59(10), 2014: https://www.jstatsoft.org/article/view/v059i10", "S. S. Stevens, On the Theory of Scales of Measurement, Science 103, 1946: https://doi.org/10.1126/science.103.2684.677"],
  tags: ["types of variables", "nominal ordinal discrete continuous", "tidy data", "categorical and numerical"],
  scenes: [
    { name: "A messy note", say: [
      "A small café writes its orders on a piece of paper. [a]Ana: a large latte, two cups. She waited four and a half minutes, at table twelve. Ben, table four, a small tea. And so on.",
      "Now somebody asks: how long do people wait? Which drink sells best? The answers are on the paper. But they are hard to [b]find.",
      ["So we give every fact its own [c]place. The same facts, in a [d]table. Now such questions are easy. And yet, one column in this table will [e]fool you. Can you see which one?", 1.8]],
      draw: (s) => {
        const N = [["Ana", "latte", "large", "2 cups", "4.5 min", "table 12"], ["Ben", "tea", "small", "1 cup", "2 min", "table 4"], ["Cem", "latte", "medium", "1 cup", "3.2 min", "table 7"], ["Dia", "mocha", "large", "3 cups", "6.1 min", "table 12"], ["Eli", "tea", "medium", "1 cup", "2.4 min", "table 3"]], V = CAFE.slice(1);
        const X = [340, 600, 860, 1090, 1330, 1580], ord = [[0, 2, 1, 3, 4, 5], [0, 5, 2, 1, 4, 3], [1, 0, 4, 2, 5, 3], [5, 0, 3, 1, 2, 4], [4, 1, 0, 5, 3, 2]], u = s.rng(21), sheet = s.box(960, 530, 1640, 860, "l", { fill: "#f7f1df", r: 10, sw: 2 }).in(0.1, "fade").out("c-0.3", 0.8);
        [["r", 700], ["b", 960], ["e", 1220]].forEach(([c, x], k) => s.cup(x, 480, 2, c).in(0.3 + k * 0.25).out("a-0.6")); s.t(960, 720, "today's orders", 100, { c: "#22314f", i: true }).in(0.9).out("a-0.6");
        N.forEach((r, k) => ord[k].forEach((j, q) => { const x = 330 + q * 252 + (u() - 0.5) * 24, y = 210 + k * 160 + (u() - 0.5) * 50, at = k ? `a+${(3.5 + k * 1.1 + q * 0.12).toFixed(2)}` : `a+${(q * 0.55).toFixed(2)}`, go = `c+${(k * 0.22 + j * 0.02).toFixed(2)}`, tx = X[j], ty = 300 + (k + 1) * 110;
          s.t(x, y, r[j], 60, { c: "#22314f", i: true }).in(at).mv(go, tx, ty, 1).out(`c+${(0.35 + k * 0.22).toFixed(2)}`, 0.3); s.t(x, y, V[k][j], 60, { kind: "fade" }).in(`c+${(0.35 + k * 0.22).toFixed(2)}`, "fade", 0.3).mv(go, tx, ty, 1); }));
        s.t(960, 1010, "How long do people wait?   Which drink sells best?", 56, { c: "o", i: true }).in("2+0.3").out("c-0.3");
        CAFE[0].forEach((h, j) => s.t(X[j], 300, h, 52, { c: "q" }).in(`d+${j * 0.08}`)); s.ln([[210, 356], [1710, 356]], "k", 5).in("d"); [1, 2, 3, 4, 5].forEach((k) => s.ln([[210, 356 + k * 110], [1710, 356 + k * 110]], "l", 3).in("d+0.3"));
        s.t(960, 160, "one of these columns will fool you", 72, { c: "r", i: true }).in("e-0.4");
      } },
    { name: "Rows, columns, cells", say: [
      "Read a table like this. Each [a]row is one observation: here, one order, with everything we know about it. Each [b]column is one variable: one thing that we wrote down for every order. And in each [c]cell sits one value.",
      "A variable is simply something that can change from row to row. Now, the first question to ask of any table is: what is one [d]row? One order? One customer? One [e]day? Suppose Ana comes back tomorrow. Then she fills two rows, and counting rows no longer counts [f]people."],
      draw: (s) => {
        const X = [340, 600, 860, 1090, 1330, 1580], T = s.table(960, 520, CAFE, { cw: CW, rh: 100, size: 58 }); T.in(0.1); const y = (k) => T.y(k);
        s.box(960, y(3), 1530, 92, "b", { sw: 7 }).in("a-0.3", "fade").out("2"); s.t(960, 905, "{b:row}: one observation", 74).in("a").out("b-0.3");
        s.box(X[4], 520, 250, 610, "e", { sw: 7 }).in("b-0.3", "fade").out("2"); s.t(960, 905, "{e:column}: one variable", 74).in("b").out("c-0.4");
        s.box(X[4], y(3), 240, 88, "o", { sw: 9, o: 0.4 }).in("c-0.2").out("2"); s.t(960, 905, "{o:cell}: one value", 74).in("c").out("2");
        s.t(960, 905, "What is one row?", 96, { c: "o" }).in("d-0.6", "pop").out("f-3.2"); s.box(960, y(1), 1530, 92, "p", { sw: 7 }).in("e+0.8", "fade");
        const nw = ["Ana", "latte", "small", "1", "3.0", "4"]; nw.forEach((v, j) => s.t(X[j], y(6), v, 58, { c: "p" }).in(`e+${(2.6 + j * 0.1).toFixed(1)}`)); s.box(960, y(6), 1530, 92, "p", { sw: 7 }).in("e+2.6", "fade");
        s.t(960, 960, "6 rows, but only 5 people", 80, { c: "p" }).in("f-2");
      } },
    { name: "Four kinds of variable", say: [
      "Now the columns. Variables come in two families. Some put things into [a]groups. They are called categorical. Others [b]count or measure. They are called numerical.",
      "Groups without an order are [c]nominal. Latte, tea, mocha: no drink stands above another. Groups with an order are [d]ordinal. Small, medium, large.",
      "Numbers that you count are [e]discrete. One cup, two cups, never one and a half. Numbers that you measure are [f]continuous. Four minutes, four point five, four point five two. You can always look closer."],
      draw: (s) => {
        s.t(960, 170, "variables", 80, { c: "q" }).in(0.1); CAFE[0].forEach((h, j) => { const x = 285 + j * 270; s.box(x, 640, 240, 120, "l", { fill: "w", sw: 4, r: 20 }).in(0.15 + j * 0.12).out("c-1.1"); s.t(x, 640, h, 54).in(0.15 + j * 0.12).col(j < 3 ? "a-0.3" : "b-0.3", j < 3 ? "p" : j < 5 ? "o" : "k").out("c-1.1"); if (j === 5) s.t(x, 760, "?", 90, { c: "r" }).in("b+0.6").out("c-1.1"); }); const X = [270, 730, 1190, 1650];
        [[500, "categorical", "p", "a"], [1420, "numerical", "o", "b"]].forEach(([x, w, c, m]) => { s.ln([[960, 220], [x, 292]], "l", 6).in(`${m}-0.6`); s.box(x, 340, 420, 100, c, { t: w, size: 66, r: 24 }).in(`${m}-0.3`); });
        [["nominal", "p", "c", "groups, no order"], ["ordinal", "p", "d", "groups in order"], ["discrete", "o", "e", "counted"], ["continuous", "o", "f", "measured"]].forEach(([w, c, m, d], i) => { s.ln([[i < 2 ? 500 : 1420, 394], [X[i], 466]], "l", 6).in(`${m}-0.7`); s.box(X[i], 720, 420, 500, "l", { fill: "w", r: 26, sw: 4 }).in(`${m}-0.6`, "fade"); s.t(X[i], 540, w, 74, { c }).in(`${m}-0.4`); s.t(X[i], 920, d, 48, { c: "q", i: true }).in(`${m}+0.4`); });
        [["r", "latte"], ["e", "tea"], ["b", "mocha"]].forEach(([c, w], k) => { s.cup(X[0] - 130 + k * 130, 700, 0.8, c).in(`c+${1 + k * 0.45}`); s.t(X[0] - 130 + k * 130, 800, w, 42).in(`c+${1 + k * 0.45}`); });
        [["S", 0.6], ["M", 0.85], ["L", 1.1]].forEach(([w, z], k) => { s.cup(X[1] - 130 + k * 128, 748 - 46 * z, z, "p").in(`d+${0.8 + k * 0.45}`); s.t(X[1] - 130 + k * 128, 800, w, 48).in(`d+${0.8 + k * 0.45}`); });
        [1, 2, 3].forEach((n, k) => { const x = X[2] - 130 + k * 130; for (let q = 0; q < n; q++) s.dot(x, 730 - q * 48, 20, "o").in(`e+${1 + k * 0.6}`); s.t(x, 800, String(n), 50).in(`e+${1 + k * 0.6}`); });
        s.ln([[X[3] - 170, 740], [X[3] + 170, 740]], "k", 5).in("f"); for (let k = 0; k <= 20; k++) s.ln([[X[3] - 160 + k * 16, 740], [X[3] - 160 + k * 16, 740 - (k % 10 ? 18 : 44)]], "q", 3).in("f+0.2"); s.t(X[3] - 160, 795, "4", 44).in("f+0.2"); s.t(X[3], 795, "5", 44).in("f+0.2"); s.t(X[3] + 160, 795, "6", 44).in("f+0.2");
        s.arr(X[3] - 160, 620, X[3] - 160, 690, "r", 9).in("f+0.8").mv("f+2", 80, 0, 0.8).mv("f+3.4", 83, 0, 0.8);
      } },
    { name: "Order and distance", say: [
      "Look closer at the [a]sizes. Large is more than medium, and medium is more than small. But how much more? The words do not [b]say. The steps can be uneven. With minutes, every step has the same [c]length.",
      "And between four and five minutes, there is always [d]more. Zoom in, and you find four point five. Zoom in [e]again, and you find four point five two. It never ends. Between two cups and three cups, there is [f]nothing."],
      draw: (s) => {
        [[430, 0.9, "small"], [760, 1.25, "medium"], [1480, 1.7, "large"]].forEach(([x, z, w], k) => { s.cup(x, 400 - 56 * z, z, "p").in(0.2 + k * 0.3).out("2-0.1"); s.t(x, 470, w, 60).in(0.2 + k * 0.3).out("2-0.1"); });
        s.ln([[300, 416], [1620, 416]], "l", 5).in(0.2).out("2-0.1"); s.brace(430, 755, 530, "?", "r", { size: 80 }).in("b-0.8").out("2-0.1"); s.brace(765, 1480, 530, "?", "r", { size: 80 }).in("b-0.5").out("2-0.1");
        const M = s.line(0, 8, 810, { size: 52 }); M.in("c-2.2"); M.out("2-0.1"); s.t(960, 940, "minutes: every step the same", 62, { c: "o" }).in("c-0.8").out("2-0.1"); for (let k = 0; k < 8; k++) s.bend(M.X(k) + 8, 780, M.X(k + 1) - 8, 780, 44, "o", 5).in(`c+${-0.8 + k * 0.14}`).out("2-0.1");
        const rows = [[0, 8, 1, 190, "2+0.1", 4, 5], [4, 5, 0.1, 440, "d-0.2", 4.5, 4.6], [4.5, 4.6, 0.01, 690, "e-0.3", null]];
        rows.forEach(([a, b, st, y, m, p, q], i) => { const L = s.line(a, b, y, { step: st, size: 44, f: (v) => v.toFixed([0, 1, 2][i]) }); L.in(m); if (p !== null) { const nx = rows[i + 1], [x1, x2] = [L.X(p), L.X(q)]; s.ln([[x1, y + 82], [x2, y + 82], [1660, nx[3] - 24], [260, nx[3] - 24]], "n", 0, { fill: "o", o: 0.16, close: true }).in(nx[4], "fade"); s.ln([[x1, y], [x2, y]], "o", 14).in(nx[4], "fade"); } if (i) s.dot(L.X(i === 1 ? 4.5 : 4.52), y, 17, "r").in(`${m.slice(0, 1)}+${i === 1 ? 1 : 1.2}`); });
        const C = s.line(1, 4, 910, { l: 460, w: 1000, size: 50 }); C.in("f-2.4"); [1, 2, 3, 4].forEach((v) => s.dot(C.X(v), 910, 22, "b").in("f-2.2")); s.t(300, 910, "cups", 60, { c: "b" }).in("f-2.4"); s.t(C.X(2.5), 850, "nothing", 58, { c: "b", i: true }).in("f-0.3");
      } },
    { name: "What you may do", say: [
      "The kind of a variable tells you what you may do with [z]it. Nominal values, you can [a]count. Two lattes, two teas, one mocha. Ordinal values, you can also put in [b]order, and find the one in the middle. And with numbers, you can [c]add, and take an average. The mean wait is three point six four [d]minutes.",
      "The picture follows the kind as well. For groups, we draw one [e]bar for each group, with gaps between them. For measured numbers, we cut the number line into pieces, and pile up the values. That is a [f]histogram. The next module is full of them."],
      draw: (s) => {
        const X = [760, 1040, 1320, 1620], K = [["nominal", "p"], ["ordinal", "p"], ["discrete", "o"], ["continuous", "o"]], Y = [350, 500, 650], W = ["count", "order", "average"], ok = [[1, 1, 1, 1], [0, 1, 1, 1], [0, 0, 1, 1]], M = ["a", "b", "c"];
        K.forEach(([w, c], j) => s.t(X[j], 200, w, 64, { c }).in(0.1 + j * 0.15).out("2-0.1")); s.ln([[250, 260], [1760, 260]], "k", 5).in(0.2).out("2-0.1");
        W.forEach((w, k) => { s.t(300, Y[k], w, 74, { a: "l" }).in(k ? `${M[k]}-0.6` : "z").out("2-0.1"); s.ln([[250, Y[k] + 75], [1760, Y[k] + 75]], "l", 3).in(k ? `${M[k]}-0.6` : "z").out("2-0.1"); ok[k].forEach((v, j) => { const x = X[j], y = Y[k], at = `${M[k]}+${(j * 0.18).toFixed(2)}`; if (v) s.ln([[x - 34, y], [x - 8, y + 28], [x + 38, y - 34]], "e", 13).in(at).out("2-0.1"); else s.ln([[x - 22, y], [x + 22, y]], "l", 11).in(at).out("2-0.1"); }); });
        s.t(960, 860, "latte 2,  tea 2,  mocha 1", 68, { c: "p" }).in("a+0.8").out("b-1"); s.t(960, 860, "small,  medium,  {o:medium},  large,  large", 68, { c: "p" }).in("b+0.3").out("c-1"); s.t(960, 860, "$\\dfrac{4.5+2+3.2+6.1+2.4}{5}=\\dfrac{18.2}{5}=3.64$ minutes", 60, { c: "o" }).in("c+1.2").out("2-0.1");
        const B = s.bars(300, 820, [0.8, 0.8, 0.4], { w: 150, gap: 70, h: 620, c: ["r", "e", "b"], labels: ["latte", "tea", "mocha"], ls: 54, ly: 44, f: (v) => String(Math.round(v * 2.5)), size: 56 }); B.in("2+0.5"); s.t(520, 960, "bar chart: gaps between groups", 54, { c: "p", i: true }).in("e+0.4");
        const P = s.plane({ x: [0, 10], y: [0, 0.34], box: [1000, 220, 760, 600], step: [2, 0], ticks: true, grid: false, size: 46 }); P.in("f-4.6"); const u = s.rng(77), D = Array.from({ length: 400 }, () => { let g = 0; for (let k = 0; k < 5; k++) g -= Math.log(1 - u()) * 0.75; return g; }), n = s.track(40, ["f-3.4", 4, 400]);
        s.hist(P, D, n, { from: 0, w: 1, bins: 10, c: "o" }).in("f-4"); s.t(1380, 160, "400 waits, in minutes", 54).in("f-4"); s.t(1380, 960, "histogram: no gaps", 54, { c: "o", i: true }).in("f-0.2");
      } },
    { name: "Numbers that are names", say: [
      "Now, the column that fools [z]people. The table [a]number. It looks like a number. So the computer happily takes the average: seven point [b]six. And where is table seven point six? [c]Nowhere. A table number is a name, written in digits. It is [d]nominal.",
      "Postcodes and phone numbers are the same. So are codes, like one for yes, and two for [e]no. Here is a test. Would it mean anything to [f]add two of them? If not, it is a name.",
      "Some cases are open to [g]debate. Stars, from one to five, have an order. But is the step from one star to two as big as the step from four to five? Many people average stars anyway. If you do, say [h]so."],
      draw: (s) => {
        const at = (k) => [390 + ((k - 1) % 5) * 285, 330 + Math.floor((k - 1) / 5) * 245], us = new Set([3, 4, 7, 12]), z = (n) => n.out("2-0.1");
        z(s.box(960, 575, 1500, 740, "l", { fill: "w", r: 20, sw: 5 }).in(0.05, "fade"));
        for (let k = 1; k <= 15; k++) { const [x, y] = at(k), hot = us.has(k); z(s.dot(x, y, 78, hot ? "o" : "l", { o: hot ? 0.95 : 0.55, t: String(k), size: 74, tc: hot ? "d" : "q" }).in(0.1 + k * 0.06)); }
        z(s.t(960, 145, "(12 + 4 + 7 + 12 + 3) / 5 = {r:7.6}", 76).in("b-1.6")); const [x7, y7] = at(7), [x8] = at(8), g = (x7 + x8) / 2; z(s.ln(ring(g, y7 + 10, 62), "r", 8, { dash: "8 7" }).in("b+0.6", "fade")); z(s.t(g, y7 + 10, "7.6", 58, { c: "r" }).in("b+0.6", "pop"));
        z(s.t(960, 1000, "a table number is a name: {p:nominal}", 70).in("d-0.6"));
        const y = (n) => n.out("3-0.1"); [["postcode", "10115"], ["phone", "555 0142"], ["1 = yes, 2 = no", "2"]].forEach(([w, v], i) => { const x = 380 + i * 580, m = ["2+0.2", "2+1.2", "e-1.6"][i]; y(s.box(x, 370, 500, 300, "l", { fill: "w", r: 26, sw: 4 }).in(m, "fade")); y(s.t(x, 295, w, 56, { c: "q" }).in(m)); y(s.t(x, 410, v, 100, { c: "p" }).in(m)); });
        y(s.t(960, 680, "10115 + 555 0142 = ?", 110, { c: "r" }).in("f-0.4", "pop")); y(s.t(960, 850, "adding means nothing, so it is a name", 70, { i: true }).in("f+1.2"));
        const St = (x, y0, r) => Array.from({ length: 10 }, (_, i) => { const a = -Math.PI / 2 + (i * Math.PI) / 5, q = i % 2 ? r * 0.42 : r; return [x + q * Math.cos(a), y0 + q * Math.sin(a)]; }), SX = [300, 480, 900, 1240, 1640];
        SX.forEach((x, i) => { s.ln(St(x, 390, 92), "o", 5, { fill: "o", o: 0.85, close: true }).in(`3+${(0.2 + i * 0.2).toFixed(1)}`, "fade"); s.t(x, 540, String(i + 1), 70).in(`3+${(0.2 + i * 0.2).toFixed(1)}`); });
        s.brace(300, 480, 610, "this step", "r", { size: 58 }).in("g+4"); s.brace(1240, 1640, 610, "as big as this one?", "r", { size: 58 }).in("g+6"); s.t(960, 880, "ordinal, often averaged: say so", 74, { c: "p" }).in("h-1.2");
      } },
    { name: "A tidy table", say: [
      "Last, the shape of a [z]table. This one is very common. Each drink has a row, and each [a]day has a column. It is nice to read. But the day is a variable too, and it is hiding in the [b]headings.",
      "So we turn the table. One row for each drink on each [c]day, and three columns: drink, day, and cups sold. Every column is one variable. Every row is one observation. Every cell is one value. This is called a [d]tidy table, and most tools in this course want their data in this shape."],
      draw: (s) => {
        const D = ["Mon", "Tue", "Wed"], K = ["latte", "tea"], V = [[31, 28, 35], [22, 25, 19]], X = [500, 860, 1160, 1460], Y = [360, 520, 680], LX = [600, 960, 1320], ly = (r) => 250 + (r + 1) * 108, out = (n) => n.out("c-1", 0.4);
        s.ln([[360, 430], [1600, 430]], "k", 5).in(0.1).out("c-1", 0.4); s.ln([[360, 600], [1600, 600]], "l", 3).in(0.1).out("c-1", 0.4); const hb = s.box(1160, 360, 880, 110, "r", { sw: 7 }).in("b-0.4", "fade"); out(hb); out(s.t(1160, 235, "day: a hidden variable", 70, { c: "r" }).in("b-0.2"));
        K.forEach((w, i) => D.forEach((d, j) => { const r = i * 3 + j, m = `c+${(-0.8 + r * 0.12).toFixed(2)}`; const a = s.t(X[0], Y[i + 1], w, 80, { c: "p", kind: "fade" }).mv(m, LX[0], ly(r), 1), b = s.t(X[j + 1], Y[0], d, 80, { c: "e", kind: "fade" }).mv(m, LX[1], ly(r), 1); if (j) a.in("c-0.85", "fade", 0.05); else a.in(0.1, "fade"); if (i) b.in("c-0.85", "fade", 0.05); else b.in(0.1, "fade"); s.t(X[j + 1], Y[i + 1], String(V[i][j]), 80, { c: "o", kind: "fade" }).in(0.1, "fade").mv(m, LX[2], ly(r), 1); s.ln([[420, ly(r) + 54], [1500, ly(r) + 54]], "l", 3).in(`c+${(0.4 + r * 0.1).toFixed(1)}`, "fade"); }));
        ["drink", "day", "cups sold"].forEach((h, j) => s.t(LX[j], 250, h, 62, { c: "q" }).in("c+0.4")); s.ln([[420, 304], [1500, 304]], "k", 5).in("c+0.4");
        s.t(960, 1000, "tidy: {e:column} = variable, {b:row} = observation, {o:cell} = value", 60).in("d-0.4");
      } },
  ],
  turn: [
    ["One. A hospital writes down the blood group of each patient. What kind of variable is that?", "Blood group: A, B, AB or O. What kind of variable?", "One: nominal. The groups have names, and no order.", "Nominal: names without an order"],
    ["Two. And the number of children in a family?", "Number of children in a family. What kind?", "Two: discrete. You count them, and there is no child and a half.", "Discrete: you count it"],
    ["Three. In a survey, one means single, two means married, three means divorced. The average is one point eight. What does it tell you?", "1 = single, 2 = married, 3 = divorced. The average is 1.8. What does it tell you?", "Three: nothing. The numbers are only names. Give the share of each group instead.", "Nothing: they are names. Give shares instead"],
  ],
  keep: ["Know what one row is, and know the kind of each column. Then you know what you may do.", "Know what {b:one row} is,\nand know the {o:kind} of each column"],
});
