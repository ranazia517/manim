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

lesson({
  id: "1.3", yt: "Populations and Samples: Why a Spoonful Can Describe the Pot", thumb: { scene: 0, at: "c+0.4", words: "One spoon is enough", c: "e", view: [240, 110, 1500] },
  about: "A cook tastes one spoonful and knows the whole pot. This lesson explains when a small sample can speak for a whole population, what parameters and statistics are, why two samples never agree exactly, and why the size of the country hardly matters.",
  learn: ["Population, sample, parameter and statistic", "Why every sample gives a slightly different answer", "Why the size of the sample counts, and not the size of the population", "Why the stirring matters most", "How to say which population you mean"],
  refs: ["os", "ims", "nist"], tags: ["population and sample", "parameter and statistic", "sampling error", "random sample"],
  scenes: [
    { name: "A spoonful of soup", say: [
      "A cook has made a large pot of [a]soup. Is there enough salt in it? Nobody drinks the whole pot to find [b]out. The cook takes one [c]spoon, tastes it, and knows.",
      "One spoon, out of hundreds. Why is that [d]enough? And when is it not? The answer is one of the most useful ideas in all of [e]statistics."],
      draw: (s) => {
        const u = s.rng(5), C = ["r", "g", "e"]; s.pot(960, 330, 860, 560).in(0.1); s.ln([[545, 400], [1375, 400]], "o", 8).in(0.3);
        const pts = Array.from({ length: 150 }, () => [570 + u() * 780, 440 + u() * 410]); C.forEach((c, k) => s.cloud(pts.filter((_, i) => i % 3 === k), c, 13, 0.85).in(0.3 + k * 0.3).fn((v, t) => { v.x += 7 * Math.sin(t * 0.9 + k * 2); v.y += 5 * Math.cos(t * 0.7 + k); }));
        const sp = s.spoon(960, 560, 1.15).in("c-0.6").mv("c+0.3", 1180, 215, 1.1); const bits = C.map((c, k) => s.dot(960 + (k - 1) * 34, 552, 12, c).in("c-0.4").mv("c+0.3", 1180 + (k - 1) * 34, 207, 1.1));
        s.t(560, 200, "enough salt?", 84, { c: "o", i: true }).in("b-1.2"); s.t(960, 985, "one spoon, hundreds in the pot", 66, { c: "q" }).in("d-1.6");
      } },
    { name: "Four words", say: [
      "Let us give names to the parts. The [a]population is everyone, or everything, that your question is about. Here it is a town, with one thousand [b]people. The [c]sample is the part that you really look at. Say, fifty of them.",
      "We want to know how many people in the town cycle to [d]work. The true share is a fixed number: forty [e]percent. A number that describes the population is called a [f]parameter. Usually nobody knows it.",
      "In our sample, eighteen of fifty cycle. That is thirty-six [g]percent. A number that we work out from a sample is called a [h]statistic. We know the statistic, and we want the parameter. P goes with p, and S goes with [i]s: population, parameter. Sample, statistic."],
      draw: (s) => {
        const pts = s.rows(600, 520, 40, 25, 26, 32), u = s.rng(9), cy = new Set(s.pick(u, 1000, 400)), yes = [...cy], no = pts.map((_, i) => i).filter((i) => !cy.has(i)), S = [...yes.slice(0, 18), ...no.sort((a, b) => ((a * 7919) % 997) - ((b * 7919) % 997)).slice(0, 32)], In = new Map(S.map((i, k) => [i, k])), slot = s.rows(1540, 520, 10, 5, 62, 86);
        s.people(pts, 26, "q").in("a-0.2", 1.4).color("d", (i) => (cy.has(i) ? "e" : "q"), 1);
        s.people(S.map((i) => pts[i]), 26, "o").in("c-0.2", 0.3).move("c+0.4", (k) => slot[k], 1.2, 0.5).out("c+2", 0.3); s.people(slot, 62, "o").in("c+1.9", 0.1).color("3+0.2", (k) => (k < 18 ? "e" : "o"), 0.8);
        s.box(1540, 520, 660, 470, "o", { o: 0.05 }).in("c+0.4", "fade"); s.t(600, 985, "{b:population}: 1,000 people", 60).in("b-0.4").out("e-0.4"); s.t(1540, 215, "{o:sample}: 50 people", 60).in("c+0.6");
        s.t(600, 985, "{b:parameter}: 40%, unknown", 66).in("f-0.4"); s.t(600, 985, "true share: 40%", 66, { c: "e" }).in("e-0.3").out("f-0.6"); s.t(1540, 830, "18 of 50 = 36%", 76, { c: "e" }).in("g-0.8"); s.t(1540, 985, "{o:statistic}: 36%, known", 66).in("h-0.4");
      } },
    { name: "No two samples agree", say: [
      "The sample said thirty-six, and the truth is forty. Did we do something wrong? [a]No. Let us draw again. Another fifty people: forty-four [b]percent. And another fifty: thirty-eight [c]percent.",
      "Now let the computer draw two thousand [d]samples, and pile up the answers. Most of them land near [e]forty. Some are far off. The distance between a sample and the truth, that comes from luck alone, is called sampling [f]error. It is not a mistake. It is the price for asking only a few."],
      draw: (s) => {
        const u = s.rng(9); [[36, "0.1"], [44, "b-0.8"], [38, "c-0.8"]].forEach(([v, m], k) => { const x = 420 + k * 540, at = m === "0.1" ? 0.1 : m, n = v / 2, ord = s.pick(s.rng(k + 3), 50, 50), set = new Set(ord.slice(0, n)); s.off("2-0.1", s.box(x, 470, 480, 470, "l", { fill: "w", r: 24, sw: 4 }).in(at, "fade"), s.people(s.rows(x, 450, 10, 5, 42, 78), 60, (i) => (set.has(i) ? "e" : "q")).in(at, 0.7), s.t(x, 790, `${v}%`, 120, { c: "e" }).in(m === "0.1" ? 0.5 : m)); });
        s.t(960, 950, "the truth: 40%", 66, { c: "b" }).in("a-2").out("2-0.1");
        const P = s.plane({ x: [14, 66], y: [0, 0.185], box: [240, 170, 1440, 690], step: [10, 0], ticks: true, grid: false, names: ["percent in the sample", ""], nx: -260, size: 48 }).in("2+0.1"), g = s.rng(31), D = Array.from({ length: 2000 }, () => { let k = 0; for (let i = 0; i < 50; i++) k += g() < 0.4; return k * 2; }), n = s.track(30, ["d+0.2", 3.4, 2000]);
        s.drops(P, D.slice(0, 30), { from: 13, w: 2, r: 13, at: "2+0.2", d: 1.6 }).out("d-0.4", 0.5); s.hist(P, D, n, { from: 13, w: 2, bins: 27, c: "e" }).in("d-0.4"); s.num(1460, 230, () => `${Math.round(n()).toLocaleString("en-US")} samples`, 64, { c: "e" }).in("2+0.3");
        s.ln([[P.X(40), 150], [P.X(40), 858]], "b", 7).in("e-0.4"); s.t(P.X(40) - 30, 190, "truth: 40", 58, { c: "b", a: "r" }).in("e-0.3"); s.arr(P.X(40), 1018, P.X(52), 1018, "o", 10).in("f-0.4"); s.t(P.X(53), 1018, "sampling error", 54, { c: "o", a: "l" }).in("f-0.4");
      } },
    { name: "How big must it be?", say: [
      "How large should a sample be? Many people think it must be a fixed part of the population. Ten percent, [a]perhaps. But the cook does not need a bigger spoon for a bigger [b]pot.",
      "Take a town of one hundred [c]thousand people, and a country of one hundred [d]million. From each of them, draw one thousand people by lot. In both, the answer usually lands within about three points of the [e]truth. The country is a thousand times larger, and it makes almost no [f]difference.",
      "What counts is the number of people in the [g]sample. With one hundred people, you are usually within ten points. With one thousand, within three. With ten thousand, within [h]one. Later we will see exactly where these numbers come from."],
      draw: (s) => {
        const pot = (x, y, w, h) => { const a = s.pot(x, y, w, h).in(0.2), b = s.ln([[x - w / 2 + 6, y + h * 0.15], [x + w / 2 - 6, y + h * 0.15]], "o", 7).in(0.3); const u = s.rng(w), f = s.cloud(Array.from({ length: Math.round((w * h) / 2300) }, () => [x - w / 2 + 24 + u() * (w - 48), y + h * 0.22 + u() * h * 0.68]), "g", 10, 0.75).in(0.3); s.off("2-0.1", a, b, f); }; pot(500, 520, 300, 230); pot(1320, 330, 720, 480);
        s.off("2-0.1", s.spoon(500, 420, 0.62, "e").in("b-0.8"), s.spoon(1250, 240, 0.62, "e").in("b-0.8"), s.t(960, 950, "same spoon", 90, { c: "e" }).in("b"));
        [[500, "town", "100,000", "2+0.6", 300], [1420, "country", "100,000,000", "c+0.8", 720]].forEach(([x, w, n, m, d], k) => { const u = s.rng(k + 2), R0 = d === 300 ? 130 : 270, pts = Array.from({ length: d }, () => { const a = u() * 6.283, r = R0 * Math.sqrt(u()); return [x + r * Math.cos(a) * 1.25, 480 + r * Math.sin(a)]; }); s.off("3-0.1", s.t(x, 160, `${w}: ${n}`, 66).in(m), s.cloud(pts, "b", 6, 0.55).in(m), s.t(x, 835, "ask {e:1,000}", 66).in("e-4.5"), s.t(x, 935, "within about {e:3 points}", 70).in("e-1")); });
        const V = [["100", 9.8, "±10"], ["1,000", 3.1, "±3"], ["10,000", 0.98, "±1"]]; s.ln([[960, 200], [960, 820]], "b", 6, { dash: "12 12" }).in("3+0.2"); s.t(960, 150, "truth", 56, { c: "b" }).in("3+0.2");
        V.forEach(([n, e, w], k) => { const y = 310 + k * 210, W = e * 45, at = ["g+0.4", "g+3", "h-1.2"][k]; s.t(150, y, `${n} people`, 62, { a: "l" }).in(at); s.box(960, y, 2 * W, 90, "e", { r: 12, o: 0.5 }).in(at, "fade"); s.t(1500, y, `${w} points`, 72, { c: "e", a: "l" }).in(at); });
        s.t(960, 930, "what counts: how many people you ask", 66, { c: "o" }).in("3+0.6").out("h+0.2"); s.t(960, 930, "ten times more people: about three times closer", 60, { i: true, c: "q" }).in("h+0.4");
      } },
    { name: "Stir first", say: [
      "But the spoon has one condition. The soup must be [a]stirred. If all the salt lies at the bottom, a spoon from the top tells you [b]nothing. Nor does a bigger spoon.",
      "In our town, the cyclists live mostly in the [c]centre. Ask fifty people there, and you get seventy-six percent. Wrong by [d]far. Now choose the fifty by lot, from the whole town. [e]Forty-two percent. Close.",
      "Choosing by lot is our way of stirring. Every person has a known chance to be [f]chosen, and nobody, not even you, decides who. That is a random [g]sample."],
      draw: (s) => {
        const u = s.rng(14); s.off("2-0.1", s.pot(960, 330, 860, 540).in(0.1), s.ln([[545, 400], [1375, 400]], "o", 8).in(0.2), s.t(960, 200, "salt at the bottom", 70, { c: "k", i: true }).in("a+0.4"), s.cloud(Array.from({ length: 220 }, () => [580 + u() * 760, 760 + u() * 90]), "k", 7, 0.9).in(0.3), s.spoon(1000, 440, 1, "r").in("b-1.4"), s.t(960, 970, "a spoon from the top: no salt", 66, { c: "r" }).in("b-0.4"));
        const pts = s.rows(620, 540, 34, 20, 29, 39), ctr = [620, 540], dist = (i) => Math.hypot((pts[i][0] - ctr[0]) / 1.25, pts[i][1] - ctr[1]), g = s.rng(6), cy = pts.map((_, i) => g() < (dist(i) < 185 ? 0.76 : 0.27)), near = pts.map((_, i) => i).filter((i) => dist(i) < 130), take = (pool, k, seed) => { const o = s.pick(s.rng(seed), pool.length, pool.length).map((j) => pool[j]); return [...o.filter((i) => cy[i]).slice(0, k), ...o.filter((i) => !cy[i]).slice(0, 50 - k)]; };
        const A = new Set(take(near, 38, 2)), B = new Set(take(pts.map((_, i) => i), 21, 8));
        s.people(pts, 34, (i) => (cy[i] ? "e" : "q")).in("2+0.1", 0.8); s.ln(ring(...ctr, 178, 142), "o", 8).in("c+0.4").out("e-2.6");
        const mark = (S, a, b) => { const n = s.cloud([...S].map((i) => pts[i]), "o", 19, 0.32).in(a); if (b) n.out(b); }; mark(A, "c+1.4", "e-2.6"); mark(B, "e-1.8");
        s.t(1500, 330, "asked in the centre", 60, { c: "o" }).in("c+0.8"); s.t(1500, 450, "76%", 130, { c: "r" }).in("d-1.4"); s.t(1500, 640, "chosen by lot", 60, { c: "o" }).in("e-1.6"); s.t(1500, 760, "42%", 130, { c: "e" }).in("e-0.2"); s.t(1500, 930, "a random sample", 72, { c: "o", i: true }).in("g-0.6"); s.t(1500, 180, "truth: 40%", 60, { c: "b" }).in("2+0.6");
      } },
    { name: "Which population?", say: [
      "One more trap. A sample can only speak for the group it was drawn [a]from. You ask your customers. Then you learn about your customers, not about people who never came [b]in. You ask adults with a phone. Then nobody without a phone can ever be [c]chosen.",
      "The list that you draw from is called the sampling [d]frame. Compare it with the population you mean. The part that is missing is where surprises [e]live."],
      draw: (s) => {
        s.ln(ring(820, 540, 620, 380), "b", 8, { fill: "b", o: 0.08 }).in(0.1, "fade"); s.t(820, 225, "the population you mean", 60, { c: "b" }).in(0.3); s.ln(ring(960, 610, 400, 260), "o", 8, { fill: "o", o: 0.12 }).in("a-0.8", "fade"); s.t(960, 420, "the list you draw from", 56, { c: "o" }).in("a-0.4");
        const u = s.rng(3), pts = []; while (pts.length < 170) { const x = 230 + u() * 1180, y = 280 + u() * 620, a = Math.hypot((x - 820) / 620, (y - 540) / 380), b = Math.hypot((x - 960) / 400, (y - 610) / 260); if (a < 0.9 && Math.abs(b - 1) > 0.09 && !(y < 290) && !(Math.abs(y - 420) < 60 && Math.abs(x - 960) < 330) && pts.every(([p, q]) => Math.hypot(p - x, q - y) > 38)) pts.push([x, y]); } const inn = pts.map(([x, y]) => Math.hypot((x - 960) / 400, (y - 610) / 260) < 1);
        s.people(pts, 44, (i) => (inn[i] ? "o" : "b")).in(0.2, 1.2).color("e-1.4", (i) => (inn[i] ? "o" : "r"), 0.5);
        s.t(1690, 420, "sampling\nframe", 74, { c: "o" }).in("d-0.4"); s.t(1690, 700, "never\nasked", 74, { c: "r" }).in("e-1.2");
      } },
  ],
  turn: [
    ["One. A factory tests fifty lamps out of ten thousand. What is the population, and what is the sample?", "A factory tests 50 lamps out of 10,000. Population? Sample?", "One: the population is all ten thousand lamps. The sample is the fifty that were tested.", "Population: 10,000 lamps. Sample: the 50 tested"],
    ["Two. A school works out the mean height of all its pupils, from the full register. Is that a parameter or a statistic?", "Mean height of all pupils of a school. Parameter or statistic?", "Two: a parameter, if the question is about this school. Nobody was left out.", "A parameter: nobody was left out"],
    ["Three. A town and a country that is a hundred times larger each ask one thousand people, chosen by lot. Which answer is closer to the truth?", "A town and a country 100 times larger each ask 1,000 by lot. Which is more exact?", "Three: they are about equally good. The size of the sample counts, not the size of the country.", "About the same: the sample size counts"],
  ],
  keep: ["A small sample can speak for a large population, if you stir first.", "A small {o:sample} can speak\nfor a large {b:population}, if you stir first"],
});

lesson({
  id: "1.4", yt: "Experiments vs Observational Studies: Where Data Comes From", thumb: { scene: 1, at: "c+0.6", words: "Ice cream kills?", c: "r", view: [140, 90, 1640], keep: true },
  about: "On days when more ice cream is sold, more people drown. Data can come from watching, from an experiment, from a survey, or from logs and registers, and each source allows different conclusions. A real case shows why: a hormone treatment that looked good for the heart until sixteen thousand women were split by lot.",
  learn: ["What a confounder is", "Why an experiment with a lot can show a cause", "The hormone trial of 2002", "What surveys, logs and registers can and cannot tell", "One question that sorts every study"],
  refs: ["os", "ims", "Writing Group for the Women's Health Initiative, Risks and Benefits of Estrogen Plus Progestin in Healthy Postmenopausal Women, JAMA 288, 2002: https://pubmed.ncbi.nlm.nih.gov/12117397/"],
  tags: ["experiment vs observational study", "confounding", "correlation and causation", "randomized trial"],
  scenes: [
    { name: "Ice cream and drowning", say: [
      "Here is a strange fact. In months when people buy more [a]ice cream, more people [b]drown. The two curves climb together, and they fall together. The numbers here are invented, but the pattern is well known.",
      ["So should we forbid ice cream at the [c]beach? What is wrong with that idea?", 1.6]],
      draw: (s) => {
        const P = s.plane({ x: [0.5, 12.5], y: [0, 1.15], box: [260, 190, 1400, 660], step: [0, 0], grid: false, bare: true }).in(0.1); s.ln([[260, 850], [1660, 850]], "k", 5).in(0.1); "J F M A M J J A S O N D".split(" ").forEach((m, i) => s.t(P.X(i + 1), 900, m, 50, { c: "q" }).in(0.1 + i * 0.05));
        const ice = [0.1, 0.13, 0.24, 0.4, 0.62, 0.86, 1.02, 0.97, 0.68, 0.38, 0.18, 0.12], dr = [0.12, 0.1, 0.17, 0.27, 0.46, 0.7, 0.87, 0.82, 0.5, 0.26, 0.15, 0.13], L = (v) => v.map((y, i) => [P.X(i + 1), P.Y(y)]);
        s.ln(L(ice), "o", 10).in("a-0.4", "draw", 1.6); s.ln(L(dr), "b", 10).in("b-0.2", "draw", 1.6); ice.forEach((y, i) => s.dot(P.X(i + 1), P.Y(y), 13, "o").in(`a+${(-0.4 + i * 0.14).toFixed(2)}`)); dr.forEach((y, i) => s.dot(P.X(i + 1), P.Y(y), 13, "b").in(`b+${(-0.2 + i * 0.14).toFixed(2)}`));
        s.t(480, 250, "ice cream sold", 70, { c: "o" }).in("a"); s.t(480, 350, "people drowned", 70, { c: "b" }).in("b"); s.t(960, 1000, "forbid ice cream?", 84, { c: "r", i: true }).in("c-0.6", "pop");
      } },
    { name: "Only watching", say: [
      "Of course, ice cream drowns nobody. A third thing stands behind both: the summer [a]heat. When it is hot, people eat more [b]ice cream. And when it is hot, more people [c]swim. Such a hidden third thing is called a [d]confounder.",
      "This is the problem with all data that comes from only [e]watching. We call it an observational study. We look at what people do, but we do not decide who does what. So the groups can differ in many ways, and we never know if we have found them [f]all."],
      draw: (s) => {
        const sun = s.dot(960, 270, 88, "o").in("a-0.3"); for (let k = 0; k < 12; k++) { const a = (k * Math.PI) / 6; s.ln([[960 + 108 * Math.cos(a), 270 + 108 * Math.sin(a)], [960 + 140 * Math.cos(a), 270 + 140 * Math.sin(a)]], "o", 9).in(`a+${(k * 0.04).toFixed(2)}`); }
        s.box(480, 640, 480, 170, "o", { t: "ice cream", size: 80, r: 26 }).in(0.1); s.box(1440, 640, 480, 170, "b", { t: "drowning", size: 80, r: 26 }).in(0.3); s.arr(740, 640, 1180, 640, "q", 14).in(0.6).fd("a", 0.35); s.ln([[930, 590], [990, 690]], "r", 14).in("a+0.6"); s.ln([[990, 590], [930, 690]], "r", 14).in("a+0.7");
        s.arr(840, 340, 590, 535, "o", 14).in("b-0.4"); s.arr(1080, 340, 1330, 535, "o", 14).in("c-0.4"); s.t(960, 480, "heat", 80, { c: "o" }).in("a"); s.t(1350, 250, "the confounder", 76, { c: "o", i: true }).in("d-0.4");
        s.t(960, 860, "observational study: we only watch", 74, { c: "e" }).in("e"); s.t(960, 960, "the groups made themselves", 60, { c: "q", i: true }).in("f-3");
      } },
    { name: "An experiment", say: [
      "In an experiment, you do not only watch. You [a]decide. You split the people into two groups, by [b]lot. One group gets the treatment, and the other does not.",
      "Look at what the lot does. In this crowd, some people are [c]old, and some are young. Some smoke, and some do not. We shuffle, and [d]split. Both groups now have about the same mix. And that holds for everything, even for things that nobody thought of [e]measuring.",
      "So the groups are alike, except for the treatment. If they end up different, by more than luck can explain, the treatment is the [f]cause. That is the great power of an experiment."],
      draw: (s) => {
        const n = 96, base = s.rows(960, 430, 16, 6, 74, 104), kind = (i) => (i % 16 < 6 ? "p" : i % 16 < 11 ? "o" : "b"), ord = s.pick(s.rng(42), n, n), A = s.rows(500, 450, 8, 6, 78, 104), B = s.rows(1420, 450, 8, 6, 78, 104), slot = []; ord.forEach((i, k) => (slot[i] = k < 48 ? A[k] : B[k - 48]));
        const mid = s.pick(s.rng(7), n, n).map((j) => base[j]); s.people(base, 82, "q").in(0.1, 0.9).color("c-0.4", kind, 1).move("d-1.4", (i) => mid[i], 0.8, 0.3).move("d-0.1", (i) => slot[i], 0.9, 0.3);
        s.t(960, 850, "you decide who gets what, by lot", 72, { c: "e" }).in("b-0.6").out("c-0.6"); [["old", "p", 560], ["smokers", "o", 960], ["others", "b", 1360]].forEach(([w, c, x], k) => s.t(x, 850, w, 72, { c }).in(`c+${(k * 0.4).toFixed(1)}`).out("d-1.4"));
        s.t(500, 850, "treatment", 76, { c: "e" }).in("d+1"); s.t(1420, 850, "no treatment", 76, { c: "q" }).in("d+1"); s.t(960, 965, "the same mix on both sides", 62, { i: true }).in("e-2.2").out("f-1.2"); s.t(960, 965, "a difference now has {e:one cause}", 70).in("f-0.8");
      } },
    { name: "The hormone trial", say: [
      "A real case shows how much this matters. For years, doctors saw that women who took hormones after the menopause had less heart [a]disease. Many studies found it. But they had only [b]watched. Women who chose the pills often differed from the others. They were, for example, healthier and better [c]off.",
      "Then came an experiment. More than sixteen thousand [d]women, split by lot. Half of them got hormones, and half got a pill without any drug in it. In two thousand and two, the trial was [e]stopped early. With hormones, one hundred and sixty-four women had heart disease. Without them, one hundred and [f]twenty-two.",
      "Per ten thousand women and year, that is thirty-seven against [g]thirty. The protection was gone. Watching had pointed one way, and the lot pointed the other [h]way."],
      draw: (s) => {
        s.off("2-0.1", s.t(960, 170, "only watching", 84, { c: "q" }).in(0.1), s.people(s.rows(500, 470, 10, 5, 62, 96), 78, (i) => (i % 5 < 4 ? "e" : "q")).in(0.3, 0.8), s.people(s.rows(1420, 470, 10, 5, 62, 96), 78, (i) => (i % 5 < 2 ? "e" : "q")).in(0.6, 0.8), s.t(500, 790, "took hormones", 66, { c: "p" }).in(0.6), s.t(1420, 790, "did not", 66).in(0.9), s.t(500, 890, "less heart disease", 66, { c: "e" }).in("a-0.4"), s.t(960, 1000, "{e:green}: healthy and well off before the study (invented shares)", 50, { c: "q" }).in("c-1"));
        s.t(960, 150, "split by lot: 16,608 women", 80, { c: "o" }).in("d-0.8"); s.box(960, 520, 8, 560, "l").in("d", "fade");
        s.cloud(s.rows(520, 520, 45, 28, 17, 18), "p", 5, 0.45).in("d").fd("f-6.5", 0.12, 0.8); s.cloud(s.rows(1400, 520, 45, 27, 17, 18), "q", 5, 0.45).in("d+0.4").fd("f-6.5", 0.12, 0.8);
        s.people(s.rows(520, 500, 21, 8, 36, 58).slice(0, 164), 46, "r").in("f-5.8", 1.4); s.people(s.rows(1400, 500, 21, 8, 36, 58).slice(0, 122), 46, "r").in("f-1.2", 1.2);
        s.t(520, 850, "hormones: {r:164}", 78).in("f-4.8"); s.t(1400, 850, "empty pill: {r:122}", 78).in("f-0.4"); s.t(520, 960, "37 per 10,000 a year", 58, { c: "q" }).in("g-2"); s.t(1400, 960, "30 per 10,000 a year", 58, { c: "q" }).in("g-0.4");
      } },
    { name: "Asking people", say: [
      "A third source is the [a]survey. You ask, and people answer. It is the only way to learn what they think or [b]plan. But answers are not facts. People forget. They say what sounds [c]good. And small words can move the result.",
      "Compare these two questions. Should the city [d]help families who are poor? Or: should the city spend more on [e]welfare? The aim is almost the same. But you should expect different answers. So always read the question before you read the [f]result."],
      draw: (s) => {
        s.off("2-0.1", s.people([[420, 520]], 330, "b").in(0.1), s.box(1180, 300, 900, 170, "o", { t: "How much do you exercise?", size: 70, r: 40 }).in("a-0.4"), s.box(1080, 520, 700, 130, "l", { fill: "w", t: "“Three times a week.”", size: 62, r: 40, tc: "k" }).in("b+0.8"), s.t(1080, 680, "forgotten?", 74, { c: "p", i: true }).in("c-2"), s.t(1080, 800, "said to look good?", 74, { c: "r", i: true }).in("c-0.4"));
        [["Should the city help\nfamilies who are poor?", 500, "e", "d-0.8", "“help families”"], ["Should the city spend\nmore on welfare?", 1420, "r", "e-1.2", "“spend more”"]].forEach(([q, x, c, m, w]) => { s.box(x, 400, 800, 330, c, { r: 34 }).in(m, "fade"); s.t(x, 400, q, 78).in(m); s.t(x, 660, w, 70, { c, i: true }).in(`${m.slice(0, 1)}+1`); });
        s.t(960, 890, "read the question before the result", 80, { c: "o" }).in("f-1.6");
      } },
    { name: "Data that is already there", say: [
      "The fourth source is data that already [a]exists. A shop records each sale. A phone logs each step. A state keeps [b]registers of births and deaths. Such data is cheap, and there is often a huge amount of [c]it.",
      "But nobody collected it for your [d]question. The log shows who clicked. It does not show who gave up, or [e]why. So ask how each row got into the table, and what could never get [f]in."],
      draw: (s) => {
        const u = s.rng(17), rows = [["09:14", "user 381", "opened page"], ["09:14", "user 112", "clicked “buy”"], ["09:15", "user 907", "opened page"], ["09:17", "user 381", "clicked “buy”"], ["09:18", "user 566", "opened page"], ["09:21", "user 907", "left"]];
        s.box(620, 520, 1000, 720, "l", { fill: "w", r: 22, sw: 4 }).in(0.1, "fade"); rows.forEach((r, k) => r.forEach((v, j) => s.t(170 + [0, 220, 560][j], 230 + k * 116, v, 56, { a: "l", c: ["q", "b", "k"][j] }).in(0.3 + k * 0.7 + j * 0.05)));
        [["sales", "e", "a+0.8"], ["steps", "b", "a+2.6"], ["births", "p", "b"]].forEach(([w, c, m], k) => { s.off("d-0.6", s.box(1520, 270 + k * 190, 420, 140, c, { t: w, size: 74, r: 24 }).in(m)); }); s.off("d-0.6", s.t(1520, 830, "cheap, and huge", 66, { c: "o", i: true }).in("c-1.2"));
        s.t(1520, 330, "in the log:", 60, { c: "q" }).in("d+0.4"); s.t(1520, 420, "who clicked", 76, { c: "e" }).in("d+1.2"); s.t(1520, 590, "not in the log:", 60, { c: "q" }).in("e-2"); s.t(1520, 680, "who gave up", 76, { c: "r" }).in("e-1.2"); s.t(1520, 780, "and why", 76, { c: "r" }).in("e-0.3"); s.t(960, 985, "how did each row get in?", 74, { c: "o" }).in("f-2");
      } },
    { name: "One question", say: [
      "So which source is best? It depends on what you want to [z]know. To show a cause, use an experiment, if you [a]can. Often you cannot. Nobody may order people to smoke for thirty [b]years. Then you need many careful studies that only watch, and that agree.",
      "Whatever you read, ask one question first. [c]Who decided which person came into which group? If a lot decided, the study can show a [d]cause. If the people decided themselves, look for the [e]confounder."],
      draw: (s) => {
        [["experiment", "shows causes", "e", "z-0.6"], ["watching", "shows patterns", "b", "z"], ["survey", "shows opinions", "p", "z+0.6"], ["logs, registers", "show what was recorded", "o", "z+1.2"]].forEach(([w, d, c, m], k) => { const x = 300 + k * 440; s.off("2-0.1", s.box(x, 480, 410, 420, c, { r: 28, o: 0.12 }).in(m, "fade"), s.t(x, 400, w, 66, { c }).in(m), s.t(x, 540, d, 50, { w: 330 }).in(m)); }); s.off("2-0.1", s.t(960, 850, "nobody may order people to smoke", 74, { c: "r", i: true }).in("b-1.4"));
        s.t(960, 230, "Who decided the groups?", 120, { c: "o" }).in("c-0.4", "pop"); s.ln([[860, 320], [500, 470]], "l", 8).in("d-1.8"); s.ln([[1060, 320], [1420, 470]], "l", 8).in("e-1.8"); s.box(500, 570, 560, 180, "e", { t: "a lot", size: 90, r: 28 }).in("d-1.6"); s.box(1420, 570, 560, 180, "r", { t: "the people", size: 90, r: 28 }).in("e-1.8"); s.t(500, 760, "can show a cause", 74, { c: "e" }).in("d-0.4"); s.t(1420, 760, "look for a confounder", 74, { c: "r" }).in("e-0.6");
      } },
  ],
  turn: [
    ["One. A city gives free breakfast to some school classes, chosen by lot, and compares their marks with the rest. What kind of study is that?", "Free breakfast for classes chosen by lot, then compare marks. What kind of study?", "One: an experiment. A lot decided the groups.", "An experiment: a lot decided"],
    ["Two. In a fitness app, people who switch on reminders train more often. Do the reminders work?", "App users with reminders on train more. Do reminders work?", "Two: we cannot tell. Keen people may be the ones who switch them on.", "Cannot tell: keen people switch them on"],
    ["Three. How could the app find out?", "How could the app find out?", "Three: switch reminders on for half of the users, chosen by lot, and compare the two halves.", "Give reminders to half, by lot, and compare"],
  ],
  keep: ["To show a cause, let a lot decide the groups.", "To show a {e:cause},\nlet a {o:lot} decide the groups"],
});

lesson({
  id: "1.5", yt: "How Samples Go Wrong: Survivorship and Non-Response Bias", thumb: { scene: 0, at: "c-0.3", words: "Where is the armour?", c: "b", view: [350, 60, 1220] },
  about: "Bombers come home full of holes. Where would you put more armour? Not where the holes are. This lesson shows how samples go wrong: survivors, unanswered letters, lists with gaps, and friends who are easy to ask. It explains why more data does not repair any of them.",
  learn: ["Survivorship bias", "The election poll of 1936 that got two million answers and the wrong winner", "Selection, non-response and convenience samples", "Why a larger sample does not remove bias", "Three questions to ask of every sample"],
  refs: ["os", "ims", "American Mathematical Society, The Legend of Abraham Wald: https://www.ams.org/samplings/feature-column/fc-2016-06", "Dominic Lusinchi, President Landon and the 1936 Literary Digest Poll, Social Science History, 2012: https://www.cambridge.org/core/journals/social-science-history/article/president-landon-and-the-1936-literary-digest-poll/E360C38884D77AA8D71555E7AB6B822C"],
  tags: ["survivorship bias", "sampling bias", "non-response bias", "literary digest poll"],
  scenes: [
    { name: "Holes in the wings", say: [
      "In the Second World War, bombers come back from their flights, full of [a]holes. The holes are counted. Many are in the [b]wings and in the body. Hardly any are in the [c]engines.",
      ["Armour is heavy, so you can protect only one part. Where would you put [d]it? Think for a moment.", 2.5]],
      draw: (s) => {
        s.aircraft(960, 520, 1.25).in(0.1); const u = s.rng(23), pts = []; while (pts.length < 74) { const w = u(), side = u() < 0.5 ? -1 : 1; let x, y; if (w < 0.62) { x = side * (70 + u() * 440); const k = Math.abs(x) / 550; y = -100 + 75 * k + u() * (165 - 130 * k); if (y < -70 + 62 * k) continue; if ([156, 294].some((q) => Math.abs(Math.abs(x) - q) < 38) && y < -20) continue; } else { x = (u() - 0.5) * 60; y = -200 + u() * 560; } if (pts.every(([a, b]) => Math.hypot(a - x, b - y) > 22)) pts.push([x, y]); }
        pts.forEach(([x, y], i) => s.dot(960 + x, 520 + y, 10, "r").in(`a+${(i * 0.045).toFixed(2)}`)); [-294, -156, 156, 294].forEach((q, k) => s.ln(ring(960 + q, 388, 46, 72), "o", 7).in(`c+${(-0.5 + k * 0.12).toFixed(2)}`)); s.t(1560, 280, "engines:\nhardly a hole", 66, { c: "o" }).in("c-0.2"); s.t(330, 760, "where is the armour\nneeded most?", 74, { c: "b", i: true }).in("d-0.8");
      } },
    { name: "The ones that are missing", say: [
      "Not where the holes are. We only see the planes that came [a]back. The enemy cannot aim that well, so the hits should fall [b]everywhere, on the engines too. But planes that were hit in the engine did not come [c]home. The missing holes are on the missing planes. So the armour belongs on the [d]engines.",
      "The mathematician Abraham Wald worked out how to do this [e]properly, in nineteen forty-three. The story is often told with more drama than the papers support. But the thinking is his, and it has a name: survivorship [f]bias."],
      draw: (s) => {
        const X = s.rows(960, 360, 8, 2, 200, 330), u = s.rng(4), eng = new Set([1, 4, 6, 9, 11, 15]); X.forEach(([x, y], i) => { const at = 0.1 + i * 0.05, a = s.aircraft(x, y, 0.21, eng.has(i) ? "r" : "e").in(at), hit = eng.has(i) ? [(i % 2 ? 1 : -1) * 50, -22] : [(u() - 0.5) * 120, (u() - 0.2) * 14], h = s.dot(x + hit[0], y + hit[1], 9, "r").in(`b+${(-0.6 + i * 0.05).toFixed(2)}`); if (eng.has(i)) { a.fn((v, t) => { const k = Math.max(0, Math.min(1, (t - s.R("c") + 0.6) / 1.4)); v.y += 60 * k * k; }).fd("c-0.6", 0.1, 1.4); h.fd("c-0.6", 0.15, 1.4); } });
        s.t(960, 760, "{e:came back}: what we see", 70).in("a-0.6"); s.t(960, 860, "{r:lost}: what we do not see", 70).in("c-0.2"); s.t(960, 980, "armour the engines", 84, { c: "o" }).in("d-0.8").out("e-1"); s.t(960, 980, "survivorship bias", 92, { c: "b" }).in("f-0.8");
      } },
    { name: "Two million answers", say: [
      "Here is a second case. In nineteen thirty-six, an American magazine wants to know who will be the next [a]president. It sends out ten million [b]cards. More than two million come [c]back. The result: Landon wins, with fifty-seven [d]percent.",
      "On election day, Roosevelt gets sixty-one percent, and Landon only [e]thirty-seven. One of the largest polls ever made was wrong by twenty [f]points. In the same year, George Gallup asked only about fifty [g]thousand people, and he named the right winner."],
      draw: (s) => {
        const N = s.rows(500, 520, 40, 25, 17, 24); s.cloud(N, "l", 7, 1).in(0.5); const back = s.pick(s.rng(6), 1000, 230); s.cloud(back.map((i) => N[i]), "o", 7, 1).in("c-0.8"); s.t(500, 880, "10 million cards sent", 62, { c: "q" }).in("b"); s.t(500, 965, "over 2 million came back", 62, { c: "o" }).in("c-0.4"); s.t(500, 140, "1936: who will win?", 72).in(0.1); s.box(500, 520, 760, 640, "l", { o: 0 }).in(0.3, "fade");
        const B = s.bars(1200, 790, [0.57, 0.43], { w: 190, gap: 110, h: 850, c: ["r", "b"], labels: ["Landon", "Roosevelt"], ls: 58, ly: 48, f: (v) => `${Math.round(v * 100)}%`, size: 80 }); B.in("d-1.4"); B.to("e-1.6", [0.37, 0.61], 1.4); s.t(1350, 130, "the magazine says", 72, { c: "o" }).in("d-1.4").out("e-2"); s.t(1350, 130, "the election", 72, { c: "e" }).in("e-1.6"); s.t(1350, 965, "Gallup: 50,000 people, right winner", 60, { c: "e" }).in("g-0.6");
      } },
    { name: "Two holes in one sample", say: [
      "What went wrong? Two things. First, [a]selection. The addresses came largely from lists of telephones and cars. In those years, that meant richer people. Second, [b]non-response. Most people threw the card away, and those who answered thought differently from those who did [c]not. Later studies put much of the error on this second hole.",
      "See how strong it is. A shop has one thousand customers. Half are [d]happy, half are not. Of the happy ones, ten in a hundred answer. That makes [e]fifty. Of the unhappy ones, forty in a hundred answer. That makes two [f]hundred. In the answers, only one of five is [g]happy. In truth, it is one of two."],
      draw: (s) => {
        [["everyone", 640, "b", 0.1], ["on the list", 440, "p", "a+0.2"], ["answered", 220, "o", "b+0.2"]].forEach(([w, W, c, m], k) => { const y = 270 + k * 230; s.off("2-0.1", s.box(760, y, W * 1.6, 150, c, { r: 24, o: 0.25, t: w, size: 72 }).in(m, "fade")); if (k) s.off("2-0.1", s.arr(760, y - 148, 760, y - 84, "q", 12).in(m), s.t(1460, y - 115, ["selection", "non-response"][k - 1], 76, { c: "r" }).in(["a-0.3", "b-0.3"][k - 1])); }); s.off("2-0.1", s.t(960, 910, "those who answer are not like the rest", 68, { i: true }).in("c-0.6"));
        const pts = s.rows(620, 480, 40, 25, 25, 27), ans = new Set([...s.pick(s.rng(2), 500, 50), ...s.pick(s.rng(3), 500, 200).map((i) => i + 500)]); const at = (i) => { const c = i % 40, r = Math.floor(i / 40); return c < 20 ? r * 20 + c : 500 + r * 20 + c - 20; };
        s.people(pts, 23, (i) => (i % 40 < 20 ? "e" : "r")).in("2+0.1", 1).color("e-1.6", (i) => (i % 40 < 20 ? (ans.has(at(i)) ? "e" : "l") : "r"), 0.6).color("f-1.6", (i) => (ans.has(at(i)) ? (i % 40 < 20 ? "e" : "r") : "l"), 0.6);
        s.t(370, 880, "happy: 500", 62, { c: "e" }).in("d-0.3"); s.t(870, 880, "unhappy: 500", 62, { c: "r" }).in("d+0.4"); s.t(370, 970, "50 answer", 66, { c: "e" }).in("e-0.4"); s.t(870, 970, "200 answer", 66, { c: "r" }).in("f-0.4");
        const B = s.bars(1420, 790, [0.5, 0.2], { w: 150, gap: 120, h: 900, c: ["b", "o"], labels: ["truth", "answers"], ls: 58, ly: 48, f: (v) => `${Math.round(v * 100)}%`, size: 80 }); B.in("g-1.4"); s.t(1555, 180, "share of happy", 68, { c: "e" }).in("g-1.4");
      } },
    { name: "More does not help", say: [
      "Can we repair this with more data? Watch two shops. The first asks people chosen by [a]lot. With more and more answers, its result settles on the truth: fifty [b]percent. The second shop waits for whoever [c]writes. Its result settles down as well. But it settles on twenty percent, and it stays [d]there.",
      "More data makes the luck [e]smaller. It does not touch the [f]bias. A large biased sample is worse in one way: it looks so [g]sure."],
      draw: (s) => {
        const P = s.plane({ x: [0, 1000], y: [0, 0.82], box: [220, 150, 1400, 720], step: [200, 0], ticks: true, grid: false, names: ["number of answers", ""], nx: -200, size: 46 }).in(0.1); [[0.5, "50%", "b"], [0.2, "20%", "r"]].forEach(([v, w, c], k) => { s.t(150, P.Y(v), w, 58, { c }).in(k ? "d-1.6" : "b-0.8"); }); s.ln([[P.X(0), P.Y(0.5)], [P.X(1000), P.Y(0.5)]], "b", 5, { dash: "14 14" }).in("b-0.8");
        const run = (p, seed) => { const u = s.rng(seed), d = [0]; let k = 0; for (let i = 1; i <= 1000; i++) { k += u() < p; d[i] = k / i; } return d; }, line = (d, c, a, b) => { const t = s.track(5, [a, b, 1000]), n = s.ln("", c, 9); n.kind = "fade"; n.in(a); n.p.removeAttribute("stroke-dasharray"); n.p.removeAttribute("pathLength"); n.draws.push(() => { const m = Math.round(t()); let q = ""; for (let i = 5; i <= m; i += i < 100 ? 1 : 4) q += `${q ? "L" : "M"}${P.X(i).toFixed(1)} ${P.Y(d[i]).toFixed(1)}`; n.d(q || "M0 0"); }); };
        line(run(0.5, 5), "e", "a-0.2", 5); line(run(0.2, 12), "o", "c-0.4", 5); s.t(1400, P.Y(0.62), "chosen by lot", 64, { c: "e" }).in("a"); s.t(1400, P.Y(0.31), "whoever writes", 64, { c: "o" }).in("c"); s.arr(1690, P.Y(0.49), 1690, P.Y(0.21), "r", 12).in("f-0.4"); s.t(1800, P.Y(0.35), "bias", 72, { c: "r" }).in("f-0.4"); s.t(960, 1010, "large, wrong, and very sure", 68, { c: "r", i: true }).in("g-1.2");
      } },
    { name: "Everyday traps", say: [
      "Once you know these holes, you see them [z]everywhere. Asking only your friends is a [a]convenience sample. They are easy to reach, and they are a lot like you. Books about successful founders who left [b]school tell us nothing about the many who left school and [c]failed. And product reviews come from people who are thrilled, or [d]furious.",
      "So put three questions to every sample. [e]Who could not be chosen? Who did not [f]answer? And who has already [g]gone? Then choose by lot where you can, ask again those who stay silent, and say openly who is missing."],
      draw: (s) => {
        s.off("2-0.1", s.box(370, 480, 500, 560, "l", { fill: "w", r: 26, sw: 4 }).in("z-0.4", "fade"), s.people(s.rows(370, 430, 4, 3, 100, 120), 96, "b").in("z", 0.8), s.t(370, 690, "your friends", 62, { c: "b" }).in("a-0.4"), s.box(960, 480, 500, 560, "l", { fill: "w", r: 26, sw: 4 }).in("b-2.2", "fade"), s.people(s.rows(960, 430, 6, 4, 72, 92), 74, (i) => (i === 9 ? "o" : "l")).in("b-1.8", 0.8).color("c-0.6", (i) => (i === 9 ? "o" : "r"), 0.6), s.t(960, 690, "one book, many failures", 50, { c: "o" }).in("c-1"), s.box(1550, 480, 500, 560, "l", { fill: "w", r: 26, sw: 4 }).in("d-3", "fade"));
        const B = s.bars(1390, 620, [0.45, 0.12, 0.1, 0.18, 0.95], { w: 60, gap: 20, h: 330, c: ["r", "q", "q", "q", "e"], vals: false }); B.in("d-2.6"); B.out("2-0.1"); s.off("2-0.1", s.t(1550, 690, "reviews: 1 to 5 stars", 50, { c: "q" }).in("d-2.4"));
        [["Who could not be chosen?", "p", "e-0.2"], ["Who did not answer?", "o", "f-0.6"], ["Who has already gone?", "b", "g-0.8"]].forEach(([w, c, m], k) => { s.dot(420, 260 + k * 210, 60, c, { t: String(k + 1), size: 74, tc: "d" }).in(m); s.t(540, 260 + k * 210, w, 96, { a: "l", c }).in(m); }); s.t(960, 900, "choose by lot, ask again, say who is missing", 66, { i: true, c: "e" }).in("g+1");
      } },
  ],
  turn: [
    ["One. On a Friday evening, a gym asks the people in the gym how often they train. What goes wrong?", "A gym asks people in the gym how often they train. What goes wrong?", "One: those who train often are more likely to be there. The answer comes out too high.", "Frequent visitors are there more: too high"],
    ["Two. Old houses are more beautiful than new ones, people say. Were builders better then?", "“Old houses are more beautiful.” Were builders better then?", "Two: perhaps not. The ugly old houses were torn down long ago. We see the survivors.", "Ugly ones were torn down: survivorship"],
    ["Three. Ten thousand customers get a questionnaire, two hundred reply, and ninety-five percent of them are satisfied. What do you say?", "10,000 asked, 200 reply, 95% of them satisfied. What do you say?", "Three: only two in a hundred answered. We know next to nothing about the other ninety-eight.", "Only 2% replied. What about the other 98%?"],
  ],
  keep: ["Ask who is missing. More data does not bring them back.", "Ask {r:who is missing}.\nMore data does not bring them back"],
});

lesson({
  id: "1.6", yt: "Precision, Bias, Reliability, Validity: Good and Bad Measurements", thumb: { scene: 1, at: "d+0.4", words: "Precise, and wrong", c: "p", view: [60, 130, 1800] },
  about: "Three kitchen scales weigh the same bag of flour. One of them always says the same number, and it is wrong. This lesson separates noise from bias and reliability from validity, and shows a real measuring device that was less honest for some patients than for others.",
  learn: ["Precision and bias, shown on a target", "Measurement = truth + bias + noise", "What averaging repairs and what it does not", "Reliability and validity", "How to check a measurement before you trust it"],
  refs: ["nist", "Sjoding and others, Racial Bias in Pulse Oximetry Measurement, New England Journal of Medicine 383, 2020: https://pmc.ncbi.nlm.nih.gov/articles/PMC7808260/", "os"], tags: ["accuracy vs precision", "reliability and validity", "measurement error", "bias and noise"],
  scenes: [
    { name: "Three scales", say: [
      "Here is a bag of flour. It weighs exactly one thousand [a]grams. We put it on three kitchen scales, five times [b]each.",
      "The first scale is a little off each time, but close. The second says one thousand and fifty, again and [c]again. The third jumps [d]around, sometimes too low, sometimes too high.",
      ["The first one is clearly good. But if you could only have the second or the [e]third, which would you take?", 2]],
      draw: (s) => {
        const V = [[1001, 999, 1000, 1002, 998], [1050, 1051, 1049, 1050, 1050], [985, 1020, 1000, 975, 1020]], C = ["e", "p", "o"], M = ["b", "b+1", "b+2"], X = [360, 960, 1560];
        const bag = s.ln("M800 640L780 270Q960 190 1140 270L1120 640Z", "k", 6, { fill: "#fffdf8", o: 0.9, close: false }).in(0.1, "fade").out("b-0.7"); s.t(960, 440, "flour", 110, { c: "#33486b" }).in(0.2).out("b-0.7"); s.t(960, 780, "1,000 g", 130, { c: "b" }).in("a-0.8").out("b-0.7");
        V.forEach((v, k) => { const x = X[k], m = ["b-0.3", "2+3.4", "d-1.4"][k]; s.box(x, 250, 470, 130, C[k], { t: `scale ${k + 1}`, size: 70, r: 26 }).in("b-0.3"); v.forEach((g, i) => s.t(x, 390 + i * 100, `${g.toLocaleString("en-US")} g`, 76, { c: "k" }).in(`${k ? (k === 1 ? "c" : "d") : "2"}+${(k ? -2.2 : 0.3) + i * 0.4}`)); });
        s.t(960, 935, "scale 2 or scale 3?", 90, { c: "r", i: true }).in("e-0.4", "pop");
      } },
    { name: "On the target", say: [
      "Think of a target. The middle is the [a]truth, and each shot is one measurement. The first scale hits close together, and in the [b]middle. The third hits in the middle on average, but the shots are spread [c]out. It is not precise.",
      "The second scale puts all its shots in one spot, far from the middle. It is very precise, and it is [d]wrong. This constant shift is called [e]bias. And there is a danger in it. Five equal numbers look [f]trustworthy."],
      draw: (s) => {
        const u = s.rng(12), X = [370, 960, 1550], P = [[0, 0, 26], [70, -80, 20], [0, 0, 72]], M = ["b-0.6", "d-2.4", "c-1.8"]; X.forEach((x) => s.target(x, 480, 250).in(0.1)); X.forEach((x) => s.dot(x, 480, 10, "b").in("a-0.3"));
        [["1", "close, and centred", "e", "b"], ["2", "precise, but biased", "p", "e-0.4"], ["3", "centred, not precise", "o", "c"]].forEach(([n, w, c, m], k) => { for (let i = 0; i < 9; i++) s.dot(X[k] + P[k][0] * 1.6 + u.g() * P[k][2], 480 + P[k][1] * 1.4 + u.g() * P[k][2], 14, c).in(`${M[k].slice(0, 1)}+${(parseFloat(M[k].slice(1)) + i * 0.13).toFixed(2)}`); s.t(X[k], 800, `scale ${n}`, 66, { c }).in(0.3 + k * 0.1); s.t(X[k], 890, w, 58).in(m); });
        s.arr(960, 480, 1058, 380, "r", 12).in("e-0.4"); s.t(960, 170, "bias", 84, { c: "r" }).in("e-0.4"); s.t(960, 990, "five equal numbers look trustworthy", 58, { i: true, c: "q" }).in("f-1.4");
      } },
    { name: "Truth plus bias plus noise", say: [
      "We can write it as one short formula. What you measure is the [a]truth, plus the [b]bias, plus the [c]noise. The bias is the same every time. The noise is new every [d]time, now up, now down.",
      "What happens if you measure many times, and take the [e]average? The ups and downs cancel, so the noise fades away. After a thousand tries, the third scale comes very close to one thousand [f]grams. But the bias is in every single value, so it is in the average [g]too. The second scale stays at one thousand and fifty, for [h]ever."],
      draw: (s) => {
        const f = s.f(960, 230, R`\p{m}{\text{measured}}=\p{t}{\text{truth}}+\p{b}{\text{bias}}+\p{n}{\text{noise}}`, 100).in(0.1); f.hl("t", "a-0.3", "b").hl("b", "b-0.3", "r").hl("n", "c-0.3", "o");
        const u = s.rng(8), L = s.line(900, 1100, 720, { step: 25, size: 48 }); L.in("a-0.2"); s.ln([[L.X(1000), 390], [L.X(1000), 720]], "b", 7).in("a+0.2", "draw"); s.t(L.X(1000), 350, "truth", 56, { c: "b" }).in("a+0.2").out("2-0.2");
        s.arr(L.X(1000), 640, L.X(1050), 640, "r", 12).in("b").out("2-0.2"); s.t(L.X(1025), 580, "bias", 56, { c: "r" }).in("b").out("2-0.2"); for (let i = 0; i < 14; i++) s.dot(L.X(1050 + u.g() * 9), 690 - (i % 4) * 30, 11, "o").in(`c+${(i * 0.18).toFixed(2)}`).out("2-0.2");
        const run = (m, sd, seed) => { const g = s.rng(seed), d = [m]; let t = 0; for (let i = 1; i <= 1000; i++) { t += m + sd * g.g(); d[i] = t / i; } return d; }, A = run(1000, 22, 15), B = run(1050, 3, 16), n = s.track(1, ["e+0.3", 6, 1000]);
        [[A, "o", 470, "scale 3"], [B, "p", 590, "scale 2"]].forEach(([d, c, y, w]) => { const q = s.dot(0, 0, 24, c).in("e-0.4"); q.fn((v) => { v.x = L.X(d[Math.round(n())]); v.y = y; }); s.t(230, y, w, 62, { c }).in("e-0.4"); s.num(1700, y, () => `${d[Math.round(n())].toFixed(0).replace(/^1/, "1,")} g`, 70, { c }).in("e-0.4"); });
        s.num(960, 860, () => `average of ${Math.round(n()).toLocaleString("en-US")} ${Math.round(n()) === 1 ? "try" : "tries"}`, 66).in("e-0.4"); s.t(960, 970, "averaging removes {o:noise}, never {r:bias}", 76).in("h-1.4");
      } },
    { name: "Do you measure the right thing?", say: [
      "There is a second pair of words, used most of all for tests and questionnaires. A measurement is [a]reliable, if you get the same answer when you do it again. It is [b]valid, if it measures what you say it measures.",
      "Suppose I measure how clever people are, with a tape around the [c]head. My numbers are very reliable: the same head gives the same number [d]tomorrow. But they are not valid. The number is about hats, not about [e]thinking.",
      "It happens in less silly ways, too. Minutes spent in an app can mean joy, or a menu that nobody [f]understands. Always ask: what does this number stand [g]for?"],
      draw: (s) => {
        s.off("2-0.1", s.box(500, 430, 700, 330, "e", { r: 30 }).in("a-0.4", "fade"), s.t(500, 360, "reliable", 110, { c: "e" }).in("a-0.4"), s.t(500, 500, "again gives the same", 60).in("a+1.4"), s.box(1420, 430, 700, 330, "b", { r: 30 }).in("b-0.4", "fade"), s.t(1420, 360, "valid", 110, { c: "b" }).in("b-0.4"), s.t(1420, 500, "it is what you say it is", 60).in("b+1"), s.t(960, 800, "two different questions", 70, { c: "q", i: true }).in(0.2));
        s.off("3-0.1", s.people([[560, 560]], 560, "p").in("2+0.1"), s.ln("M470 345Q560 400 650 345", "o", 16).in("c-0.4"), s.t(1330, 300, "57.2 cm", 100, { c: "o" }).in("c+0.6"), s.t(1330, 420, "57.2 cm", 100, { c: "o" }).in("d-0.6"), s.t(1330, 580, "reliable: {e:yes}", 80).in("d"), s.t(1330, 700, "valid for cleverness: {r:no}", 80).in("e-2.4"));
        s.box(960, 330, 760, 200, "o", { t: "50 minutes in the app", size: 78, r: 34 }).in("3+0.3"); s.arr(800, 450, 560, 590, "q", 12).in("f-2.6"); s.arr(1120, 450, 1360, 590, "q", 12).in("f-1.2"); s.box(500, 680, 560, 150, "e", { t: "joy?", size: 84, r: 30 }).in("f-2.4"); s.box(1420, 680, 560, 150, "r", { t: "lost in a menu?", size: 74, r: 30 }).in("f-1"); s.t(960, 900, "what does the number stand for?", 80, { c: "o", i: true }).in("g-1.6");
      } },
    { name: "A bias that hurts", say: [
      "Bias can be worse for some people than for [a]others. A pulse oximeter is a small clip on the finger. It estimates the oxygen in the [b]blood by shining light through the skin.",
      "In twenty twenty, researchers in Michigan compared the clip with exact blood [c]tests. They looked at cases where the clip said everything was fine. Among White patients, about four in a hundred of those readings hid a dangerously low [d]value. Among Black patients, it was about twelve in a [e]hundred. Three times as [f]often.",
      "The clip gave steady numbers. Only a check against a better measurement, group by [g]group, brought the bias to light."],
      draw: (s) => {
        s.ln("M200 580H930Q1040 580 1040 645T930 710H200", "k", 7, { fill: "#c98f6b", o: 0.55 }).in(0.2, "fade").out("2-0.1"); s.off("2-0.1", s.box(900, 520, 420, 110, "b", { fill: "w", r: 24 }).in("a+0.4"), s.box(900, 760, 420, 110, "b", { fill: "w", r: 24 }).in("a+0.4"), s.t(900, 520, "97%", 72, { c: "e" }).in("a+1.2")); for (let k = 0; k < 5; k++) s.ln([[800 + k * 50, 582], [800 + k * 50, 700]], "r", 7, { dash: "10 12" }).in(`b+${(0.4 + k * 0.1).toFixed(1)}`).out("2-0.1"); s.t(960, 270, "is the bias the same for everybody?", 80, { c: "r", i: true }).in(0.2).out("a-0.7"); s.off("2-0.1", s.t(960, 270, "a clip that estimates oxygen", 80, { c: "b" }).in("a"), s.t(1480, 640, "light through\nthe skin", 70, { c: "r" }).in("b+0.6"));
        [[500, "White patients", 4, "d-1.6", "3.6%"], [1420, "Black patients", 12, "e-1.6", "11.7%"]].forEach(([x, w, k, m, p], j) => { const set = new Set(s.pick(s.rng(j + 5), 100, k)); s.t(x, 190, w, 70).in("2+0.2"); s.people(s.rows(x, 500, 20, 5, 40, 100), 62, "e").in("2+0.4", 1.6).color(m, (i) => (set.has(i) ? "r" : "e"), 0.8); s.t(x, 850, p, 120, { c: "r" }).in(`${m.slice(0, 1)}-0.4`); });
        s.t(960, 975, "{e:the clip said “fine”}   {r:the blood test said “too low”}", 56).in("d-3");
      } },
    { name: "Before you trust a number", say: [
      "Here is a short check, before you trust any [z]column. First: measure the same thing [a]twice, and see how far the answers differ. That shows you the noise. Second: measure something you already [b]know. That shows you the bias.",
      "Third: look at the [c]units. If some people wrote kilograms, and others wrote pounds, the picture shows two [d]hills instead of one. And fourth: look at the last [e]digits. If nearly every blood pressure ends in zero, somebody has been [f]rounding."],
      draw: (s) => {
        s.off("2-0.1", s.box(500, 470, 740, 520, "l", { fill: "w", r: 28, sw: 4 }).in("a-0.6", "fade"), s.t(500, 290, "1  measure twice", 72, { c: "o" }).in("a-0.5"), s.t(500, 440, "985 g", 90).in("a+0.4"), s.t(500, 560, "1,020 g", 90).in("a+0.8"), s.t(500, 665, "noise", 66, { c: "o", i: true }).in("a+2.2"), s.box(1420, 470, 740, 520, "l", { fill: "w", r: 28, sw: 4 }).in("b-1.6", "fade"), s.t(1420, 290, "2  measure what you know", 72, { c: "r" }).in("b-1.5"), s.t(1420, 440, "known: 1,000 g", 84, { c: "b" }).in("b-0.6"), s.t(1420, 560, "shown: 1,050 g", 84).in("b+0.2"), s.t(1420, 665, "bias", 66, { c: "r", i: true }).in("b+1.4"));
        const u = s.rng(19), P = s.plane({ x: [40, 220], y: [0, 0.3], box: [150, 260, 760, 560], step: [40, 0], ticks: true, grid: false, size: 44, names: ["weight", ""], nx: -60 }).in("2+0.2"), D = Array.from({ length: 600 }, () => (u() < 0.6 ? 72 + 9 * u.g() : 2.2 * (72 + 9 * u.g()))); s.t(530, 180, "3  kilograms or pounds?", 70, { c: "p" }).in("2+0.2"); s.hist(P, D, s.track(60, ["c+0.2", 2, 600]), { from: 40, w: 8, bins: 23, c: "b", hot: (x) => x > 112, hc: "p", hotAt: "d-0.6" }).in("c-0.2");
        s.t(1440, 180, "4  last digits", 70, { c: "o" }).in("e-1.4"); const B = s.bars(1100, 820, [0.95, 0.06, 0.12, 0.05, 0.12, 0.3, 0.1, 0.05, 0.13, 0.04], { w: 52, gap: 24, h: 560, c: ["r", "q", "q", "q", "q", "q", "q", "q", "q", "q"], vals: false, labels: [..."0123456789"], ls: 50, ly: 44 }); B.in("e-0.8"); s.t(1440, 960, "120, 130, 140 ... rounded", 60, { c: "r", i: true }).in("f-1");
      } },
  ],
  turn: [
    ["One. A clock always runs ten minutes fast. Is it noisy, or biased?", "A clock is always 10 minutes fast. Noisy or biased?", "One: biased. But the shift is constant, and you know it. So you can subtract it.", "Biased. Known and constant, so subtract it"],
    ["Two. The first centimetre of a tape measure has broken off. You measure a table a thousand times, and take the average. Does that help?", "The first cm of a tape has broken off. Does the average of 1,000 tries help?", "Two: no. Every value is one centimetre too long, and so is the average.", "No: every value is 1 cm too long"],
    ["Three. A shop measures happiness by the number of times people open its app. What do you ask?", "“More app openings means happier customers.” What do you ask?", "Three: is it valid? People also open an app when a parcel is late.", "Is it valid? A late parcel opens apps too"],
  ],
  keep: ["Averaging removes noise. It never removes bias.", "Averaging removes {o:noise}.\nIt never removes {r:bias}"],
});

lesson({
  id: "1.7", yt: "Just Enough Math for Statistics: Sigma, Powers, Logs", thumb: { scene: 5, at: "2+0.3", words: "Read this aloud", c: "b", view: [260, 60, 1400], keep: true },
  about: "Formulas in statistics look frightening, but they are short sentences. This lesson teaches the few signs you need: letters with small numbers, the big sigma, squares and roots, and logarithms. At the end you read the formula of the standard deviation aloud, and work it out by hand.",
  learn: ["Letters with small numbers, and n", "The big sigma as an instruction to add", "Why the order of squaring and adding matters", "What a logarithm counts", "How to read a formula from the inside out"],
  refs: ["os", "nist"], tags: ["math for statistics", "sigma notation", "logarithms explained", "standard deviation formula"],
  scenes: [
    { name: "Formulas are sentences", say: [
      "This is a [a]formula. Many people see something like this, and close the book. That would be a pity. It says only this: add up all the [b]values, and divide by how many there are. It is the ordinary [c]average.",
      "A formula is a short sentence, in a language with very few [d]words. In this lesson you learn the words. That is all the math you need, for a long [e]time."],
      draw: (s) => {
        const f = s.f(960, 350, R`\p{x}{\bar{x}}=\p{n}{\frac{1}{n}}\p{s}{\sum_{i=1}^{n}x_i}`, 165).in(0.1); f.hl("s", "b-1.2", "o", "c-0.4").hl("n", "b+0.6", "e", "c-0.4").hl("x", "c-0.6", "b");
        s.t(960, 700, "{o:add up all the values}, {e:divide by how many there are}", 68).in("b-1.2"); s.t(960, 820, "{b:the average}", 84).in("c-0.4"); s.t(960, 950, "a formula is a short sentence", 70, { i: true, c: "q" }).in("d-1.4");
      } },
    { name: "Letters and small numbers", say: [
      "Here are the five waiting times from the [a]café. We call the whole list x. To point at one of them, we write a small number [b]below. x one is the first value, four point five. x three is the [c]third, three point two.",
      "And when we mean any one of them, no matter which, we write x [d]i. The i is a finger that moves along the list. How many values there are is called [e]n. Here, n is [f]five."],
      draw: (s) => {
        const V = ["4.5", "2.0", "3.2", "6.1", "2.4"], X = (k) => 400 + k * 280; V.forEach((v, k) => { s.box(X(k), 430, 230, 190, "l", { fill: "w", r: 26, sw: 5 }).in(0.1 + k * 0.12); s.t(X(k), 430, v, 100).in(0.2 + k * 0.12); s.f(X(k), 610, `x_{${k + 1}}`, 100, { c: "b" }).in(`b+${(k * 0.25).toFixed(2)}`); }); s.t(960, 230, "x: minutes of waiting", 72, { c: "b" }).in("a-0.4");
        s.box(X(0), 430, 246, 206, "o", { sw: 9 }).in("c-5").out("c-2.4"); s.box(X(2), 430, 246, 206, "o", { sw: 9 }).in("c-1.2").out("2-0.1");
        const i = s.track(0, ["d+0.8", 0.6, 1], ["d+1.6", 0.6, 2], ["d+2.4", 0.6, 3], ["d+3.2", 0.6, 4]), a = s.arr(0, 780, 0, 680, "r", 16).in("d-0.4"); a.fn((v) => { v.x = X(i()); }); const l = s.f(400, 840, "x_i", 120, { c: "r" }).in("d-0.4"); l.fn((v) => { v.x = X(i()); }); s.f(960, 980, "n=5", 100, { c: "e" }).in("e-0.4");
      } },
    { name: "The big sigma", say: [
      "Now the large sign that looks like a [a]broken E. It is the Greek letter sigma, and it means one thing: [b]add. Below it, you read where the finger starts. Above it, where it [c]stops. So: let i go from one to five, and add up every x [d]i.",
      "Let us do [e]it. Four point five. Plus two, that is six point five. Plus three point two: nine point seven. Plus six point one: fifteen point [f]eight. Plus two point four: eighteen point [g]two. Divide by five, and you have the average: three point six [h]four."],
      draw: (s) => {
        const f = s.f(960, 290, R`\mathop{\p{S}{\sum}}\limits_{\p{a}{i=1}}^{\p{z}{5}}\p{x}{x_i}`, 140).in(0.1); f.hl("S", "b-0.4", "o").hl("a", "c-2.6", "e").hl("z", "c-0.4", "r").hl("x", "d-0.8", "b"); s.t(1330, 280, "add up", 90, { c: "o", a: "l" }).in("b-0.2"); s.t(660, 432, "start", 66, { c: "e" }).in("c-2.4"); s.t(720, 142, "stop", 66, { c: "r" }).in("c-0.3");
        const V = ["4.5", "2.0", "3.2", "6.1", "2.4"], T = ["4.5", "6.5", "9.7", "15.8", "18.2"], M = ["e", "e+1.8", "e+4.6", "f-0.6", "g-0.8"], X = (k) => 400 + k * 280; V.forEach((v, k) => { s.box(X(k), 610, 220, 140, "l", { fill: "w", r: 24, sw: 5 }).in(0.3 + k * 0.1); s.t(X(k), 610, v, 84).in(0.35 + k * 0.1); s.box(X(k), 610, 236, 156, "b", { sw: 9 }).in(M[k]).out(M[k + 1] || "h-1.6", 0.2); s.t(X(k), 750, T[k], 84, { c: "o" }).in(M[k]); if (k) s.t(X(k) - 140, 750, "→", 54, { c: "q" }).in(M[k]); });
        s.f(960, 910, R`\bar{x}=\frac{18.2}{5}=3.64`, 100, { c: "b" }).in("h-1.6");
      } },
    { name: "Squares and roots", say: [
      "Next: [a]powers. x squared means x times x. You can see it as an area. A square with side three has an area of [b]nine. The square root goes back: from the area to the [c]side.",
      "Squares and sums together hide a famous trap. Take one, two, three. First square each, then [d]add: one, plus four, plus nine, makes [e]fourteen. Now first add, then [f]square: one plus two plus three is six, and six squared is [g]thirty-six. The order matters. The brackets tell you what comes [h]first."],
      draw: (s) => {
        const u = 90, sq = (x, y, k, c, m, out) => { const n = s.box(x, y, k * u, k * u, c, { r: 4, o: 0.35 }).in(m, "fade"); if (out) n.out(out); for (let i = 1; i < k; i++) { [s.ln([[x - (k * u) / 2 + i * u, y - (k * u) / 2], [x - (k * u) / 2 + i * u, y + (k * u) / 2]], c, 2), s.ln([[x - (k * u) / 2, y - (k * u) / 2 + i * u], [x + (k * u) / 2, y - (k * u) / 2 + i * u]], c, 2)].forEach((l) => { l.in(m, "fade"); if (out) l.out(out); }); } };
        sq(620, 480, 3, "b", 0.4, "2-0.1"); s.off("2-0.1", s.t(620, 680, "side 3", 66, { c: "q" }).in(0.6), s.f(1240, 400, R`3^2=3\cdot 3=9`, 120, { c: "b" }).in("b-1"), s.f(1240, 600, R`\sqrt{9}=3`, 120, { c: "e" }).in("c-1.6"), s.t(960, 850, "area and side", 70, { i: true, c: "q" }).in("c"));
        sq(170, 560, 1, "e", "d-0.4"); sq(400, 515, 2, "e", "d+0.4"); sq(700, 470, 3, "e", "d+1.4"); s.f(450, 760, R`1^2+2^2+3^2=14`, 84, { c: "e" }).in("e-0.6"); s.f(450, 220, R`\sum x_i^2`, 110, { c: "e" }).in("2+0.3"); s.t(960, 640, "1, 2, 3", 130).in("2+0.3").out("d-0.6");
        sq(1420, 530, 6, "r", "f+0.6"); s.f(1420, 890, R`(1+2+3)^2=36`, 84, { c: "r" }).in("g-1.2"); s.f(1420, 150, R`(\textstyle\sum x_i)^2`, 90, { c: "r" }).in("f-0.4"); s.t(700, 960, "brackets first", 80, { c: "o", i: true }).in("h-0.6");
      } },
    { name: "Logarithms", say: [
      "The last word is the [a]logarithm. It sounds hard, but it only counts. How many times must you multiply by ten to get there? A hundred is ten times ten: the logarithm is [b]two. A thousand: [c]three. A million: [d]six.",
      "Why do we need it? Look at some yearly [e]incomes. Two thousand, four thousand, eight thousand, and one million. On a normal line, the small ones are squeezed into one [f]corner. On a log line, each step to the right means ten times [g]more. Now you can see them all. And doubling is always the same [h]distance, whether from two to four thousand, or from four to eight."],
      draw: (s) => {
        [["100", "10 \\cdot 10", "2", "b-2.4", "b"], ["1{,}000", "10 \\cdot 10 \\cdot 10", "3", "c-0.9", "c"], ["1{,}000{,}000", "10 \\cdot 10 \\cdot 10 \\cdot 10 \\cdot 10 \\cdot 10", "6", "d-0.9", "d"]].forEach(([n, p, l, m, q], k) => { const y = 340 + k * 180; s.off("2-0.1", s.f(160, y, `${n}=${p}`, 64, { a: "l" }).in(m), s.f(1770, y, `\\log_{10}(${n})=${l}`, 64, { c: "o", a: "r" }).in(q)); }); s.off("2-0.1", s.t(960, 170, "how many tens do I multiply?", 80, { c: "o", i: true }).in(0.2));
        const I = [2000, 4000, 8000, 1e6], C = ["b", "e", "o", "r"], A = (v) => 240 + (v / 1e6) * 1400, B = (v) => 240 + ((Math.log10(v) - 3) / 3) * 1400; [[340, A, [0, 250000, 500000, 750000, 1e6], "normal line", "2+0.2"], [720, B, [1e3, 1e4, 1e5, 1e6], "log line", "g-2.4"]].forEach(([y, F, T, w, m], k) => { s.ln([[210, y], [1690, y]], "k", 5).in(m, "fade"); T.forEach((v) => { s.ln([[F(v), y - 13], [F(v), y + 13]], "k", 4).in(m, "fade"); s.t(F(v), y + 56, v.toLocaleString("en-US"), 46, { c: "q" }).in(m); }); s.t(960, y - 160, w, 66, { c: k ? "e" : "q" }).in(m); I.forEach((v, i) => s.dot(F(v), y - 4, 21, C[i], { o: 0.9 }).in(k ? `g+${(-1.8 + i * 0.25).toFixed(2)}` : `e+${(0.4 + i * 0.9).toFixed(1)}`)); });
        s.ln(ring(248, 336, 62), "r", 7).in("f-1.2"); [[2000, 4000], [4000, 8000]].forEach(([a, b], i) => s.bend(B(a), 684, B(b), 684, -46, "o", 7).in(`h+${(-0.6 + i * 1).toFixed(1)}`)); s.t(B(4000), 600, "× 2      × 2", 58, { c: "o" }).in("h"); s.bend(B(1e4), 830, B(1e5), 830, 46, "e", 7).in("g-0.4"); s.t((B(1e4) + B(1e5)) / 2, 920, "× 10", 62, { c: "e" }).in("g-0.4");
      } },
    { name: "Reading a hard one", say: [
      "Now you know all the words. Let us read a formula that scares many [z]beginners: the standard deviation. Start on the [a]inside, and work outwards.",
      "Our values are two, four, and nine. Their mean is five. Inside the bracket: each value [b]minus the mean. That gives minus three, minus one, and [c]four. Now the square: nine, one, and [d]sixteen. The sigma says: add. That is [e]twenty-six. Divide by n minus one, that is two: thirteen. And the [f]root: about three point [g]six.",
      "So the values lie, roughly, three or four away from the mean. That is all it [h]says. Why we divide by n minus one is a story of its own, and it gets its own lesson."],
      draw: (s) => {
        const g = s.f(960, 240, R`s=\sqrt{\p{q}{\frac{1}{n-1}}\p{S}{\sum_{i=1}^{n}}\p{b}{(x_i-\bar{x})}^{\p{p}{2}}}`, 108).in(0.1); g.hl("b", "b-1", "b", "d-1").hl("p", "d-0.9", "p", "e-1.4").hl("S", "e-1.3", "o", "e+0.4").hl("q", "e+0.5", "e", "f-0.6"); s.t(960, 520, "from the inside out", 72, { i: true, c: "q" }).in("a-0.6").out("2-0.1");
        const X = [760, 1060, 1360], row = (y, w, v, c, m) => { s.t(180, y, w, 60, { a: "l", c }).in(m); v.forEach((q, k) => s.t(X[k], y, q, 78, { c }).in(`${m.slice(0, 1)}+${(parseFloat(m.slice(1) || 0) + k * 0.4).toFixed(1)}`)); }; row(530, "values", ["2", "4", "9"], "k", "2+0.2"); s.t(1650, 530, "mean 5", 62, { c: "q" }).in("b-2.4"); row(630, "minus the mean", ["−3", "−1", "4"], "b", "c-1.8"); row(730, "squared", ["9", "1", "16"], "p", "d-1.6"); s.t(1650, 730, "sum {o:26}", 70).in("e-0.4"); s.f(960, 860, R`\frac{26}{2}=13`, 84, { c: "e" }).in("f-2.4").out("f-0.5"); s.f(960, 860, R`\sqrt{13}\approx 3.6`, 100, { c: "r" }).in("f-0.3"); s.t(960, 985, "a usual distance from the mean", 66, { i: true }).in("3+0.4");
      } },
  ],
  turn: [
    ["One. x is three, five, ten. What is the sum of all x i, and what is the mean?", "x = 3, 5, 10. What is $\\sum x_i$, and what is the mean?", "One: the sum is eighteen, and the mean is six.", "Sum 18, mean 18/3 = 6"],
    ["Two. What is the logarithm, to base ten, of ten thousand?", "What is $\\log_{10}$ of 10,000?", "Two: four. Ten times ten times ten times ten.", "4: ten, multiplied four times"],
    ["Three. x is one and three. Square each and add. Then add first, and square. What do you get?", "x = 1, 3. Compare $\\sum x_i^2$ with $(\\sum x_i)^2$", "Three: one plus nine is ten. But four squared is sixteen.", "1 + 9 = 10, but 4² = 16"],
  ],
  keep: ["A formula is a sentence. Read it from the inside out.", "A {b:formula} is a sentence.\nRead it from the {o:inside out}"],
});

lesson({
  id: "1.8", yt: "Python and R for Statistics in One Sitting", thumb: { scene: 2, at: "2+2", words: "Python or R?", c: "e", view: [60, 90, 1800], keep: true },
  about: "The same small analysis in Python and in R, side by side: load a table, look at it, take an average, count, compare groups, and draw a histogram. You also see what neither of them will warn you about.",
  learn: ["Why analysts write code", "Load a table in pandas and in R", "Mean, counts, and one number per group", "A first histogram", "The mistake a computer will not notice"],
  refs: ["pandas, Getting started tutorials: https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html", "An Introduction to R, the R manual: https://cran.r-project.org/doc/manuals/r-release/R-intro.html", "Google Colab, Python in the browser: https://colab.research.google.com/", "ims"], tags: ["python for statistics", "r for statistics", "pandas tutorial", "python vs r"],
  scenes: [
    { name: "Why write code?", say: [
      "You can work out an average with a pen, or in a [a]spreadsheet. So why do people who work with data write [b]code? Because a click leaves no trace. A year later, nobody knows what was [c]done. Code is a recipe. Anybody can read it, check it, and run it [d]again, on new data, in one second.",
      "Two languages are used most for this: [e]Python, and [f]R. Both are free. We will do the same small job in both. You do not need to choose [g]today."],
      draw: (s) => {
        s.off("2-0.1", s.box(500, 470, 740, 560, "l", { fill: "w", r: 28, sw: 4 }).in(0.1, "fade"), s.t(500, 260, "clicks", 80, { c: "r" }).in(0.2)); for (let k = 0; k < 6; k++) { const u = s.rng(k + 40), x = 240 + u() * 520, y = 350 + u() * 340; s.dot(x, y, 34, "r", { o: 0.25, st: "r" }).in(0.4 + k * 0.4).fd("c-1.6", 0.12, 0.8).out("2-0.1"); } s.off("2-0.1", s.t(500, 670, "what was done?", 66, { c: "q", i: true }).in("c-0.8"));
        const C = s.code(1130, 330, [["load the table", "b"], ["take the minutes", "b+0.5"], ["average them", "b+1"], ["draw a picture", "b+1.5"]], 54, { w: 700 }); C.out("2-0.1"); s.off("2-0.1", s.t(1420, 200, "code", 80, { c: "e" }).in("b-0.3"), s.t(1440, 780, "read, check, run again", 70, { c: "e", i: true }).in("d-1.6"));
        s.box(560, 480, 620, 360, "b", { t: "Python", size: 150, r: 40 }).in("e-0.3"); s.box(1360, 480, 620, 360, "e", { t: "R", size: 190, r: 40 }).in("f-0.3"); s.t(960, 800, "both free, same job", 76, { i: true, c: "q" }).in("f+0.8");
      } },
    { name: "Load the table", say: [
      "Here is our café table, saved as a [a]file. The first line holds the names of the columns, and commas stand between the values. Such a file is called c s [b]v.",
      "In Python, we first fetch a toolbox for tables, called [c]pandas. Everybody shortens it to p d. Then one line reads the [d]file. We give the table a name: cafe.",
      "In R, tables are built [e]in. The arrow means: put this under that [f]name. The command head shows the first rows. Always look at them, before you do anything [g]else."],
      draw: (s) => {
        s.t(270, 150, "cafe.csv", 60, { c: "o" }).in(0.1); s.code(130, 260, ["customer,drink,size,cups,minutes,table", "Ana,latte,large,2,4.5,12", "Ben,tea,small,1,2.0,4", "Cem,latte,medium,1,3.2,7", "Dia,mocha,large,3,6.1,12", "Eli,tea,medium,1,2.4,3"], 42).in(0.2);
        s.t(200, 712, "Python", 60, { c: "b" }).in("c-0.6"); s.code(130, 810, [["{p:import} pandas {p:as} pd", "c-0.4"], ["cafe = pd.read_csv({o:\"cafe.csv\"})", "d-0.6"], ["cafe.head()", "g-3.4"]], 42, { w: 850 }); s.t(1090, 712, "R", 60, { c: "e" }).in("3+0.2"); s.code(1070, 810, [["cafe <- read.csv({o:\"cafe.csv\"})", "e-0.4"], ["head(cafe)", "g-3.4"], ["{q:# look first}", "g-0.8"]], 42, { w: 810 });
        s.arr(1290, 440, 1420, 440, "q", 14).in("d+0.2"); s.box(1640, 440, 380, 170, "b", { t: "cafe", size: 90, r: 28 }).in("d+0.4");
      } },
    { name: "Ask the first questions", say: [
      "How long do people wait, on average? In Python: take the table, take the column minutes, and ask for its [a]mean. In R, the dollar sign picks the [b]column. Both answer: three point six [c]four. The number that we worked out by hand.",
      "Which drink sells best? For names, we [d]count. value counts in Python, and table in [e]R. Two lattes, two teas, one mocha.",
      "And now a question that would take a while by hand: who waits longest? One mean for each [f]drink. Group by drink, take the minutes, take the mean. The mocha takes six point [g]one minutes, the latte three point eight five, and the tea two point [h]two. With five orders, that is only a hint. With five thousand, it is the same line of [i]code."],
      draw: (s) => {
        s.t(500, 160, "Python", 72, { c: "b" }).in(0.1); s.t(1420, 160, "R", 72, { c: "e" }).in(0.1); s.ln([[960, 130], [960, 960]], "l", 4).in(0.1, "fade");
        s.code(110, 270, [["cafe[{o:\"minutes\"}].mean()", "a-1.6"]], 44, { w: 810 }); s.code(1050, 270, [["mean(cafe$minutes)", "b-0.8"]], 44, { w: 790 }); [500, 1420].forEach((x) => s.t(x, 375, "3.64", 76, { c: "o" }).in("c-0.8"));
        s.code(110, 490, [["cafe[{o:\"drink\"}].value_counts()", "d-0.3"]], 44, { w: 810 }); s.code(1050, 490, [["table(cafe$drink)", "e-0.8"]], 44, { w: 790 }); [500, 1420].forEach((x) => s.t(x, 595, "latte 2,  tea 2,  mocha 1", 58, { c: "o" }).in("e+0.6"));
        s.code(110, 710, [["cafe.groupby({o:\"drink\"})[", "f"], ["    {o:\"minutes\"}].mean()", "f"]], 44, { w: 810 }); s.code(1050, 710, [["aggregate(minutes ~ drink,", "f+0.8"], ["  data = cafe, FUN = mean)", "f+0.8"]], 44, { w: 790 }); [500, 1420].forEach((x) => s.t(x, 900, "mocha 6.1,  latte 3.85,  tea 2.2", 58, { c: "o" }).in("g-0.8")); s.t(960, 1010, "five orders: only a hint", 56, { c: "q", i: true }).in("h+0.6");
      } },
    { name: "Draw a picture", say: [
      "Numbers alone hide a lot, so draw [a]early. In Python, you ask the column to plot itself as a [b]histogram. In R, the command is simply [c]hist. Here is the picture for four hundred orders. Most people wait three or four [d]minutes, and a few wait for a very long time.",
      "The first picture does not have to be [e]pretty. It has to be quick. It is for you, not for the [f]newspaper."],
      draw: (s) => {
        s.t(200, 150, "Python", 60, { c: "b" }).in(0.1); s.code(130, 260, [["cafe[{o:\"minutes\"}].plot.hist()", "a"]], 44, { w: 800 }); s.t(1110, 150, "R", 60, { c: "e" }).in(0.1); s.code(1090, 260, [["hist(cafe$minutes)", "c-0.6"]], 44, { w: 740 });
        const P = s.plane({ x: [0, 14], y: [0, 0.34], box: [360, 380, 1200, 500], step: [2, 0], ticks: true, grid: false, size: 46, names: ["minutes", ""], nx: -100 }).in("c+0.6"), u = s.rng(77), D = Array.from({ length: 400 }, () => { let g = 0; for (let k = 0; k < 5; k++) g -= Math.log(1 - u()) * 0.75; return g; }); s.hist(P, D, s.track(40, ["c+1", 3, 400]), { from: 0, w: 1, bins: 14, c: "o", hot: (x) => x > 8, hotAt: "d+0.8" }).in("c+0.8"); s.t(1420, 640, "a few wait long", 62, { c: "r" }).in("d+1");
        s.t(960, 1020, "quick, not pretty", 64, { i: true, c: "e" }).in("e+0.4");
      } },
    { name: "What it will not tell you", say: [
      "A warning. The computer does what you say, not what you [a]mean. Ask for the mean of the table numbers, and it answers at once: seven point [b]six. No warning. It cannot know that these numbers are [c]names.",
      "You can tell it. In Python, you turn the column into a [d]category. In R, into a [e]factor. Then the mean of the table numbers is refused, and you are safe.",
      "One more difference trips up everybody. Python counts from [f]zero, and R counts from [g]one. So the first drink in the list has number zero here, and number one [h]there."],
      draw: (s) => {
        s.off("2-0.1", s.code(300, 330, [["cafe[{o:\"table\"}].mean()", "a+0.4"]], 62, { w: 1300 }), s.t(960, 560, "7.6", 190, { c: "r" }).in("b-0.6"), s.t(960, 780, "no warning at all", 80, { i: true, c: "r" }).in("b+0.6"), s.t(960, 170, "it does what you say", 76, { c: "q" }).in(0.2));
        s.off("3-0.1", s.t(230, 212, "Python", 64, { c: "b" }).in("2+0.2"), s.code(140, 330, [["cafe[{o:\"table\"}] = cafe[{o:\"table\"}].astype({o:\"category\"})", "d-1.4"]], 48, { w: 1640 }), s.t(160, 522, "R", 64, { c: "e" }).in("2+0.2"), s.code(140, 640, [["cafe\\$table <- factor(cafe\\$table)", "e-0.4"]], 48, { w: 1640 }), s.t(960, 850, "now it knows: these are {p:names}", 80).in("e+1.2"));
        const W = ["latte", "tea", "latte", "mocha", "tea"]; W.forEach((w, k) => { const x = 460 + k * 270; s.box(x, 480, 240, 140, "l", { fill: "w", r: 22, sw: 4 }).in(`3+${0.1 + k * 0.1}`); s.t(x, 480, w, 66).in(`3+${0.1 + k * 0.1}`); s.t(x, 340, String(k), 90, { c: "b" }).in(`f+${(-0.3 + k * 0.15).toFixed(2)}`); s.t(x, 620, String(k + 1), 90, { c: "e" }).in(`g+${(-0.3 + k * 0.15).toFixed(2)}`); }); s.t(190, 340, "Python", 60, { c: "b" }).in("f-0.3"); s.t(190, 620, "R", 60, { c: "e" }).in("g-0.3"); s.box(460, 480, 262, 162, "o", { sw: 9 }).in("h-3"); s.t(960, 830, "the first one: number 0, or number 1", 70, { c: "o", i: true }).in("h-2.4");
      } },
    { name: "Which one, and where?", say: [
      "So which one should you [z]learn? R was made by statisticians, and new statistical methods often appear there [a]first. Python is used for everything, from web pages to machine [b]learning. If your team uses one of them, take [c]that one. If not, throw a coin. The ideas are the same.",
      "You do not even have to install [d]anything. A notebook in the browser, such as Google Colab, runs Python for [e]free. Type in the six lines of our café table, and repeat what you saw today. Reading code is not enough. Your fingers have to do [f]it."],
      draw: (s) => {
        s.off("2-0.1", s.box(500, 440, 700, 460, "e", { r: 34, o: 0.12 }).in("z-0.2", "fade"), s.t(500, 300, "R", 130, { c: "e" }).in("z-0.2"), s.t(500, 450, "made by statisticians", 62).in("a-3.4"), s.t(500, 550, "new methods first", 62).in("a-0.8"), s.box(1420, 440, 700, 460, "b", { r: 34, o: 0.12 }).in("b-3.8", "fade"), s.t(1420, 300, "Python", 110, { c: "b" }).in("b-3.8"), s.t(1420, 450, "used for everything", 62).in("b-2.8"), s.t(1420, 550, "machine learning", 62).in("b-0.6"), s.t(960, 820, "take the one your team uses", 80, { c: "o" }).in("c-0.8"));
        s.box(960, 500, 1300, 640, "l", { fill: "w", r: 26, sw: 5 }).in("2+0.1", "fade"); s.ln([[310, 270], [1610, 270]], "l", 4).in("2+0.1", "fade"); ["r", "o", "e"].forEach((c, k) => s.dot(360 + k * 46, 226, 14, c).in("2+0.2")); s.t(960, 226, "a notebook in the browser", 50, { c: "q" }).in("d-0.6"); s.code(400, 370, [["{p:import} pandas {p:as} pd", "e-0.6"], ["cafe = pd.read_csv({o:\"cafe.csv\"})", "e"], ["cafe[{o:\"minutes\"}].mean()", "e+0.6"]], 48, { w: 1120 }); s.t(960, 720, "3.64", 110, { c: "o" }).in("e+1.4"); s.t(960, 950, "now you: type it, and run it", 80, { c: "e", i: true }).in("f-1.6");
      } },
  ],
  turn: [
    ["One. Which line gives the mean number of cups in Python?", "Which code gives the mean number of cups in Python?", "One: cafe, in square brackets the word cups, then dot mean. The answer is one point six.", "cafe[\"cups\"].mean(), which is 1.6"],
    ["Two. You want to know how often each size was sold. Mean, or count?", "How often was each size sold? Mean or count?", "Two: count. The sizes are words. Use value counts, or table in R.", "Count: value_counts(), or table() in R"],
    ["Three. You have just loaded a new file. What do you do first?", "You have just loaded a new file. What comes first?", "Three: look at the first rows, and ask what one row is.", "Look at the first rows: what is one row?"],
  ],
  keep: ["Code is a recipe that others can read, check and run again.", "{b:Code} is a recipe:\nread it, check it, run it {e:again}"],
});

lesson({
  id: "1.9", yt: "The Data Analysis Loop, and the Chart That Missed Challenger", thumb: { scene: 1, at: "d+0.4", words: "They left out 16 flights", c: "r", view: [60, 80, 1800] },
  about: "On the night before the space shuttle Challenger was launched, engineers looked at a few data points and argued about the cold. The flights without damage were not in the picture. This lesson shows the loop that every analysis goes through, from the question to the decision and back, and what happens when a step is skipped.",
  learn: ["The five steps: question, data, exploring, model, decision", "How to sharpen a question", "Why you draw before you calculate", "Why the flights without damage mattered", "Why an analysis is a loop and not a line"],
  refs: ["Report of the Presidential Commission on the Space Shuttle Challenger Accident, volume 1, chapter 6: https://www.nasa.gov/history/rogersrep/v1p146.htm", "Challenger O-ring data for 23 flights: https://datahub.io/commons/challenger-o-rings", "Dalal, Fowlkes and Hoadley, Risk Analysis of the Space Shuttle, Journal of the American Statistical Association, 1989: https://doi.org/10.1080/01621459.1989.10478858", "ims"], tags: ["data analysis process", "challenger o-ring data", "exploratory data analysis", "statistical thinking"],
  scenes: [
    { name: "The night before the launch", say: [
      "January, nineteen eighty-six. The space shuttle Challenger is due to fly the next [a]morning, and it will be very cold. Some engineers are worried. Rubber rings that seal the rockets had been damaged on earlier [b]flights. Does the cold make it worse?",
      "Here are the seven earlier flights with [c]damage. To the right, it is warmer. Upwards, there are more damaged [d]rings. There was damage in cool weather, and there was damage in warm [e]weather. In this picture, there is no clear [f]pattern."],
      draw: (s) => {
        s.off("2-0.1", s.ln("M700 760V400Q700 250 760 180Q820 250 820 400V760Z", "k", 6, { fill: "#e8edf6", o: 0.9 }).in(0.2, "fade"), s.ln("M650 760V470Q650 420 672 390Q694 420 694 470V760Z", "o", 6, { fill: "o", o: 0.55 }).in(0.3, "fade"), s.ln("M826 760V470Q826 420 848 390Q870 420 870 470V760Z", "o", 6, { fill: "o", o: 0.55 }).in(0.3, "fade"), s.ln([[540, 800], [980, 800]], "q", 10).in(0.2), s.t(760, 900, "Challenger, January 1986", 62).in(0.4)); const u = s.rng(3); for (let k = 0; k < 46; k++) { const x0 = 200 + u() * 1500, y0 = u() * 700, q = s.dot(x0, y0, 5, "k", { o: 0.6 }).in("a+0.4").out("2-0.1"); q.fn((v, t) => { v.y = ((y0 + t * 45) % 820) + 90; v.x += 14 * Math.sin(t + k); }); } s.off("2-0.1", s.t(1390, 380, "very cold", 90, { c: "b" }).in("a+0.4"), s.ln(ring(672, 640, 38, 13), "r", 9).in("b-0.8"), s.ln(ring(848, 640, 38, 13), "r", 9).in("b-0.8"), s.t(1390, 640, "rubber rings:\ndamaged before", 72, { c: "r" }).in("b-0.6"));
        const P = s.plane({ x: [50, 85], y: [0, 2.6], box: [260, 200, 1400, 620], step: [5, 1], ticks: true, size: 48, bare: true }); P.in("2+0.1"); s.ln([[260, 820], [1660, 820]], "k", 5).in("2+0.1", "fade"); s.t(960, 950, "temperature at launch, °F", 58).in("2+0.4"); s.t(330, 140, "damaged rings", 56, { c: "q" }).in("d-0.6"); FLIGHTS.filter(([, d]) => d).forEach(([t, d, dx], k) => s.dot(P.X(t) + (dx || 0), P.Y(d), 22, "r").in(`c+${(-0.6 + k * 0.15).toFixed(2)}`)); s.t(1400, 300, "no clear pattern?", 72, { c: "o", i: true }).in("f-0.8");
      } },
    { name: "What was missing", say: [
      "But something is [z]missing. What about the flights without any [a]damage? They were not in the picture. Here they are: sixteen [b]flights. All of them took off in warm weather, at sixty-five degrees Fahrenheit or [c]more. That is about eighteen degrees Celsius.",
      "Now look again. In the cooler weather, four flights, and damage on all [d]four. In the warm weather, nineteen flights, and damage on only [e]three. The forecast for the morning was thirty-one [f]degrees. Far colder than any flight before.",
      "The launch went ahead. Seven people [g]died. The data was there. The picture had left out the flights that would have shown [h]it."],
      draw: (s) => {
        const P = s.plane({ x: [28, 85], y: [0, 2.6], box: [160, 200, 1600, 580], step: [5, 1], ticks: true, size: 44, bare: true }); P.in(0.1); s.ln([[160, 780], [1760, 780]], "k", 5).in(0.1, "fade"); s.t(960, 890, "temperature at launch, °F", 54, { c: "q" }).in(0.2);
        FLIGHTS.forEach(([t, d, dx, dy], k) => s.dot(P.X(t) + (dx || 0), P.Y(d) - (d ? 0 : 20 + (dy || 0)), 18, d ? "r" : "e").in(d ? 0.2 : `b+${(-0.8 + (k % 16) * 0.09).toFixed(2)}`)); s.ln([[P.X(65), 170], [P.X(65), 780]], "o", 5, { dash: "12 12" }).in("c-0.8", "fade"); s.t(1470, 170, "{e:no damage}: 16 flights", 58).in("b").out("d-1.4");
        s.box((P.X(51) + P.X(65)) / 2, 460, P.X(65) - P.X(51) - 16, 560, "r", { o: 0.1, sw: 3 }).in("d-1", "fade"); s.t((P.X(51) + P.X(65)) / 2, 235, "4 of 4", 88, { c: "r" }).in("d-0.4"); s.t(P.X(75), 235, "3 of 19", 88, { c: "e" }).in("e-0.4"); s.arr(P.X(31), 560, P.X(31), 760, "b", 14).in("f-0.8"); s.t(P.X(31) + 50, 500, "forecast: 31", 60, { c: "b" }).in("f-0.8"); s.t(960, 985, "the missing flights were the evidence", 70, { c: "o" }).in("h-2");
      } },
    { name: "The loop", say: [
      "So a good analysis is more than a formula. It has [z]steps. It begins with a [a]question. Then comes the [b]data. Then you [c]explore: you draw, and you look for the unexpected. Then you build a [d]model, which separates the signal from the noise. And then somebody makes a [e]decision.",
      "It is a circle, not a line. Exploring shows that data is missing, so you go [f]back. The model raises a new question, so you start [g]again. That is not a failure. That is how it works."],
      draw: (s) => {
        const W = [["question", "o", "a"], ["data", "b", "b"], ["explore", "e", "c"], ["model", "p", "d"], ["decision", "r", "e"]], at = (k) => { const a = -Math.PI / 2 + (k * 2 * Math.PI) / 5; return [960 + 520 * Math.cos(a), 545 + 330 * Math.sin(a)]; }; s.ln(ring(960, 545, 520, 330), "l", 10).in(0.1, "draw", 1.6);
        W.forEach(([w, c, m], k) => { const [x, y] = at(k); s.box(x, y, 400, 150, c, { fill: "w", st: c, r: 40, sw: 6 }).in(`${m}-0.4`); s.t(x, y, `${k + 1}  ${w}`, 72, { c }).in(`${m}-0.4`); });
        const q = s.track(0, ["2+0.4", 9, 5]), d = s.dot(0, 0, 20, "k").in("2+0.2"); d.e.parentNode.insertBefore(d.e, d.e.parentNode.children[1]); d.fn((v) => { const a = -Math.PI / 2 + (q() * 2 * Math.PI) / 5; v.x = 960 + 520 * Math.cos(a); v.y = 545 + 330 * Math.sin(a); }); const [ax, ay] = at(2), [bx, by] = at(1); s.bend(ax - 90, ay - 85, bx - 120, by + 85, -70, "b", 9).in("f-0.8"); s.t(960, 520, "a circle,\nnot a line", 84, { i: true }).in("2+0.4");
      } },
    { name: "Ask a sharp question", say: [
      "Let us go round once, with our [z]café. The owner asks: are we too [a]slow? You cannot answer that. Too slow for what? Make it [b]sharp. Do people who wait longer than five minutes come back less [c]often? Now it is clear who counts, what to measure, and what to [d]compare.",
      "Next, the data. What is one row? Here, one [e]customer. For each of them, we need the minutes they waited, and whether they came back within a [f]month. And we ask who is missing. People who left the queue, for [g]example. They never got into the table."],
      draw: (s) => {
        s.off("2-0.1", s.t(960, 280, "Are we too slow?", 130, { c: "k" }).in(0.3).fd("b-0.4", 0.35), s.arr(960, 370, 960, 480, "o", 14).in("b-0.2"), s.t(960, 590, "Do people who wait {o:longer than 5 minutes}\n{e:come back} less often?", 92).in("b+0.2")); [["who?", 480], ["measure what?", 960], ["compare what?", 1440]].forEach(([w, x], k) => s.off("2-0.1", s.box(x, 860, 420, 130, "b", { t: w, size: 62, r: 28 }).in(`d+${(-2.6 + k * 0.9).toFixed(1)}`)));
        const T = s.table(760, 480, [["customer", "minutes", "came back"], ["0481", "2.4", "yes"], ["0482", "7.5", "no"], ["0483", "3.1", "yes"], ["0484", "5.8", "yes"]], { cw: [380, 340, 380], rh: 110, size: 64, in: ["2+0.3", "e-0.6", "e", "f-1", "f-0.4"] }); s.people([[1500, 400], [1590, 400], [1680, 400]], 130, "l").in("g-2.4", 0.4); s.t(1590, 540, "left the queue:\nnot in the table", 62, { c: "r" }).in("g-1.2");
      } },
    { name: "Draw, then model", say: [
      "Third step: [a]draw. And at once, something is odd. Somebody waited for forty-five [b]minutes? We check the receipt. It was four point five. A typing [c]error. Without the picture, it would have pulled our average up, and nobody would have [d]noticed.",
      "Fourth step: the [e]model. Ours is simple. Of a hundred people with a short wait, sixty came [f]back. Of a hundred with a long wait, only thirty-eight. Could that be luck? We shuffle, as in the first [g]lesson. Luck alone makes such a gap about once in seven hundred times. So the signal is [h]real."],
      draw: (s) => {
        const L = s.line(0, 50, 640, { step: 10, size: 50 }), u = s.rng(28); L.in(0.1); L.out("2-0.1"); s.t(960, 780, "minutes", 60, { c: "q" }).in(0.2).out("2-0.1"); const st = {}; for (let k = 0; k < 70; k++) { let g = 0; for (let j = 0; j < 5; j++) g -= Math.log(1 - u()) * 0.75; const b = Math.round(g * 1.2); st[b] = (st[b] || 0) + 1; s.dot(L.X(b / 1.2), 624 - st[b] * 19, 9, "e").in(`a+${(k * 0.02).toFixed(2)}`).out("2-0.1"); } const od = s.dot(L.X(45), 596, 18, "r").in("b-1.8").mv("c-0.6", L.X(4.5) + 330, 300, 0.9).out("2-0.1"); s.off("2-0.1", s.t(L.X(45), 500, "45?", 90, { c: "r" }).in("b-1.2").out("c-0.8"), s.t(L.X(4.5) + 620, 300, "4.5, typed wrong", 70, { c: "r" }).in("c-0.2"), s.t(960, 930, "draw before you calculate", 78, { c: "e", i: true }).in("d-1.6"));
        const B = s.bars(420, 800, [0.6, 0.38], { w: 230, gap: 130, h: 780, c: ["e", "r"], labels: ["short wait", "long wait"], ls: 58, ly: 50, f: (v) => `${Math.round(v * 100)}%`, size: 92 }); B.in("f-1.4"); s.t(600, 150, "came back", 70, { c: "q" }).in("f-1.4");
        const P = s.plane({ x: [-32, 32], y: [0, 0.16], box: [1060, 300, 720, 500], step: [10, 0], ticks: true, grid: false, size: 40, bare: true }); P.in("g-1.4"); s.ln([[1060, 800], [1780, 800]], "k", 5).in("g-1.4", "fade"); const D = s.shuffles(3, 200, 98, 100, 5000); s.hist(P, D, s.track(200, ["g-0.6", 2.6, 5000]), { from: -33, w: 2, bins: 33, c: "b" }).in("g-1"); s.t(1420, 220, "5,000 shuffles", 62, { c: "b" }).in("g-1"); s.arr(P.X(22), 560, P.X(22), 780, "r", 12).in("g+2.4"); s.t(P.X(22), 510, "+22", 66, { c: "r" }).in("g+2.4"); s.t(1420, 930, "about 1 in 700", 76, { c: "r" }).in("h-2.6");
      } },
    { name: "Decide, and go round again", say: [
      "Fifth step: the [z]decision. The owner could hire a second person for the busy [a]hours. That costs money, and the data does not decide alone. But now the owner knows what is at [b]stake. And at once there is a new question. We only watched. Do long waits really drive people away, or are the busy hours full of people passing [c]through? An experiment could tell us. Back to step [d]one.",
      "One rule keeps the loop [e]honest. If you try twenty questions, one of them will look exciting by [f]luck. So write down every round, not only the one that worked. And test a surprise on new [g]data.",
      "With that, the first module is [h]done. You can ask what one row is, who is missing, and who decided the groups. In the next module, we take one single column, and squeeze everything out of [i]it."],
      draw: (s) => {
        s.off("2-0.1", s.people([[330, 480], [470, 480]], 240, (i) => (i ? "l" : "b")).in("z-0.2", 0.3).color("a-0.8", "b"), s.t(400, 690, "a second person?", 60, { c: "b" }).in("a-0.8"), s.box(1250, 330, 900, 170, "e", { t: "what it costs, what is at stake", size: 62, r: 34 }).in("b-3"), s.box(1250, 600, 900, 170, "o", { t: "new question: is it the wait?", size: 62, r: 34 }).in("c-3.6"), s.bend(1250, 700, 1250, 880, 0, "o", 9).in("d-1"), s.t(1250, 940, "back to step 1", 76, { c: "o", i: true }).in("d-0.8"));
        const Q = s.rows(960, 430, 10, 2, 150, 210); Q.forEach(([x, y], k) => (s.dot(x, y, 58, "l", { t: String(k + 1), size: 56, tc: "q", o: 0.6 }).in(`2+${(0.2 + k * 0.08).toFixed(2)}`).out(k === 12 ? "f-0.65" : "3-0.1", 0.2))); s.off("3-0.1", s.dot(...Q[12], 66, "r", { t: "13", size: 64, tc: "d" }).in("f-0.6"), s.t(960, 740, "20 questions: one looks exciting by {r:luck}", 74).in("f-0.4"), s.t(960, 880, "write down every round, test on new data", 70, { c: "e" }).in("g-2.4"));
        [["What is one row?", "b"], ["Who is missing?", "r"], ["Who decided the groups?", "o"]].forEach(([w, c], k) => s.t(960, 270 + k * 170, w, 110, { c }).in(`h+${(0.8 + k * 1.3).toFixed(1)}`)); s.t(960, 850, "next: one single column", 84, { i: true, c: "e" }).in("i-3");
      } },
  ],
  turn: [
    ["One. Is our website good? Make that question sharp.", "“Is our website good?” Make the question sharp", "One: for example, do more visitors finish an order with the new page than with the old one?", "E.g. do more visitors finish an order on the new page?"],
    ["Two. Somebody calculates first, and never draws the data. What can go wrong?", "Someone calculates and never draws the data. What can go wrong?", "Two: one typing error can move the result, and nobody will see it.", "A typing error moves the result, unseen"],
    ["Three. You tried twenty ideas, and one gives a surprising result. What now?", "You tried 20 ideas, and one gives a surprise. What now?", "Three: treat it as a new question, and test it on new data. And report all twenty.", "Test it on new data, and report all 20"],
  ],
  keep: ["Question, data, explore, model, decide. And then go round again.", "{o:question}, {b:data}, {e:explore}, {p:model}, {r:decide},\nand then go round again"],
});
