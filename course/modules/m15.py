"""Module 15, Neighbours, trees and ensembles: words and pictures of its five lessons."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parents[1]), str(Path(__file__).parent)]
from build import *
from drawing import *

ESL = "Hastie, Tibshirani and Friedman, The Elements of Statistical Learning (free PDF): https://hastie.su.domains/ElemStatLearn/"
ISL = "James et al., An Introduction to Statistical Learning (free PDF): https://www.statlearning.com/"

script("15.1-nearest-neighbours-and-kde", title="Nearest neighbours and kernel density", yt="k-Nearest Neighbours and Kernel Density Estimation | ML Math 15.1",
 about="Two methods with no training at all. To label a new point, look at the points nearest to it and let them vote. To estimate a density, put a small bump on every point and add the bumps up. In both, one number decides how smooth the answer is.",
 learn=["How k-nearest neighbours makes a prediction", "What a small or a large k does to the boundary", "How kernel density estimation turns points into a smooth curve", "What the bandwidth does"],
 refs=[ESL + " (chapters 2.3, 6.6 and 13)", ISL + " (section 2.2)", "Yen-Chi Chen, A Tutorial on Kernel Density Estimation and Recent Advances: https://arxiv.org/abs/1704.03924"], tags=["k nearest neighbors", "KNN", "kernel density estimation", "bandwidth"],
 lines=[
 ("new","Red points and blue points. Now a new point arrives, with no colour. Which one should it get?",.6,"Ask the neighbours"),
 ("ask","Grow a circle around it until it holds five points. Three are red and two are blue, so we say red.",1),
 ("name","That is the whole method. It is called k nearest neighbours, and here k is five.",.9),
 ("one","Colour every place on the map this way. With k equal to one, the map has little islands around single points. It trusts every accident.",1,"Choosing k"),
 ("many","With k equal to fifteen, the border is smooth. Make k too large, though, and every place gets the more common colour.",1.1),
 ("dens","The same idea can answer another question. Where do points tend to fall?",.6,"From points to density"),
 ("bump","Put a small bump on every point, and add them all up. This is a kernel density estimate.",1.4),
 ("width","The width of the bumps matters. Too narrow, and you see every point. Too wide, and the two groups melt into one.",1.4,"The bandwidth"),
 ("high","Both methods need neighbours that are close. With hundreds of features, almost every point is far away, and they struggle.",.9),
 ("quiz","Your turn. Ten nearest neighbours, and eight of them are blue. How likely is blue?",4.5,"Your turn"),
 ("answer","Eight out of ten. The share of the votes is the estimate.",.9),
 ("end","Look near you, and choose with care how far to look.",1)])
script("15.2-decision-trees", title="Decision trees", yt="Decision Trees: Entropy, Gini and Splits | ML Math 15.2",
 about="A decision tree is a game of twenty questions. Each question cuts the data in two, and a good question leaves two purer groups. This lesson measures purity with Gini and entropy on ten points, picks the best cut, and shows how a tree can grow too far.",
 learn=["How a tree cuts the space into boxes", "How Gini impurity is computed", "How entropy measures the same thing in bits", "Why trees overfit, and what to do about it"],
 refs=[ESL + " (section 9.2)", ISL + " (chapter 8)", "scikit-learn, Decision Trees, mathematical formulation: https://scikit-learn.org/stable/modules/tree.html"], tags=["decision tree", "Gini impurity", "entropy", "information gain"],
 lines=[
 ("pts","Ten points, five red and five blue. We want to tell them apart with simple yes or no questions.",.6,"Yes or no questions"),
 ("cut","Is x less than four? That question is a straight cut. On the left, four points, all red. On the right, one red and five blue.",1.1),
 ("tree","Ask again on the right. Is y more than seven? Now every box has one colour. The questions form a tree.",1.1),
 ("good","How does the tree find a good question? It tries every cut, and measures how mixed the two sides are.",.9,"Measuring the mix"),
 ("gini","Draw two points at random from a box, putting the first one back. Gini is the chance that their colours differ. Half and half gives one half. A pure box gives zero.",1.1,"Gini impurity"),
 ("score","After our cut, the left side scores zero, and the right side nought point two eight. Weighted by their size, that is nought point one seven, down from one half.",1.2),
 ("ent","Entropy does the same job in bits. It is one for half and half, and zero for a pure box. The two curves almost always agree.",1.1,"Entropy"),
 ("deep","A tree can keep cutting until every point has its own box. Then it learns the noise, and draws strange thin strips.",1.1,"Growing too far"),
 ("stop","So we stop early, or prune the branches that do not help on new data.",.9),
 ("quiz","Your turn. A box has three red points and one blue. What is its Gini?",5,"Your turn"),
 ("answer","One, minus nine sixteenths, minus one sixteenth. That is three eighths.",1),
 ("end","A good question leaves two groups that are less mixed.",1)])
script("15.3-bagging-and-random-forests", title="Bagging and random forests", yt="Random Forests: Why Averaging Trees Works | ML Math 15.3",
 about="One deep tree is jumpy: change the data a little, and it changes a lot. Average many such trees and the jumps cancel. This lesson shows the bootstrap, the averaging, and the formula that explains why a random forest hides features from its own trees.",
 learn=["What bootstrap sampling is", "Why averaging lowers variance", "Why correlated trees limit the gain", "What makes a random forest random"],
 refs=["Leo Breiman, Bagging Predictors: https://link.springer.com/article/10.1007/BF00058655", "Leo Breiman, Random Forests: https://link.springer.com/article/10.1023/A:1010933404324", ESL + " (chapters 8.7 and 15)"], tags=["random forest", "bagging", "bootstrap", "variance reduction"],
 lines=[
 ("one","This is a deep tree fitted to noisy points. It chases every one of them.",.6,"One jumpy tree"),
 ("other","Draw a slightly different set of points, and you get a very different tree. It has high variance.",1),
 ("boot","We have only one data set. So make new ones from it. Draw points at random, and put each one back before the next draw.",.9,"The bootstrap"),
 ("twice","Some points come up twice, and some not at all. On average, about sixty three percent of the points get in.",1),
 ("avg","Fit one deep tree to each new set. Then average them all. The jumps cancel, and the trend stays. This is bagging.",1.6,"Averaging"),
 ("var","How much does it help? If the trees were independent, a hundred of them would have one hundredth of the variance.",.9,"The variance formula"),
 ("corr","But they come from the same data, so they agree with each other. Call that correlation rho. Then part of the variance never averages out.",1.1),
 ("forest","So make the trees less alike. At every cut, let the tree look at only a few features, chosen at random. That is a random forest.",1.2,"Random forests"),
 ("free","And the points a tree did not see make a free test set for it.",.9),
 ("quiz","Your turn. Each tree has variance one, and the correlation is nought point two. With endless trees, what variance is left?",4.5,"Your turn"),
 ("answer","Nought point two. The second part goes to zero, the first one stays.",1),
 ("end","Average many trees, and keep them different.",1)])
script("15.4-adaboost", title="AdaBoost", yt="AdaBoost and the Exponential Loss | ML Math 15.4",
 about="Can many weak rules make one strong rule? AdaBoost says yes. After each round it turns up the weight of the points it got wrong, so the next rule must care about them. This lesson runs three rounds on ten points, and shows the loss that hides behind the recipe.",
 learn=["What a weak learner is", "How AdaBoost changes the weights of the points", "How much each rule gets to say", "Why this is the exponential loss"],
 refs=["Robert Schapire, Explaining AdaBoost: http://rob.schapire.net/papers/explaining-adaboost.pdf", "Friedman, Hastie and Tibshirani, Additive Logistic Regression, a Statistical View of Boosting: https://projecteuclid.org/journals/annals-of-statistics/volume-28/issue-2/Additive-logistic-regression--a-statistical-view-of-boosting-With/10.1214/aos/1016218223.full", ESL + " (chapter 10)"], tags=["AdaBoost", "boosting", "exponential loss", "weak learner"],
 lines=[
 ("weak","Ten points. And one very weak kind of rule: a single straight cut, with red on one side and blue on the other.",.6,"Weak rules"),
 ("first","The best single cut gets seven right and three wrong. No single cut can do better here.",1,"Round one"),
 ("heavy","So make the three mistakes heavier, and the others lighter. Now the next rule must care about them.",1.1),
 ("second","The best cut for the new weights gets those three right. It makes other mistakes. Make those heavier.",1.1,"Round two"),
 ("third","A third cut, this time across. Now we have three weak rules.",1,"Round three"),
 ("say","Each rule gets a say. The smaller its weighted error, the larger its say.",.8,"How much each one says"),
 ("vote","Let them vote with these weights, and all ten points come out right. None of the rules could do that alone.",1.3),
 ("loss","Behind this recipe is one loss. The margin is positive when the vote is right. The loss is e to the minus margin.",.9,"The exponential loss"),
 ("grow","It grows very fast for bad mistakes. So AdaBoost works hard on them, and wrong labels can hurt it.",1.1),
 ("quiz","Your turn. A rule is wrong exactly half of the time. How much does it get to say?",4.5,"Your turn"),
 ("answer","Nothing. The logarithm of one is zero. It is a coin flip.",1),
 ("end","Each new rule works on what the others got wrong.",1)])
script("15.5-gradient-boosting", title="Gradient boosting", yt="Gradient Boosting: Gradient Descent in Function Space | ML Math 15.5",
 about="Start with a poor guess and fix it, one small tree at a time. Each tree is fitted to what is still wrong. This lesson shows that what is still wrong is exactly a negative gradient, so boosting is gradient descent where every step is a tree.",
 learn=["How trees are fitted to residuals", "Why a residual is a negative gradient", "What function space means", "Why the learning rate is small, and when to stop"],
 refs=["Jerome Friedman, Greedy Function Approximation, a Gradient Boosting Machine: https://projecteuclid.org/journals/annals-of-statistics/volume-29/issue-5/Greedy-function-approximation-A-gradient-boosting-machine/10.1214/aos/1013203451.full", "Chen and Guestrin, XGBoost, a Scalable Tree Boosting System: https://arxiv.org/abs/1603.02754", ESL + " (chapter 10)"], tags=["gradient boosting", "XGBoost", "residuals", "function space"],
 lines=[
 ("flat","Start with the simplest guess there is, one flat line at the average.",.6,"A poor first guess"),
 ("resid","The gaps between the points and the line are the residuals. They are everything we still get wrong.",1),
 ("fit","Fit a small tree to the residuals. Then add a part of it to the guess.",1.1,"Fit what is left"),
 ("again","The gaps shrink. Fit another small tree to the new gaps, and add a part of that. Then again, and again.",2.4),
 ("why","Why does this have gradient in its name? Take the squared loss at one point, and ask how to change the prediction.",.9,"Where the gradient is"),
 ("neg","The slope is the prediction minus the target. So the downhill direction is the residual itself.",1.2),
 ("space","Think of all the predictions together, one axis for each point. The model is one place in that space, and every tree is a step downhill.",1.4,"Function space"),
 ("other","Change the loss, and only the gradient changes. The same recipe can rank, classify, or predict a median.",1),
 ("rate","Take small steps, and watch the error on new data. When that error turns up, stop.",1.4,"When to stop"),
 ("quiz","Your turn. The target is ten, the guess is six, and the tree predicts the gap exactly. With learning rate one tenth, what is the new guess?",5,"Your turn"),
 ("answer","The gap is four, and a tenth of it is nought point four. So six point four.",1),
 ("end","Boosting is gradient descent, and every step is a small tree.",1)])

# Small trees, grown on the spot. `tree` fits steps to pairs (x, y); `boxes` cuts
# a square into boxes by Gini, for points [x, y, colour].
TREES = KIT + r'''
const mean = (a) => a.reduce((s, v) => s + v, 0) / a.length;
const tree = (pts, depth, leaf = 1) => {
  const m = mean(pts.map((p) => p[1])), sse = (a) => { const c = mean(a.map((p) => p[1])); return a.reduce((s, p) => s + (p[1] - c) ** 2, 0); };
  if (depth === 0 || pts.length < 2 * leaf) return () => m;
  const s = [...pts].sort((a, b) => a[0] - b[0]); let best = [sse(s) - 1e-9, -1];
  for (let i = leaf; i <= s.length - leaf; i++) if (s[i][0] > s[i - 1][0]) { const e = sse(s.slice(0, i)) + sse(s.slice(i)); if (e < best[0]) best = [e, i]; }
  if (best[1] < 0) return () => m;
  const i = best[1], c = (s[i][0] + s[i - 1][0]) / 2, L = tree(s.slice(0, i), depth - 1, leaf), H = tree(s.slice(i), depth - 1, leaf); return (x) => (x < c ? L(x) : H(x));
};
const gini = (a) => { if (!a.length) return 0; const p = mean(a.map((q) => q[2])); return 2 * p * (1 - p); };
const boxes = (pts, depth, b = [0, 10, 0, 10]) => {
  const own = [{ b, c: mean(pts.map((p) => p[2])) >= 0.5 ? 1 : 0 }]; if (depth === 0 || gini(pts) === 0) return own;
  let best = [1e9]; for (const k of [0, 1]) { const v = pts.map((p) => p[k]).sort((a, b) => a - b); for (let i = 1; i < v.length; i++) { const c = (v[i] + v[i - 1]) / 2, L = pts.filter((p) => p[k] < c), H = pts.filter((p) => p[k] >= c); if (!L.length || !H.length) continue; const g = L.length * gini(L) + H.length * gini(H); if (g < best[0] - 1e-9) best = [g, k, c, L, H]; } }
  if (best.length < 2) return own; const [, k, c, L, H] = best, bl = [...b], bh = [...b]; bl[2 * k + 1] = c; bh[2 * k] = c; return [...boxes(L, depth - 1, bl), ...boxes(H, depth - 1, bh)];
};
const tint = (P, list, parent) => list.map(({ b: [x0, x1, y0, y1], c }) => add("rect", { x: P.X(x0), y: P.Y(y1), width: P.X(x1) - P.X(x0), height: P.Y(y0) - P.Y(y1), fill: c ? RED : BLUE, "fill-opacity": 0.22, stroke: INK, "stroke-width": 3 }, parent));
const wave = (x) => 2.2 * Math.sin(0.72 * x) + 0.12 * x;
'''
frame = r'''add("rect", { x: 95, y: 75, width: 930, height: 930, fill: "none", stroke: "#b9ad93", "stroke-width": 4 }, A);'''

# ---------------------------------------------------------------- 15.1
page("15.1-nearest-neighbours-and-kde", "Nearest neighbours and kernels", "ask-0.3",
 d(330,"say","3 red, 2 blue","ask:three","name-0.3") + d(450,"say",red("so: red"),"ask:say","name-0.3")
 + d(330,"say","k nearest neighbours","name:called","one-0.3") + d(450,"eq",f"{i_('k')} = 5","name:five","one-0.3")
 + d(330,"eq",f"{i_('k')} = 1","one:one","many-0.3") + d(480,"say","it trusts every accident","one:accident-0.8","many-0.3")
 + d(330,"eq",f"{i_('k')} = 15","many","dens-0.3") + d(480,"say","a smooth border","many:smooth","dens-0.3") + d(620,"mid q","too large: one colour everywhere","many:large","dens-0.3")
 + d(330,"say","a bump on each point","bump","width-0.3") + d(450,"say",red("then the sum"),"bump:add","width-0.3") + d(600,"mid q","a kernel density estimate","bump:kernel","width-0.3")
 + d(330,"say","the bandwidth","width","high-0.3") + d(450,"mid","too narrow: every point","width:narrow","high-0.3") + d(530,"mid","too wide: one lump","width:wide","high-0.3")
 + d(330,"say","many features: nobody is near","high:hundreds","quiz-0.4"),
 [(400,"say","10 neighbours, 8 of them blue")], [(640,"eq",frac("8","10")+" = 0.8","answer")],
 "Look near you, and choose how far to look", "15.2 Decision trees", TREES + r'''
const A = add("g", {}), P = plain({ x: [0, 10], y: [0, 10], parent: A }), D = dice(7), pts = [];
for (let i = 0; i < 44; i++) { const c = i % 2, m = c ? [6.4, 6.2] : [3.6, 3.9]; let q, k = 0; do { q = [m[0] + 1.75 * D.n(), m[1] + 1.75 * D.n()]; k++; } while (k < 200 && (q[0] < 0.5 || q[0] > 9.5 || q[1] < 0.5 || q[1] > 9.5 || pts.some((p) => Math.hypot(p[0] - q[0], p[1] - q[1]) < 0.62))); pts.push([...q, c]); }
const near = (x, y, k) => pts.map((p, i) => [Math.hypot(p[0] - x, p[1] - y), i]).sort((a, b) => a[0] - b[0]).slice(0, k).map((v) => v[1]), votes = (x, y, k) => near(x, y, k).reduce((s, i) => s + (pts[i][2] ? -1 : 1), 0);
// The map for one k: runs of equal colour in a fine grid.
const paint = (k) => { const n = 93, h = 10 / n, d = ["", ""]; for (let j = 0; j < n; j++) { let s = 0, c = null; for (let i = 0; i <= n; i++) { const v = i === n ? null : votes((i + 0.5) * h, (j + 0.5) * h, k) > 0 ? 0 : 1; if (v !== c) { if (c !== null) d[c] += `M${P.X(s * h).toFixed(1)} ${P.Y((j + 1) * h).toFixed(1)}H${P.X(i * h).toFixed(1)}V${(P.Y(j * h) + 0.6).toFixed(1)}H${P.X(s * h).toFixed(1)}Z`; s = i; c = v; } } } const g = add("g", { "fill-opacity": 0.24 }, A); add("path", { d: d[0], fill: RED }, g); add("path", { d: d[1], fill: BLUE }, g); return g; };
const maps = [1, 15].map(paint); ''' + frame + r'''
const Q0 = [5.2, 4.6], five = near(...Q0, 5), ties = five.map(() => pen(GOLD, 7, A)), ring = add("circle", { cx: P.X(Q0[0]), cy: P.Y(Q0[1]), fill: GOLD, "fill-opacity": 0.13, stroke: GOLD, "stroke-width": 7 }, A), dots = pts.map((p) => put(disc(p[2] ? BLUE : RED, 17, A), [P.X(p[0]), P.Y(p[1])])), nw = put(disc(INK, 30, A), [P.X(Q0[0]), P.Y(Q0[1])]), qm = word(P.X(Q0[0]), P.Y(Q0[1]) + 16, "?", "sm on", A);
const B = add("g", {}), xs = [1.1, 1.7, 2.1, 2.4, 2.9, 3.3, 4.2, 6.3, 6.9, 7.2, 7.5, 8.4], Z = plain({ x: [0, 10], y: [0, 0.4], box: [95, 90, 930, 800], parent: B }), bumps = xs.map(() => pen(BLUE, 5, B)), total = pen(RED, 11, B); add("line", { x1: 85, x2: 1035, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, B); xs.forEach((x) => put(disc(INK, 15, B), [Z.X(x), 935]));
const N = (x, m, h) => Math.exp(-((x - m) ** 2) / 2 / h / h) / h / 2.5066;
// How near is the nearest of a hundred random points, next to the average one?
const C = add("g", {}), U = dice(5), dims = [1, 2, 10, 100, 1000], ratio = dims.map((d) => { let s = 0; for (let r = 0; r < 6; r++) { const q = Array.from({ length: d }, () => U.u()), e = Array.from({ length: 100 }, () => Math.sqrt(q.reduce((a, v) => a + (v - U.u()) ** 2, 0))); s += Math.min(...e) / mean(e) / 6; } return s; });
const bars = ratio.map((v, i) => { word(205 + i * 178, 960, dims[i], "sm q", C); return [add("rect", { x: 145 + i * 178, width: 120, rx: 8, fill: RED }, C), word(205 + i * 178, 0, v.toFixed(2), "sm", C), v]; }); add("line", { x1: 105, x2: 1015, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, C); word(560, 1035, "number of features", "sm q", C); word(105, 100, "nearest distance ÷ average distance", "sm", C, "start");
const E = add("g", {}), ten = Array.from({ length: 10 }, (_, i) => put(disc(i === 3 || i === 7 ? RED : BLUE, 60, E), [200 + (i % 5) * 180, 440 + Math.floor(i / 5) * 200]));
lesson((t) => {
  set(A, { o: 1 - go("dens-0.3", 0.3) }); dots.forEach((e, i) => set(e, { o: go(0.1 + 0.012 * i, 0.3) })); const k = go("ask", 1.6); set(ring, { r: 93 * 1.35 * k, o: k > 0 ? 1 - go("one-0.2", 0.3) : 0 });
  five.forEach((j, i) => { const v = go("ask:five+" + (0.12 * i).toFixed(2), 0.4); set(ties[i], { d: `M${P.X(Q0[0])} ${P.Y(Q0[1])}L${P.X(Q0[0] + (pts[j][0] - Q0[0]) * v)} ${P.Y(Q0[1] + (pts[j][1] - Q0[1]) * v)}`, o: v > 0 ? 1 - go("one-0.2", 0.3) : 0 }); });
  set(nw, { o: go("new:new", 0.3) * (1 - go("one-0.2", 0.3)), fill: go("ask:red#2", 0.3) > 0.5 ? RED : INK }); set(qm, { o: show("new:new", "ask:red#2") * 1 }); pulse(nw, "new:arrives", "new:one", "ask:red#2", "name:method", "name:nearest");
  five.forEach((j, i) => pulse(dots[j], ["ask:three", "ask:blue"][pts[j][2]], "name:neighbours")); set(maps[0], { o: show("one:map-0.3", "many-0.1", 0.7) }); set(maps[1], { o: go("many", 0.7) });
  set(B, { o: show("dens-0.1", "high-0.3") }); const h = track(0.5, ["width:narrow-0.3", 1.2, 0.13], ["width:wide-0.4", 1.4, 1.9]), n = xs.length; bumps.forEach((e, i) => { const v = go("bump+" + (0.14 * i).toFixed(2), 0.5); e.setAttribute("d", Z.path((x) => (N(x, xs[i], h) / n) * v, 0, 10, 220)); set(e, { o: v ? 0.55 : 0 }); });
  const s = line("bump:add", 1.8) * 10; total.setAttribute("d", Z.path((x) => xs.reduce((a, m) => a + N(x, m, h), 0) / n, 0, s, 320)); set(total, { o: s > 0 ? 1 : 0 });
  set(C, { o: show("high-0.1", "quiz-0.4") }); bars.forEach(([e, w, v], i) => { const g = go(i < 2 ? "high:neighbours+" + 0.4 * i : "high:hundreds+" + 0.4 * (i - 2), 0.9); set(e, { y: 900 - 720 * v * g, height: 720 * v * g }); set(w, { y: 880 - 720 * v * g, o: g }); });
  set(E, { o: go("quiz", 0.4) }); ten.forEach((e, i) => { set(e, { o: go("quiz:ten+" + (0.08 * i).toFixed(2), 0.3) }); if (i !== 3 && i !== 7) pulse(e, "answer:eight+" + (0.05 * i).toFixed(2)); });
});''')

# ---------------------------------------------------------------- 15.2
page("15.2-decision-trees", "Decision trees", "cut-0.3",
 d(330,"say","which cut leaves the least mixed sides?","good","gini-0.3")
 + d(330,"say","Gini: do two draws differ?","gini","score-0.3") + d(530,"eq",f"1 − {i_('p')}{sq} − {i_('q')}{sq}","gini:chance","score-0.3")
 + d(330,"mid","before the cut: 0.5","score","ent-0.3") + d(420,"mid","after the cut:","score:weighted","ent-0.3") + d(510,"eq",f"{frac('4','10')} × 0 + {frac('6','10')} × 0.28","score:weighted","ent-0.3","font-size:70px") + d(680,"eq","= 0.17","score:nought#2","ent-0.3")
 + d(330,"say",blue("entropy, in bits"),"ent","deep-0.3") + d(450,"eq",f"−{i_('p')} log {i_('p')} − {i_('q')} log {i_('q')}","ent:bits","deep-0.3","font-size:72px")
 + d(330,"say","a box for every point","deep","stop-0.3") + d(450,"mid q","it has learned the noise","deep:noise","stop-0.3")
 + d(330,"say","stop early, or prune","stop","quiz-0.4"),
 [(400,"say","3 red and 1 blue")], [(620,"eq",f"1 − {frac('9','16')} − {frac('1','16')}","answer:one"), (800,"eq",f"= {frac('3','8')}","answer:three")],
 "Ask what leaves two less mixed groups", "15.3 Bagging and random forests", TREES + r'''
const A = add("g", {}), P = plain({ x: [0, 10], y: [0, 10], parent: A }), pts = [[1.1, 2.6, 1], [1.9, 6.6, 1], [2.7, 4.3, 1], [3.2, 8.4, 1], [7, 8.6, 1], [4.9, 5.6, 0], [6.3, 2.2, 0], [7.4, 5.9, 0], [8.6, 3.4, 0], [8.2, 6.3, 0]];
const box = [[0, 4, 0, 10, 1], [4, 10, 0, 10, 0], [4, 10, 7.5, 10, 1]].map(([a, b, c, d, r]) => add("rect", { x: P.X(a), y: P.Y(d), width: P.X(b) - P.X(a), height: P.Y(c) - P.Y(d), fill: r ? RED : BLUE }, A)); ''' + frame + r'''
word(P.X(4) + 0, P.Y(0) + 56, "4", "sm q", A); word(P.X(0) - 34, P.Y(7) + 16, "7", "sm q", A); const w1 = word(P.X(9.7), P.Y(0) + 56, "x", "q", A); w1.setAttribute("font-style", "italic"); word(P.X(0) - 34, P.Y(9.6), "y", "q", A).setAttribute("font-style", "italic");
const c1 = pen(INK, 11, A), c2 = pen(INK, 11, A), sw = pen(GOLD, 9, A), dots = pts.map((p) => put(disc(p[2] ? RED : BLUE, 26, A), [P.X(p[0]), P.Y(p[1])])), sv = [word(P.X(2), P.Y(0.45), "0", "", A), word(P.X(7), P.Y(0.45), "0.28", "", A)];
// The tree itself, in the right column.
const T = add("g", {}), box2 = (x, y, s, col, w = 210) => { const g = add("g", {}, T); add("rect", { x: x - w / 2, y: y - 50, width: w, height: 100, rx: 18, fill: col }, g); word(x, y + 18, s, "on", g); return g; }, wire = (x1, y1, x2, y2, s, dx) => { const g = add("g", {}, T); add("line", { x1, y1, x2, y2, stroke: INK, "stroke-width": 6 }, g); word((x1 + x2) / 2 + dx, (y1 + y2) / 2 + 8, s, "sm q", g); return g; };
const tr = [["cut:x", wire(1440, 350, 1290, 500, "yes", -70)], ["cut:x", wire(1440, 350, 1590, 500, "no", 60)], ["tree:y", wire(1590, 550, 1470, 730, "yes", -66)], ["tree:y", wire(1590, 550, 1720, 730, "no", 60)], ["cut:x", box2(1440, 320, "x < 4 ?", INK, 260)], ["cut:red", box2(1270, 540, "red", RED)], ["tree:y", box2(1590, 540, "y > 7 ?", INK, 260)], ["tree:every", box2(1460, 770, "red", RED)], ["tree:every", box2(1730, 770, "blue", BLUE)]];
const G = add("g", {}), Z = plain({ x: [0, 1], y: [0, 1.08], box: [170, 110, 830, 800], parent: G }), cg = pen(RED, 11, G), ce = pen(BLUE, 9, G), gd = disc(INK, 24, G); add("path", { d: "M170 100V910H1010", fill: "none", stroke: INK, "stroke-width": 4 }, G); [["0", 0], ["½", 0.5], ["1", 1]].forEach(([s, v]) => { word(Z.X(v), 975, s, "sm q", G); word(135, Z.Y(v) + 15, s, "sm q", G); }); word(585, 1045, "share of red in the box", "sm q", G); const lg = word(Z.X(0.5), Z.Y(0.5) + 80, "Gini", "red", G), le = word(Z.X(0.5), Z.Y(1) + 80, "entropy", "blue", G);
const H = (p) => (p <= 0 || p >= 1 ? 0 : -p * Math.log2(p) - (1 - p) * Math.log2(1 - p));
// Noisy points: the truth is one slanted border, and a few points sit on the wrong side.
const N = add("g", {}), V = plain({ x: [0, 10], y: [0, 10], parent: N }), D = dice(12), many = []; for (let i = 0; i < 64; i++) { const x = 0.35 + 9.3 * ((i % 8) + 0.1 + 0.8 * D.u()) / 8, y = 0.35 + 9.3 * (Math.floor(i / 8) + 0.1 + 0.8 * D.u()) / 8; many.push([x, y, (x + 0.35 * y < 6.4 ? 1 : 0) ^ (D.u() < 0.1 ? 1 : 0)]); }
const grown = [1, 2, 3, 4, 5, 6, 9].map((k) => { const g = add("g", {}, N); tint(V, boxes(many, k), g); return g; }); many.forEach((p) => put(disc(p[2] ? RED : BLUE, 16, N), [V.X(p[0]), V.Y(p[1])]));
const Q = add("g", {}); add("rect", { x: 230, y: 230, width: 660, height: 620, rx: 20, fill: "none", stroke: INK, "stroke-width": 8 }, Q); const qs = [[400, 400, 1], [700, 440, 1], [430, 690, 1], [710, 700, 0]].map(([x, y, r]) => put(disc(r ? RED : BLUE, 60, Q), [x, y]));
lesson((t) => {
  set(A, { o: 1 - go("gini-0.3", 0.3) + show("score-0.1", "ent-0.3") }); dots.forEach((e, i) => set(e, { o: go(0.2 + 0.1 * i, 0.3) })); const sc = t > at("score-0.2"), hide = sc ? 0 : go("good-0.2", 0.3), a = go("cut:straight", 0.7), b = go("tree:y", 0.7);
  set(c1, { d: `M${P.X(4)} ${P.Y(10)}V${P.Y(10 - 10 * a)}`, o: a ? 1 - hide : 0 }); set(c2, { d: `M${P.X(4)} ${P.Y(7)}H${P.X(4 + 6 * b)}`, o: b && !sc ? 1 - hide : 0 }); box[2].setAttribute("y", P.Y(10)); box[2].setAttribute("height", P.Y(7) - P.Y(10));
  set(box[0], { "fill-opacity": 0.2 * go("cut:left") * (1 - hide) }); const lid = sc ? 0 : go("tree:every", 0.5); set(box[1], { y: P.Y(10 - 3 * lid), height: P.Y(0) - P.Y(10 - 3 * lid), "fill-opacity": 0.2 * go("cut:right") * (1 - hide) }); set(box[2], { "fill-opacity": sc ? 0 : 0.2 * lid * (1 - hide) }); sv.forEach((e, i) => set(e, { o: sc ? go(i ? "score:right" : "score:left") : 0 }));
  const s = 0.6 + 8.8 * line("good:tries-0.3", 3) , back = track(s, ["good:mixed-0.2", 0.9, 4]); set(sw, { d: `M${P.X(back)} ${P.Y(0)}V${P.Y(10)}`, o: show("good:tries-0.4", "gini-0.3") }); pulse(dots[4], "cut:one", "tree:again"); [0, 1, 2, 3].forEach((i) => pulse(dots[i], "cut:four#2"));
  set(T, { o: 1 - go("good-0.3", 0.3) }); tr.forEach(([m, e]) => set(e, { o: go(m, 0.4) }));
  set(G, { o: show("gini-0.1", "score-0.3") + show("ent-0.1", "deep-0.3") }); const k = line("gini:draw", 2.4); cg.setAttribute("d", Z.path((p) => 2 * p * (1 - p), 0, k)); ce.setAttribute("d", Z.path(H, 0, line("ent:entropy", 1.6), 200)); set(lg, { o: go("gini:chance") }); set(le, { o: go("ent:bits") });
  const u = t > at("ent-0.2") ? track(0.5, ["ent:zero-0.3", 1, 1]) : track(0.12, ["gini:half-0.3", 0.8, 0.5], ["gini:pure-0.2", 1, 1]), f = t > at("ent-0.2") ? H(u) : 2 * u * (1 - u); put(gd, [Z.X(u), Z.Y(f)], t > at("ent-0.2") ? go("ent:one", 0.3) : go("gini:chance", 0.3));
  set(N, { o: show("deep-0.1", "quiz-0.4") }); const n = t > at("stop-0.1") ? 1 : Math.min(6, Math.floor(6.99 * line("deep:cutting-0.3", 4.2))); grown.forEach((g, i) => set(g, { o: i === n ? 1 : 0 }));
  set(Q, { o: go("quiz", 0.4) }); qs.forEach((e, i) => { set(e, { o: go("quiz:three+" + 0.15 * i, 0.3) }); pulse(e, "answer:one"); });
});''')

# ---------------------------------------------------------------- 15.3
page("15.3-bagging-and-random-forests", "Bagging and random forests", "other-0.3",
 d(330,"say",red("one set of points"),"other","boot-0.3") + d(450,"say",blue("another set"),"other:different","boot-0.3") + d(600,"mid q","high variance","other:variance-0.4","boot-0.3")
 + d(330,"say","draw, and put it back","boot:draw","avg-0.3") + d(530,"mid","about 63% get in","twice:sixty","avg-0.3") + d(620,"mid q",f"1 − 1/{i_('e')}","twice:percent","avg-0.3")
 + d(330,"say","average the trees","avg:average","var-0.3") + d(450,"mid q","bagging","avg:bagging","var-0.3") + d(600,"say","<span id='nt'>1 tree</span>","avg:fit","var-0.3")
 + d(330,"mid","independent trees","var:independent","corr-0.3") + d(420,"eq",frac("σ"+sq,"B"),"var:hundred","corr-0.3")
 + d(330,"mid","correlated trees","corr","free-0.3") + d(420,"eq",f"{red('ρσ'+sq)} + {frac('1 − ρ','B')} σ{sq}","corr:rho","free-0.3","font-size:86px") + d(640,"mid q","B is the number of trees","corr:part","forest-0.3")
 + d(640,"mid","each cut sees a few random features","forest:few","free-0.3") + d(330,"say","unseen points: a free test","free","quiz-0.4"),
 [(395,"mid","variance 1, ρ = 0.2<br>endless trees")], [(620,"eq",red("0.2")+" + 0 = 0.2","answer")],
 "Average many trees, and keep them different", "15.4 AdaBoost and exponential loss", TREES + r'''
const sample = (seed) => { const D = dice(seed), o = []; for (let i = 0; i < 24; i++) { const x = 0.25 + (9.5 * (i + 0.8 * D.u())) / 24; o.push([x, wave(x) + 0.85 * D.n()]); } return o; };
const A = add("g", {}), P = plain({ x: [0, 10], y: [-5, 5.6], parent: A }), s1 = sample(3), s2 = sample(8), t1 = tree(s1, 9), t2 = tree(s2, 9), U = dice(4), bags = Array.from({ length: 60 }, () => tree(Array.from({ length: 24 }, () => s1[Math.floor(24 * U.u())]), 9));
const thin = bags.map(() => pen(BLUE, 3, A)); thin.forEach((e, i) => e.setAttribute("d", P.path(bags[i], 0, 10, 300))); const truth = pen(INK, 6, A, { "stroke-dasharray": "3 15" }); truth.setAttribute("d", P.path(wave, 0, 10)); const l2 = pen(BLUE, 8, A), l1 = pen(RED, 9, A), d1 = s1.map((p) => put(disc(INK, 14, A), [P.X(p[0]), P.Y(p[1])])), d2 = s2.map((p) => put(disc(BLUE, 14, A), [P.X(p[0]), P.Y(p[1])])), tw = word(P.X(9.9), P.Y(-4.7), "dotted: the truth", "sm q", A, "end");
const run1 = Array.from({ length: 301 }, (_, i) => { let s = 0; return bags.map((f, k) => (s += f(i / 30)) / (k + 1)); });
// Ten points, and ten draws from them.
const B = add("g", {}), W = dice(29), draws = Array.from({ length: 10 }, () => Math.floor(10 * W.u())), bx = (i) => 140 + i * 93, top0 = draws.map((_, i) => { const g = add("g", {}, B); put(disc(INK, 40, g), [bx(i), 300]); word(bx(i), 318, i + 1, "sm on", g); return g; }), low = draws.map((d) => { const g = add("g", {}, B); put(disc(RED, 40, g), [0, 0]); word(0, 18, d + 1, "sm on", g); return g; }); word(100, 200, "the data", "sm q", B, "start"); const nl = word(100, 640, "a new set", "sm q", B, "start"), un = word(560, 460, "", "sm", B);
const C = add("g", {}), Z = plain({ x: [0, 50], y: [0, 1.08], box: [170, 110, 830, 800], parent: C }), cv = pen(BLUE, 10, C), fl = pen(RED, 7, C, { "stroke-dasharray": "3 15" }); add("path", { d: "M170 100V910H1010", fill: "none", stroke: INK, "stroke-width": 4 }, C); [[0, 0], [0.5, 0.5], [1, 1]].forEach(([v, s]) => word(150, Z.Y(v) + 15, s, "sm q", C, "end")); [1, 10, 25, 50].forEach((v) => word(Z.X(v), 975, v, "sm q", C)); word(585, 1045, "number of trees", "sm q", C); word(200, 88, "variance of the average", "sm q", C, "start"); const rl = word(Z.X(49), 0, "ρ", "red", C, "end");
const F = add("g", {}), feat = Array.from({ length: 9 }, (_, i) => add("rect", { x: 1160 + i * 72, y: 850, width: 58, height: 58, rx: 10 }, F)), pick = dice(6), sets = Array.from({ length: 12 }, () => { const s = new Set(); while (s.size < 3) s.add(Math.floor(9 * pick.u())); return s; });
lesson((t) => {
  const av = t > at("avg-0.2"); set(A, { o: 1 - go("boot-0.3", 0.3) + show("avg-0.1", "var-0.3") }); const o1 = go("other:slightly", 0.6); l1.setAttribute("d", P.path(t1, 0, 10 * line("one:deep-0.3", 1.8), 300)); d1.forEach((e, i) => { set(e, { o: (go(0.1 + 0.02 * i, 0.3) - 0.75 * o1 * (av ? 0 : 1)) }); if (!av) pulse(e, "one:chases+" + (0.05 * i).toFixed(2)); }); d2.forEach((e, i) => set(e, { o: av ? 0 : go("other:slightly+" + (0.02 * i).toFixed(2), 0.3) })); l2.setAttribute("d", P.path(t2, 0, 10 * line("other:very-0.3", 1.6), 300)); set(l2, { o: av ? 0 : 1 });
  const n = av ? Math.max(1, Math.round(60 * line("avg:tree", at("avg:trend") - at("avg:tree")) ** 1.7)) : 0; if (n) { $("nt").textContent = n + (n > 1 ? " trees" : " tree"); l1.setAttribute("d", P.path((x) => run1[Math.round(x * 30)][n - 1], 0, 10, 300)); } set(l1, { "stroke-width": av ? 12 : 9, o: av ? go("avg:tree") : 1 - 0.35 * o1 }); thin.forEach((e, i) => set(e, { o: av && i < n ? 0.16 : 0 })); set(truth, { o: av ? go("avg:trend") : 0 }); set(tw, { o: av ? go("avg:trend") : 0 });
  const fr = t > at("free-0.2"), got = new Set(); set(B, { o: show("boot-0.1", "avg-0.3") + show("free-0.1", "quiz-0.4") }); set(nl, { o: fr ? 1 : go("boot:draw") }); low.forEach((g, i) => { const k = fr ? 1 : go(i < 3 ? "boot:draw+" + 0.55 * i : "boot:draw+" + (1.65 + 0.3 * (i - 3)).toFixed(2), 0.5); g.setAttribute("transform", `translate(${bx(draws[i]) + (bx(i) - bx(draws[i])) * k} ${300 + 440 * k})`); set(g, { o: k > 0 ? 1 : 0 }); });
  const all = new Set(draws), miss = fr ? 1 : go("twice:not", 0.5); top0.forEach((g, i) => { set(g, { o: all.has(i) ? 1 : 1 - 0.65 * miss * (fr ? 1 - go("free:points", 0.5) : 1) }); const gold = fr && !all.has(i) && t > at("free:points"); set(g.firstChild, { fill: gold ? GOLD : INK }); g.lastChild.style.fill = gold ? INK : ""; }); set(un, { text: fr ? "gold: not seen by this tree" : `${all.size} of 10 got in this time`, o: fr ? go("free:free") : go("twice:average") });
  const qz = t > at("quiz-0.35"), rho = qz ? 0.2 : track(0, ["corr:rho", 1.4, 0.5], ["forest:less", 1.6, 0.35], ["forest:random", 1.6, 0.15]), kq = qz ? line("answer", 1.6) : line("var:hundred", 1.8); set(C, { o: show("var-0.1", "free-0.3") + (qz ? go("quiz-0.1", 0.4) : 0) }); cv.setAttribute("d", Z.path((b) => rho + (1 - rho) / Math.max(1, b), 1, 1 + 49 * kq, 300)); const ro = qz ? go("answer:stays") : go("corr:rho"); set(fl, { d: `M170 ${Z.Y(rho)}H1000`, o: ro }); set(rl, { y: Z.Y(rho) + 62, text: `ρ = ${rho.toFixed(2)}`, o: ro });
  const f = show("forest:every-0.2", "free-0.3"), z = sets[Math.floor(Math.max(0, t - at("forest:every-0.2")) / 0.7) % 12]; set(F, { o: f }); feat.forEach((e, i) => set(e, { fill: z.has(i) ? GOLD : SOFT }));
});''')

# ---------------------------------------------------------------- 15.4
page("15.4-adaboost", "AdaBoost", "first-0.3",
 d(330,"say","round 1: error 0.30","first","second-0.3") + d(470,"say",red("heavier: the mistakes"),"heavy","second-0.3")
 + d(330,"say","round 2: error 0.21","second","third-0.3") + d(330,"say","round 3: error 0.14","third","say-0.3")
 + d(330,"eq",f"say = ½ ln {frac('1 − error','error')}","say:smaller","loss-0.3","font-size:72px") + d(530,"mid","error 0.30: say 0.42","say:weighted","loss-0.3") + d(610,"mid","error 0.21: say 0.65","say:weighted+0.6","loss-0.3") + d(690,"mid","error 0.14: say 0.92","say:larger","loss-0.3")
 + d(330,"eq",red(f"loss = {i_('e')}<sup>−margin</sup>"),"loss:loss#2","quiz-0.4") + d(480,"mid q","margin above 0: the vote is right","loss:positive","quiz-0.4"),
 [(400,"say","error = one half")], [(630,"eq",f"½ ln {frac('0.5','0.5')} = 0","answer:nothing")],
 "Each new rule works on what the others got wrong", "15.5 Gradient boosting", TREES + r'''
const pts = [[1.2, 3.2, 1], [1.7, 5.6, 1], [4, 8.6, 1], [6, 9.1, 1], [7.3, 8, 1], [3.6, 6.3, -1], [4.7, 2.8, -1], [8.7, 8.3, -1], [8.5, 4.6, -1], [6.6, 2.2, -1]], rules = [[0, 2.65, 1], [0, 7.9, 1], [1, 7.15, -1]], says = (r, p) => (p[r[0]] < r[1] ? r[2] : -r[2]), W = [pts.map(() => 0.1)], al = [];
rules.forEach((r) => { const w = W.at(-1), e = pts.reduce((s, p, i) => s + (says(r, p) !== p[2] ? w[i] : 0), 0), a = 0.5 * Math.log((1 - e) / e); al.push(a); const v = w.map((x, i) => x * Math.exp(-a * pts[i][2] * says(r, pts[i]))), z = v.reduce((s, x) => s + x, 0); W.push(v.map((x) => x / z)); });
const A = add("g", {}), P = plain({ x: [0, 10], y: [0, 10], parent: A }), half = [add("rect", { fill: RED, "fill-opacity": 0.16 }, A), add("rect", { fill: BLUE, "fill-opacity": 0.16 }, A)];
// The weighted vote: colours of the six boxes that the three cuts make.
const xc = [0, 2.65, 7.9, 10], yc = [0, 7.15, 10], cells = add("g", {}, A); for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { const q = [(xc[i] + xc[i + 1]) / 2, (yc[j] + yc[j + 1]) / 2], v = rules.reduce((s, r, k) => s + al[k] * says(r, q), 0); add("rect", { x: P.X(xc[i]), y: P.Y(yc[j + 1]), width: P.X(xc[i + 1]) - P.X(xc[i]), height: P.Y(yc[j]) - P.Y(yc[j + 1]), fill: v > 0 ? RED : BLUE, "fill-opacity": 0.22 }, cells); } ''' + frame + r'''
const cuts = rules.map(() => pen(INK, 10, A)), marks = pts.map(() => add("circle", { fill: "none", stroke: GOLD, "stroke-width": 10 }, A)), dots = pts.map((p) => put(disc(p[2] > 0 ? RED : BLUE, 26, A), [P.X(p[0]), P.Y(p[1])]));
const S = add("g", {}), Z = plain({ x: [0, 1], y: [-1.6, 1.6], box: [170, 100, 830, 850], parent: S }), sc = pen(BLUE, 10, S), f = (e) => 0.5 * Math.log((1 - e) / e); add("path", { d: `M170 90V955M160 ${Z.Y(0)}H1010`, fill: "none", stroke: INK, "stroke-width": 4 }, S); [[0.5, "½"], [1, "1"]].forEach(([v, s]) => word(Z.X(v) + (v === 1 ? -8 : 0), Z.Y(0) + 62, s, "sm q", S)); word(200, 1020, "weighted error, from 0 to 1", "sm q", S, "start"); word(275, 120, "its say", "sm q", S, "start"); word(150, Z.Y(0) + 15, "0", "sm q", S, "end"); word(150, Z.Y(1) + 15, "1", "sm q", S, "end"); const sd = [0.3, 0.2143, 0.1364].map((e) => put(disc(RED, 20, S), [Z.X(e), Z.Y(f(e))])), qd = disc(RED, 26, S);
const M = add("g", {}), V = plain({ x: [-2.2, 3], y: [0, 9.5], box: [95, 90, 930, 820], parent: M }), ex = pen(RED, 11, M), st = pen(INK, 6, M, { "stroke-dasharray": "3 15" }), md = disc(BLUE, 26, M); add("path", { d: `M95 910H1025M${V.X(0)} 90V910`, fill: "none", stroke: INK, "stroke-width": 4 }, M); [-2, -1, 0, 1, 2].forEach((v) => word(V.X(v), 975, L.fix(v), "sm q", M)); word(560, 1045, "margin", "sm q", M); st.setAttribute("d", `M95 ${V.Y(1)}H${V.X(0)}V${V.Y(0)}H1025`); const sl = word(115, V.Y(1) + 56, "1 if wrong", "sm q", M, "start"), wr = word(V.X(-1.1), 150, "wrong", "sm q", M), ri = word(V.X(1.5), 150, "right", "sm q", M);
lesson((t) => {
  set(A, { o: 1 - go("say-0.3", 0.3) + show("vote-0.1", "loss-0.3") }); const vt = t > at("vote-0.2"), cue = [at("first:best"), at("second:best"), at("third:cut")], up = [at("heavy:make"), at("second:make"), 1e9]; let r = -1; cue.forEach((c, i) => { if (t >= c) r = i; });
  const w = pts.map((_, i) => track(0.1, ["heavy:heavier", 1, W[1][i]], ["second:heavier", 1, W[2][i]])); dots.forEach((e, i) => set(e, { r: 82 * Math.sqrt(vt ? 0.1 : w[i]), o: go(0.2 + 0.08 * i, 0.3) }));
  const wild = r < 0 ? line("weak:single", 2.6) : 0; cuts.forEach((e, i) => { const [k, c] = rules[i], g = vt ? 1 : go(cue[i], 0.8), o = vt ? 0.6 : i === r ? 1 : 0.22; if (r < 0 && i === 0) { const x = 2 + 6 * (0.5 - 0.5 * Math.cos(2 * Math.PI * wild * 1.2)); set(e, { d: `M${P.X(x)} ${P.Y(0)}V${P.Y(10)}`, o: go("weak:single", 0.3) }); } else set(e, { d: k ? `M${P.X(0)} ${P.Y(c)}H${P.X(10 * g)}` : `M${P.X(c)} ${P.Y(10)}V${P.Y(10 - 10 * g)}`, o: g > 0 ? o : 0 }); });
  if (r < 0 || vt) { const x = 2 + 6 * (0.5 - 0.5 * Math.cos(2 * Math.PI * wild * 1.2)), o = vt ? 0 : go("weak:side", 0.4); set(half[0], { x: P.X(0), y: P.Y(10), width: P.X(x) - P.X(0), height: 930, o }); set(half[1], { x: P.X(x), y: P.Y(10), width: P.X(10) - P.X(x), height: 930, o }); }
  else { const [k, c, s] = rules[r], o = go(cue[r] + 0.4, 0.5), lo = k ? { x: P.X(0), y: P.Y(c), width: 930, height: P.Y(0) - P.Y(c) } : { x: P.X(0), y: P.Y(10), width: P.X(c) - P.X(0), height: 930 }, hi = k ? { x: P.X(0), y: P.Y(10), width: 930, height: P.Y(c) - P.Y(10) } : { x: P.X(c), y: P.Y(10), width: P.X(10) - P.X(c), height: 930 }; set(half[s > 0 ? 0 : 1], { ...lo, o }); set(half[s > 0 ? 1 : 0], { ...hi, o }); }
  marks.forEach((e, i) => { const bad = r >= 0 && says(rules[r], pts[i]) !== pts[i][2], g = vt || !bad ? 0 : go(["first:wrong", "second:other", "third:three"][r], 0.4); set(e, { cx: P.X(pts[i][0]), cy: P.Y(pts[i][1]), r: 82 * Math.sqrt(w[i]) + 20, o: g }); }); set(cells, { o: vt ? go("vote:all", 0.7) : 0 }); if (vt) dots.forEach((e, i) => pulse(e, "vote:ten+" + 0.05 * i));
  const qz = t > at("quiz-0.35"); set(S, { o: show("say-0.1", "vote-0.3") + (qz ? go("quiz-0.1", 0.4) : 0) }); sc.setAttribute("d", Z.path(f, 0.04, 0.04 + 0.92 * (qz ? line("answer", 1) : line("say:rule", 1.8)), 200)); sd.forEach((e, i) => set(e, { o: qz ? 0 : go(["say:weighted", "say:weighted+0.6", "say:larger"][i]) })); const q = go("answer", 0.8); put(qd, [Z.X(0.5), Z.Y(0) - 330 * (1 - q)], qz ? go("answer", 0.2) : 0);
  set(M, { o: show("loss-0.1", "quiz-0.4") }); const m = track(2, ["loss:right-0.4", 1.4, 1], ["grow:mistakes-0.7", 1.6, -2.1], ["grow:labels", 1.2, -1.6]); ex.setAttribute("d", V.path((x) => Math.exp(-x), 3 - 5.2 * line("loss:loss#2", 2), 3, 240)); put(md, [V.X(m), V.Y(Math.exp(-m))], go("loss:loss#2", 0.3)); set(st, { o: go("loss:margin") }); set(sl, { o: go("loss:margin") }); set(wr, { o: go("loss:margin") }); set(ri, { o: go("loss:margin") });
});''')

# ---------------------------------------------------------------- 15.5
page("15.5-gradient-boosting", "Gradient boosting", "resid-0.3",
 d(330,"say","residual = target − guess","resid:residuals","fit-0.3")
 + d(330,"say","fit a small tree to the gaps","fit","why-0.3") + d(530,"say","add a part of it","fit:add","why-0.3") + d(680,"mid q","<span id='nt'>1</span>","again","why-0.3")
 + d(330,"eq",f"loss = ½(<i>p</i> − <i>y</i>){sq}","why:squared","space-0.3","font-size:84px") + d(470,"eq","slope = <i>p</i> − <i>y</i>","neg","space-0.3","font-size:84px") + d(610,"eq",red("downhill = <i>y</i> − <i>p</i>"),"neg:downhill","space-0.3","font-size:84px") + d(740,"mid q","that is the residual","neg:residual","space-0.3")
 + d(330,"say","one axis for each point","space:axis","other-0.3") + d(530,"say",red("each tree: one step"),"space:tree","other-0.3")
 + d(330,"say","another loss, another gradient","other","rate-0.3") + d(530,"mid q","the recipe stays","other:same","rate-0.3")
 + d(330,"say",blue("error on the training data"),"rate:small","quiz-0.4") + d(520,"say",red("error on new data"),"rate:new","quiz-0.4") + d(660,"mid","lowest: stop here","rate:stop","quiz-0.4"),
 [(395,"mid","target 10, guess 6<br>learning rate 0.1")], [(630,"say","6 + 0.1 × 4 = 6.4","answer:six")],
 "Boosting is gradient descent, and each step is a tree", "16.1 Principal component analysis", TREES + r'''
const D = dice(31), make = (n) => Array.from({ length: n }, (_, i) => { const x = 0.25 + (9.5 * (i + 0.8 * D.u())) / n; return [x, wave(x) + 0.75 * D.n()]; }), data = make(26), test = make(120), rate = 0.3, slow = 0.1, M = 150, base = mean(data.map((p) => p[1])), trees = [], F = [data.map(() => base)], F1 = [F[0]], G = [test.map(() => base)];
for (let m = 0; m < 40; m++) { const f = tree(data.map((p, i) => [p[0], p[1] - F[m][i]]), 2, 1); trees.push(f); F.push(F[m].map((v, i) => v + rate * f(data[i][0]))); }
// The same with small steps, for the errors.
for (let m = 0; m < M; m++) { const f = tree(data.map((p, i) => [p[0], p[1] - F1[m][i]]), 2, 1); F1.push(F1[m].map((v, i) => v + slow * f(data[i][0]))); G.push(G[m].map((v, i) => v + slow * f(test[i][0]))); }
const grid = Array.from({ length: 301 }, (_, i) => i / 30), curve = [grid.map(() => base)]; for (let m = 0; m < 40; m++) curve.push(curve[m].map((v, i) => v + rate * trees[m](grid[i]))); const err = (H, S) => H.map((h) => mean(h.map((v, i) => (v - S[i][1]) ** 2))), eT = err(F1, data), eN = err(G, test), low = eN.indexOf(Math.min(...eN));
const A = add("g", {}), P = plain({ x: [0, 10], y: [-4.2, 4.6], parent: A }), gaps = data.map(() => pen(GOLD, 6, A)), guess = pen(RED, 11, A), small = pen(BLUE, 8, A), dots = data.map((p) => put(disc(INK, 15, A), [P.X(p[0]), P.Y(p[1])]));
const B = add("g", {}), Z = plain({ x: [-3, 3], y: [0, 4.6], box: [130, 110, 860, 780], parent: B }), par0 = pen(INK, 10, B), tan = pen(BLUE, 8, B), dn = shape(RED, B), bd = disc(RED, 26, B); add("line", { x1: 105, x2: 1015, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, B); const yl = word(Z.X(0), 958, "target y", "sm q", B), pl = word(0, 958, "prediction p", "sm red", B), bl = word(560, 1035, "", "sm q", B);
const C = add("g", {}), V = plane({ x: [0, 6], y: [0, 6], parent: C }), goal = [4.9, 4.3], walk = [[0.9, 1.2], [1.9, 1.3], [2.3, 2.5], [3.3, 2.7], [3.7, 3.4], [4.3, 3.6], [4.55, 4.05], [4.8, 4.15]]; [1, 2, 3, 4, 5].forEach((k) => add("circle", { cx: V.X(goal[0]), cy: V.Y(goal[1]), r: 125 * k, fill: "none", stroke: "#a89f8b", "stroke-width": 4 }, C)); add("rect", { x: 1027, y: 0, width: 900, height: 1080, fill: "#f4efe4" }, C); add("rect", { x: 0, y: 0, width: 93, height: 1080, fill: "#f4efe4" }, C); add("rect", { x: 0, y: 0, width: 1030, height: 73, fill: "#f4efe4" }, C); const wp = pen(RED, 10, C), wd = disc(RED, 25, C); put(disc(INK, 20, C), [V.X(goal[0]), V.Y(goal[1])]); word(V.X(goal[0]), V.Y(goal[1]) - 40, "the targets", "sm", C); word(1010, 1060, "prediction at point 1", "sm q", C, "end"); word(115, 62, "prediction at point 2", "sm q", C, "start");
const E = add("g", {}), U = plain({ x: [0, M], y: [0, 3.2], box: [150, 110, 860, 800], parent: E }), ct = pen(BLUE, 9, E), cn = pen(RED, 10, E), sp = pen(INK, 5, E, { "stroke-dasharray": "3 14" }), ld = disc(RED, 24, E); add("path", { d: "M150 100V910H1015", fill: "none", stroke: INK, "stroke-width": 4 }, E); word(580, 985, "number of trees", "sm q", E); word(180, 92, "error", "sm q", E, "start"); const poly = (a, n) => "M" + a.slice(0, Math.max(1, n)).map((v, i) => `${U.X(i).toFixed(1)} ${U.Y(Math.min(3.2, v)).toFixed(1)}`).join("L");
const Q = add("g", {}), qx = numline({ x0: 5, x1: 11, parent: Q }), qa = shape(GOLD, Q), qt = put(disc(INK, 24, Q), [qx(10), 540]), qg = disc(RED, 26, Q); word(qx(10), 480, "target", "sm", Q); const qs = word(qx(6), 480, "guess", "sm red", Q); const qn = word(qx(6.4), 700, "6.4", "red", Q);
const steps = (c, n) => "M" + c.map((v, i) => `${P.X(grid[i]).toFixed(1)} ${P.Y(v).toFixed(1)}`).slice(0, n).join("L");
lesson((t) => {
  set(A, { o: 1 - go("why-0.3", 0.3) }); dots.forEach((e, i) => set(e, { o: go(0.1 + 0.02 * i, 0.3) }));
  const m = go("fit:add", 0.9) + 29 * line("again:gaps-0.2", at("again.end") + 1.2 - at("again:gaps-0.2")) ** 1.6, a = Math.floor(m), k = m - a, now = curve[a].map((v, i) => v + ((curve[a + 1] ?? curve[a])[i] - v) * k), pr = data.map((p) => now[Math.round(p[0] * 30)]); guess.setAttribute("d", steps(now, Math.max(2, Math.ceil(301 * go("flat:flat-0.6", 1.2))))); set(guess, { o: go("flat:flat-0.6", 0.2) });
  gaps.forEach((e, i) => { const g = go("resid+" + (0.03 * i).toFixed(2), 0.4); set(e, { d: `M${P.X(data[i][0])} ${P.Y(pr[i])}V${P.Y(pr[i] + (data[i][1] - pr[i]) * g)}`, o: g ? 1 : 0 }); }); if (m <= 1) small.setAttribute("d", steps(grid.map((x) => base + trees[0](x)), Math.max(2, Math.ceil(301 * line("fit:tree-0.3", 1))))); set(small, { o: show("fit:tree-0.3", "again-0.2", 0.3) }); $("nt").textContent = `after ${Math.max(1, Math.round(m))} ${Math.round(m) > 1 ? "trees" : "tree"}`;
  set(B, { o: show("why-0.1", "space-0.3") + show("other-0.1", "rate-0.3") }); const ot = t > at("other-0.2"), ls = ot ? (x) => (1 - go("other:loss", 0.8)) * x * x / 2 + go("other:loss", 0.8) * Math.abs(x) * 1.35 : (x) => (x * x) / 2, p = ot ? track(2.2, ["other:rank", 2, 0.4]) : track(-2.4, ["why:change", 1.2, -1.7], ["neg:downhill", 0.1, -1.7], ["neg:residual", 1.4, 0]); par0.setAttribute("d", Z.path(ls, -3, 3, 200)); put(bd, [Z.X(p), Z.Y(ls(p))]); set(pl, { x: Z.X(p), o: Math.abs(p) > 1.35 ? 1 : 0 });
  const s = (ls(p + 0.01) - ls(p - 0.01)) / 0.02; set(tan, { d: `M${Z.X(p - 0.55)} ${Z.Y(ls(p) - 0.55 * s)}L${Z.X(p + 0.55)} ${Z.Y(ls(p) + 0.55 * s)}`, o: ot ? 1 : show("neg:slope-0.2", "neg:residual") }); const ar = ot ? 0 : show("neg:downhill", "neg:residual+0.8"); set(dn, { d: arrow(Z.X(p), 835, Z.X(p) + (Z.X(0) - Z.X(p)) * go("neg:downhill", 0.8), 835, 16), o: ar }); set(bl, { text: ot ? "absolute loss: it leads to the median" : "", o: ot ? go("other:loss") : 0 });
  set(C, { o: show("space-0.1", "other-0.3") }); const w = trace(V, walk, 7 * line("space:model", at("space.end") + 0.9 - at("space:model"))); wp.setAttribute("d", w.d); put(wd, w.head);
  set(E, { o: show("rate-0.1", "quiz-0.4") }); const kE = Math.round((M + 1) * line("rate:small", 3)), kN = Math.round((M + 1) * line("rate:new-0.3", 2.6)); ct.setAttribute("d", poly(eT, kE)); set(ct, { o: kE ? 1 : 0 }); cn.setAttribute("d", poly(eN, kN)); set(cn, { o: kN ? 1 : 0 }); set(sp, { d: `M${U.X(low)} ${U.Y(eN[low])}V910`, o: go("rate:stop-0.4") }); put(ld, [U.X(low), U.Y(eN[low])], go("rate:stop-0.4", 0.3)); pulse(ld, "rate:stop");
  set(Q, { o: go("quiz", 0.4) }); const q = go("answer:tenth", 0.9); put(qg, [qx(6 + 0.4 * q), 540]); set(qs, { x: qx(6 + 0.4 * q) }); set(qa, { d: arrow(qx(6) + 34, 620, qx(6) + 34 + (qx(10) - qx(6) - 34) * go("answer:gap", 0.7), 620, 14), o: go("answer:gap", 0.2) * (1 - go("answer:tenth", 0.4)) }); set(qn, { o: go("answer:six") });
});''')
