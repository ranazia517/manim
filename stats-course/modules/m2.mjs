// Module 2: describing one variable
lesson({
  id: "2.1", yt: "Counts, Proportions and Rates: Always Ask, Out of What?", thumb: { scene: 0, at: "g+0.6", words: "Which city is safer?", c: "o", view: [120, 90, 1680] },
  about: "Eighty bicycles were stolen in one city, and thirty in another. Which city is safer? The answer changes twice in this lesson, although no number changes. We look at counts, proportions, percent and rates, at percentage points against percent, and at the reason why small places have both the best and the worst rates.",
  learn: ["Why a count alone says little", "Proportions, percent and rates per 100,000", "How the choice of the denominator changes the answer", "Rates over time, and person-years", "Percent against percentage points", "Why small groups give extreme rates"],
  refs: ["os", "ims", "Howard Wainer, The Most Dangerous Equation, American Scientist 95(3), 2007, on small groups and extreme rates: https://www.americanscientist.org/article/the-most-dangerous-equation"],
  tags: ["proportion and rate", "percentage points", "denominator", "person-years", "per capita"],
  scenes: [
    { name: "Which city is safer?", say: [
      "Two cities, with invented numbers. Last year, in the [a]blue city, eighty bicycles were stolen. In the [b]red city, only thirty.",
      "So where would you rather leave your [c]bicycle? In the red city, it seems. But one thing is [d]missing. The blue city has four hundred thousand people. The red city has one hundred [e]thousand.",
      "So let us make it fair, and ask for each hundred thousand people. Eighty, divided by four, is [f]twenty. Thirty, divided by one, is [g]thirty. The red city is now the worse [h]one.",
      ["The thefts did not change. Only the question [i]did. And later in this lesson, the answer will change once [j]more.", 1.2]],
      draw: (s) => {
        s.city(480, 640, 1.35, "b", 8).in(0.1); s.city(1440, 640, 1.35, "r", 4).in(0.5); s.ln([[130, 642], [1790, 642]], "l", 6).in(0.1);
        s.bike(480, 165, 0.8, "b").in("a-0.2").out("3-0.2"); s.bike(1440, 165, 0.8, "r").in("b-0.2").out("3-0.2");
        const u = s.rng(5); s.t(480, 740, "{b:80} stolen", 96).in("a+1").out("3-0.2"); s.t(1440, 740, "{r:30} stolen", 96).in("b+1").out("3-0.2");
        s.t(960, 900, "count alone: the red city looks safer", 64, { c: "q", i: true }).in("c+0.6").out("d-0.2");
        s.people(s.rows(480, 895, 20, 2, 40, 74), 58, "b").in("d+1.4", 1.4).out("3-0.2"); s.people(s.rows(1440, 895, 10, 1, 40, 74), 58, "r").in("e-1.6", 0.6).out("3-0.2"); s.t(480, 1005, "400,000 people", 54, { c: "q" }).in("d+1.4").out("3-0.2"); s.t(1440, 1005, "100,000 people", 54, { c: "q" }).in("e-1.6").out("3-0.2");
        s.t(960, 180, "stolen for each 100,000 people", 72, { c: "o" }).in("3+0.6");
        s.f(480, 800, R`\frac{80}{4}=\p{a}{20}`, 110).in("f-1.4").hl("a", "f", "b"); s.f(1440, 800, R`\frac{30}{1}=\p{a}{30}`, 110).in("g-1.6").hl("a", "g", "r");
        s.box(1440, 800, 560, 260, "r", { o: 0.12, r: 26 }).in("h-0.6", "fade"); s.t(960, 1000, "same thefts, another question", 64, { i: true }).in("i-0.3");
      } },
    { name: "Count, proportion, percent", say: [
      "Three words, then. A [a]count says how many. Twelve customers took tea. It is honest, but it does not say whether twelve is a [b]lot.",
      "A [c]proportion says what share. Twelve, out of forty customers, is zero point [d]three. It always lies between zero and one. Times a hundred, it is a [e]percentage: thirty percent.",
      "The number at the bottom is called the [f]denominator. It answers the question: out of what? So whenever you meet a percentage, look for its denominator [g]first. Nine out of ten dentists. Which [h]ten? Who was asked?"],
      draw: (s) => {
        const tea = new Set(s.pick(s.rng(31), 40, 12)), order = [...Array(40).keys()].sort((a, b) => tea.has(b) - tea.has(a)), rank = []; order.forEach((i, k) => { rank[i] = k; }); const T = s.rows(500, 520, 8, 5, 100, 132);
        s.people(s.rows(500, 520, 8, 5, 100, 132), 100, "q").in(0.1, 1).color("a+0.6", (i) => (tea.has(i) ? "e" : "q"), 0.8).move("c-0.3", (i) => T[rank[i]], 1.2, 0.4);
        s.t(500, 930, "{e:12} took tea", 76).in("a+0.8").out("c-0.4"); s.t(500, 930, "{e:12} out of 40", 76).in("c+0.4");
        s.t(1370, 230, "count", 64, { c: "q" }).in("a-0.2"); s.t(1700, 230, "12", 90, { c: "e" }).in("a+0.8"); s.t(1370, 330, "a lot, or not?", 54, { i: true, c: "r" }).in("b-0.6").out("c-0.4");
        const F = s.f(1510, 430, R`\frac{12}{\p{d}{40}}=0.3`, 110).in("c+1"); F.hl("d", "f-0.4", "o"); s.t(1080, 430, "proportion", 56, { c: "q" }).in("c-0.2");
        s.t(1080, 620, "percent", 56, { c: "q" }).in("e-1.2"); s.t(1520, 620, "$0.3\\cdot 100=30\\%$", 80).in("e-0.8");
        s.t(1390, 790, "denominator: {o:out of what?}", 68).in("f-0.2"); s.box(1390, 940, 900, 130, "r", { t: "“9 out of 10 dentists”: which 10?", size: 56, r: 24 }).in("g+0.8", "fade");
      } },
    { name: "Per what?", say: [
      "Back to the two [z]cities. We divided by people. But people are not stolen. [a]Bicycles are. So a better denominator may be the number of bicycles.",
      "The blue city has two hundred thousand [b]bicycles. In the red city, almost everybody rides, and there are seventy-five [c]thousand.",
      "Now divide again. Eighty by two hundred thousand is four in ten [d]thousand. Thirty by seventy-five thousand is four in ten thousand [e]too. For one parked bicycle, the risk is exactly the [f]same.",
      "Per city, per person, per bicycle: three denominators, and three different [g]answers. None of them is wrong. They answer different questions. The denominator should be whatever could have been [h]hit."],
      draw: (s) => {
        const X = [560, 1360]; s.t(X[0], 190, "blue city", 70, { c: "b" }).in(0.1); s.t(X[1], 190, "red city", 70, { c: "r" }).in(0.1); s.ln([[960, 150], [960, 700]], "l", 4).in(0.1).out("4-0.2");
        s.people(s.rows(X[0], 330, 8, 1, 62), 74, "b").in(0.2, 0.6).fd("a-0.2", 0.2).out("b-0.6"); s.people(s.rows(X[1], 330, 2, 1, 62), 74, "r").in(0.3, 0.3).fd("a-0.2", 0.2).out("b-0.6"); s.t(960, 640, "what can be stolen?", 80, { c: "o", i: true }).in("a-0.4").out("b-0.8"); s.bike(960, 480, 1.3, "o").in("a-0.2").out("b-0.8");
        s.rows(X[0], 350, 4, 2, 150, 120).forEach(([x, y], i) => s.bike(x, y, 0.55, "b").in(`b+${(-0.6 + i * 0.09).toFixed(2)}`).out("4-0.2")); s.rows(X[1], 350, 3, 1, 150, 120).forEach(([x, y], i) => s.bike(x, y, 0.55, "r").in(`c+${(-1 + i * 0.09).toFixed(2)}`).out("4-0.2"));
        s.t(X[0], 490, "200,000 bicycles", 58).in("b-0.2").out("4-0.2"); s.t(X[1], 490, "75,000 bicycles", 58).in("c-0.6").out("4-0.2");
        s.f(X[0], 680, R`\frac{80}{200{,}000}=\frac{4}{10{,}000}`, 78).in("3+0.6").out("4-0.2"); s.f(X[1], 680, R`\frac{30}{75{,}000}=\frac{4}{10{,}000}`, 78).in("d+0.8").out("4-0.2"); s.t(960, 920, "for one bicycle: the {e:same} risk", 88).in("f-1.4").out("4-0.2");
        const Y = [330, 510, 690], W = [["per city", "80", "30", "red is safer", "r"], ["per 100,000 people", "20", "30", "blue is safer", "b"], ["per 10,000 bicycles", "4", "4", "the same", "e"]];
        W.forEach(([w, a, b, r, c], i) => { const m = `4+${(0.3 + i * 0.9).toFixed(1)}`; s.t(960, Y[i], w, 58, { c: "q" }).in(m); s.t(X[0] - 90, Y[i], a, 110, { c: "b" }).in(m); s.t(X[1] + 10, Y[i], b, 110, { c: "r" }).in(m); s.t(1650, Y[i], r, 52, { c, i: true }).in(`4+${(0.6 + i * 0.9).toFixed(1)}`); s.ln([[250, Y[i] + 88], [1840, Y[i] + 88]], "l", 3).in(m); });
        s.t(960, 910, "divide by {o:whatever could have been hit}", 80).in("h-2.4");
      } },
    { name: "Rates over time", say: [
      "Often, time belongs in the denominator as [z]well. One machine broke down six times, and another four times. But the first was watched for two years, the second for [a]one. That is three a year, against four a [b]year.",
      "With people, it gets more interesting. We follow five [c]people, and note who falls ill. Some stay for five years. One moves away after [d]three. One falls ill after two, and one after [e]five.",
      "So we add up the time that everybody was watched. Five, three, two, five, and five. That is twenty [f]person-years. Two people fell ill. Two divided by twenty is ten cases per hundred person-years. That is a true [g]rate, and nobody's time is wasted."],
      draw: (s) => {
        const L = s.line(0, 2, 520, { l: 420, w: 1080, step: 1, size: 48, f: (v) => (v ? v + (v > 1 ? "\\text{ years}" : "\\text{ year}") : "0") }); L.in(0.1); L.out("2-0.1"); const o = (n) => n.out("2-0.1");
        o(s.t(250, 330, "machine 1", 58, { c: "b" }).in(0.2)); o(s.t(250, 440, "machine 2", 58, { c: "p" }).in(0.2)); o(s.ln([[420, 330], [1500, 330]], "b", 10).in(0.4)); o(s.ln([[420, 440], [960, 440]], "p", 10).in("a-1.2"));
        [0.2, 0.55, 0.9, 1.2, 1.55, 1.85].forEach((v, i) => o(s.dot(L.X(v), 330, 26, "r", { t: "×", size: 46 }).in(1 + i * 0.12))); [0.15, 0.4, 0.68, 0.9].forEach((v, i) => o(s.dot(L.X(v), 440, 26, "r", { t: "×", size: 46 }).in(2 + i * 0.12)));
        o(s.t(620, 760, "$\\dfrac{6}{2}=3$ a year", 92, { c: "b" }).in("a+0.8")); o(s.t(1300, 760, "$\\dfrac{4}{1}=4$ a year", 92, { c: "p" }).in("b-0.8"));
        const D = [[5, 0], [3, 1], [2, 2], [5, 2], [5, 0]], y = (i) => 210 + i * 108, Z = s.line(0, 5, 760, { l: 420, w: 1080, size: 48 }); Z.in("2+0.1"); s.t(1660, 760, "years", 50, { c: "q" }).in("2+0.1");
        s.people(D.map((_, i) => [300, y(i)]), 86, "b").in("c-0.4", 0.8).color("d+2", (i) => (i === 2 ? "r" : "b")).color("e-0.2", (i) => (D[i][1] === 2 ? "r" : "b"));
        D.forEach(([t, k], i) => { s.ln([[420, y(i)], [420 + t * 216, y(i)]], k === 1 ? "q" : "b", 16).in(`c+${(0.4 + i * 0.15).toFixed(2)}`); if (k === 2) s.dot(420 + t * 216, y(i), 26, "r", { t: "×", size: 46 }).in(i === 2 ? "d+2" : "e-0.2"); if (k === 1) s.t(420 + t * 216 + 130, y(i), "moved", 46, { c: "q", i: true }).in("d-0.2"); s.t(1640, y(i), String(t), 72, { c: "o" }).in(`3+${(1.8 + i * 0.55).toFixed(2)}`); });
        s.t(620, 920, "{o:20} person-years", 80).in("f-0.4"); s.t(1340, 920, "$\\dfrac{2}{20}=\\dfrac{10}{100}$ {r:a rate}", 80).in("f+2.6");
      } },
    { name: "Percent and percentage points", say: [
      "Now a trap that newspapers fall into every [z]week. Four in a hundred customers return their order. Next year, it is six in a [a]hundred. By how much did returns rise?",
      "From four percent to six percent is two percentage [b]points. That is the difference. But six is one and a half times four, so returns rose by fifty [c]percent. That is the relative change. Both are [d]true. One sounds small, and one sounds [e]terrible.",
      "So say both, and always say from what, to what. And be careful on the way [f]back. A price of one hundred rises by fifty percent, to one hundred and [g]fifty. Then it falls by fifty percent. It is not one hundred again. It is [h]seventy-five. The denominator has changed."],
      draw: (s) => {
        const o = (n) => n.out("3-0.1"), a = new Set([12, 37, 58, 81]), b = new Set([12, 37, 58, 81, 25, 66]); o(s.t(480, 180, "last year", 60, { c: "q" }).in(0.1)); o(s.t(1440, 180, "this year", 60, { c: "q" }).in("a-1.6"));
        o(s.people(s.rows(480, 480, 20, 5, 38, 92), 56, (i) => (a.has(i) ? "r" : "l")).in(0.1, 1)); o(s.people(s.rows(1440, 480, 20, 5, 38, 92), 56, (i) => (b.has(i) ? "r" : "l")).in("a-1.6", 1)); o(s.t(480, 780, "4%", 120, { c: "r" }).in(2.6)); o(s.t(1440, 780, "6%", 120, { c: "r" }).in("a-0.2")); o(s.arr(700, 780, 1220, 780, "o", 12).in("2-0.2"));
        o(s.t(960, 700, "+ 2 percentage points", 62, { c: "o" }).in("b-0.5")); o(s.t(960, 860, "+ 50 percent", 62, { c: "p" }).in("c-0.6")); o(s.t(960, 1000, "both are true", 68, { i: true }).in("d-0.4"));
        [["3+2", 0], ["g-1.6", 1], ["h-1.4", 2]].forEach(([m, k]) => { const v = [1, 1.5, 0.75][k], c = "brp"[k]; s.box(460 + k * 500, 800 - v * 190, 220, v * 380, c, { fill: c, o: 0.9, sw: 0, r: 8 }).in(m); s.t(460 + k * 500, 750 - v * 380, String(v * 100), 90, { c }).in(m); });
        s.ln([[260, 802], [1660, 802]], "k", 5).in("3+0.2"); s.t(960, 170, "say from what, to what", 70, { c: "o" }).in("3+0.2").out("f+1"); s.t(710, 890, "+50% {q:of 100}", 58).in("g-1.2"); s.t(1210, 890, "−50% {q:of 150}", 58).in("h-2.2"); s.ln([[350, 420], [1600, 420]], "b", 5, { dash: "14 12" }).in("h-1");
      } },
    { name: "Small places, wild rates", say: [
      "One last [z]trap. Here is a thousand places, from villages to big cities. In this simulation, everybody everywhere has the same risk: one hundred cases for each hundred thousand [a]people.",
      "On the right, in the big cities, the rates stay close to the [b]truth. On the left, in the villages, they fly [c]around. A village with a thousand people expects one case. By luck it may have none, or [d]three. That is a rate of zero, or of three hundred.",
      "So the best places on the list are [e]small. And the worst places are small [f]too. Not because of the air, or the water. Only because luck is big when the group is [g]small. Before you explain an extreme rate, look at its denominator."],
      draw: (s) => {
        const P = s.plane({ x: [3, 6], y: [0, 420], box: [240, 150, 1440, 700], step: [0, 100], ticks: true, size: 44, bare: true }).in(0.1); s.ln([[240, 850], [1680, 850]], "k", 5).in(0.1, "fade"); [["1,000", 3], ["10,000", 4], ["100,000", 5], ["1,000,000", 6]].forEach(([w, v]) => s.t(P.X(v), 892, w, 46, { c: "q" }).in(0.1)); s.t(960, 960, "people in the place", 54).in(0.1); s.t(330, 108, "cases for each 100,000", 50, { a: "l" }).in(0.1);
        const u = s.rng(23), A = [], z = (m) => { if (m > 40) return Math.max(0, Math.round(m + Math.sqrt(m) * u.g())); let k = 0, p = u(), L = Math.exp(-m); while (p > L) { k++; p *= u(); } return k; };
        for (let i = 0; i < 1000; i++) { const g = 3 + 3 * u(), n = 10 ** g, k = z(n / 1000), r = (k / n) * 1e5; if (r <= 415) A.push([P.X(g), P.Y(r), r, g]); }
        const f = (t) => A.filter(t).map(([x, y]) => [x, y]); for (let q = 0; q < 6; q++) s.cloud(f((v) => v[3] >= 3 + q / 2 && v[3] < 3.5 + q / 2), "b", 7, 0.65).in(`1+${(1.6 + (5 - q) * 0.4).toFixed(1)}`);
        s.ln([[240, P.Y(100)], [1680, P.Y(100)]], "o", 7, { dash: "18 14" }).in("a-1.4"); s.t(1500, P.Y(100) - 95, "the truth: 100", 58, { c: "o" }).in("a-0.8");
        s.cloud(f((v) => v[2] < 12), "e", 10, 1).in("e-0.4"); s.t(P.X(4.3), P.Y(0) - 40, "best: small", 60, { c: "e" }).in("e-0.3"); s.cloud(f((v) => v[2] > 235), "r", 10, 1).in("f-0.4"); s.t(P.X(4.05), P.Y(330), "worst: small too", 60, { c: "r", a: "l" }).in("f-0.3");
      } },
  ],
  turn: [
    ["One. A village with two thousand people had four burglaries. What is the rate for a hundred thousand people?", "2,000 people, 4 burglaries. What is the rate for 100,000 people?", "One: two hundred. Four in two thousand is two hundred in a hundred thousand. But the group is small, so be careful.", "200, but the village is small"],
    ["Two. A party goes from twenty percent of the votes to twenty-five percent. Say it in two ways.", "A party goes from 20% to 25% of the votes. Say it in two ways", "Two: plus five percentage points, or plus twenty-five percent.", "+5 percentage points, or +25%"],
    ["Three. Most car accidents happen close to home. Is it safer to drive far away?", "“Most car accidents happen close to home.” Is it safer far away?", "Three: we cannot say. Most driving happens close to home too. Divide by the kilometres driven there.", "Divide by the km driven near home, and far away"],
  ],
  keep: ["Behind every count, there is a question. Out of what?", "Behind every count, there is a question:\n{o:out of what?}"],
});

lesson({
  id: "2.2", yt: "Histograms: How to Read the Shape of Your Data", thumb: { scene: 4, at: "d+0.6", words: "Two groups in one", c: "o", view: [60, 200, 1800], keep: true },
  about: "Nobody can read a list of four hundred numbers. A histogram turns the list into a shape that you see in a second. We build one ball by ball, see how the width of the bins can hide or invent a story, learn the names of the shapes, and look for peaks, gaps and spikes.",
  learn: ["How a histogram is built", "How the bin width changes the picture", "Symmetric, right-skewed, left-skewed, uniform", "What two peaks usually mean", "What gaps, spikes and lone values tell you"],
  refs: ["os", "ims", "Eric Allen, Patricia Dechow, Devin Pope and George Wu, Reference-Dependent Preferences: Evidence from Marathon Runners, Management Science 63(6), 2017: https://doi.org/10.1287/mnsc.2015.2417"],
  tags: ["histogram", "bin width", "skewed distribution", "bimodal", "shape of data"],
  scenes: [
    { name: "A list nobody can read", say: [
      "Here are the waiting times of a hundred and sixty customers in our [a]café, in minutes. Look at the list. Is a wait of six minutes normal here, or [b]rare? The answer is in there. But nobody can see [c]it.",
      "So let every number become a ball, and [d]drop it on a line, at its own place. Where many customers waited about the same time, the balls pile [e]up.",
      "And now we see it at once. Most people wait between two and five minutes. Six is a bit [f]long. And one unlucky customer waited more than [g]ten. The pile has a shape. This lesson is about reading [h]it."],
      draw: (s) => {
        const u = s.rng(77), D = Array.from({ length: 160 }, () => { let g = 0; for (let k = 0; k < 5; k++) g -= Math.log(1 - u()) * 0.8; return Math.min(12.9, g); });
        s.rows(960, 540, 16, 10, 108, 84).forEach(([x, y], i) => { s.t(x, y, D[i].toFixed(1), 46, { kind: "fade", c: "q" }).in(0.1 + i * 0.008, "fade", 0.3).out(`d+${(-0.4 + i * 0.006).toFixed(2)}`, 0.3); });
        const P = s.plane({ x: [0, 13], y: [0, 40], box: [260, 150, 1400, 700], step: [1, 0], ticks: true, grid: false, bare: true, size: 48, names: ["minutes", ""], nx: -100 }); P.in("d+0.7"); s.ln([[230, 850], [1690, 850]], "k", 5).in("d+0.7");
        s.drops(P, D, { from: 0, w: 0.5, r: 13, c: "o", at: "d+0.9", d: 4.2 }); s.brace(P.X(2), P.X(5), 965, "", "e").in("3+1.6"); s.t(P.X(3.5), 1025, "most", 56, { c: "e" }).in("3+1.8"); s.arr(P.X(6.25), 460, P.X(6.25), 640, "b", 10).in("f-0.7"); s.t(P.X(6.25), 410, "6: a bit long", 58, { c: "b" }).in("f-0.5"); s.arr(P.X(10.25), 630, P.X(10.25), 780, "r", 10).in("g-1.4"); s.t(P.X(10.25), 580, "more than 10: one", 58, { c: "r" }).in("g-1.2");
      } },
    { name: "Building a histogram", say: [
      "What we made is almost a histogram. Here is the full recipe, with twelve [z]waits. First, cut the line into pieces of equal width. The pieces are called [a]bins. Here, each bin is two minutes wide.",
      "Second, count the values in each [b]bin. What about a value exactly on a border, like four point [c]zero? It needs a rule. Here, it goes to the right, into the bin from four to six.",
      "Third, draw a [d]bar over each bin, as high as its count. The bars touch, because the line has no [e]gaps. You can also write shares in place of counts. Five of twelve is forty-two [f]percent. The shape stays the same, and you can compare groups of different size."],
      draw: (s) => {
        const V = [1.2, 2.3, 2.8, 3.1, 3.4, 3.9, 4.0, 4.6, 5.3, 6.4, 7.1, 9.2], P = s.plane({ x: [0, 10], y: [0, 6], box: [260, 150, 1400, 660], step: [2, 0], ticks: true, grid: false, bare: true, size: 52 }).in(0.1), c = [0, 0, 0, 0, 0], n = [1, 5, 3, 2, 1]; s.ln([[230, 810], [1690, 810]], "k", 5).in(0.1); s.t(960, 930, "minutes", 54, { c: "q" }).in(0.1);
        for (let k = 0; k <= 5; k++) s.ln([[P.X(k * 2), 150], [P.X(k * 2), 810]], "b", 4, { dash: "12 12" }).in(`a+${(-0.8 + k * 0.12).toFixed(2)}`); s.brace(P.X(0) + 6, P.X(2) - 6, 975, "a bin", "b", { size: 54, dy: 50 }).in("a").out("3-0.2");
        V.forEach((v, i) => { const b = Math.floor(v / 2), k = c[b]++, sp = v === 4, d = s.dot(P.X(v), 780, 22, sp ? "r" : "o").in(0.3 + i * 0.1), at = sp ? "c+3" : `b+${(-0.4 + i * 0.08).toFixed(2)}`; d.mv(at, P.X(b * 2 + 1), 810 - (k + 0.5) * 110, 0.8).fd("d-0.2", 0.35); });
        s.t(P.X(4), 725, "4.0", 60, { c: "r" }).in("c-0.4").out("c+2.8"); s.t(P.X(7.6), 260, "on the border: to the right", 58, { c: "r", i: true }).in("c+0.8").out("d-0.4");
        n.forEach((m, k) => { s.box(P.X(k * 2 + 1), 810 - m * 55, 272, m * 110, "o", { o: 0.45, r: 4, sw: 5 }).in(`d+${(-0.4 + k * 0.14).toFixed(2)}`, "fade"); s.t(P.X(k * 2 + 1), 770 - m * 110, String(m), 66, { c: "g" }).in(`d+${(-0.2 + k * 0.14).toFixed(2)}`).out("f-3"); s.t(P.X(k * 2 + 1), 770 - m * 110, `${Math.round((m / 12) * 100)}%`, 66, { c: "e" }).in("f-2.5"); });
        s.t(P.X(7.6), 260, "counts, or shares", 64, { c: "e", i: true }).in("f-2.3");
      } },
    { name: "How wide is a bin?", say: [
      "One choice is yours, and it matters: the width of the [z]bins. Here are four hundred waits, with bins of one [a]minute. We see one peak, and a long tail.",
      "Now make the bins five minutes [b]wide. Two fat blocks and a rest. The peak is gone, and the story is [c]hidden. Now make them six [d]seconds wide. We see every accident of the data, a wild comb. The story is lost in [e]noise.",
      "There are formulas for a good width, and software uses [f]them. But they are only a first guess. So try three or four widths, and look. What you see in all of them is [g]real. What you see in only one may be a trick of the bins."],
      draw: (s) => {
        const u = s.rng(9), D = Array.from({ length: 400 }, () => { let g = 0; for (let k = 0; k < 5; k++) g -= Math.log(1 - u()) * 0.78; return Math.min(14.9, g); }), all = () => 400;
        const mk = (w, bins, ymax, c, a, b) => { const P = s.plane({ x: [0, 15], y: [0, ymax], box: [260, 200, 1400, 620], step: [0, 0], grid: false, bare: true }), h = s.hist(P, D, all, { from: 0, w, bins, c, gap: w < 0.3 ? 1 : 3 }); h.in(a, "fade"); if (b) h.out(b, 0.25); return P; };
        const P = mk(1, 15, 0.27, "o", 0.1, "b-0.7"); s.ln([[230, 820], [1690, 820]], "k", 5).in(0.1).out("3-0.1"); [0, 5, 10, 15].forEach((v) => s.t(P.X(v), 865, String(v), 50, { c: "q" }).in(0.1).out("3-0.1"));
        mk(5, 3, 0.85, "p", "b-0.4", "d-0.7"); mk(0.1, 150, 0.05, "b", "d-0.4", "3-0.1"); s.t(1250, 260, "bins of 1 minute", 72, { c: "o" }).in("a-0.6").out("b-0.7"); s.t(1250, 260, "bins of 5 minutes", 72, { c: "p" }).in("b-0.4").out("d-0.7"); s.t(1250, 350, "too wide: hidden", 60, { i: true }).in("c-0.4").out("d-0.7"); s.t(1250, 260, "bins of 6 seconds", 72, { c: "b" }).in("d-0.4").out("3-0.1"); s.t(1250, 350, "too narrow: noise", 60, { i: true }).in("e-0.8").out("3-0.1");
        [[0.5, 30, 0.16, 340, 330, "½ minute"], [1, 15, 0.27, 1210, 330, "1 minute"], [1.5, 10, 0.4, 340, 740, "1½ minutes"], [2, 8, 0.5, 1210, 740, "2 minutes"]].forEach(([w, b, ym, x, y, t], i) => { const Q = s.plane({ x: [0, 15], y: [0, ym], box: [x - 200, y - 150, 760, 280], step: [0, 0], grid: false, bare: true }); s.hist(Q, D, all, { from: 0, w, bins: b, c: "eobp"[i] }).in(`3+${(0.2 + i * 0.4).toFixed(1)}`, "fade"); s.ln([[x - 210, y + 131], [x + 570, y + 131]], "k", 4).in(`3+${(0.2 + i * 0.4).toFixed(1)}`); s.t(x + 390, y - 90, t, 54, { c: "eobp"[i] }).in(`3+${(0.2 + i * 0.4).toFixed(1)}`); });
        s.t(960, 965, "in all four: {e:one peak, tail to the right}", 66).in("g-1.6");
      } },
    { name: "Names for shapes", say: [
      "Shapes have names. If the left side mirrors the right side, it is [a]symmetric. Heights of adults of one sex look like [b]this.",
      "If one side has a long tail, it is [c]skewed. And the name follows the tail, not the pile. A tail to the right: skewed to the [d]right. Incomes, waiting times and house prices do this. They cannot fall below zero, but there is no [e]ceiling. A tail to the left: skewed to the [f]left. Think of the points in an easy exam. Most are near the top.",
      "And if all bars are about as high, it is [g]uniform. The last digit of a phone number, for [h]example."],
      draw: (s) => {
        const u = s.rng(41), mk = (f) => Array.from({ length: 1500 }, f), G5 = (q) => { let g = 0; for (let k = 0; k < 3; k++) g -= Math.log(1 - u()) * q; return g; };
        [[510, 330, "symmetric", "b", mk(() => 5 + 1.45 * u.g()), "a-1.2", "adult heights, one sex", "b-0.8", 0.2], [1410, 330, "skewed to the right", "o", mk(() => Math.min(9.95, G5(1.0))), "d-1.6", "incomes, waits, prices", "d+0.2", 0.21], [510, 770, "skewed to the left", "p", mk(() => Math.max(0.05, 10 - G5(0.95))), "f-1.6", "an easy exam", "f+0.4", 0.21], [1410, 770, "uniform", "e", mk(() => 10 * u()), "g-1.2", "last digits of numbers", "h-1.6", 0.17]].forEach(([x, y, t, c, D, m, w, m2, ym]) => {
          const P = s.plane({ x: [0, 10], y: [0, ym], box: [x - 350, y - 130, 700, 260], step: [0, 0], grid: false, bare: true }), n = s.track(250, [m, 1.6, 1500]); s.hist(P, D, n, { from: 0, w: c === "e" ? 1 : 0.625, bins: c === "e" ? 10 : 16, c }).in(m, "fade"); s.ln([[x - 365, y + 131], [x + 365, y + 131]], "k", 5).in(m); s.t(x, y - 185, t, 64, { c }).in(m); s.t(x, y + 172, w, 48, { c: "q", i: true }).in(m2); });
        s.arr(1480, 400, 1740, 400, "r", 10).in("d-0.2"); s.t(1620, 352, "tail", 52, { c: "r" }).in("d"); s.arr(440, 780, 180, 780, "r", 10).in("f-0.2"); s.t(300, 732, "tail", 52, { c: "r" }).in("f");
      } },
    { name: "Two peaks", say: [
      "Now a shape that should wake you [z]up. Here is how long guests stay in the café. There are two [a]peaks, one near five minutes, and one near forty. The average is about twenty-two minutes. But look there. Hardly [b]anybody stays that long.",
      "Two peaks usually mean two [c]groups that were thrown together. Here, some people take their coffee with them, and others sit [d]down. Once we split them, each group has one simple peak, and each average means [e]something.",
      "So when you see two peaks, do not calculate. [f]Ask. Which two groups are hiding in here?"],
      draw: (s) => {
        const u = s.rng(6), A = Array.from({ length: 700 }, () => Math.max(0.6, 5.5 + 2.1 * u.g())), B = Array.from({ length: 640 }, () => Math.min(69, 40 + 8.5 * u.g())), P = s.plane({ x: [0, 70], y: [0, 360], box: [220, 170, 1480, 680], step: [10, 0], ticks: true, grid: false, bare: true, size: 50, names: ["minutes in the café", ""], nx: -220 }).in(0.1); s.ln([[190, 850], [1730, 850]], "k", 5).in(0.1);
        const all = s.pick(u, 1340, 1340).map((i) => (i < 700 ? A[i] : B[i - 700])), n = s.track(40, [0.3, 3, 1340]); s.hist(P, all, n, { from: 0, w: 2.5, bins: 28, c: "q", count: true }).in(0.2).out("d-1.2");
        const m = all.reduce((a, b) => a + b) / 1340; s.ln([[P.X(m), 330], [P.X(m), 850]], "r", 7, { dash: "16 12" }).in("b-3.4").out("d-1.2"); s.t(P.X(m), 280, `average: ${m.toFixed(0)}`, 62, { c: "r" }).in("b-3.2").out("d-1.2"); s.t(P.X(m), 200, "nobody is here", 56, { i: true, c: "r" }).in("b-0.2").out("c-0.6");
        s.t(960, 180, "two peaks: two groups?", 76, { c: "o" }).in("c-0.4").out("d-1.2");
        s.hist(P, A, () => 700, { from: 0, w: 2.5, bins: 28, c: "o", count: true }).in("d-1.4"); s.hist(P, B, () => 640, { from: 0, w: 2.5, bins: 28, c: "b", count: true }).in("d-1.4"); s.t(P.X(16.5), 330, "takes it away", 66, { c: "o", a: "l" }).in("d-1"); s.cup(P.X(12), 330, 0.8, "o").in("d-1"); s.t(P.X(53.5), 640, "sits down", 66, { c: "b", a: "l" }).in("d-0.2"); s.cup(P.X(49), 640, 0.8, "b").in("d-0.2");
        const mA = A.reduce((a, b) => a + b) / 700, mB = B.reduce((a, b) => a + b) / 640; s.ln([[P.X(mA), 200], [P.X(mA), 850]], "k", 6, { dash: "16 12" }).in("e-1.4"); s.ln([[P.X(mB), 560], [P.X(mB), 850]], "k", 6, { dash: "16 12" }).in("e-1.4"); s.t(P.X(mA), 150, `average ${mA.toFixed(0)}`, 56).in("e-1.2"); s.t(P.X(mB), 510, `average ${mB.toFixed(0)}`, 56).in("e-1.2");
        s.t(1200, 230, "which groups are hiding here?", 66, { c: "r", i: true }).in("f");
      } },
    { name: "Gaps, spikes and lone values", say: [
      "Three more things to look [z]for. A [a]gap, where values should be but are not. Perhaps a filter removed them. A lone [b]value, far from the rest. An error, or a discovery. And a [c]spike, where far too many values sit on one spot. People like to round.",
      "Here is a beautiful real case. Researchers looked at almost ten million finishing times of marathon [d]runners. You would expect a smooth hill. But just before three hours, and just before four hours, there are extra [e]people. And just after, some are missing.",
      "No body stops at four hours by [f]itself. The runners have a goal in their heads, and they push for [g]it. The shape of the data shows us something about people."],
      draw: (s) => {
        const o = (n) => n.out("2-0.1"), u = s.rng(15), D = Array.from({ length: 900 }, () => 5 + 1.5 * u.g()), c = new Array(24).fill(0); D.forEach((v) => { const k = Math.floor(v * 2); if (k >= 0 && k < 20) c[k]++; });
        const three = [[380, "a gap", "r", "a", (k, v) => (k === 11 || k === 12 ? 0 : v)], [960, "a lone value", "p", "b", (k, v) => (k >= 15 ? (k === 19 ? 22 : 0) : v)], [1540, "a spike", "o", "c", (k, v) => (k === 10 ? 235 : v)]];
        three.forEach(([x, t, cc, m, f], i) => { o(s.ln([[x - 260, 700], [x + 260, 700]], "k", 5).in(0.2 + i * 0.2)); for (let k = 2; k < 20; k++) { const v = f(k, c[k]), hot = (i === 1 && k === 19) || (i === 2 && k === 10), q = i === 0 && (k === 11 || k === 12); if (v > 1) o(s.box(x - 250 + (k - 1.5) * 27, 700 - v, 24, v * 2, hot ? cc : "b", { fill: hot ? cc : "b", o: hot ? 1 : 0.75, sw: 0, r: 2 }).in(0.3 + i * 0.2, "fade")); if (q && k === 11) o(s.box(x - 250 + 10 * 27, 560, 60, 260, "r", { sw: 5, o: 0.12, r: 10 }).in(`${m}-0.3`, "fade")); } o(s.t(x, 800, t, 72, { c: cc }).in(`${m}-0.2`)); });
        o(s.t(960, 930, "ask where each one comes from", 64, { i: true }).in("c+2"));
        const P = s.plane({ x: [2, 6.5], y: [0, 1.25], box: [220, 200, 1480, 640], step: [0, 0], grid: false, bare: true }); s.ln([[190, 840], [1730, 840]], "k", 5).in("2+0.2"); [3, 4, 5, 6].forEach((h) => { s.t(P.X(h), 890, `${h} hours`, 52, { c: "q" }).in("2+0.2"); s.ln([[P.X(h), 840], [P.X(h), 862]], "k", 4).in("2+0.2"); });
        const hill = (x) => Math.exp(-0.5 * ((Math.log(x - 1.2) - Math.log(3.05)) / 0.29) ** 2), kick = (x) => [[3, 0.55], [4, 0.24], [5, 0.12]].reduce((a, [h, z]) => { const d = x - h; return a * (d < 0 && d > -0.17 ? 1 + z * (1 + d / 0.17) : d >= 0 && d < 0.14 ? 1 - z * 0.75 * (1 - d / 0.14) : 1); }, 1);
        for (let k = 0; k < 90; k++) { const x = 2 + (k + 0.5) * 0.05, v = hill(x) * kick(x) * 640 * 0.8, hot = [3, 4].some((h) => x < h && x > h - 0.16); const q = (n) => n.in(`d+${(-1.6 + k * 0.012).toFixed(2)}`, "fade"); q(s.box(P.X(x), 840 - v / 2, 14, v, "b", { fill: "b", o: 0.8, sw: 0, r: 2 })); if (hot) s.box(P.X(x), 840 - v / 2, 14, v, "o", { fill: "o", o: 1, sw: 0, r: 2 }).in("e-0.6", "fade"); }
        s.t(960, 990, "a sketch of the pattern, not the real counts", 46, { c: "q", i: true }).in("2+0.6"); s.arr(P.X(3) - 90, 420, P.X(3) - 24, 600, "o", 10).in("e-0.5"); s.t(P.X(3) - 120, 370, "just under 3", 58, { c: "o" }).in("e-0.5"); s.arr(P.X(4) + 90, 210, P.X(4) - 10, 240, "o", 10).in("e-0.2"); s.t(P.X(4) + 120, 200, "just under 4", 58, { c: "o", a: "l" }).in("e-0.2"); s.t(1560, 340, "a goal in the head\nmakes a spike", 66, { i: true }).in("g-0.8");
      } },
  ],
  turn: [
    ["One. Two histograms of the same data look different. How is that possible?", "Two histograms of the same data look different. How can that be?", "One: they have different bins. The width, or the starting point, is not the same.", "The bins differ: another width or start"],
    ["Two. A few houses in a town are extremely expensive. To which side are the prices skewed?", "A few houses are extremely expensive. Skewed to which side?", "Two: to the right. The name follows the tail.", "To the right: the name follows the tail"],
    ["Three. A histogram of body heights has two peaks. What would you check first?", "A histogram of body heights has two peaks. What do you check first?", "Three: whether two groups are mixed, for example children and adults.", "Are two groups mixed, such as children and adults?"],
  ],
  keep: ["Draw the shape first, and calculate later.", "{o:Draw the shape} first,\nand calculate later"],
});

lesson({
  id: "2.3", yt: "Mean, Median and Mode, and When Each One Lies", thumb: { scene: 0, at: "e+0.8", words: "Everyone is rich now?", c: "o", view: [120, 70, 1680] },
  about: "A very rich guest walks into a café, and on average everybody is rich. We take the mean, the median and the mode apart: the mean is the balance point, the median is the person in the middle, and the mode is the most common value. Then we see a case where each one of them lies.",
  learn: ["The mean as a fair share and as a balance point", "The median, for odd and even groups", "The mode, and why categories have nothing else", "How a long tail pulls the mean", "When the mean lies, and when the median lies"],
  refs: ["os", "ims", "Paul T. von Hippel, Mean, Median, and Skew: Correcting a Textbook Rule, Journal of Statistics Education 13(2), 2005: https://doi.org/10.1080/10691898.2005.11910556"],
  tags: ["mean median mode", "average", "balance point", "robust statistics", "skewed data"],
  scenes: [
    { name: "A rich guest", say: [
      "Ten people sit in a café. We write down what each one earns in a [a]year, in thousands. Together they earn four hundred. So on average, forty [b]thousand.",
      "Now the door opens, and an eleventh guest walks [c]in. This one earns ten million a [d]year. We calculate again. On average, everybody in this café now earns nine hundred and forty-five [e]thousand.",
      ["Is anybody at the first ten tables richer than a minute [f]ago? Of course not. The calculation is right. And still, as a description of these people, it is [g]nonsense. What went wrong?", 1.6]],
      draw: (s) => {
        const V = [24, 28, 30, 32, 35, 38, 41, 45, 52, 75], X = (i) => 215 + i * 140; s.people(V.map((_, i) => [X(i), 560]), 130, "b").in(0.1, 0.8); V.forEach((v, i) => s.t(X(i), 690, String(v), 66, { c: "q" }).in(`a+${(-0.6 + i * 0.08).toFixed(2)}`)); s.ln([[130, 640], [1800, 640]], "l", 5).in(0.1);
        s.t(1000, 910, "earned in a year, in thousands", 50, { c: "q", i: true }).in("a"); const v = s.track(40, ["e-1.2", 1.6, 945.45]); s.num(960, 250, () => `average: {o:${v() < 41 ? "40" : Math.round(v()).toLocaleString("en-US")}}`, 120).in("b-0.8");
        s.people([[2050, 530]], 200, "o").in("c-0.6", 0.1).move("c-0.6", () => [1680, 530], 1.6, 0); s.t(1680, 690, "10,000", 76, { c: "o" }).in("d-0.6");
        s.t(960, 400, "is anybody richer?", 76, { c: "r", i: true }).in("f-1"); s.t(960, 1000, "right sum, wrong picture", 72, { c: "r" }).in("g-0.6");
      } },
    { name: "The mean is a balance point", say: [
      "Start with the [z]mean. Add up all values, and divide by how many there are. You can see it as a fair [a]share. Four people have two, three, four and seven coins. Put them together, sixteen, and share them out. Four [b]each.",
      "But there is a better picture. Put the values on a [c]beam, as weights. Where must we support it, so that it does not tip? Exactly at the mean, at [d]four.",
      "On the left, the distances are two and one. On the right, there is one distance of [e]three. The two sides always cancel. And that is why the mean reacts to [f]everybody. Move one weight far out, and the whole balance point must [g]follow."],
      draw: (s) => {
        const V = [2, 3, 4, 7], o = (n) => n.out("2-0.1"), X = [390, 620, 850, 1080], sp = []; o(s.ln([[260, 800], [1210, 800]], "k", 5).in(0.1)); X.forEach((x, i) => { for (let k = 0; k < V[i]; k++) { const d = s.dot(x, 762 - k * 66, 30, "o", { st: "g", sw: 5 }).in(0.2 + i * 0.12 + k * 0.05); if (i === 3 && k >= 4) sp.push(d); o(d); } }); [[0, 2], [0, 3], [1, 3]].forEach(([i, k], q) => sp[q].mv(`b-${(1.4 - q * 0.25).toFixed(2)}`, X[i], 762 - k * 66, 0.9));
        o(s.t(1540, 330, "add up, divide", 60, { c: "q" }).in(1.6)); o(s.f(1540, 500, R`\frac{2+3+4+7}{4}`, 92).in("a+1.2")); o(s.t(1540, 690, "= 4", 110, { c: "o" }).in("b-0.3")); X.forEach((x, i) => o(s.t(x, 860, String(V[i]), 62, { c: "q" }).in("a+0.8")));
        const P = (v) => 300 + (v - 0) * 110, pos = s.track(7, ["g-2.6", 1.6, 11]), mean = () => (2 + 3 + 4 + pos()) / 4, beam = s.ln([[260, 560], [1660, 560]], "k", 12).in("2+0.1"); for (let v = 0; v <= 12; v++) { s.ln([[P(v), 566], [P(v), 588]], "q", 4).in("2+0.1"); s.t(P(v), 625, String(v), 48, { c: "q" }).in("2+0.1"); }
        [2, 3, 4].forEach((v, i) => s.dot(P(v), 516, 38, "b").in(`c+${(-0.4 + i * 0.12).toFixed(2)}`)); s.dot(P(7), 516, 38, "r").in("c").fn((q) => { q.x = P(pos()); });
        const tri = s.ln([[0, 0], [-58, 110], [58, 110]], "o", 7, { fill: "o", o: 0.6, close: true }).in("d-0.6", "fade"); tri.x = 0; tri.fn((q) => { q.x = P(mean()); q.y = 668; }); s.num(0, 850, () => `mean ${s.fmt(mean(), Math.abs(mean() - Math.round(mean())) < 0.02 ? 0 : 1)}`, 80, { c: "o" }).in("d-0.2").fn((q) => { q.x = P(mean()); });
        s.bend(P(4), 470, P(2), 470, 90, "b", 7).in("3+0.6").out("f-0.4"); s.bend(P(4), 470, P(3), 470, 40, "b", 7).in("3+0.9").out("f-0.4"); s.bend(P(4), 470, P(7), 470, -110, "r", 7).in("e-0.8").out("f-0.4"); s.t(P(2.7), 340, "2 + 1", 72, { c: "b" }).in("3+1.2").out("f-0.4"); s.t(P(5.5), 340, "3", 72, { c: "r" }).in("e-0.4").out("f-0.4"); s.f(1420, 330, R`2+1=3`, 90).in("e+0.6").out("f-0.4"); s.t(960, 240, "every value pulls on the mean", 74, { i: true }).in("f-0.2");
      } },
    { name: "The median is the middle person", say: [
      "The median is much [z]calmer. Line everybody up, from the smallest value to the largest. Then walk to the person in the [a]middle. With ten people, there are two in the middle, thirty-five and thirty-eight. We take the point halfway between them: thirty-six and a [b]half.",
      "Now the rich guest joins the [c]line, at the very end. With eleven people, the middle is one person, number six. The median is [d]thirty-eight. It has hardly [e]moved.",
      "And it would not matter if the guest earned ten million, or a hundred [f]million. The median does not ask how far away you are. It only asks on which [g]side you stand. Half of the values are below, and half are above. We say: the median is [h]robust."],
      draw: (s) => {
        const V = [24, 28, 30, 32, 35, 38, 41, 45, 52, 75], O = [6, 2, 9, 0, 5, 3, 8, 1, 7, 4], X = (i) => 215 + i * 145; s.people(V.map((_, i) => [X(O[i]), 520]), 130, (i) => "b").in(0.05, 0.5).move(2.2, (i) => [X(i), 520], 1.3, 0.3).color("a-0.2", (i) => (i === 4 || i === 5 ? "e" : "b")).color("d-1.4", (i) => (i === 5 ? "e" : "b"));
        V.forEach((v, i) => { const t = s.t(X(O[i]), 650, String(v), 66, { c: "q" }).in(0.2); t.mv(2.2 + 0.03 * i, X(i), 650, 1.3); if (i === 4 || i === 5) t.col("a-0.2", "e", i === 4 ? "d-1.4" : undefined); }); s.ln([[130, 602], [1800, 602]], "l", 5).in(0.1);
        s.t(960, 230, "36.5", 120, { c: "e" }).in("b-0.8").out("d-1.4").x = X(4.5); s.arr(X(4.5), 300, X(4.5), 430, "e", 11).in("a-0.2").out("d-1.4"); s.arr(X(5), 300, X(5), 430, "e", 11).in("d-1.2"); s.t(X(5), 230, "median: 38", 110, { c: "e" }).in("d-0.4");
        s.people([[2050, 505]], 170, "o").in("c-0.8", 0.1).move("c-0.8", () => [X(10), 505], 1.4, 0); s.t(X(10), 650, "10,000", 62, { c: "o" }).in("c+0.4").out("f-1"); s.t(X(10) + 28, 650, "100,000", 56, { c: "o" }).in("f-0.6");
        s.brace(X(0) - 40, X(4) + 40, 740, "5 below", "b", { size: 64 }).in("g-0.4"); s.brace(X(6) - 40, X(10) + 40, 740, "5 above", "p", { size: 64 }).in("g+0.1"); s.t(960, 970, "{e:robust}: one extreme value cannot move it far", 68).in("h-0.6");
      } },
    { name: "The mode is the favourite", say: [
      "The third one is the [z]mode: the value that comes most [a]often. For drinks, or colours, or cities, it is the only one that works. You cannot add up lattes and [b]teas, and they have no middle. But you can say which one is the [c]favourite.",
      "For measured numbers, exact values hardly ever [d]repeat. There we speak of the peak of the histogram instead. It moves when you change the bins, so it is a rough [e]idea, and not a precise number."],
      draw: (s) => {
        const o = (n) => n.out("2-0.1"), D = [["latte", 9, "r"], ["tea", 6, "e"], ["mocha", 4, "b"], ["water", 2, "p"]]; D.forEach(([w, n, c], j) => { const x = 420 + j * 360; for (let k = 0; k < n; k++) o(s.cup(x, 800 - k * 74, 0.55, c).in(0.2 + j * 0.15 + k * 0.08)); o(s.t(x, 890, w, 64).in(0.2 + j * 0.15)); }); o(s.ln([[240, 838], [1690, 838]], "k", 5).in(0.1)); o(s.box(420, 540, 220, 800, "o", { o: 0.1, r: 24 }).in("a-0.3", "fade")); o(s.t(570, 200, "mode: latte", 84, { c: "o", a: "l" }).in("a")); o(s.t(1330, 320, "latte + tea = {r:?}", 84).in("b-1.2")); o(s.t(1330, 450, "no sum, no middle", 60, { i: true, c: "q" }).in("b+0.8"));
        const u = s.rng(9), W = Array.from({ length: 400 }, () => { let g = 0; for (let k = 0; k < 5; k++) g -= Math.log(1 - u()) * 0.78; return Math.min(14.9, g); }); [[1, 15, 0.29, "o", 510, "bins of 1 minute"], [1.5, 10, 0.42, "p", 1410, "bins of 1½ minutes"]].forEach(([w, b, ym, c, x, t], i) => { const P = s.plane({ x: [0, 15], y: [0, ym], box: [x - 380, 300, 760, 440], step: [5, 0], ticks: true, grid: false, bare: true, size: 46 }), cn = new Array(b).fill(0); P.in(`2+${0.2 + i}`); W.forEach((v) => cn[Math.floor(v / w)]++); const top = cn.indexOf(Math.max(...cn)); s.hist(P, W, () => 400, { from: 0, w, bins: b, c, hot: (v) => Math.floor(v / w) === top, hc: "r", hotAt: "e-2.4" }).in(`2+${0.2 + i}`); s.ln([[x - 395, 740], [x + 395, 740]], "k", 5).in(`2+${0.2 + i}`); s.t(x, 230, t, 60, { c }).in(`2+${0.2 + i}`); s.t(x, 870, `peak: ${top * w} to ${(top + 1) * w}`, 70, { c: "r" }).in("e-2.2"); });
      } },
    { name: "A tail pulls the mean", say: [
      "Now watch the three on a [z]shape. When the data are symmetric, with one peak, all three sit in the same [a]place. Then it does not matter which one you take.",
      "Now we let a tail grow to the [b]right. The peak stays behind. The median moves a little. And the mean runs after the [c]tail, because it feels every distance.",
      "So a mean far above the median is a [d]warning: there is a long tail on the right. It is a useful sign, but not a [e]law. With odd shapes, it can fail. So look at the picture as well."],
      draw: (s) => {
        const z = s.track(0.02, ["b-0.6", 4.5, 0.75]), P = s.plane({ x: [0, 12], y: [0, 0.62], box: [220, 200, 1480, 600], step: [0, 0], grid: false, bare: true }), pdf = (x) => { const q = Math.max(z(), 0.02), md = 4.2, sg = q, k = 0.85 / Math.max(0.2, q * md), h = 1; if (q < 0.2) { const a = (q - 0.02) / 0.18; return (1 - a) * s.bell(x, md, 0.85) + a * ln(x, md, 0.2); } return ln(x, md, sg); }; const ln = (x, m, g) => (x <= 0.02 ? 0 : Math.exp(-0.5 * (Math.log(x / m) / g) ** 2) / (x * g * Math.sqrt(2 * Math.PI)));
        const st = () => { const q = z(), g = q < 0.2 ? 0.2 * ((q - 0.02) / 0.18) : q; return { median: 4.2, mean: 4.2 * Math.exp((g * g) / 2), mode: 4.2 * Math.exp(-g * g) }; };
        P.area(pdf, 0, 12, "b", 0.35).in(0.1); P.live(pdf, "b").in(0.1); s.ln([[190, 800], [1730, 800]], "k", 5).in(0.1);
        [["mode", "p", 870], ["median", "e", 940], ["mean", "o", 1010]].forEach(([k, c, y]) => { const l = s.ln("", c, 8); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); l.in("a-1.6", "fade"); l.draws.push(() => { const x = P.X(st()[k]); l.d(`M${x} ${P.Y(Math.min(0.6, pdf(st()[k])))}V${y - 34}`); }); s.t(0, y, k, 64, { c, bg: "#11203a" }).in("a-1.4").fn((q) => { q.x = P.X(st()[k]); }); });
        s.t(1330, 300, "the tail pulls the mean", 72, { c: "o" }).in("c-1").out("d-1.6"); s.t(1330, 300, "mean far above median:\na tail on the right", 68, { c: "r" }).in("d-1.2"); s.t(1330, 480, "a sign, not a law", 60, { i: true, c: "q" }).in("e-0.4");
      } },
    { name: "When each one lies", say: [
      "So which one should you [z]use? Each of them can lie. The mean lies when there is a long tail, like our rich [a]guest. And it lies when there are two groups. On this playground there are children of four, and parents of [b]thirty-six. The mean age is twenty. And nobody here is [c]twenty.",
      "But the median can lie [d]too. A hundred lottery tickets. Ninety win nothing, and ten win fifty euros [e]each. The median win is [f]zero. So are the tickets worth nothing? No! The mean is five euros a ticket. If all of them cost three hundred, [g]buy.",
      "Here is my rule. If you want the [h]typical case, take the median. If the total matters, costs, energy, bread for two hundred guests, take the [i]mean. And if they are far apart, report [j]both."],
      draw: (s) => {
        const o = (n) => n.out("2-0.1"), q = (n) => n.out("3-0.1"); const L = s.line(0, 40, 740, { step: 10, size: 50, l: 300, w: 1320 }); L.in(0.1); L.out("2-0.1"); o(s.people(s.rows(L.X(4), 640, 5, 2, 48, 78), 60, "e").in("a+1.6", 0.6)); o(s.people(s.rows(L.X(36), 590, 5, 2, 74, 130), 104, "b").in("a+3", 0.6)); o(s.t(L.X(4), 480, "children: 4", 58, { c: "e" }).in("a+1.8")); o(s.t(L.X(36), 405, "parents: 36", 58, { c: "b" }).in("b-0.8"));
        s.t(960, 230, "the mean lies: {o:a long tail}", 76).in(1.4).out("a+0.8"); o(s.t(960, 230, "the mean lies: {o:two groups}", 76).in("a+1.4")); o(s.arr(L.X(20), 480, L.X(20), 700, "o", 11).in("c-2.2")); o(s.t(L.X(20), 425, "mean: 20", 72, { c: "o" }).in("c-2")); o(s.t(L.X(20), 900, "nobody here is 20", 68, { c: "r", i: true }).in("c-0.6"));
        q(s.t(960, 180, "the median can lie too", 76, { c: "e" }).in("d-0.6")); const win = new Set(s.pick(s.rng(14), 100, 10)); s.rows(620, 580, 10, 10, 92, 66).forEach(([x, y], i) => { const w = win.has(i); q(s.box(x, y, 80, 52, w ? "o" : "l", { t: w ? "50" : "0", size: 38, tc: w ? "d" : "q", fill: w ? "o" : "w", sw: 3, r: 8 }).in(`2+${(0.4 + i * 0.012).toFixed(2)}`, "fade")); });
        q(s.t(1480, 380, "median: {e:0}", 88).in("f-0.4")); q(s.t(1480, 540, "$\\dfrac{10\\cdot 50}{100}$ = {o:5}", 88).in("f+3")); q(s.t(1480, 680, "mean: {o:5} a ticket", 68).in("f+3.4")); q(s.t(1480, 850, "worth 500, price 300", 64, { c: "r" }).in("g-1.2"));
        [["the typical case", "median", "e", "h"], ["the total matters", "mean", "o", "i"], ["far apart", "report both", "b", "j"]].forEach(([a, b, c, m], i) => { const y = 300 + i * 230; s.box(960, y, 1500, 180, "l", { fill: "w", r: 26, sw: 4 }).in(`${m}-1`, "fade"); s.t(560, y, a, 74).in(`${m}-0.9`); s.arr(890, y, 1050, y, "q", 11).in(`${m}-0.5`); s.t(1370, y, b, 92, { c }).in(`${m}-0.3`); });
      } },
  ],
  turn: [
    ["One. Five people wait one, two, two, three and twelve minutes. What are the mean, the median and the mode?", "Waits: 1, 2, 2, 3, 12. Mean, median, mode?", "One: the sum is twenty, so the mean is four. The median and the mode are both two.", "Mean 4, median 2, mode 2"],
    ["Two. A report says: the average house here costs nine hundred thousand. What would you ask?", "“The average house here costs 900,000.” What do you ask?", "Two: what is the median? A few palaces can pull the mean up.", "And the median? A few palaces pull the mean"],
    ["Three. You plan how much water a festival needs. Median, or mean?", "How much water does a festival need? Median or mean?", "Three: the mean. The total matters, and the mean times the number of guests gives the total.", "The mean: mean × guests = total"],
  ],
  keep: ["The mean balances. The median stands in the middle. Look at both.", "The {o:mean} balances,\nthe {e:median} stands in the middle"],
});

lesson({
  id: "2.4", yt: "Range, Quartiles and the Box Plot, Explained Visually", thumb: { scene: 3, at: "e+0.8", words: "How to read this", c: "o", view: [120, 110, 1680] },
  about: "Two delivery firms need thirty minutes on average. One is always on time, and the other is a lottery. An average hides that. We measure spread with the range, the quartiles and the interquartile range, build a box plot step by step, look at the one and a half rule for outliers, and see what a box plot hides.",
  learn: ["Why an average is not enough", "The range, and its weakness", "Percentiles, quartiles and the interquartile range", "How to draw and read a box plot", "What the 1.5 rule says, and what it does not say", "What a box plot hides"],
  refs: ["os", "ims", "nist", "Rob Hyndman and Yanan Fan, Sample Quantiles in Statistical Packages, The American Statistician 50(4), 1996: https://doi.org/10.1080/00031305.1996.10473566"],
  tags: ["box plot", "quartiles", "interquartile range", "outliers", "percentile"],
  scenes: [
    { name: "Same average, different days", say: [
      "Two firms bring your lunch. We write down twenty deliveries of [a]each. The blue firm needs thirty minutes on average. The orange firm needs thirty minutes on average [b]too. So they are equal?",
      "Look at the single [c]deliveries. The blue firm always comes between twenty-seven and thirty-three minutes. You can set your watch by [d]it. The orange firm sometimes comes after twelve minutes, and sometimes after [e]fifty.",
      "The average says where the data are. It does not say how far they are [f]spread. In this lesson we measure the spread, and we draw the most useful little picture in statistics."],
      draw: (s) => {
        const L = s.line(0, 60, 830, { step: 10, size: 52, l: 300, w: 1400 }); L.in(0.1); s.t(1000, 960, "minutes", 54, { c: "q" }).in(0.1);
        const A = [27, 28, 28, 29, 29, 29, 30, 30, 30, 30, 30, 30, 30, 30, 31, 31, 31, 32, 32, 33], B = [12, 14, 17, 19, 21, 23, 25, 27, 29, 30, 30, 31, 33, 35, 37, 39, 41, 43, 46, 48], put2 = (V, y, c, at) => { const h = {}; V.forEach((v, i) => { const k = (h[v] = (h[v] || 0) + 1) - 1; s.dot(L.X(v), y - k * 27, 13, c).in(`${at}${i * 0.04 >= 0 ? "+" : ""}${(i * 0.04).toFixed(2)}`); }); s.ln([[270, y + 18], [1730, y + 18]], "l", 4).in(0.1); };
        s.t(150, 390, "blue", 64, { c: "b" }).in("a-0.6"); s.t(150, 690, "orange", 64, { c: "o" }).in("a+2.4"); put2(A, 420, "b", "c"); put2(B, 720, "o", "e-3"); 
        s.ln([[L.X(30), 180], [L.X(30), 815]], "r", 6, { dash: "16 12" }).in("a+0.6"); s.t(L.X(30), 140, "average: 30", 70, { c: "r" }).in("a+0.8"); s.t(1380, 330, "always on time", 62, { c: "b", i: true }).in("d-0.6"); s.t(1500, 590, "a lottery", 62, { c: "o", i: true }).in("e+0.2");
        s.arr(L.X(30) + 30, 520, L.X(48), 520, "o", 10).in("f-0.6"); s.arr(L.X(30) - 30, 520, L.X(12), 520, "o", 10).in("f-0.6"); s.arr(L.X(30) + 14, 232, L.X(33.4), 232, "b", 10).in("f-0.4"); s.arr(L.X(30) - 14, 232, L.X(26.6), 232, "b", 10).in("f-0.4");
      } },
    { name: "The range", say: [
      "The simplest measure is the [a]range: the largest value minus the smallest. For the orange firm, forty-eight minus twelve, thirty-six [b]minutes. For the blue firm, only six.",
      "It is quick, and it is easy to [c]explain. But it listens to two values only, and it ignores all [d]others. One broken bicycle, and the range explodes.",
      "And it grows when you simply watch [e]longer. Here we collect more and more deliveries from one and the same firm. Nothing changes in the kitchen. But with every hundred deliveries, a new record becomes [f]possible, and the range creeps up. So never compare the ranges of a small group and a large one."],
      draw: (s) => {
        const o = (n) => n.out("3-0.1"), X = (v) => 300 + v * 22; o(s.ln([[270, 620], [1750, 620]], "k", 5).in(0.1)); const B = [12, 14, 17, 19, 21, 23, 25, 27, 29, 30, 30, 31, 33, 35, 37, 39, 41, 43, 46, 48];
        B.forEach((v, i) => { const e = i === 0 || i === 19, h = i === 10 ? 1 : 0; const d = o(s.dot(X(v), 595 - h * 38, 18, e ? "r" : "o").in(0.2 + i * 0.03)); if (!e) d.fd("d-1.2", 0.2); }); o(s.brace(X(12), X(48), 680, "range: 48 − 12 = 36", "r", { size: 74, dy: 80 }).in("a+0.4")); o(s.t(960, 220, "largest − smallest", 88).in("a-0.4")); o(s.t(960, 340, "blue firm: 33 − 27 = {b:6}", 66).in("b+0.2")); o(s.t(X(30), 470, "nobody listens to us", 56, { c: "q", i: true }).in("d-0.4"));
        o(s.dot(X(63), 595, 24, "r").in("d+0.9")); o(s.t(X(61), 520, "broken bicycle", 52, { c: "r" }).in("d+0.9"));
        const u = s.rng(52), D = Array.from({ length: 1000 }, () => 30 + 8 * u.g()), m = s.track(8, ["3+2.4", 9, 1000]), P = s.plane({ x: [0, 62], y: [0, 0.3], box: [260, 200, 1400, 560], step: [10, 0], ticks: true, grid: false, bare: true, size: 50 }).in("3+0.2"); s.ln([[230, 760], [1690, 760]], "k", 5).in("3+0.2");
        s.hist(P, D, m, { from: 0, w: 2, bins: 31, c: "o" }).in("3+0.3"); const lo = [], hi = []; D.forEach((v, i) => { lo[i] = Math.min(v, lo[i - 1] ?? 99); hi[i] = Math.max(v, hi[i - 1] ?? 0); }); const k = () => Math.round(m()) - 1;
        [lo, hi].forEach((A) => s.dot(0, 760, 18, "r").in("3+0.4").fn((q) => { q.x = P.X(A[k()]); })); const l = s.ln("", "r", 8); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); l.in("3+0.4", "fade"); l.draws.push(() => l.d(`M${P.X(lo[k()])} 890H${P.X(hi[k()])}`));
        s.num(960, 965, () => `range: {r:${(hi[k()] - lo[k()]).toFixed(0)}}`, 76).in("3+0.6"); s.num(1400, 230, () => `${(k() + 1).toLocaleString("en-US")} deliveries`, 66, { c: "o" }).in("3+0.4");
      } },
    { name: "Quartiles", say: [
      "We need something calmer. You know the [z]median: it cuts the line of people into two halves. Now cut each half [a]again. That gives four quarters, and three cuts. They are called the [b]quartiles.",
      "Eleven customers, sorted by their [c]wait. The middle one is number six, with five minutes. The lower half has its middle at [d]three. That is the first quartile. A quarter of the people waited less. The upper half has its middle at [e]eight. That is the third quartile.",
      "The distance between them is called the interquartile [f]range. Eight minus three is five minutes. The middle half of the people lives in [g]there. And the poor person with nineteen minutes does not change it at [h]all.",
      "The same idea works with any [i]percentage. If ninety percent wait less than nine minutes, nine is the ninetieth [j]percentile. By the way, programs use slightly different rules for the cuts. Some would say seven and a half instead of eight. With many data, that hardly matters."],
      draw: (s) => {
        const V = [1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 19], X = (i) => 260 + i * 140; s.people(V.map((_, i) => [X(i), 430]), 130, "b").in(0.1, 0.8).color("c+1", (i) => (i === 5 ? "e" : "b")).color("d-0.8", (i) => (i === 5 ? "e" : i === 2 ? "o" : "b")).color("e-0.8", (i) => (i === 5 ? "e" : i === 2 || i === 8 ? "o" : "b"));
        V.forEach((v, i) => s.t(X(i), 560, String(v), 72, { c: i === 10 ? "r" : "q" }).in(`c+${(-0.6 + i * 0.07).toFixed(2)}`)); s.ln([[180, 512], [1740, 512]], "l", 5).in(0.1);
        s.arr(X(5), 210, X(5), 340, "e", 11).in("z"); s.t(X(5), 160, "median {e:5}", 68).in("c+1.6"); s.arr(X(2), 210, X(2), 340, "o", 11).in("a-0.4"); s.arr(X(8), 210, X(8), 340, "o", 11).in("a-0.2"); s.t(X(2), 160, "$Q_1$ = {o:3}", 68).in("d-0.4"); s.t(X(8), 160, "$Q_3$ = {o:8}", 68).in("e-0.4"); s.t(960, 700, "three cuts, four quarters", 70, { i: true }).in("b-0.8").out("2-0.1");
        s.brace(X(2), X(8), 640, "", "o").in("f-1"); s.t(X(5), 730, "interquartile range: 8 − 3 = {o:5}", 72).in("f-0.8"); s.t(X(5), 830, "the middle half lives here", 58, { c: "q", i: true }).in("g-0.8").out("4-0.1"); s.t(X(10), 660, "ignored", 52, { c: "r", i: true }).in("h-0.6");
        s.t(960, 860, "90th percentile: 90% are below", 66, { c: "p" }).in("i"); s.t(960, 965, "programs differ a little: $Q_3$ = 8, or 7.5", 58, { c: "q" }).in("j+2.4");
      } },
    { name: "Building the box plot", say: [
      "Now the picture. We take the same eleven [z]waits. Draw a box from the first quartile to the [a]third, from three to eight. Draw a line inside, at the [b]median, five.",
      "Next, the [c]whiskers. They reach out to the last values that are still not far away. Here, down to one, and up to [d]nine. And what is far away becomes a single [e]point: nineteen.",
      "Five numbers and a few points, and you see [f]everything that matters: the centre, the middle half, the reach, and the strange ones. This is the box plot, made popular by John [g]Tukey, in the nineteen seventies."],
      draw: (s) => {
        const V = [1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 19], X = (v) => 260 + v * 72, L = s.line(0, 20, 830, { step: 2, l: 260, w: 1440, size: 50 }); L.in(0.1); s.t(980, 950, "minutes", 54, { c: "q" }).in(0.1); V.forEach((v, i) => s.dot(X(v), 785 - (i === 3 ? 38 : 0), 17, "b").in(0.2 + i * 0.07));
        s.box((X(3) + X(8)) / 2, 480, X(8) - X(3), 220, "o", { fill: "o", o: 0.28, r: 8, sw: 7 }).in("a-0.8", "fade"); s.ln([[X(5), 370], [X(5), 590]], "e", 12).in("b-0.4"); s.ln([[X(3), 480], [X(1), 480]], "o", 7).in("d-1.6"); s.ln([[X(1), 430], [X(1), 530]], "o", 7).in("d-1.2"); s.ln([[X(8), 480], [X(9), 480]], "o", 7).in("d-0.4"); s.ln([[X(9), 430], [X(9), 530]], "o", 7).in("d"); s.dot(X(19), 480, 19, "r").in("e-0.2");
        [[3, "a-0.6", 590], [8, "a-0.2", 590], [5, "b-0.3", 590], [1, "d-1.4", 530], [9, "d", 530], [19, "e-0.2", 500]].forEach(([v, m, y]) => s.ln([[X(v), y], [X(v), 755]], "l", 4, { dash: "8 10" }).in(m));
        s.t(X(3), 320, "$Q_1$", 64, { c: "o" }).in("a"); s.t(X(8), 320, "$Q_3$", 64, { c: "o" }).in("a+0.2"); s.t(X(5), 320, "median", 60, { c: "e" }).in("b"); s.t(X(1), 380, "whisker", 52, { c: "o" }).in("c"); s.t(X(10.6), 400, "whisker", 52, { c: "o" }).in("d+0.2"); s.t(X(19), 410, "far away", 56, { c: "r" }).in("e"); s.t(960, 190, "centre, middle half, reach, strange ones", 70, { i: true }).in("f-0.2");
      } },
    { name: "The rule of one and a half", say: [
      "How far is far [z]away? Tukey gave a simple rule. Take the length of the box. Here it is [a]five. Take one and a half times that: seven and a half. Now measure it from both ends of the [b]box. Eight plus seven and a half is fifteen and a half. That is the [c]fence. Nineteen lies beyond it, so it is drawn as a point.",
      "Many people read such a point as an [d]error. It is not. The rule only says: please look at [e]me. Here are a thousand perfectly healthy values from a bell curve. About seven of them fall outside the [f]fences, just by luck.",
      "So never delete a point because a box plot has [g]marked it. Ask first how it got there. It may be a typing error. It may also be your most important [h]customer."],
      draw: (s) => {
        const X = (v) => 260 + v * 72, o = (n) => n.out("2-0.1"), L = s.line(0, 20, 760, { step: 2, l: 260, w: 1440, size: 50 }); L.in(0.1); L.out("2-0.1"); o(s.box((X(3) + X(8)) / 2, 500, X(8) - X(3), 180, "o", { fill: "o", o: 0.28, r: 8, sw: 7 }).in(0.1, "fade")); o(s.ln([[X(5), 410], [X(5), 590]], "e", 12).in(0.1)); o(s.ln([[X(3), 500], [X(1), 500]], "o", 7).in(0.1)); o(s.ln([[X(8), 500], [X(9), 500]], "o", 7).in(0.1)); o(s.dot(X(19), 500, 19, "r").in(0.1, "fade"));
        o(s.brace(X(3), X(8), 385, "5", "o", { up: true, size: 70 }).in("a-0.3")); o(s.arr(X(8), 640, X(15.5), 640, "p", 11).in("b-0.2")); o(s.t(X(11.7), 695, "1.5 · 5 = 7.5", 60, { c: "p" }).in("a+2")); o(s.ln([[X(15.5), 330], [X(15.5), 745]], "p", 7, { dash: "16 12" }).in("c-0.6")); o(s.t(X(15.5), 280, "fence: 15.5", 66, { c: "p" }).in("c-0.4")); o(s.t(X(19), 420, "beyond", 56, { c: "r" }).in("c+1"));
        const u = s.rng(33), D = Array.from({ length: 1000 }, () => u.g()).sort((a, b) => a - b), q1 = D[249], q3 = D[749], f1 = q1 - 1.5 * (q3 - q1), f2 = q3 + 1.5 * (q3 - q1), Z = (v) => 960 + v * 220, h = {}, inn = [], out = []; D.forEach((v) => { const b = Math.round(v / 0.08), k = (h[b] = (h[b] || 0) + 1); (v < f1 || v > f2 ? out : inn).push([Z(b * 0.08), 700 - k * 13]); });
        s.cloud(inn, "b", 6, 0.9).in("2+0.2"); s.cloud(out, "b", 6, 0.9).in("2+0.2").out("f-1", 0.2); s.cloud(out, "r", 12, 1).in("f-1"); s.ln([[180, 705], [1740, 705]], "k", 5).in("2+0.2"); s.box((Z(q1) + Z(q3)) / 2, 800, Z(q3) - Z(q1), 100, "o", { fill: "o", o: 0.28, r: 8, sw: 6 }).in("e+1", "fade"); s.ln([[Z(D[499]), 750], [Z(D[499]), 850]], "e", 9).in("e+1"); s.ln([[Z(q1), 800], [Z(f1), 800]], "o", 6).in("e+1"); s.ln([[Z(q3), 800], [Z(f2), 800]], "o", 6).in("e+1");
        [f1, f2].forEach((f) => s.ln([[Z(f), 420], [Z(f), 860]], "p", 6, { dash: "14 12" }).in("f-1.6")); s.t(420, 250, `${out.length} of 1,000 outside,\\nby luck alone`.replace("\\n", "\n"), 66, { c: "r" }).in("f-0.6"); s.t(1500, 250, "a point says:\nplease look at me", 66, { i: true }).in("e-0.4"); s.t(960, 965, "ask first, and never just delete", 72, { c: "o" }).in("g-0.4");
      } },
    { name: "Its strength, and its blind spot", say: [
      "The box plot is at its best when you compare many [z]groups. Here are the waits in our café, for each day of the [a]week. One look is enough. Friday is slower, and it is far less [b]predictable.",
      "But it has a blind [c]spot. These two boxes are the same. The same quartiles, the same median, the same [d]whiskers. Now look at the data [e]behind them. One has a single hill. The other has two, and an empty [f]middle.",
      "A box plot cannot show peaks. So look at a histogram, or at the points [g]themselves, before you trust the box."],
      draw: (s) => {
        const o = (n) => n.out("2-0.1"), D = [["Mon", 1.2, 2.6, 3.4, 4.6, 7.2], ["Tue", 1, 2.4, 3.2, 4.3, 6.8], ["Wed", 1.1, 2.7, 3.6, 4.8, 7.5], ["Thu", 1.2, 2.8, 3.8, 5, 7.9], ["Fri", 1.6, 4, 6.3, 9.2, 14.5]], Y = (v) => 850 - v * 46; o(s.ln([[260, 850], [1700, 850]], "k", 5).in(0.1)); o(s.ln([[260, 850], [260, 150]], "k", 5).in(0.1)); [0, 5, 10, 15].forEach((v) => o(s.t(205, Y(v), String(v), 48, { c: "q" }).in(0.1))); o(s.t(260, 112, "minutes", 48, { c: "q" }).in(0.1));
        D.forEach(([d, a, q, m, r, z], i) => { const x = 440 + i * 280, c = i === 4 ? "r" : "b", t = `a+${(-1.4 + i * 0.25).toFixed(2)}`; o(s.t(x, 905, d, 60).in(0.1)); o(s.ln([[x, Y(a)], [x, Y(z)]], c, 6).in(t, "fade")); o(s.box(x, (Y(q) + Y(r)) / 2, 150, Y(q) - Y(r), c, { fill: "w", r: 6, sw: 6 }).in(t, "fade")); o(s.box(x, (Y(q) + Y(r)) / 2, 150, Y(q) - Y(r), c, { r: 6, sw: 6, o: 0.3 }).in(t, "fade")); o(s.ln([[x - 75, Y(m)], [x + 75, Y(m)]], "g", 9).in(t, "fade")); }); o(s.t(1060, 220, "Friday: slower, and less predictable", 64, { c: "r" }).in("b-1.2"));
        const u = s.rng(8), Z = (x, v) => x + (v - 5) * 74, H = [Array.from({ length: 1200 }, () => { for (;;) { const v = 5 + 1.85 * u.g(); if (v > 0.6 && v < 9.4) return v; } }), Array.from({ length: 1200 }, () => { for (;;) { const v = (u() < 0.5 ? 3.55 : 6.45) + 0.85 * u.g() * (u() < 0.25 ? 1.9 : 1); if (v > 0.6 && v < 9.4) return v; } })];
        [500, 1420].forEach((x, i) => { const c = "bp"[i], b = "2+0.2"; s.ln([[Z(x, 0.6), 830], [Z(x, 9.4), 830]], c, 7).in(b); [0.6, 9.4].forEach((v) => s.ln([[Z(x, v), 800], [Z(x, v), 860]], c, 7).in(b)); s.box(x, 830, 74 * 2.5, 130, c, { fill: "w", r: 6, sw: 7 }).in(b, "fade"); s.ln([[x, 765], [x, 895]], "g", 10).in(b); const P = s.plane({ x: [0, 10], y: [0, 0.2], box: [x - 370, 250, 740, 440], step: [0, 0], grid: false, bare: true }); s.hist(P, H[i], s.track(200, [`e+${i * 1.6}`, 1.4, 1200]), { from: 0, w: 0.5, bins: 20, c }).in(`e+${i * 1.6}`, "fade"); s.ln([[x - 380, 690], [x + 380, 690]], "k", 5).in(`e+${i * 1.6}`); });
        s.t(960, 170, "the same box", 76, { c: "o" }).in("c+0.6"); s.t(960, 985, "look at the data behind the box", 68, { i: true }).in("g-0.4");
      } },
  ],
  turn: [
    ["One. The first quartile is ten, and the third is sixteen. Where is the upper fence?", "$Q_1=10$, $Q_3=16$. Where is the upper fence?", "One: the box is six long. One and a half times six is nine, and sixteen plus nine is twenty-five.", "$16+1.5\\cdot 6=25$"],
    ["Two. You waited longer than eighty percent of the customers. What is your percentile?", "You waited longer than 80% of the customers. Your percentile?", "Two: you are at the eightieth percentile.", "The 80th percentile"],
    ["Three. A small shop has a range of ten minutes, and a large one has twenty. Is the large one less reliable?", "Range: small shop 10 min, large shop 20 min. Is the large one less reliable?", "Three: you cannot say. The range grows with the number of customers. Compare the interquartile ranges.", "Cannot say: the range grows with the group. Compare the IQR"],
  ],
  keep: ["An average needs a partner. Always say how far the data are spread.", "An {b:average} needs a partner:\nsay how far the data are {o:spread}"],
});

lesson({
  id: "2.5", yt: "Variance and Standard Deviation, Built Square by Square", thumb: { scene: 1, at: "2+3", words: "Why squares?", c: "o", view: [120, 90, 1680], keep: true },
  about: "How far are the data from their mean, typically? The plain distances always cancel, so we square them, and you can see the squares. Their average is the variance, and the side of the average square is the standard deviation. We read the formula aloud, try what changes the number and what does not, and see how one extreme value moves it.",
  learn: ["Why distances from the mean always add up to zero", "The variance as an average square", "The standard deviation as the side of that square", "What happens when you shift or stretch the data", "Why the standard deviation is not robust"],
  refs: ["os", "ims", "nist"], tags: ["standard deviation", "variance", "spread", "squared deviations"],
  scenes: [
    { name: "How far away, typically?", say: [
      "Eight customers waited two, four, four, four, five, five, seven and nine [a]minutes. The mean is [b]five. But most of them did not wait exactly five minutes. So how far away are they, typically?",
      "Let us measure. The first one is three minutes [c]below. The last one is four minutes [d]above. We write a minus for below, and a plus for above. And now we take the [e]average of these distances.",
      ["Minus three, minus one, minus one, minus one, zero, zero, two and four. The sum is [f]zero. Of course it is. The mean is the balance point, so the two sides always [g]cancel. This idea gives zero for any data in the world. We need a better one.", 1.2]],
      draw: (s) => {
        const V = [2, 4, 4, 4, 5, 5, 7, 9], X = (v) => 300 + v * 132, L = s.line(0, 10, 640, { l: 300, w: 1320, size: 52 }); L.in(0.1); const h = {}; V.forEach((v, i) => { const k = (h[v] = (h[v] || 0) + 1) - 1; s.dot(X(v), 600 - k * 58, 27, "b").in(0.4 + i * 0.35); });
        const m = s.ln([[0, 0], [-46, 84], [46, 84]], "o", 6, { fill: "o", o: 0.6, close: true }).in("b-0.4", "fade"); m.x = X(5); m.y = 720; s.t(X(5), 860, "mean 5", 72, { c: "o" }).in("b-0.2").out("3-0.2"); s.ln([[X(5), 180], [X(5), 625]], "o", 5, { dash: "14 12" }).in("b-0.2");
        s.arr(X(5), 520, X(2) + 20, 520, "r", 10).in("c-0.6"); s.t(X(3.1), 465, "−3", 74, { c: "r" }).in("c-0.4"); s.arr(X(5), 380, X(9), 380, "e", 10).in("d-0.6"); s.t(X(7.2), 325, "+4", 74, { c: "e" }).in("d-0.4");
        const W = ["−3", "−1", "−1", "−1", "0", "0", "+2", "+4"]; W.forEach((w, i) => s.t(330 + i * 145, 900, w, 76, { c: i < 4 ? "r" : i < 6 ? "q" : "e" }).in(`3+${(0.2 + i * 0.55).toFixed(2)}`)); s.t(1590, 900, "sum = {o:0}", 84).in("f-0.4"); s.t(960, 1010, "the two sides always cancel", 60, { i: true, c: "q" }).in("g-0.4");
      } },
    { name: "Square by square", say: [
      "The trouble is the [z]minus sign. So we square every distance. Minus three times minus three is [a]nine. A square has no minus. And we can really draw [b]it. From the mean to the value, we draw a square.",
      "Three away gives a square of [c]nine. One away gives a small square of one, three times. Two away gives [d]four. And four away gives sixteen, the [e]giant. Together that is thirty-two.",
      "Now share the area fairly among all eight customers. Thirty-two divided by eight is [f]four. This average square is called the [g]variance. And how long is its side? The square root of four is [h]two. That is the standard [i]deviation. Two minutes. A typical distance from the mean."],
      draw: (s) => {
        const U = 92, y0 = 690, X = (v) => 620 + (v - 5) * U, sq = (d, m, c, x0, yy, o = 0.32) => { const w = Math.abs(d) * U; return s.box(x0 + (d < 0 ? -w / 2 : w / 2), yy - w / 2, w, w, c, { o, r: 4, sw: 6 }).in(m, "fade"); };
        const ax = s.line(1, 10, y0, { l: X(1), w: 9 * U, size: 46 }); ax.in(0.1); ax.out("3-0.1"); const h = {}; [2, 4, 4, 4, 5, 5, 7, 9].forEach((v, i) => { const k = (h[v] = (h[v] || 0) + 1) - 1; s.dot(X(v), y0 + 100 + k * 44, 19, "b").in(0.2).out("3-0.1"); }); s.ln([[X(5), 230], [X(5), y0]], "o", 6, { dash: "14 12" }).in(0.1).out("3-0.1");
        s.t(1480, 210, "$(-3)\\cdot(-3)=9$", 88).in("a-1.4").out("2-0.2");
        const o = (n) => n.out("3-0.1"); o(sq(-3, "b", "r", X(5), y0)); o(s.t(X(2.95), y0 - 2.2 * U, "9", 100, { c: "r" }).in("c-0.4")); [0, 1, 2].forEach((k) => o(sq(-1, `c+${(1.6 + k * 0.3).toFixed(1)}`, "p", X(5), y0, 0.25))); o(s.t(X(4.5), y0 - 0.5 * U, "1", 60, { c: "k" }).in("c+1.6")); o(s.t(X(4.4), y0 - 1.35 * U, "3 times", 44, { c: "k" }).in("c+2.2")); o(sq(4, "e-0.8", "e", X(5), y0, 0.18)); o(sq(2, "d-0.6", "b", X(5), y0, 0.35)); o(s.t(X(6), y0 - U, "4", 84, { c: "b" }).in("d-0.4")); o(s.t(X(7.6), y0 - 3 * U, "16", 110, { c: "e" }).in("e-0.4"));
        o(s.t(1490, 450, "$9+1+1+1+0+0+4+16$", 60).in("e+0.4")); o(s.t(1500, 570, "= {o:32}", 110).in("e+1.4"));
        s.f(480, 330, R`\frac{32}{8}=\p{v}{4}`, 130).in("f-1.6").hl("v", "f", "o"); s.box(1180, 520, 400, 400, "o", { o: 0.35, r: 6, sw: 8 }).in("f-0.2", "fade"); s.t(1180, 520, "4", 170, { c: "o" }).in("f"); s.t(480, 560, "variance = {o:4}", 88).in("g-0.6"); s.t(480, 650, "the average square", 56, { c: "q", i: true }).in("g"); s.brace(980, 1380, 750, "$\\sqrt{4}=2$", "e", { size: 88, dy: 90 }).in("h-0.8"); s.t(480, 830, "standard deviation = {e:2}", 78).in("i-0.6"); s.t(480, 915, "2 minutes: a typical distance", 56, { c: "q", i: true }).in("i+0.8");
      } },
    { name: "Why take the root?", say: [
      "Why not stop at the [z]variance? Because of its unit. We squared minutes, so the variance is four square [a]minutes. Nobody has ever waited a square minute. The root brings us back to [b]minutes.",
      "So we need both. The variance is the one that [c]calculates well. Later you will see that variances of independent things simply [d]add. The standard deviation is the one that people can [e]read.",
      "In symbols, the standard deviation of a whole population is a small Greek [f]sigma, and the variance is sigma squared. Calculated from a sample, we write a Latin [g]s."],
      draw: (s) => {
        const o = (n) => n.out("3-0.1"); o(s.box(560, 470, 380, 380, "o", { o: 0.3, r: 8, sw: 8 }).in(0.1, "fade")); o(s.t(560, 470, "$4\\ \\text{min}^2$", 90, { c: "o" }).in("a-0.6")); o(s.t(560, 740, "variance", 76, { c: "o" }).in(0.3)); o(s.arr(810, 470, 1090, 470, "k", 13).in("b-1.4")); o(s.t(950, 400, "$\\sqrt{\\ \\ }$", 90).in("b-1.2")); o(s.ln([[1190, 470], [1570, 470]], "e", 16).in("b-0.6")); o(s.t(1380, 400, "2 min", 90, { c: "e" }).in("b-0.4")); o(s.t(1380, 740, "standard deviation", 76, { c: "e" }).in("b-0.2")); o(s.t(560, 850, "calculates well", 62, { i: true }).in("c-0.4")); o(s.t(1380, 850, "people can read it", 62, { i: true }).in("e-1")); o(s.t(560, 940, "independent variances add", 52, { c: "q" }).in("d-1.2"));
        s.table(960, 520, [["", "variance", "standard deviation"], ["whole population", "$\\sigma^2$", "$\\sigma$"], ["a sample", "$s^2$", "$s$"]], { cw: [560, 460, 560], rh: 200, size: 82, in: ["3+0.2", "f-0.8", "g-1.4"], c: ["q", "o", "e"] });
      } },
    { name: "Reading the formula", say: [
      "Now you can read the [z]formula. You know all its parts. Start inside. Each value, minus the [a]mean: that is the distance. [b]Squared: that is the area. Add up all the [c]areas. Divide by how many there [d]are. And take the [e]root.",
      "Distance, square, average, [f]root. In English, people call it the root mean square distance. Four small steps.",
      "One detail is waiting for us. For a sample, most programs divide by n minus one, and not by [g]n. Here, that gives two point one four in place of [h]two. The next lesson is only about this little minus one."],
      draw: (s) => {
        const F = s.f(960, 330, R`\sigma=\p{e}{\sqrt{\p{d}{\frac{1}{n}}\p{c}{\sum_{i=1}^{n}}(\p{a}{x_i-\mu})^{\p{b}{2}}}}`, 128).in(0.2); F.hl("a", "a-1", "b"); F.hl("b", "b-0.2", "o"); F.hl("c", "c-1", "p"); F.hl("d", "d-1.2", "e");
        [["distance", "b", "a", "−3"], ["square", "o", "b", "9"], ["average", "p", "d", "4"], ["root", "e", "e", "2"]].forEach(([w, c, m, v], i) => { const x = 360 + i * 400; s.box(x, 700, 330, 220, c, { fill: "w", r: 24, sw: 6 }).in(`${m}-0.3`); s.t(x, 650, w, 68, { c }).in(`${m}-0.2`); s.t(x, 755, v, 78).in(`${m}+0.2`); if (i) s.arr(x - 232, 700, x - 170, 700, "q", 10).in(`${m}-0.4`); });
        s.t(960, 930, "for a sample: divide by $n-1$,  $\\sqrt{32/7}\\approx 2.14$", 66, { c: "r" }).in("g-1.4");
      } },
    { name: "Shift it, stretch it", say: [
      "Let us play with it, so that you get a feeling. Everybody waits three minutes [a]longer. The whole picture slides to the right. The mean grows by three. But the standard deviation stays at [b]two. Nobody has moved away from the others.",
      "Now every wait [c]doubles. The mean doubles. And the distances double [d]too. So the standard deviation becomes four, and the variance grows by a factor of [e]four, to sixteen.",
      "And when is the standard deviation [f]zero? Only when all values are the same. It can never be [g]negative. If a program shows a negative one, something is broken."],
      draw: (s) => {
        const V = [2, 4, 4, 4, 5, 5, 7, 9], X = (v) => 240 + v * 78, L = s.line(0, 19, 700, { l: 240, w: 1482, size: 46 }); L.in(0.1); const sh = s.track(0, ["a-0.4", 1.4, 3], ["2-0.2", 0.8, 0]), k = s.track(1, ["c-0.4", 1.4, 2], ["3+0.2", 1.4, 0]), c0 = s.track(0, ["3+0.2", 1.4, 5]), f = (v) => v * k() + sh() + c0(), h = {};
        V.forEach((v) => { const j = (h[v] = (h[v] || 0) + 1) - 1; s.dot(0, 0, 27, "b").in(0.2).fn((q) => { q.x = X(f(v)); q.y = 660 - j * 56; }); }); const band = s.ln("", "o", 5, { fill: "o", o: 0.18 }); band.kind = "fade"; band.p.removeAttribute("stroke-dasharray"); band.in(0.8, "fade"); band.draws.push(() => { const a = X(f(3)), b = X(f(7)); band.d(`M${a} 400H${b}V694H${a}Z`); });
        s.num(0, 350, () => `± ${s.fmt(2 * k(), 1).replace(".0", "")}`, 74, { c: "o" }).in(0.8).fn((q) => { q.x = X(f(5)); });
        s.num(500, 890, () => `mean: ${s.fmt(f(5), 1).replace(".0", "")}`, 86).in(0.6); s.num(1240, 890, () => `standard deviation: {o:${s.fmt(2 * k(), 1).replace(".0", "")}}`, 86).in(0.6); s.t(960, 190, "+ 3 for everybody", 84, { c: "b" }).in("a-0.6").out("2-0.3"); s.t(960, 190, "times 2 for everybody", 84, { c: "b" }).in("c-0.6").out("3-0.2"); s.t(960, 1000, "variance: 4 → 16", 64, { c: "q" }).in("e-0.6").out("3-0.2"); s.t(960, 190, "all the same: zero", 84, { c: "b" }).in("f-0.2"); s.t(960, 1000, "never negative", 64, { c: "q" }).in("g-0.4");
      } },
    { name: "One extreme value", say: [
      "One warning. The last customer waits twenty-nine minutes now, and not [a]nine. The mean moves from five to seven and a half. And the standard deviation jumps from two to more than [b]eight.",
      "The squares are to [c]blame. This one square has an area of four hundred and sixty-two. All the others together have [d]eighty. So the standard deviation is not robust. With wild data, show the interquartile range [e]too.",
      "But when the data look like a bell, the standard deviation is a wonderful [f]ruler. About two thirds of all values lie within one standard deviation of the [g]mean. And we will use this ruler in almost every lesson from now on."],
      draw: (s) => {
        const o = (n) => n.out("3-0.1"), V = [2, 4, 4, 4, 5, 5, 7], last = s.track(9, ["a-1", 1.4, 29]), X = (v) => 200 + v * 50, L = s.line(0, 30, 740, { step: 5, l: 200, w: 1500, size: 48 }); L.in(0.1); L.out("3-0.1"); const h = {}; V.forEach((v) => { const j = (h[v] = (h[v] || 0) + 1) - 1; o(s.dot(X(v), 708 - j * 46, 22, "b").in(0.1)); }); o(s.dot(0, 708, 22, "r").in(0.1).fn((q) => { q.x = X(last()); }));
        const st = () => { const A = [...V, last()], m = A.reduce((a, b) => a + b) / 8; return [m, Math.sqrt(A.reduce((a, b) => a + (b - m) ** 2, 0) / 8)]; }; o(s.num(560, 900, () => `mean ${s.fmt(st()[0], 1)}`, 84).in(0.4)); o(s.num(1300, 900, () => `standard deviation {o:${s.fmt(st()[1], 1)}}`, 84).in(0.4));
        o(s.box(X(7.5) + 10.75 * 24, 735 - 21.5 * 12, 21.5 * 24, 21.5 * 24, "r", { o: 0.2, r: 6, sw: 6 }).in("c-0.2", "fade")); o(s.t(X(7.5) + 10.75 * 24, 460, "462", 130, { c: "r" }).in("c+1.6")); o(s.box(1500, 560, 215, 215, "b", { o: 0.3, r: 6, sw: 6 }).in("d-0.6", "fade")); o(s.t(1500, 560, "80", 84, { c: "b" }).in("d-0.4")); o(s.t(1500, 400, "all the others", 52, { c: "b" }).in("d-0.4"));
        const u = s.rng(71), P = s.plane({ x: [-4, 4], y: [0, 0.19], box: [260, 230, 1400, 580], step: [0, 0], grid: false, bare: true }), D = Array.from({ length: 4000 }, () => u.g()); s.hist(P, D, s.track(300, ["3+0.3", 3, 4000]), { from: -4, w: 0.333333, bins: 24, c: "q", hot: (x) => Math.abs(x) < 1, hc: "o", hotAt: "g-2.4" }).in("3+0.2"); s.ln([[230, 810], [1690, 810]], "k", 5).in("3+0.2"); s.t(P.X(0), 870, "mean", 60).in("f"); s.t(P.X(-1), 870, "− 1 sd", 56, { c: "o" }).in("g-2.6"); s.t(P.X(1), 870, "+ 1 sd", 56, { c: "o" }).in("g-2.6"); s.t(960, 170, "about {o:two thirds} within one standard deviation", 72).in("g-1.8");
      } },
  ],
  turn: [
    ["One. Three waits: four, six and eight. What is the variance, if you divide by three?", "Waits: 4, 6, 8. Variance, dividing by 3?", "One: the mean is six. The squares are four, zero and four. Their average is two point six seven.", "$\\dfrac{4+0+4}{3}\\approx 2.67$"],
    ["Two. All prices rise by ten euros. What happens to the standard deviation?", "All prices rise by 10 euros. What happens to the standard deviation?", "Two: nothing. Everything moves together, so no distance changes.", "Nothing: no distance changes"],
    ["Three. Heights have a standard deviation of seven centimetres. What is it in millimetres, and the variance?", "Heights: sd 7 cm. The sd and the variance in millimetres?", "Three: seventy millimetres. The variance goes from forty-nine to four thousand nine hundred, a factor of one hundred.", "sd 70 mm, variance 4,900 mm²"],
  ],
  keep: ["Distance, square, average, root. That is the standard deviation.", "{b:Distance}, {o:square}, {p:average}, {e:root}:\nthe standard deviation"],
});

lesson({
  id: "2.6", yt: "Why Divide by n − 1? Bessel's Correction by Simulation", thumb: { scene: 0, at: "end", words: "2 or 2.14?", c: "r", view: [60, 40, 1760], keep: true },
  about: "The same eight numbers, and two programs give two different standard deviations. Neither is wrong. We build a world where the true variance is known, take thousands of small samples, and watch: dividing by n gives too little, and dividing by n minus one repairs it. Then we see why, and what degrees of freedom are.",
  learn: ["Why programs give two different standard deviations", "How a simulation shows that dividing by n is too small", "Why the sample mean sits too close to its own data", "What degrees of freedom are", "When n is right, and when n − 1 is right"],
  refs: ["os", "nist", "NumPy documentation, numpy.std and its argument ddof: https://numpy.org/doc/stable/reference/generated/numpy.std.html", "pandas documentation, Series.std: https://pandas.pydata.org/docs/reference/api/pandas.Series.std.html"],
  tags: ["n-1", "bessel's correction", "degrees of freedom", "sample variance", "unbiased estimator"],
  scenes: [
    { name: "Two programs, two answers", say: [
      "Take our eight waits from the last lesson, and ask Python for the standard [a]deviation. Using NumPy, you get exactly [b]two. Now ask [c]pandas, which is also Python. Two point one [d]four. R agrees with pandas.",
      "Is one of them [e]broken? No. NumPy divides by n, by eight. Pandas and R divide by n minus one, by [f]seven. And spreadsheets have two functions, one for [g]each.",
      ["So who took away the one? And why? This little question confuses students all over the world. We will not prove it. We will [h]watch it.", 1.2]],
      draw: (s) => {
        s.t(960, 190, "2, 4, 4, 4, 5, 5, 7, 9", 92, { c: "b" }).in(0.1); [["NumPy", "np.std(waits)", "2.0", "a", "b", "8", "o"], ["pandas", "waits.std()", "2.14", "c-0.4", "d", "7", "r"], ["R", "sd(waits)", "2.14", "d+0.4", "d+1", "7", "r"]].forEach(([n, c, v, m, m2, k, cc], i) => { const y = 380 + i * 170; s.t(230, y, n, 72).in(m); s.code(420, y, [c], 56, { w: 640 }).in(m); s.t(1220, y, v, 110, { c: cc }).in(m2); s.t(1560, y, `divide by ${k}`, 62, { c: cc }).in(i ? "f-0.6" : "e+2.4"); });
        s.t(960, 890, "in a spreadsheet: STDEV.P, and STDEV.S", 60, { c: "q" }).in("g-1.8"); s.t(960, 1000, "who took away the one?", 76, { i: true, c: "o" }).in("3+0.4");
      } },
    { name: "A world where we know the truth", say: [
      "In real life, nobody knows the true [z]variance. So we build a world of our own. A huge population, with a variance of exactly [a]four. Now we play the poor researcher, who only sees five [b]people.",
      "Take five, calculate their mean, and their variance, dividing by [c]five. We get two point something, or five, or one. It [d]jumps. That is normal. Samples jump. The question is: where does it land on [e]average?",
      "So we do it again and again, and keep the average of all [f]results. After ten samples it is still nervous. After hundreds, it calms down. But look where it goes. Not to four. It settles near three point [g]two. We are too low, and more samples do not [h]help. This is a bias."],
      draw: (s) => {
        const u = s.rng(2024), N = 3000, S = Array.from({ length: N }, () => Array.from({ length: 5 }, () => 6 + 2 * u.g())), va = S.map((v) => { const m = v.reduce((a, b) => a + b) / 5; return v.reduce((a, b) => a + (b - m) ** 2, 0) / 5; }), run = []; let z = 0; va.forEach((v, i) => { z += v; run[i] = z / (i + 1); });
        const o = (n) => n.out("3-0.1"), P = s.plane({ x: [0, 12], y: [0, 0.24], box: [200, 200, 900, 480], step: [2, 0], ticks: true, grid: false, bare: true, size: 46 }).in(0.1); P.out("3-0.1"); o(P.area((x) => s.bell(x, 6, 2), 0, 12, "b", 0.35).in(0.1)); o(s.ln([[180, 680], [1120, 680]], "k", 5).in(0.1)); o(s.t(1500, 260, "true variance: {b:4}", 84).in("a-0.8"));
        [0, 1, 2, 3].forEach((k) => { const a = k ? `c+${(0.9 + k * 1.5).toFixed(1)}` : "b-0.4", b = `c+${(2.3 + k * 1.5).toFixed(1)}`; S[k].forEach((v, i) => { const d = s.dot(P.X(v), 655, 19, "o").in(k ? a : `b+${(-0.4 + i * 0.12).toFixed(2)}`); k < 3 ? d.out(b, 0.15) : o(d); }); const t = s.t(1500, 480, `$\\dfrac{1}{5}\\sum(x_i-\\bar{x})^2=${va[k].toFixed(1)}$`, 74, { c: "o" }).in(k ? a : "c-0.6"); k < 3 ? t.out(b, 0.15) : o(t); }); o(s.t(1500, 660, "it jumps", 64, { i: true }).in("d-0.3")); o(s.t(960, 880, "where does it land on average?", 76, { c: "e" }).in("e-1.4"));
        const m = s.track(2, ["3+1.2", 4.5, 60], ["f+2.6", 5, N]), Q = s.plane({ x: [0, 1], y: [0, 6], box: [240, 170, 1420, 690], step: [0, 1], ticks: true, size: 48, bare: true }).in("3+0.1"); s.ln([[240, 860], [1660, 860]], "k", 5).in("3+0.1"); s.ln([[240, Q.Y(4)], [1660, Q.Y(4)]], "b", 7, { dash: "18 14" }).in("3+0.1"); s.t(1440, Q.Y(4) - 48, "the truth: 4", 62, { c: "b" }).in("3+0.2");
        const l = s.ln("", "o", 8); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); l.in("3+0.8", "fade"); l.draws.push(() => { const n = Math.max(2, Math.round(m())), st = Math.max(1, Math.floor(n / 400)); let d = ""; for (let i = 0; i < n; i += st) d += `${i ? "L" : "M"}${(240 + (i / (n - 1)) * 1420).toFixed(1)} ${Q.Y(Math.min(6, run[i])).toFixed(1)}`; l.d(d); }); s.num(960, 940, () => `${Math.round(m()).toLocaleString("en-US")} samples, average {o:${run[Math.round(m()) - 1].toFixed(2)}}`, 72).in("3+0.8"); s.t(1440, Q.Y(3.2) + 62, "about 3.2", 66, { c: "o" }).in("g-0.6");
      } },
    { name: "Too close to its own data", say: [
      "Why too [z]low? Because the researcher does not know the true mean. They use the mean of the [a]sample. And the sample mean has a special talent. It sits right in the middle of its own [b]data.",
      "Try it. Here are five values, and we slide a centre along the line. For every place, we add up the [c]squares. The sum is smallest exactly at the sample [d]mean. Everywhere else, it is larger. Also at the true [e]mean.",
      "So the sample always looks a little calmer than it [f]is. It measures the distances from its own centre, and not from the true one. It is like letting pupils mark their own [g]exam. The result is a bit too friendly."],
      draw: (s) => {
        const V = [4.2, 6.9, 7.6, 8.4, 9.4], xb = V.reduce((a, b) => a + b) / 5, T = 6, SS = (c) => V.reduce((a, v) => a + (v - c) ** 2, 0), P = s.plane({ x: [3, 11], y: [0, 75], box: [260, 170, 1400, 560], step: [0, 0], grid: false, bare: true }), y0 = 810; const L = s.line(3, 11, y0, { l: 260, w: 1400, size: 50 }); L.in(0.1);
        V.forEach((v, i) => s.dot(P.X(v), y0 - 32, 23, "o").in(0.2 + i * 0.1)); s.ln([[P.X(T), 190], [P.X(T), y0]], "b", 6, { dash: "16 12" }).in("z"); s.t(P.X(T) - 20, 150, "true mean 6", 60, { c: "b" }).in("z"); s.ln([[P.X(xb), 740], [P.X(xb), y0]], "r", 9).in("a-0.4"); s.t(P.X(xb), 950, `sample mean ${xb.toFixed(1)}`, 60, { c: "r" }).in("a-0.2");
        const c = s.track(3.6, ["2+1.8", 5, 10.9], ["d-1.6", 1.6, xb], ["e-0.6", 1.2, T], ["3+0.4", 1.4, xb]); const far = s.track(3.6, ["2+1.8", 5, 10.9]); P.live((x) => (x <= far() ? SS(x) : NaN), "p", { w: 9 }).in("2+1.6"); P.run(() => [c(), Math.min(74, SS(c()))], 20, "k").in("2+1.6"); s.num(1180, 230, () => `sum of squares: {p:${SS(c()).toFixed(1)}}`, 70).in("2+1.6");
        s.t(P.X(xb), P.Y(SS(xb)) + 62, "smallest here", 58, { c: "r" }).in("d-0.2"); s.t(960, 1030, "the sample marks its own exam", 58, { i: true, c: "o" }).in("g-0.8");
      } },
    { name: "Degrees of freedom", say: [
      "And why exactly one? Look at the [z]distances of five values from their own mean. They must add up to [a]zero. So choose the first four as you [b]like. Minus three, one, two, minus [c]one. The last one has no choice. It must be plus [d]one.",
      "Five numbers, but only four of them are [e]free. We say: there are four degrees of [f]freedom. One was used up, when we calculated the mean from the same data.",
      "So the sum of squares carries the information of four free values, and not of [g]five. And it is fair to share it among [h]four. That is n minus one."],
      draw: (s) => {
        const W = ["−3", "+1", "+2", "−1", "+1"], X = (i) => 340 + i * 310; W.forEach((w, i) => { const l = i === 4, m = l ? "d-0.5" : `b+${(0.4 + i * 0.55).toFixed(2)}`; s.box(X(i), 420, 250, 220, l ? "r" : "e", { fill: "w", r: 26, sw: 6 }).in(0.1 + i * 0.1, "fade"); s.t(X(i), 420, "?", 110, { c: "l" }).in(0.1 + i * 0.1, "fade").out(`${m}-0.25`, 0.2); s.t(X(i), 420, w, 110, { c: l ? "r" : "e" }).in(m, "pop"); s.t(X(i), 580, l ? "forced" : "free", 58, { c: l ? "r" : "e", i: true }).in("e-1"); if (i) s.t(X(i) - 155, 420, "+", 60, { c: "q" }).in("a-0.6"); });
        s.t(960, 210, "distances from their own mean: sum = {o:0}", 72).in("a-0.8"); s.t(960, 730, "4 {e:degrees of freedom}", 96).in("f-0.8").out("3+0.6"); s.f(960, 830, R`s^2=\frac{1}{\p{n}{n-1}}\sum_{i=1}^{n}(x_i-\bar{x})^2`, 104).in("3+1").hl("n", "h-0.6", "r");
      } },
    { name: "The repair works", say: [
      "Does it really [z]work? Back to our world, with the true variance of four. The same samples of five. The orange line divides by five. The green line divides by [a]four. And the green line finds the [b]truth.",
      "How much does it matter? With two values, dividing by n finds only [c]half of the variance. With five, eighty [d]percent. With thirty, ninety-seven. With a thousand, nobody will ever see the [e]difference.",
      "This repair is called Bessel's [f]correction. So the little one matters in small samples, and it fades away in large [g]ones."],
      draw: (s) => {
        const u = s.rng(2024), N = 3000, va = Array.from({ length: N }, () => { const v = Array.from({ length: 5 }, () => 6 + 2 * u.g()), m = v.reduce((a, b) => a + b) / 5; return v.reduce((a, b) => a + (b - m) ** 2, 0); }), run = []; let z = 0; va.forEach((v, i) => { z += v; run[i] = z / (i + 1); });
        const m = s.track(2, ["1+1.5", 9, N]), Q = s.plane({ x: [0, 1], y: [0, 6], box: [240, 170, 1420, 690], step: [0, 1], ticks: true, size: 48, bare: true }).in(0.1); Q.out("2-0.1"); const o = (n) => n.out("2-0.1"); o(s.ln([[240, 860], [1660, 860]], "k", 5).in(0.1)); o(s.ln([[240, Q.Y(4)], [1660, Q.Y(4)]], "b", 7, { dash: "18 14" }).in(0.1)); o(s.t(500, Q.Y(5.4), "the truth: 4", 62, { c: "b" }).in(0.2));
        [[5, "o"], [4, "e"]].forEach(([k, c]) => { const l = s.ln("", c, 8); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); o(l.in(k === 4 ? "a-0.6" : 1, "fade")); l.draws.push(() => { const n = Math.max(2, Math.round(m())), st = Math.max(1, Math.floor(n / 400)); let d = ""; for (let i = 0; i < n; i += st) d += `${i ? "L" : "M"}${(240 + (i / (n - 1)) * 1420).toFixed(1)} ${Q.Y(Math.min(6, run[i] / k)).toFixed(1)}`; l.d(d); }); o(s.num(k === 5 ? 560 : 1360, 950, () => `divide by ${k}: {${c}:${(run[Math.round(m()) - 1] / k).toFixed(2)}}`, 72).in(k === 4 ? "a-0.6" : 1)); });
        const X = [420, 780, 1140, 1500], v = [0.5, 0.8, 29 / 30, 0.999], M = ["c-1.6", "d-0.8", "d+0.8", "e-1.8"]; s.ln([[230, 820], [1690, 820]], "k", 5).in("2+0.2"); s.ln([[230, 280], [1690, 280]], "b", 6, { dash: "18 14" }).in("2+0.2"); s.t(960, 215, "the true variance", 60, { c: "b" }).in("2+0.2"); v.forEach((w, i) => { s.box(X[i], 820 - w * 270, 210, w * 540, "o", { fill: "o", o: 0.85, sw: 0, r: 6 }).in(M[i], "fade"); s.t(X[i], 820 - w * 540 + 70, ["50%", "80%", "97%", "99.9%"][i], 72, { c: "d" }).in(M[i]); s.t(X[i], 880, `n = ${["2", "5", "30", "1,000"][i]}`, 66).in(M[i]); }); s.t(960, 990, "what dividing by {o:n} finds: $\\dfrac{n-1}{n}$ of the truth", 60).in("3+0.2");
      } },
    { name: "When to use which", say: [
      "So here is the [z]rule. Do you have everybody, the whole population? Then the mean is the true mean, and you divide by [a]n. Do you have a sample, and you want to speak about the population? Divide by n minus [b]one. That is the usual case, and so most programs do it by default.",
      "Two honest footnotes. First, the repair makes the variance right on average. The standard deviation, its root, still comes out a tiny bit too [c]small. In practice, hardly anybody corrects that.",
      "Second, right on average does not mean right this [d]time. With five people, your estimate jumps, whatever you divide [e]by. Only more data cures that."],
      draw: (s) => {
        const o = (n) => n.out("2-0.1"); [[500, "everybody", "divide by $n$", "b", "a", 0], [1420, "a sample", "divide by $n-1$", "o", "b", 1]].forEach(([x, w, t, c, m, k]) => { o(s.box(x, 540, 780, 700, c, { fill: "w", r: 34, sw: 6 }).in(k ? "a+0.8" : 0.1, "fade")); const pick = new Set([14, 23, 31, 47, 52]); o(s.people(s.rows(x, 505, 12, 5, 56, 78), 60, (i) => (!k || pick.has(i) ? c : "l")).in(k ? "a+1" : 0.2, 0.8)); o(s.t(x, 250, w, 76, { c }).in(k ? "a+0.8" : 0.2)); o(s.t(x, 770, t, 90).in(`${m}-0.6`)); });
        const u = s.rng(77), P = s.plane({ x: [0, 14], y: [0, 0.22], box: [260, 230, 1400, 560], step: [2, 0], ticks: true, grid: false, bare: true, size: 50 }).in("2+0.2"), D = Array.from({ length: 4000 }, () => { const v = Array.from({ length: 5 }, () => 2 * u.g()), m = v.reduce((a, b) => a + b) / 5; return Math.min(13.9, v.reduce((a, b) => a + (b - m) ** 2, 0) / 4); }); s.ln([[230, 790], [1690, 790]], "k", 5).in("2+0.2"); s.hist(P, D, s.track(300, ["2+0.4", 4, 4000]), { from: 0, w: 0.7, bins: 20, c: "e" }).in("2+0.3");
        s.ln([[P.X(4), 200], [P.X(4), 790]], "b", 7, { dash: "18 14" }).in("2+0.4"); s.t(P.X(4), 160, "right on average: 4", 64, { c: "b" }).in("2+0.6"); s.t(1320, 330, "estimates from samples of 5,\ndivided by 4", 56, { c: "e" }).in("2+0.8"); s.t(1320, 540, "but any one of them\ncan be far away", 66, { i: true }).in("d-0.4"); s.t(960, 960, "only more data cures that", 72, { c: "o" }).in("e+0.4");
      } },
  ],
  turn: [
    ["One. You have the ages of all thirty people in your team, and only the team interests you. Do you divide by n, or by n minus one?", "The ages of all 30 people in your team, and only the team interests you. $n$ or $n-1$?", "One: by n. You have everybody, so nothing has to be estimated.", "$n$: you have everybody"],
    ["Two. The distances of four values from their mean are two, minus five, one, and a fourth. Which one?", "Distances from the mean: 2, −5, 1 and ?", "Two: plus two. All four must add up to zero.", "+2: the sum must be 0"],
    ["Three. NumPy says the variance of ten values is nine. What does pandas say?", "NumPy: the variance of 10 values is 9. And pandas?", "Three: ten. The sum of squares is ninety, and ninety divided by nine is ten.", "$\\dfrac{9\\cdot 10}{9}=10$"],
  ],
  keep: ["A sample sits too close to its own mean. Dividing by n minus one makes up for it.", "A sample sits too close to its own mean.\nDividing by {r:n − 1} makes up for it"],
});

lesson({
  id: "2.7", yt: "Z-Scores, Percentiles and the 68-95-99.7 Rule", thumb: { scene: 3, at: "d+0.8", words: "68, 95, 99.7", c: "o", view: [120, 80, 1680] },
  about: "Seventy-eight points in maths, or eighty-five in history: which result is better? You cannot compare the points, but you can compare how many standard deviations each one lies above its mean. That number is the z-score. We standardize a whole histogram, learn the 68-95-99.7 rule, and see when it must not be used.",
  learn: ["How a z-score puts unlike things on one ruler", "Why standardizing does not change the shape", "The 68-95-99.7 rule for bell curves", "From a z-score to a percentile", "What holds for every shape: Chebyshev's rule"],
  refs: ["os", "ims", "nist"], tags: ["z-score", "standardize", "68-95-99.7 rule", "percentile", "chebyshev"],
  scenes: [
    { name: "Which result is better?", say: [
      "Mia has two exam results. Seventy-eight points in [a]maths, and eighty-five in [b]history. In which one did she do better? Eighty-five is more. But is it a better [c]result?",
      "That depends on the others. In maths, the mean was seventy, with a standard deviation of [d]eight. In history, the exam was easy. The mean was eighty, and the standard deviation was [e]ten.",
      "So in maths, she is eight points above the mean. That is one full standard [f]deviation. In history, she is five points above, and that is only half of [g]one. Compared with the others, maths is her better [h]result."],
      draw: (s) => {
        const u = s.rng(3), row = (y, m, q, c, name, at, v, dm, seed) => { const P = s.plane({ x: [40, 115], y: [0, 0.056], box: [420, y - 250, 1340, 250], step: [0, 0], grid: false, bare: true }); P.area((x) => s.bell(x, m, q), 40, 115, c, 0.35).in(dm); s.ln([[400, y], [1780, y]], "k", 5).in(at); [40, 60, 80, 100].forEach((t) => s.t(P.X(t), y + 42, String(t), 44, { c: "q" }).in(at)); s.t(230, y - 160, name, 76, { c }).in(0.3 + seed * 0.4); s.t(230, y - 60, `${v} points`, 62).in(at); s.dot(P.X(v), y, 22, "o").in(at); s.ln([[P.X(m), y - s.bell(0, 0, q) / 0.056 * 250], [P.X(m), y]], "k", 5, { dash: "12 10" }).in(dm); s.t(P.X(m), y - 285, `mean ${m}, sd ${q}`, 50, { c: "q" }).in(dm); return P; };
        const P = row(470, 70, 8, "b", "maths", "a-0.4", 78, "d-3", 1), Q = row(900, 80, 10, "e", "history", "b-0.4", 85, "e-3", 2);
        s.arr(P.X(70), 440, P.X(78) - 4, 440, "o", 11).in("f-1.4"); s.t(P.X(84) + 90, 330, "8 / 8 = {o:1 sd}", 66, { a: "l" }).in("f-0.8"); s.arr(Q.X(80), 870, Q.X(85) - 4, 870, "o", 11).in("g-2"); s.t(P.X(95) + 60, 760, "5 / 10 = {o:½ sd}", 66, { a: "l" }).in("g-1"); s.box(230, 365, 340, 230, "o", { o: 0.12, r: 24 }).in("h-1.4", "fade");
      } },
    { name: "The z-score", say: [
      "This number has a name. Take the value, subtract the [z]mean, and divide by the standard [a]deviation. That is the z-score. It answers one question: how many standard deviations away from the mean are [b]you?",
      "Zero means: exactly at the [c]mean. Plus two means: two standard deviations [d]above. And minus one means: one [e]below.",
      "The unit is [f]gone. Points divided by points, or kilos divided by kilos, is a pure number. So you may compare points with kilos, and prices with [g]temperatures. A pumpkin of nine kilos, and a man of two metres. Which one is more [h]unusual in its own world? Now you can answer that."],
      draw: (s) => {
        const F = s.f(960, 270, R`z=\frac{\p{a}{x}-\p{m}{\text{mean}}}{\p{s}{\text{standard deviation}}}`, 110).in(0.2); F.hl("m", "z-0.4", "b"); F.hl("s", "a-0.8", "o"); const L = s.line(-3, 3, 640, { l: 360, w: 1200, size: 58, f: (v) => (v > 0 ? "+" + v : String(v)) }); L.in("b-1.6");
        s.dot(L.X(0), 640, 26, "b").in("c-0.4"); s.t(L.X(0), 490, "the mean", 58, { c: "b" }).in("c-0.4"); s.dot(L.X(2), 640, 26, "e").in("d-0.6"); s.bend(L.X(0) + 10, 600, L.X(2) - 6, 600, -70, "e", 7).in("d-0.4"); s.t(L.X(2) + 40, 540, "2 above", 58, { c: "e" }).in("d-0.2"); s.dot(L.X(-1), 640, 26, "r").in("e-0.4"); s.t(L.X(-1), 560, "1 below", 58, { c: "r" }).in("e-0.2");
        s.f(500, 850, R`\frac{\text{points}}{\text{points}}=\text{a pure number}`, 74).in("f+0.4"); const g = s.dot(1120, 870, 72, "o").in("h-4.6"); s.ln([[1120, 800], [1132, 772]], "e", 14).in("h-4.6"); s.t(1120, 985, "9 kg", 58, { c: "o" }).in("h-4.6"); s.people([[1580, 860]], 210, "b").in("h-3.2", 0.1); s.t(1580, 1005, "2 m", 58, { c: "b" }).in("h-3.2"); s.t(1350, 860, "?", 120, { c: "r" }).in("h-1");
      } },
    { name: "Moving the whole histogram", say: [
      "You can do this with every value at once. That is called [z]standardizing. Here are a thousand waits, with a mean of four minutes, and a standard deviation of about [a]two.",
      "First we subtract the mean. The whole hill slides to [b]zero. Then we divide by the standard deviation. The hill gets [c]narrower, until its standard deviation is one.",
      "Look at the shape. It was skewed to the right, and it still [d]is. Standardizing changes the ruler, and never the shape. A widespread mistake is to believe that z-scores make data [e]bell-shaped. They do not."],
      draw: (s) => {
        const u = s.rng(17), D = Array.from({ length: 1000 }, () => { let g = 0; for (let k = 0; k < 4; k++) g -= Math.log(1 - u()); return g; }), m = D.reduce((a, b) => a + b) / 1000, q = Math.sqrt(D.reduce((a, b) => a + (b - m) ** 2, 0) / 1000), sh = s.track(0, ["b-1.2", 1.8, m]), k = s.track(1, ["c-1.2", 1.8, q]), X = (v) => 640 + v * 96, w = 0.5, c = new Array(26).fill(0); D.forEach((v) => { const i = Math.floor(v / w); if (i < 26) c[i]++; }); const L = s.line(-4, 11, 800, { l: X(-4), w: 15 * 96, size: 48 }); L.in(0.1);
        c.forEach((n, i) => { if (!n) return; const b = s.ln("", "o", 2, { fill: "o", o: 0.85 }); b.kind = "fade"; b.p.removeAttribute("stroke-dasharray"); b.in(0.2 + i * 0.03, "fade"); b.draws.push(() => { const a = X((i * w - sh()) / k()) + 1.5, z = X(((i + 1) * w - sh()) / k()) - 1.5, h = n * 2.35 * k(); b.d(`M${a} 797V${800 - h}H${z}V797Z`); }); });
        const l = s.ln("", "b", 7); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); l.in(1, "fade"); l.draws.push(() => l.d(`M${X((m - sh()) / k())} 200V800`)); s.num(1450, 290, () => `mean {b:${s.fmt((m - sh()) / k(), 1)}}`, 80).in("a-2.6"); s.num(1450, 400, () => `sd {o:${s.fmt(q / k(), 1)}}`, 80).in("a-0.8");
        s.t(500, 950, "1. subtract the mean", 66, { c: "b" }).in("b-1.2").out("3-0.2"); s.t(1320, 950, "2. divide by the sd", 66, { c: "o" }).in("c-1.2").out("3-0.2"); s.t(960, 950, "new ruler, {o:same shape}", 84).in("d-0.6"); s.t(1450, 560, "still skewed", 66, { c: "r", i: true }).in("d");
      } },
    { name: "Sixty-eight, ninety-five", say: [
      "For one shape, the z-score tells you even [z]more: for the bell curve. Many measurements come close to it, for example body heights within one [a]sex.",
      "Within one standard deviation of the mean, you find about sixty-eight percent of all [b]values. Within two, about ninety-five [c]percent. Within three, ninety-nine point [d]seven. It is worth learning these three numbers by [e]heart.",
      "So a z-score of one is quite [f]normal. Two is rather rare, about one in twenty lies further out, on one side or the [g]other. And beyond three, only three in a thousand are left."],
      draw: (s) => {
        const P = s.plane({ x: [-4, 4], y: [0, 0.43], box: [260, 150, 1400, 560], step: [0, 0], grid: false, bare: true }), f = (x) => s.bell(x); P.area(f, -4, 4, "q", 0.18).in(0.1); P.fn(f, "k", { w: 7 }).in(0.2); s.ln([[230, 710], [1690, 710]], "k", 5).in(0.1); for (let v = -3; v <= 3; v++) s.t(P.X(v), 755, v > 0 ? `+${v}` : `${v}`.replace("-", "−"), 52, { c: "q" }).in(0.3);
        P.area(f, -3, 3, "p", 0.55).in("d-0.9"); P.area(f, -2, 2, "b", 0.75).in("c-0.9"); P.area(f, -1, 1, "o", 0.9).in("b-1.6"); s.t(960, 480, "68%", 130, { c: "d" }).in("b-1.4"); [[2, "95%", "b", "c-0.9", 870], [3, "99.7%", "p", "d-0.9", 975]].forEach(([k, w, c, m, y]) => { s.ln([[P.X(-k), y], [P.X(k), y]], c, 9).in(m); [-k, k].forEach((v) => s.ln([[P.X(v), y - 22], [P.X(v), y + 22]], c, 9).in(m)); s.t(960, y - 44, w, 68, { c }).in(m); });
        s.t(400, 330, "beyond 2:\nabout 1 in 20", 62, { c: "r" }).in("g-2"); s.t(1540, 330, "beyond 3:\n3 in 1,000", 62, { c: "r" }).in("g+0.6");
      } },
    { name: "From z to percentile", say: [
      "On a bell curve, every z-score belongs to a [z]percentile. At zero you are exactly in the middle, at the fiftieth. Slide to the [a]right, and the coloured share below you grows. At plus one, eighty-four percent are below [b]you. At plus two, nearly ninety-eight.",
      "Why eighty-four? Take the fifty percent on the left, and half of sixty-eight on the [c]right. Fifty plus thirty-four.",
      "Mia's one point zero in maths is about the eighty-fourth [d]percentile. That is, if the points form a bell. For other shapes, the table is [e]wrong. Then simply count how many people are [f]below you. That always works."],
      draw: (s) => {
        const P = s.plane({ x: [-3.6, 3.6], y: [0, 0.43], box: [260, 190, 1400, 560], step: [0, 0], grid: false, bare: true }), f = (x) => s.bell(x), z = s.track(-3.5, [0.4, 1.8, 0], ["a+0.4", 2.4, 1], ["b+0.6", 1.4, 2], ["2+0.2", 1, 1]), cdf = (x) => { const t = 1 / (1 + 0.2316419 * Math.abs(x)), d = s.bell(x), p = d * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429)))); return x > 0 ? 1 - p : p; };
        P.area(f, -3.6, z, "e", 0.6).in(0.1); P.fn(f, "k", { w: 7 }).in(0.1); s.ln([[230, 750], [1690, 750]], "k", 5).in(0.1); [-3, -2, -1, 0, 1, 2, 3].forEach((v) => s.t(P.X(v), 795, v > 0 ? `+${v}` : `${v}`.replace("-", "−"), 52, { c: "q" }).in(0.1)); P.run(() => [z(), 0], 20, "o").in(0.2); s.num(960, 930, () => `z = {o:${s.fmt(z(), 1)}}:  {e:${(cdf(z()) * 100).toFixed(cdf(z()) > 0.95 ? 1 : 0)}%} are below`, 92).in(0.3);
        s.ln([[P.X(0), P.Y(0.399)], [P.X(0), 750]], "k", 5, { dash: "14 12" }).in("2+0.4"); s.t(P.X(-0.75), 600, "50", 110).in("2+0.8"); s.t(P.X(0.47), 600, "34", 110).in("c-0.4"); s.t(1500, 300, "only for a bell!", 72, { c: "r", i: true }).in("e-1.2"); s.t(420, 300, "always works:\ncount who is below", 58, { c: "b" }).in("f-0.8");
      } },
    { name: "What holds for every shape", say: [
      "And if the data are not a [z]bell? Then the numbers sixty-eight and ninety-five are not guaranteed. But something weaker is always [a]true, for every shape in the world.",
      "At least three quarters of the values lie within two standard deviations. And at least eight ninths, that is eighty-nine percent, within [b]three. This is Chebyshev's rule, from the nineteenth [c]century. Usually there are many more, but never fewer.",
      "So in a skewed world, a z-score of four can simply [d]happen. In a bell-shaped world, it would be a small [e]miracle: about one in thirty-two thousand. The same number, and two different meanings. First the shape, then the z-score."],
      draw: (s) => {
        const o = (n) => n.out("3-0.1"); [["any shape", "bell curve", ""], ["at least 75%", "95%", "within 2"], ["at least 89%", "99.7%", "within 3"]].forEach(([a, b, h], i) => { const y = 300 + i * 200, m = i === 0 ? 0.2 : i === 1 ? "2+0.2" : "b-2.4", c = i ? ["e", "o"] : ["q", "q"]; o(s.t(480, y, h, 80).in(m)); o(s.t(960, y, a, 84, { c: c[0] }).in(i ? m : "a-0.4")); o(s.t(1500, y, b, 84, { c: c[1] }).in(m)); o(s.ln([[260, y + 95], [1760, y + 95]], i ? "l" : "k", i ? 3 : 5).in(m)); }); o(s.f(960, 890, R`\text{at least } 1-\frac{1}{k^2}\text{ within } k \text{ standard deviations}`, 74).in("c-1"));
        const E = (x) => (x < -1 ? 0 : Math.exp(-(x + 1))), B = (x) => s.bell(x); [[500, E, "o", "skewed", "1 in 150", "3+0.2", 1.05], [1420, B, "b", "bell", "1 in 32,000", "e-1.2", 0.43]].forEach(([x, f, c, w, t, m, ym]) => { const P = s.plane({ x: [-3, 5], y: [0, ym], box: [x - 370, 260, 740, 420], step: [0, 0], grid: false, bare: true }); P.area(f, c === "o" ? -1 : -3, 5, c, 0.45).in(m); P.fn(f, c, { a: c === "o" ? -0.999 : -3, w: 6 }).in(m); s.ln([[x - 385, 680], [x + 385, 680]], "k", 5).in(m); s.t(x, 210, w, 72, { c }).in(m); s.arr(P.X(4), 520, P.X(4), 660, "r", 10).in(m); s.t(P.X(4), 470, "z = 4", 60, { c: "r" }).in(m); s.t(x, 800, `z of 4 or more: ${t}`, 56).in(c === "o" ? "d-0.4" : "e+1.6"); });
        s.t(960, 950, "first the shape, then the z-score", 76, { c: "e" }).in("3.end-2.2");
      } },
  ],
  turn: [
    ["One. The mean is fifty, and the standard deviation is four. What is the z-score of forty-four?", "Mean 50, sd 4. The z-score of 44?", "One: minus six, divided by four, is minus one point five.", "$\\dfrac{44-50}{4}=-1.5$"],
    ["Two. Heights form a bell, with mean one hundred and seventy, and standard deviation seven. Between which heights are ninety-five percent?", "Heights: a bell, mean 170, sd 7. Between which heights are 95%?", "Two: two standard deviations are fourteen. So between one hundred and fifty-six, and one hundred and eighty-four.", "156 to 184"],
    ["Three. Someone standardizes incomes, and says: now they are normally distributed. True?", "“I standardized the incomes. Now they are normal.” True?", "Three: false. The shape is still the same, with its long tail.", "False: the shape stays the same"],
  ],
  keep: ["A z-score counts standard deviations from the mean. First look at the shape.", "A {o:z-score} counts standard deviations\nfrom the mean"],
});

lesson({
  id: "2.8", yt: "Skewness, Heavy Tails and Outliers", thumb: { scene: 0, at: "f+0.5", words: "One person changes it all", c: "r", view: [30, 80, 1860], keep: true },
  about: "Put the tallest man who ever lived among a thousand people, and the average height does not move. Put a billionaire among them, and the average wealth explodes. The difference is in the tail. We measure skewness and kurtosis, compare a bell with a heavy tail, and decide what to do with an outlier, without cheating.",
  learn: ["Why some averages are stable and others are not", "Skewness: the average of the cubed z-scores", "Kurtosis, a number about the tails and not about the peak", "What heavy tails do to averages", "Three kinds of outlier, and an honest way to treat each"],
  refs: ["os", "nist", "Peter Westfall, Kurtosis as Peakedness, 1905 to 2014. R.I.P., The American Statistician 68(3), 2014: https://doi.org/10.1080/00031305.2014.917055", "Guinness World Records, tallest man ever, 272 cm: https://www.guinnessworldrecords.com/world-records/tallest-man-ever"],
  tags: ["skewness", "kurtosis", "heavy tails", "outliers", "robust statistics"],
  scenes: [
    { name: "Two worlds", say: [
      "Imagine a thousand people in a hall. On average, they are one hundred and seventy centimetres [a]tall. Now the tallest man ever measured walks in, Robert Wadlow, with two hundred and seventy-two [b]centimetres. How much does the average change? By one [c]millimetre.",
      "Now look at their money. Say each of them owns a hundred [d]thousand. In walks somebody with a hundred [e]billion. The average is now about a hundred [f]million. One single person has changed it by a factor of a thousand.",
      "So there are two [g]worlds. In one, no single value can ever matter much. In the other, a single value can be everything. The difference is hidden in the [h]tail."],
      draw: (s) => {
        s.t(480, 170, "height", 84, { c: "b" }).in(0.1); s.t(1440, 170, "money", 84, { c: "o" }).in("2+0.1"); s.ln([[960, 130], [960, 900]], "l", 4).in(0.1); s.people(s.rows(430, 420, 40, 25, 17, 15), 14, "b").in(0.1, 1); s.people(s.rows(1390, 420, 40, 25, 17, 15), 14, "o").in("2+0.1", 1);
        s.people([[1000, 390]], 190, "r").in("b-1.6", 0.1).move("b-1.6", () => [850, 460], 1.2, 0).fd("2", 0.7); s.people([[2050, 430]], 190, "r").in("e-1.6", 0.1).move("e-1.6", () => [1815, 460], 1.2, 0); s.t(850, 645, "272 cm", 50, { c: "r" }).in("b-0.4"); s.t(1770, 645, "100 billion", 46, { c: "r" }).in("e-0.4");
        const h = s.track(170, ["c-1", 0.8, 170.1]), w = s.track(5, ["f-1.2", 1.4, 8]); s.num(480, 760, () => `average {b:${h().toFixed(1)} cm}`, 80).in("a-0.8"); s.num(1440, 760, () => { const v = 10 ** w(); return `average {o:${v < 9e5 ? Math.round(v / 1e3) + " thousand" : Math.round(v / 1e6) + " million"}}`; }, 76).in("d-0.8"); s.t(480, 870, "+ 1 millimetre", 64, { c: "q" }).in("c"); s.t(1440, 870, "times 1,000", 64, { c: "r" }).in("f+1"); s.t(960, 1000, "the difference is in the {e:tail}", 76).in("h-0.8");
      } },
    { name: "A number for skew", say: [
      "How lopsided is a shape? There is a number for it, called [z]skewness. Take the z-score of every value, and cube [a]it. Then take the average.",
      "Why cubes? Because a cube keeps its [b]sign. Minus two gives minus eight, and plus two gives plus eight. In a symmetric shape, they [c]cancel, and the skewness is zero.",
      "A long tail to the right brings a few huge positive [d]cubes, and the number becomes positive. A tail to the left makes it [e]negative. As a rough guide, beyond plus or minus one, the skew is strong. But it is only a summary. One look at the histogram tells you [f]more."],
      draw: (s) => {
        s.f(960, 235, R`\text{skewness}=\frac{1}{n}\sum_{i=1}^{n}\p{z}{z_i}^{\p{c}{3}}`, 92).in(0.3).hl("z", "z+1", "b").hl("c", "a-0.4", "o"); s.t(600, 480, "$(-2)^3=-8$", 96, { c: "r" }).in("2+0.6").out("3-0.1"); s.t(1320, 480, "$(+2)^3=+8$", 96, { c: "e" }).in("2+2").out("3-0.1"); s.t(960, 640, "−8 + 8 = 0", 100).in("c-0.6").out("3-0.1");
        const G2 = (x, k) => (x <= 0 ? 0 : (x ** (k - 1) * Math.exp(-x)) / [1, 1, 1, 2, 6][k]); [[350, (x) => s.bell(x, 5, 1.5), "0", "b", "3+0.2", "symmetric"], [960, (x) => G2(x * 1.15, 3) * 1.1, "+1.2", "o", "d-1.4", "tail to the right"], [1570, (x) => G2((10 - x) * 1.15, 3) * 1.1, "−1.2", "p", "e-1", "tail to the left"]].forEach(([x, f, v, c, m, w]) => { const P = s.plane({ x: [0, 10], y: [0, 0.34], box: [x - 260, 440, 520, 300], step: [0, 0], grid: false, bare: true }); P.area(f, 0, 10, c, 0.5).in(m); P.fn(f, c, { w: 6 }).in(m); s.ln([[x - 270, 740], [x + 270, 740]], "k", 5).in(m); s.t(x, 830, v, 110, { c }).in(m); s.t(x, 930, w, 56, { c: "q" }).in(m); }); s.t(960, 1020, "beyond ±1: strong", 54, { i: true }).in("e+3");
      } },
    { name: "Kurtosis is about the tails", say: [
      "Now the fourth power of the z-scores, averaged. That is the [z]kurtosis. For a bell curve it is three. Many programs subtract that three, and report the excess, which is [a]zero for a bell.",
      "The fourth power hardly sees the values near the [b]mean. A z-score of a half gives a sixteenth. But a z-score of five gives six hundred and [c]twenty-five. So kurtosis listens to the extreme values, and to almost nothing [d]else.",
      "You may read somewhere that kurtosis measures how pointed the peak is. That is a very old [e]mistake. It measures how heavy the [f]tails are."],
      draw: (s) => {
        s.f(560, 210, R`\text{kurtosis}=\frac{1}{n}\sum z_i^{\,4}`, 92).in(0.3); s.t(1420, 180, "bell: {b:3}", 72).in("z+1.4"); s.t(1420, 270, "excess: 3 − 3 = {b:0}", 64).in("a-1");
        const P = s.plane({ x: [-5.4, 5.4], y: [0, 640], box: [240, 350, 1440, 440], step: [0, 0], grid: false, bare: true }); s.ln([[210, 790], [1710, 790]], "k", 5).in("2"); for (let v = -5; v <= 5; v++) { const h = Math.max(3, (v ** 4 / 640) * 440), c = Math.abs(v) >= 4 ? "r" : "b"; s.box(P.X(v), 790 - h / 2, 84, h, c, { fill: c, o: 0.85, sw: 0, r: 4 }).in(`2+${(0.3 + Math.abs(v) * 0.2).toFixed(1)}`, "fade"); s.t(P.X(v), 835, `${v}`.replace("-", "−"), 50, { c: "q" }).in("2"); } s.t(P.X(5) - 200, 380, "$5^4=625$", 72, { c: "r" }).in("c-0.6"); s.t(960, 660, "near the mean: nothing", 60, { c: "b", i: true }).in("b+1"); s.t(960, 900, "z-score", 50, { c: "q" }).in("2");
        s.t(620, 1000, "not the peak", 72, { c: "q" }).in("e-0.6"); s.ln([[430, 1002], [810, 1002]], "r", 8).in("e+0.2"); s.t(1250, 1000, "the {r:tails}", 84).in("f-0.4");
      } },
    { name: "Life with a heavy tail", say: [
      "Here are two worlds with the same middle. The blue one is a [z]bell. The orange one looks almost the same, but its tails are [a]heavy. They come down slowly.",
      "In the bell, a value more than five standard deviations out happens about once in one point seven [b]million. You will never see it. In a heavy-tailed world, you wait for it every [c]week. Insurance claims, city sizes, money, the views of a video.",
      "Watch the running average. In the blue world, it settles [d]quickly. In the orange world, it looks calm too, and then one value makes it [e]jump. So with heavy tails, a calm past proves very [f]little. You need far more data, or you use the median."],
      draw: (s) => {
        const T = (x) => 0.36 / (1 + (x * x) / 2.2) ** 1.6, o = (n) => n.out("3-0.1"), P = s.plane({ x: [-7, 7], y: [0, 0.42], box: [260, 180, 1400, 560], step: [0, 0], grid: false, bare: true }); o(P.area((x) => s.bell(x), -7, 7, "b", 0.3).in(0.1)); o(P.fn((x) => s.bell(x), "b").in(0.1)); o(P.fn(T, "o").in("a-1.6")); o(s.ln([[230, 740], [1690, 740]], "k", 5).in(0.1)); o(P.area(T, 3.4, 7, "o", 0.8).in("a-0.4")); o(P.area(T, -7, -3.4, "o", 0.8).in("a-0.4")); o(s.arr(P.X(5.2), 560, P.X(5.2), 690, "o", 10).in("a-0.2")); o(s.t(P.X(5.1), 500, "heavy tail", 64, { c: "o" }).in("a")); o(s.t(520, 280, "bell", 72, { c: "b" }).in(0.3));
        o(s.t(540, 880, "beyond 5 sd: {b:1 in 1.7 million}", 62).in("b-2")); o(s.t(1420, 880, "beyond 5 sd: {o:it happens}", 62).in("c-1.2")); o(s.t(960, 985, "claims, city sizes, money, views", 56, { c: "q", i: true }).in("c+0.6"));
        const u = s.rng(46), N = 1500, A = [], B = []; let a = 0, b = 0; for (let i = 0; i < N; i++) { a += 3 + u.g(); const v = 1 / (1 - u()) ** (1 / 1.25); b += v * 0.6; A.push(a / (i + 1)); B.push(b / (i + 1)); } const mb = Math.max(...B.slice(20)), m = s.track(10, ["3+0.4", 9, N]);
        [[A, "b", 380, 6], [B, "o", 830, Math.max(5, mb * 1.1)]].forEach(([V, c, y, top]) => { const Y = (v) => y - (Math.min(v, top) / top) * 260; s.ln([[260, y], [1680, y]], "k", 5).in("3+0.1"); const l = s.ln("", c, 8); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); l.in("3+0.2", "fade"); l.draws.push(() => { const n = Math.round(m()); let d = ""; for (let i = 5; i < n; i += 3) d += `${d ? "L" : "M"}${(260 + (i / N) * 1420).toFixed(1)} ${Y(V[i]).toFixed(1)}`; l.d(d || "M0 0"); }); }); s.t(1500, 430, "running average: bell", 52, { c: "b" }).in("3+0.4"); s.t(1460, 885, "running average: heavy tail", 52, { c: "o" }).in("3+0.4"); s.t(960, 990, "a calm past proves little", 72, { i: true, c: "r" }).in("f-0.8");
      } },
    { name: "What to do with an outlier", say: [
      "An outlier is a value far from the [z]rest. What should you do with it? First, find out where it came from. There are three [a]cases.",
      "One, an error. Somebody typed forty-five, and not four point [b]five. Correct it, or remove it, and write that [c]down. Two, it belongs to another group. The one adult in a class of [d]children. Then ask whether it belongs in your question at all. Three, it is [e]real. A real flood, a real giant order. Then it stays. It may be the most important value you have.",
      "And whatever you do, be open. Report the result with the outlier, and [f]without it. If both say the same, wonderful. If not, your reader must [g]know."],
      draw: (s) => {
        const u = s.rng(4), P = s.rows(560, 200, 12, 1, 62).map(([x, y]) => [x + (u() - 0.5) * 30, y + (u() - 0.5) * 60]); P.forEach(([x, y], i) => s.dot(x, y, 18, "b").in(0.1 + i * 0.04)); s.dot(1600, 200, 26, "r").in("z-0.4"); s.t(1330, 200, "where from?", 66, { i: true, c: "r" }).in("a-1.6");
        [["an error", "45, not 4.5", "correct it,\nwrite it down", "r", "2+0.1", "c-0.8"], ["another group", "an adult among\nchildren", "part of your\nquestion?", "o", "d-2.6", "d+1"], ["real", "a flood,\na giant order", "it stays", "e", "e-0.8", "e+2.6"]].forEach(([a, b, c, k, m, m2], i) => { const x = 380 + i * 580; s.box(x, 580, 520, 500, k, { fill: "w", r: 30, sw: 6 }).in(m, "fade"); s.t(x, 400, a, 78, { c: k }).in(m); s.t(x, 545, b, 58).in(i ? m + "+0.4" : "2+0.8"); s.t(x, 730, c, 60, { c: k, i: true }).in(m2); }); s.t(960, 940, "report the result {b:with} it, and {r:without} it", 80).in("f-1");
      } },
    { name: "Calm tools for wild data", say: [
      "For wild data there are calm [z]tools. You know two of them, the median and the interquartile [a]range.",
      "A third one is the trimmed [b]mean. Cut off the lowest ten percent and the highest ten percent, and average the [c]rest. Some sports do this with their judges. They throw away the best and the worst mark, so no single judge can decide the [d]game.",
      "Here are ten waits, with one typing error. The mean jumps from five to more than [e]nine. The trimmed mean stays near five. And the median does not move at [f]all. If the calm tools and the mean disagree, you have learned something. Go and look at the [g]tail."],
      draw: (s) => {
        const J = [6.1, 7.8, 8.0, 8.1, 8.3, 8.4, 9.9], o = (n) => n.out("3-0.1"); J.forEach((v, i) => { const x = 330 + i * 210, e = i === 0 || i === 6; const p = s.people([[x, 330]], 130, e ? "r" : "b").in(`b+${(-0.8 + i * 0.08).toFixed(2)}`, 0.1); if (e) p.fd("c-1.4", 0.2); o(p); o(s.box(x, 520, 170, 110, e ? "r" : "b", { t: v.toFixed(1), size: 64, fill: "w" }).in(`b+${(-0.6 + i * 0.08).toFixed(2)}`)); if (e) o(s.ln([[x - 90, 580], [x + 90, 460]], "r", 9).in("c-1.4")); }); o(s.brace(330 + 210 - 80, 330 + 5 * 210 + 80, 630, "average only these: {b:8.1}", "b", { size: 72, dy: 80 }).in("c-0.4")); o(s.t(960, 170, "median, interquartile range, trimmed mean", 70, { c: "e" }).in("a-1.2"));
        const V = [2, 3, 4, 4, 5, 5, 6, 6, 7, 8], x9 = s.track(8, ["e-2.8", 1.2, 50]), X = (v) => 260 + v * 27, L = s.line(0, 50, 400, { step: 10, l: 260, w: 1350, size: 48 }); L.in("3+0.1"); const h = {}; V.slice(0, 9).forEach((v) => { const k = (h[v] = (h[v] || 0) + 1) - 1; s.dot(X(v), 376 - k * 27, 12, "b").in("3+0.2"); }); s.dot(0, 376, 15, "r").in("3+0.2").fn((q) => { q.x = X(x9()); });
        const S = () => { const A = [...V.slice(0, 9), x9()].sort((a, b) => a - b), av = (B) => B.reduce((a, b) => a + b) / B.length; return [av(A), av(A.slice(1, 9)), (A[4] + A[5]) / 2]; }; [["mean", "r"], ["trimmed mean", "o"], ["median", "e"]].forEach(([w, c], i) => { const y = 590 + i * 135; s.t(300, y, w, 70, { c, a: "l" }).in("3+0.4"); s.num(860, y, () => s.fmt(S()[i], 1), 90, { c }).in("3+0.4"); const b = s.ln("", c, 34); b.kind = "fade"; b.p.removeAttribute("stroke-dasharray"); b.in("3+0.4", "fade"); b.draws.push(() => b.d(`M1000 ${y}H${1000 + S()[i] * 70}`)); }); s.t(960, 1000, "if they disagree, look at the tail", 70, { i: true }).in("g-1.4");
      } },
  ],
  turn: [
    ["One. The skewness of your data is plus two. Where is the long tail?", "Skewness is +2. Where is the long tail?", "One: on the right, and it is strong.", "On the right, and it is strong"],
    ["Two. One customer orders fifty times more than all others. May you delete the row?", "One customer orders 50 times more than the others. May you delete the row?", "Two: not without a reason. If the order is real, it stays. Report the result with and without it.", "Not if it is real: report with and without it"],
    ["Three. Which one can a single wrong value destroy: the mean, or the median?", "Which one can a single wrong value destroy: mean or median?", "Three: the mean. The median only sees on which side the value lies.", "The mean"],
  ],
  keep: ["Look at the tail before you trust the average.", "Look at the {r:tail}\nbefore you trust the {b:average}"],
});

lesson({
  id: "2.9", yt: "Weighted, Geometric and Harmonic Mean: Which Average?", thumb: { scene: 2, at: "end", words: "+50% and −50% = 0?", c: "r", view: [160, 80, 1640], keep: true },
  about: "Plus fifty percent, then minus fifty percent: on average zero, and yet a quarter of your money is gone. The plain average is the wrong tool here. We meet three more: the weighted mean for groups, the geometric mean for growth, and the harmonic mean for speeds, and one question that tells you which to take.",
  learn: ["Why averages of averages go wrong", "The weighted mean, as a beam with unequal weights", "The geometric mean for growth rates", "The harmonic mean for speeds and other rates", "One question that picks the right average"],
  refs: ["os", "nist"], tags: ["weighted mean", "geometric mean", "harmonic mean", "average growth rate", "average speed"],
  scenes: [
    { name: "The average of averages", say: [
      "A school has two classes. In class A, the average is ninety points. In class B, it is [a]seventy. So what is the average of the school? Eighty, you might [b]say, right in the middle.",
      "But class A has only ten [c]pupils. Class B has [d]thirty. Let every pupil speak. Ten times ninety, plus thirty times seventy, is three [e]thousand. Divided by forty pupils, that is [f]seventy-five.",
      "The average of averages is wrong, whenever the groups have different [g]sizes. The bigger group must pull [h]harder."],
      draw: (s) => {
        s.people(s.rows(480, 400, 5, 2, 90, 130), 104, "b").in("c-0.8", 0.6); s.people(s.rows(1440, 425, 10, 3, 76, 120), 98, "o").in("d-0.6", 0.8); s.t(480, 180, "class A", 72, { c: "b" }).in(0.1); s.t(1440, 180, "class B", 72, { c: "o" }).in(0.6); s.t(480, 650, "average {b:90}", 80).in(0.8); s.t(1440, 650, "average {o:70}", 80).in("a-0.6");
        s.t(960, 400, "80?", 150, { c: "r" }).in("b-1.6", "pop").out("c-1"); s.f(960, 830, R`\frac{10\cdot 90+30\cdot 70}{40}=\frac{3000}{40}=\p{v}{75}`, 100).in("d+1.6").hl("v", "f-0.4", "e"); s.t(960, 990, "the bigger group pulls harder", 68, { i: true }).in("h-1.2");
      } },
    { name: "The weighted mean", say: [
      "This is the weighted [z]mean. Every value gets a weight, multiply, add up, and divide by the sum of the [a]weights.",
      "On the beam you can see it. A light weight at ninety, and a heavy one at [b]seventy. The balance point is not in the middle. It sits closer to the heavy [c]one, at seventy-five.",
      "You meet it [d]everywhere. The final mark, where the exam counts sixty percent. A price index, where bread counts more than [e]caviar. And a survey, where young people answered too rarely, so each of them gets a larger [f]weight."],
      draw: (s) => {
        s.f(960, 210, R`\bar{x}_w=\frac{\sum \p{w}{w_i}\,x_i}{\sum \p{v}{w_i}}`, 104).in(0.2).hl("w", "a-2.6", "o").hl("v", "a-0.4", "o"); const X = (v) => 460 + (v - 60) * 25, out = (n) => n.out("3-0.1"); const p = s.track(80, ["c-1.2", 1.2, 75]);
        out(s.ln([[400, 660], [1520, 660]], "k", 12).in("2-0.2")); for (let v = 60; v <= 100; v += 10) out(s.t(X(v), 715, String(v), 50, { c: "q" }).in("2-0.2")); out(s.box(X(90), 610, 90, 86, "b", { fill: "b", o: 0.9, sw: 0, t: "10", tc: "d", size: 50 }).in("2+0.8")); out(s.box(X(70), 540, 190, 226, "o", { fill: "o", o: 0.9, sw: 0, t: "30", tc: "d", size: 90 }).in("b-0.8")); const t = s.ln([[0, 0], [-56, 100], [56, 100]], "e", 7, { fill: "e", o: 0.5, close: true }).in("2-0.2", "fade"); t.y = 760; t.fn((q) => { q.x = X(p()); }); out(t); out(s.num(0, 925, () => s.fmt(p(), 0), 90, { c: "e" }).in("2-0.2").fn((q) => { q.x = X(p()); }));
        [["final mark", "exam 60%, homework 40%", "b", "d"], ["price index", "bread counts more than caviar", "o", "e-1.4"], ["survey", "a rare group gets more weight", "e", "f-3"]].forEach(([a, b, c, m], i) => { const y = 470 + i * 200; s.box(960, y, 1500, 165, "l", { fill: "w", r: 24, sw: 4 }).in(m, "fade"); s.t(500, y, a, 72, { c }).in(m); s.t(1210, y, b, 60).in(m); });
      } },
    { name: "Growth multiplies", say: [
      "Now a trap with [z]money. You invest one hundred. In the first year you gain fifty [a]percent. In the second year you lose fifty [b]percent. The average of plus fifty and minus fifty is [c]zero. So you still have your hundred?",
      "Let us see. One hundred grows to one hundred and [d]fifty. And then half of that is gone. [e]Seventy-five. A quarter of your money has disappeared, with an average growth of zero.",
      "The reason: growth does not add. It [f]multiplies. The first year means times one point five. The second means times zero point [g]five. So we need an average for multiplying."],
      draw: (s) => {
        s.ln([[260, 820], [1660, 820]], "k", 5).in(0.1); [[460, 100, "b", 0.4, "start"], [960, 150, "e", "d-1", "year 1"], [1460, 75, "r", "e-1.4", "year 2"]].forEach(([x, v, c, m, w]) => { const h = v * 3.3; s.box(x, 820 - h / 2, 240, h, c, { fill: c, o: 0.85, sw: 0, r: 8 }).in(m, "fade"); s.t(x, 770 - h, String(v), 100, { c }).in(m); s.t(x, 875, w, 60, { c: "q" }).in(m); });
        s.t(710, 200, "+50%", 96, { c: "e" }).in("a-0.8").out("d-1.4"); s.t(1210, 200, "−50%", 96, { c: "r" }).in("b-0.8").out("d-1.4"); s.t(960, 330, "average 0%?", 84, { i: true }).in("c-0.6").out("d-1.4"); s.ln([[340, 490], [1660, 490]], "b", 5, { dash: "14 12" }).in("e-0.6"); s.t(710, 960, "× 1.5", 100, { c: "e" }).in("g-3"); s.t(1210, 960, "× 0.5", 100, { c: "r" }).in("g-0.8");
      } },
    { name: "The geometric mean", say: [
      "We look for one factor that does the same work, year after [z]year. Multiply all the factors, and then take the root, the square root for two years, the third root for [a]three. That is the geometric mean.",
      "Here, one point five times zero point five is zero point seven [b]five. The square root is zero point eight six [c]six. So you lost thirteen point four percent a [d]year. Check it. One hundred, times that factor, is eighty-six point six. Times that factor again: [e]seventy-five. Right.",
      "There is a picture for two [f]numbers. Take a rectangle, two by eight. Which square has the same [g]area? Four by four. Four is the geometric mean of two and eight. The plain mean would be [h]five."],
      draw: (s) => {
        const o = (n) => n.out("3-0.1"); o(s.f(960, 230, R`\sqrt[n]{x_1\cdot x_2\cdots x_n}`, 120).in("z")); o(s.f(960, 470, R`\sqrt{1.5\cdot 0.5}=\sqrt{0.75}\approx \p{v}{0.866}`, 100).in("2+0.4").hl("v", "c-0.6", "o")); o(s.t(960, 640, "−13.4% a year", 100, { c: "r" }).in("d-1.6")); [["100", 420, "2+8.4"], ["86.6", 960, "e-3"], ["75", 1500, "e-0.4"]].forEach(([w, x, m], i) => { const q = i ? m : "d+0.6"; o(s.t(x, 860, w, 110, { c: "b" }).in(q)); if (i) { o(s.arr(x - 390, 860, x - 140, 860, "o", 11).in(q)); o(s.t(x - 270, 795, "× 0.866", 56, { c: "o" }).in(q)); } });
        const U = 100; s.box(960, 330, 8 * U, 2 * U, "b", { o: 0.3, r: 4 }).in("f-0.2", "fade"); s.t(960, 330, "2 · 8 = 16", 90).in("f+0.4"); s.t(500, 330, "2", 80, { c: "b" }).in("f+0.2"); s.t(960, 480, "8", 80, { c: "b" }).in("f+0.2"); s.box(960, 760, 4 * U, 4 * U, "o", { o: 0.3, r: 4 }).in("g+0.2", "fade"); s.t(960, 760, "4 · 4 = 16", 80).in("g+0.6"); s.t(1500, 700, "geometric mean {o:4}", 68).in("g+1.4"); s.t(1500, 810, "plain mean 5", 64, { c: "q" }).in("h-0.6");
      } },
    { name: "Speeds, and the harmonic mean", say: [
      "One more trap. You drive sixty kilometres to a lake, at sixty kilometres an [z]hour. On the way back there is traffic, and you make only [a]thirty. What was your average speed? Forty-five?",
      "Count the [b]hours. The way there takes one hour. The way back takes [c]two. That is one hundred and twenty kilometres in three hours: [d]forty. You spent more time being slow, so the slow speed counts [e]more.",
      "This is the harmonic mean: turn each value upside down, average, and turn the result back [f]again. You need it when the distance is the same, and the time is not. For speeds, for prices per piece, and later for a famous score in machine [g]learning."],
      draw: (s) => {
        const o = (n) => n, X0 = 360, X1 = 1560; s.ln([[X0, 330], [X1, 330]], "q", 8).in(0.1); s.ln([[X0, 520], [X1, 520]], "q", 8).in(0.1); s.city(250, 440, 0.45, "b", 4).in(0.1); s.ln(ring(1690, 425, 90, 46), "b", 6, { fill: "b", o: 0.5 }).in(0.2); s.t(1690, 520, "lake", 52, { c: "b" }).in(0.2); s.t(960, 425, "60 km", 60, { c: "q" }).in(0.3);
        const g = s.track(0, ["z-2", 2.2, 1]), b = s.track(0, ["a-2.2", 4.4, 1]); s.box(X0, 296, 96, 46, "e", { fill: "e", o: 1, sw: 0, r: 16 }).in(0.2).fn((q) => { q.x = X0 + (X1 - X0) * g(); }); s.box(X1, 486, 96, 46, "r", { fill: "r", o: 1, sw: 0, r: 16 }).in("a-2.4").fn((q) => { q.x = X1 - (X1 - X0) * b(); }); s.t(960, 235, "60 km an hour", 64, { c: "e" }).in("z-1"); s.t(960, 590, "30 km an hour", 64, { c: "r" }).in("a-0.4");
        const H = (x, w, c, t, m) => { s.box(x + w / 2, 740, w, 100, c, { fill: c, o: 0.8, sw: 0, r: 8 }).in(m, "fade").out("3-0.1"); s.t(x + w / 2, 740, t, 58, { c: "d" }).in(m).out("3-0.1"); }; H(480, 310, "e", "1 hour", "b+0.6"); H(800, 630, "r", "2 hours", "c-0.6"); s.t(960, 900, "120 km / 3 hours = {o:40}", 92).in("d-1.6").out("3-0.1");
        s.f(960, 800, R`\frac{2}{\frac{1}{60}+\frac{1}{30}}=\p{v}{40}`, 98).in("3+0.6").hl("v", "f-0.4", "o"); s.t(960, 1000, "same distance, different time", 60, { i: true }).in("f+0.6");
      } },
    { name: "One question to choose", say: [
      "How do you choose? Ask: what would stay the [z]same, if all values were replaced by their [a]average?",
      "If the sum should stay the same, as with costs or weights, take the plain mean, [b]weighted if the groups differ. If the product should stay the same, as with growth, take the [c]geometric mean. If the total time for a fixed distance should stay the same, take the [d]harmonic mean.",
      "For the same positive numbers, they always come in the same [e]order. For thirty and sixty: harmonic forty, geometric forty-two point four, and plain [f]forty-five. Only when all values are equal, all three agree."],
      draw: (s) => {
        s.t(960, 170, "what must stay the same?", 84, { c: "o" }).in("z-0.6"); [["the sum", "plain (weighted) mean", "b", "2+0.2"], ["the product", "geometric mean", "e", "c-2.6"], ["the total time", "harmonic mean", "p", "d-2.4"]].forEach(([a, b, c, m], i) => { const y = 320 + i * 150; s.box(960, y, 1500, 125, "l", { fill: "w", r: 24, sw: 4 }).in(m, "fade"); s.t(520, y, a, 68).in(m); s.arr(840, y, 960, y, "q", 10).in(m); s.t(1350, y, b, 68, { c }).in(m); });
        const L = s.line(30, 60, 880, { step: 5, l: 360, w: 1200, size: 50 }); L.in("3+0.2"); [30, 60].forEach((v) => s.dot(L.X(v), 880, 20, "k").in("3+1.4")); [[40, "p", "40", "f-3.6", -50], [42.43, "e", "42.4", "f-2.4", 0], [45, "b", "45", "f-0.4", 50]].forEach(([v, c, w, m, d]) => { s.dot(L.X(v), 880, 24, c).in(m); s.t(L.X(v) + d, 800, w, 66, { c }).in(m); }); s.t(960, 1010, "harmonic ≤ geometric ≤ plain", 62, { c: "q" }).in("f+0.4");
      } },
  ],
  turn: [
    ["One. Ten items cost two euros each, and forty items cost one euro each. What is the average price of an item?", "10 items at 2 €, 40 items at 1 €. The average price?", "One: twenty plus forty is sixty euros, for fifty items. One euro twenty.", "$\\dfrac{20+40}{50}=1.20$ €"],
    ["Two. A city doubles, and in the next ten years it grows by a factor of eight. What is the average factor for ten years?", "A city grows ×2, then ×8. The average factor?", "Two: the square root of sixteen, which is four.", "$\\sqrt{2\\cdot 8}=4$"],
    ["Three. You run one kilometre at ten kilometres an hour, and one at fifteen. What is your average speed?", "1 km at 10 km/h, 1 km at 15 km/h. The average speed?", "Three: two, divided by a tenth plus a fifteenth, is twelve.", "$\\dfrac{2}{\\frac{1}{10}+\\frac{1}{15}}=12$ km/h"],
  ],
  keep: ["Values that add need the plain mean. Factors that multiply need the geometric mean.", "What adds: {b:plain mean}.\nWhat multiplies: {e:geometric mean}"],
});

lesson({
  id: "2.10", yt: "The Log Scale: How to See a Mouse and a Whale Together", thumb: { scene: 0, at: "e+1.2", words: "Mouse to whale", c: "e", view: [120, 110, 1680] },
  about: "A mouse, a cat, a person, an elephant and a blue whale on one line: on a normal scale, four of them sit on top of each other. A log scale gives each of them a place, because equal steps mean equal factors. We tame skewed data, turn growth into a straight line, and look at the traps of log axes.",
  learn: ["Why equal steps on a log scale mean equal factors", "How a log turns a long tail into a hill", "Why steady growth becomes a straight line", "Four traps when you read a log axis", "How logs, percent and the geometric mean belong together"],
  refs: ["os", "ims", "nist"], tags: ["log scale", "logarithm", "log transform", "exponential growth", "lognormal"],
  scenes: [
    { name: "From a mouse to a whale", say: [
      "Let us put five animals on a line, by their [z]weight. A mouse has about twenty grams. A cat, four kilos. A person, seventy. An elephant, five [a]tonnes. And a blue whale, about a hundred [b]tonnes.",
      "The whale is on the right. And where are the [c]others? The elephant is squeezed into the corner, and the rest are one single [d]dot. The line is correct, and it is useless.",
      "Now we change the ruler. Every step to the right now means: ten times [e]more. And suddenly, everybody has a place. This is a log [f]scale."],
      draw: (s) => {
        const A = [["mouse", 0.02, "20 g", "p"], ["cat", 4, "4 kg", "b"], ["person", 70, "70 kg", "e"], ["elephant", 5000, "5 t", "o"], ["blue whale", 100000, "100 t", "r"]], N = (v) => 260 + (v / 100000) * 1400, L = (v) => 260 + ((Math.log10(v) + 2) / 7) * 1400, M = ["z+0.8", "z+3", "z+4.4", "a-0.8", "b-1.2"];
        A.forEach(([w, v, g, c], i) => { s.t(330 + i * 315, 200, w, 64, { c }).in(M[i]); s.t(330 + i * 315, 285, g, 56, { c: "q" }).in(M[i]); s.dot(N(v), 600, 26, c).in("2+0.1", "fade").mv("e-1.4", L(v), 600, 1.6); s.ln([[330 + i * 315, 330], [L(v), 565]], c, 4, { dash: "8 10" }).in(`e+${(0.6 + i * 0.15).toFixed(2)}`); }); s.ln([[230, 600], [1690, 600]], "k", 5).in(0.3);
        [0, 25, 50, 75, 100].forEach((v) => s.t(260 + v * 14, 660, `${v} t`, 50, { c: "q" }).in(0.4).out("e-1.4")); s.brace(248, 350, 720, "four of them", "r", { size: 62 }).in("d-0.8").out("e-1.4"); ["10 g", "100 g", "1 kg", "10 kg", "100 kg", "1 t", "10 t", "100 t"].forEach((w, i) => { s.t(260 + i * 200, 660, w, 50, { c: "q" }).in("e-0.6"); s.ln([[260 + i * 200, 586], [260 + i * 200, 614]], "k", 4).in("e-0.6"); if (i) { s.bend(260 + i * 200 - 190, 720, 260 + i * 200 - 10, 720, 50, "g", 5).in(`f+${(-1.4 + i * 0.1).toFixed(2)}`); s.t(260 + i * 200 - 100, 800, "× 10", 50, { c: "g" }).in(`f+${(-1.4 + i * 0.1).toFixed(2)}`); } }); s.t(960, 940, "a log scale", 100, { c: "o" }).in("f-0.2");
      } },
    { name: "Equal steps, equal factors", say: [
      "On a normal scale, equal steps mean: equal amounts [z]more. Plus ten, plus ten, plus [a]ten. On a log scale, equal steps mean: equal [b]factors. Times ten, times ten.",
      "Behind the picture there is the [c]logarithm from lesson one point seven. The log of ten is one, the log of a hundred is two, the log of a thousand is [d]three. We draw the logs, and we write the original numbers under the [e]line.",
      "And doubling is always the same step, wherever you [f]are. From one to two, from ten to twenty, from five hundred to a thousand. The same [g]length. Because the log turns multiplying into adding."],
      draw: (s) => {
        const o = (n) => n, N = s.line(0, 40, 330, { step: 10, l: 360, w: 1200, size: 54 }); N.in(0.1); s.t(180, 330, "normal", 60, { c: "b" }).in(0.1); [0, 1, 2, 3].forEach((k) => { s.bend(N.X(k * 10) + 8, 295, N.X(k * 10 + 10) - 8, 295, -60, "b", 6).in(`a+${(-1.8 + k * 0.4).toFixed(1)}`); s.t(N.X(k * 10 + 5), 195, "+ 10", 58, { c: "b" }).in(`a+${(-1.8 + k * 0.4).toFixed(1)}`); });
        const X = (v) => 360 + Math.log10(v) * 400; s.ln([[330, 660], [1590, 660]], "k", 5).in("b-1.4"); s.t(180, 660, "log", 60, { c: "o" }).in("b-1.4"); [1, 10, 100, 1000].forEach((v, k) => { s.ln([[X(v), 645], [X(v), 675]], "k", 4).in("b-1.4"); s.t(X(v), 715, v.toLocaleString("en-US"), 58, { c: "q" }).in("b-1.2"); s.t(X(v), 800, `$\\log_{10}=${k}$`, 56, { c: "p" }).in(`d+${(-2.6 + k * 0.7).toFixed(1)}`); if (k) { s.bend(X(v) - 392, 625, X(v) - 8, 625, -60, "o", 6).in("b").out("3-0.1"); s.t(X(v) - 200, 530, "× 10", 58, { c: "o" }).in("b").out("3-0.1"); } });
        [[1, 2], [10, 20], [500, 1000]].forEach(([a, b], i) => { const m = `f+${(0.6 + i * 1.1).toFixed(1)}`; s.ln([[X(a), 640], [X(b), 640]], "e", 18).in(m); s.t((X(a) + X(b)) / 2, 580, `${a} → ${b.toLocaleString("en-US")}`, 54, { c: "e" }).in(m); }); s.f(960, 950, R`\log(a\cdot b)=\log a+\log b`, 92).in("g+0.8");
      } },
    { name: "Taming a long tail", say: [
      "Now watch what it does to skewed [z]data. Here are two thousand incomes. Most of them are crowded on the left, and a few run far away to the [a]right. The mean is pulled up, and the picture is mostly empty.",
      "Now we take the log of every income, and draw the histogram [b]again. The long tail is pulled in, the crowd on the left is spread out. And there is a [c]hill, almost symmetric.",
      "On this hill, everything from the last lessons works again: the mean, the standard deviation, the sixty-eight percent [d]rule. That is why analysts often work with the log of money, of sizes, and of [e]times. Data that become a bell after the log are called [f]log-normal."],
      draw: (s) => {
        const u = s.rng(12), D = Array.from({ length: 2000 }, () => 30 * Math.exp(0.7 * u.g())), o = (n) => n.out("2-0.1"), P = s.plane({ x: [0, 260], y: [0, 0.32], box: [260, 180, 1400, 600], step: [50, 0], ticks: true, grid: false, bare: true, size: 50, names: ["income, in thousands", ""], nx: -230 }).in(0.1); P.out("2-0.1"); o(s.ln([[230, 780], [1690, 780]], "k", 5).in(0.1)); o(s.hist(P, D, s.track(100, [0.4, 2.6, 2000]), { from: 0, w: 10, bins: 26, c: "o" }).in(0.2)); const m = D.reduce((a, b) => a + b) / 2000, md = [...D].sort((a, b) => a - b)[1000]; o(s.ln([[P.X(md), 200], [P.X(md), 780]], "e", 6, { dash: "14 12" }).in("a+0.6")); o(s.t(P.X(md) - 16, 160, `median ${md.toFixed(0)}`, 54, { c: "e" }).in("a+0.6")); o(s.ln([[P.X(m), 270], [P.X(m), 780]], "r", 6, { dash: "14 12" }).in("a+0.9")); o(s.t(P.X(m) + 20, 290, `mean ${m.toFixed(0)}`, 54, { c: "r", a: "l" }).in("a+0.9")); o(s.arr(P.X(120), 640, P.X(230), 640, "o", 10).in("a-0.8")); o(s.t(P.X(175), 580, "a long tail", 60, { c: "o" }).in("a-0.8"));
        const Q = s.plane({ x: [0.4, 2.6], y: [0, 0.16], box: [260, 180, 1400, 600], step: [0, 0], grid: false, bare: true }), lg = D.map(Math.log10), h = s.hist(Q, lg, s.track(200, ["2+0.4", 2.6, 2000]), { from: 0.4, w: 0.1, bins: 22, c: "e", hot: (x) => Math.abs(x - 1.477) < 0.304, hc: "b", hotAt: "d-1.2" }).in("2+0.2"); s.ln([[230, 780], [1690, 780]], "k", 5).in("2+0.2"); [5, 10, 20, 50, 100, 200].forEach((v) => { s.ln([[Q.X(Math.log10(v)), 780], [Q.X(Math.log10(v)), 800]], "k", 4).in("2+0.2"); s.t(Q.X(Math.log10(v)), 830, String(v), 50, { c: "q" }).in("2+0.2"); }); s.t(1480, 920, "income, log scale", 52).in("2+0.2"); s.t(1420, 260, "a hill", 80, { c: "e", i: true }).in("c-0.2"); s.t(480, 260, "about {b:68%}", 72).in("d-0.8"); s.t(760, 1000, "bell after the log: {o:log-normal}", 66).in("f-1.4");
      } },
    { name: "Growth becomes a line", say: [
      "Logs are also made for [z]growth. A video has a hundred views, and the number doubles every [a]day. On a normal axis you see nothing for a week, and then a [b]wall. The beginning is invisible.",
      "On a log axis, the same data are a straight [c]line. Every day is one step, always equally high, because every day means times [d]two.",
      "So a straight line on a log axis means: a steady rate in [e]percent. A steeper line means faster growth. And when the line bends [f]down, growth is slowing, although the total is still rising. On the normal axis, you would notice that much [g]later."],
      draw: (s) => {
        const v = (d) => (d <= 9 ? 100 * 2 ** d : 100 * 2 ** (9 + 3.2 * (1 - Math.exp(-(d - 9) / 3.2)))), top = v(14), day = s.track(0, ["a-0.6", 5, 9], ["f-1.4", 2.4, 14]), Xn = (x, d) => x + (d / 14) * 700; const P1 = (d) => [Xn(150, d), 800 - (v(d) / (top * 1.05)) * 560], P2 = (d) => [Xn(1070, d), 800 - ((Math.log10(v(d)) - 2) / 3.2) * 560];
        const mk = (P, c, m, x, w) => { s.ln([[x, 800], [x + 730, 800]], "k", 5).in(m); s.ln([[x, 800], [x, 220]], "k", 5).in(m); s.t(x + 365, 165, w, 68, { c }).in(m); s.t(x + 650, 850, "days", 50, { c: "q" }).in(m); const l = s.ln("", c, 9); l.kind = "fade"; l.p.removeAttribute("stroke-dasharray"); l.in(m, "fade"); l.draws.push(() => { let d = "M" + P(0).map((q) => q.toFixed(1)).join(" "); for (let t = 0.1; t <= day() + 0.001; t += 0.1) d += "L" + P(t).map((q) => q.toFixed(1)).join(" "); l.d(d); }); const dt = s.dot(0, 0, 18, c).in(m, "fade"); dt.fn((q) => { [q.x, q.y] = P(day()); }); };
        mk(P1, "o", 0.2, 150, "normal axis"); mk(P2, "e", "2+0.2", 1070, "log axis"); [2, 3, 4, 5].forEach((k) => { const y = 800 - ((k - 2) / 3.2) * 560; s.t(1050, y, (10 ** k).toLocaleString("en-US"), 42, { c: "q", a: "r" }).in("2+0.2"); s.ln([[1070, y], [1800, y]], "l", 3).in("2+0.2"); });
        s.num(960, 960, () => `day ${Math.round(day())}: {o:${Math.round(v(Math.round(day()))).toLocaleString("en-US")}} views`, 72).in(0.4).out("e-1.8"); s.t(960, 960, "straight line = a steady rate in percent", 72, { c: "e" }).in("e-1.4"); s.t(1500, 640, "same step\nevery day", 56, { c: "e", i: true }).in("d-0.8"); s.t(1665, 462, "bends: slowing down", 52, { c: "r" }).in("f+0.4");
      } },
    { name: "Four traps", say: [
      "Log scales have [z]traps. One. Look at the [a]labels first. One, ten, a hundred, with equal steps: that is a log axis. Many readers do not notice.",
      "Two. Large differences look [b]small. Ten thousand and twenty thousand are neighbours here. If it is your money, that is not a small [c]step.",
      "Three. There is no [d]zero. You can go down to one, to a tenth, to a hundredth, and you never arrive. So zeros in the data are a real problem. And negative numbers have no log at [e]all. Do not quietly throw these rows away.",
      "And four. Bars on a log axis make no [f]sense. A bar starts at zero, and here there is none. Use [g]dots."],
      draw: (s) => {
        const C = [[500, 330], [1420, 330], [500, 780], [1420, 780]], M = ["z", "2+0.1", "3+0.1", "4+0.1"], c = "bopr", T = ["read the labels", "big gaps look small", "no zero, no negatives", "no bars, use dots"]; C.forEach(([x, y], i) => { s.box(x, y, 860, 420, "l", { fill: "w", r: 28, sw: 4 }).in(M[i], "fade"); s.t(x, y - 150, `${i + 1}. ${T[i]}`, 62, { c: c[i] }).in(M[i]); });
        s.ln([[160, 370], [840, 370]], "k", 5).in("a-0.6"); ["1", "10", "100", "1,000"].forEach((w, k) => { s.ln([[190 + k * 206, 355], [190 + k * 206, 385]], "k", 4).in("a-0.6"); s.t(190 + k * 206, 430, w, 54, { c: "b" }).in(`a+${(0.6 + k * 0.4).toFixed(1)}`); });
        const X = (v) => 1100 + (Math.log10(v) - 2) * 210; s.ln([[1080, 370], [1760, 370]], "k", 5).in("2+0.2"); [100, 1000, 10000, 100000].forEach((v) => { s.ln([[X(v), 355], [X(v), 385]], "k", 4).in("2+0.2"); s.t(X(v), 430, v.toLocaleString("en-US"), 44, { c: "q" }).in("2+0.2"); }); s.dot(X(10000), 370, 20, "o").in("b+0.6"); s.dot(X(20000), 370, 20, "o").in("b+1.4"); s.t(X(14142), 300, "10,000 more", 54, { c: "o" }).in("c-0.8");
        const Z = (k) => 800 - k * 170; s.ln([[90, 820], [900, 820]], "k", 5).in("d-0.6"); ["10", "1", "0.1", "0.01"].forEach((w, k) => { s.ln([[Z(k), 805], [Z(k), 835]], "k", 4).in("d-0.6"); s.t(Z(k), 880, w, 50, { c: "q" }).in(k ? `d+${(k * 0.7).toFixed(1)}` : "d-0.6"); }); s.arr(230, 760, 110, 760, "p", 10).in("d+2.8"); s.t(240, 715, "never arrives", 48, { c: "p", i: true }).in("d+2.8"); s.t(640, 735, "log(−5) = ?", 58, { c: "r" }).in("e-1.4");
        s.ln([[1100, 940], [1740, 940]], "k", 5).in("f-0.8"); [[1210, 110], [1420, 170], [1630, 210]].forEach(([x, h], k) => { s.box(x, 940 - h / 2, 90, h, "r", { fill: "r", o: 0.6, sw: 0, r: 4 }).in("f-0.6", "fade").out("g-0.6"); s.dot(x, 940 - h, 22, "e").in("g-0.4"); }); s.ln([[1150, 720], [1690, 950]], "r", 12).in("f+0.2").out("g-0.6");
      } },
    { name: "Logs, percent and averages", say: [
      "Two useful links to [z]finish. First, small steps in the natural logarithm are almost [a]percent. The log of one point zero five is zero point zero four [b]nine. So a difference of zero point zero five in logs means about five percent. For large steps, that breaks [c]down.",
      "Second, take the logs, average them, and go [d]back. What do you get? The geometric [e]mean from the last lesson. For two and eight, in powers of two: the logs are one and three, their average is two, and two squared is [f]four.",
      "So after a log, think in factors, and not in [g]differences. A change of one on this scale is a multiplication. If you remember that, the log scale is one of the best friends that a data analyst can have."],
      draw: (s) => {
        const o = (n) => n.out("2-0.1"); [["1.01", "0.010", "+1%", 1], ["1.05", "0.049", "+5%", 2], ["1.20", "0.182", "+20%", 3], ["2.00", "0.693", "+100%", 4]].forEach(([x, l, p], i) => { const y = 350 + i * 145, m = [ "a-0.4", "b-2", "c-1.4", "c-0.8"][i]; o(s.t(560, y, `$\\ln(${x})$`, 80).in(m)); o(s.t(960, y, l, 84, { c: i < 2 ? "e" : "r" }).in(m)); o(s.t(1360, y, p, 80, { c: "q" }).in(m)); }); o(s.t(960, 215, "natural log", 60, { c: "q" }).in("a-1.4")); o(s.t(1360, 215, "change", 60, { c: "q" }).in("a-1.4")); o(s.ln([[380, 265], [1540, 265]], "k", 5).in("a-1.4")); o(s.t(960, 930, "small steps: log difference ≈ percent", 66, { i: true }).in("b+3"));
        const X = (k) => 460 + k * 250, y = 520; s.ln([[430, y], [1490, y]], "k", 5).in("2+0.2"); [0, 1, 2, 3, 4].forEach((k) => { s.ln([[X(k), y - 15], [X(k), y + 15]], "k", 4).in("2+0.2"); s.t(X(k), y + 65, String(2 ** k), 70).in("2+0.2"); s.t(X(k), y - 75, `$\\log_2=${k}$`, 50, { c: "p" }).in("2+0.6"); }); s.dot(X(1), y, 26, "b").in("d-0.6"); s.dot(X(3), y, 26, "b").in("d-0.4"); s.bend(X(1), y - 125, X(2) - 10, y - 125, -60, "b", 7).in("e+3"); s.bend(X(3), y - 125, X(2) + 10, y - 125, 60, "b", 7).in("e+3"); s.dot(X(2), y, 30, "o").in("f-1.8"); s.f(960, 780, R`2^{(1+3)/2}=2^2=4=\sqrt{2\cdot 8}`, 100).in("f-0.8"); s.t(960, 960, "after a log, think in {o:factors}", 80).in("g-1.8");
      } },
  ],
  turn: [
    ["One. On a log axis with base ten, how many steps are there from ten to one hundred thousand?", "Log axis, base 10. How many steps from 10 to 100,000?", "One: four. Ten, a hundred, a thousand, ten thousand, a hundred thousand.", "4 steps, each times 10"],
    ["Two. A curve is a straight line on a log axis, and rises. What is constant?", "A rising straight line on a log axis. What is constant?", "Two: the growth rate in percent. Every step in time multiplies by the same factor.", "The growth rate in percent"],
    ["Three. Your data contain zeros, and a program warns about a log. Why?", "Your data contain zeros, and a program warns about a log. Why?", "Three: there is no log of zero. Find out what the zeros mean, before you do anything.", "Zero has no log: ask what the zeros mean"],
  ],
  keep: ["On a log scale, equal steps mean equal factors.", "On a log scale,\n{o:equal steps} mean {e:equal factors}"],
});
