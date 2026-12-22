"""Module 14, Kernels and Gaussian processes: words and pictures of its eight lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

CS229 = "Andrew Ng and Tengyu Ma, Stanford CS229 lecture notes (free): https://cs229.stanford.edu/main_notes.pdf"
HOF = "Hofmann, Schölkopf and Smola, Kernel Methods in Machine Learning: https://arxiv.org/abs/math/0701907"
GPML = "Rasmussen and Williams, Gaussian Processes for Machine Learning (free): https://gaussianprocess.org/gpml/"
CONN = "Kanagawa et al., Gaussian Processes and Kernel Methods: https://arxiv.org/abs/1807.02582"

_script = script


def script(slug, **k):
    """As in build.py, but the voice reads "M M D" where the captions say "MMD"."""
    _script(slug, **k)
    p = ROOT / slug / "script.json"
    o = json.loads(p.read_text())
    for x in o["lines"]:
        if "M M D" in x["text"]:
            x["say"], x["text"] = x["text"], x["text"].replace("M M D", "MMD")
    p.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")


script("14.1-maximum-margin", title="The maximum margin idea", yt="Which Line Is Best? The Maximum Margin | ML Math 14.1",
 about="Many lines can separate two groups of points. Which one should you trust with a new point? This lesson turns the line into a road, makes the road as wide as it can go, and finds that only a few points decide where it ends up.",
 learn=["Why not every separating line is equally good", "The margin as the width of a road", "How to work out the width from the weights", "What support vectors are", "Why a wide road is the safer choice"],
 refs=[MML + " (chapter 12)", CS229 + " (chapter 6)", "scikit-learn, Support Vector Machines: https://scikit-learn.org/stable/modules/svm.html"], tags=["maximum margin", "support vector machine", "svm", "support vectors", "classification"],
 lines=[
 ("two","Red points here. Blue points there. Draw a line between them.",.7,"Too many good lines"),
 ("many","Easy. This line works. So does this one. And this one. They all get every point right.",.8),
 ("fresh","But now a new red point arrives, close to the old ones. This line gets it wrong. It was standing too close.",1),
 ("road","So do not draw a line. Build a road. Straight, with no points on it, and as wide as you can.",.9,"Build a road"),
 ("widen","Widen it until it touches a point on each side. Then turn it, and see if it can get wider still.",1.1),
 ("best","This is the widest road there is. Its middle line is the one we choose.",.9,"The widest road"),
 ("touch","Look at who stops it. Only the points at the edge. They are called support vectors.",.9),
 ("others","Move any other point around, out there. The road does not care.",1),
 ("score","Now in numbers. The line gives each point a score. Zero in the middle, plus one on the red edge, minus one on the blue.",.9,"How wide is it?"),
 ("width","Then the width is two, divided by the length of the weight vector. So a wide road means small weights.",1.1),
 ("num","Here the weights are one half and one half. Their length is about point seven, so the road is about two point eight wide.",1.1),
 ("ml","A wide road leaves room for error. New points can wobble a little, and still land on the right side.",.9,"Why it helps"),
 ("quiz","Your turn. The weight vector has length one half. How wide is the road?",4,"Your turn"),
 ("answer","Four. Two, divided by a half.",.8),
 ("end","Do not just separate. Leave the widest road.",1)])
script("14.2-support-vector-machine", title="The support vector machine and its dual", yt="The SVM and Its Dual: Only a Few Points Matter | ML Math 14.2",
 about="The widest road is an optimization problem. This lesson writes it down, lets a few points break the rules for a price, and then looks at the same problem from the other side, where the answer is built from the support vectors and nothing but dot products.",
 learn=["The support vector machine as a problem with rules", "Soft margins, and what C does", "The dual view: one weight per data point", "Why only support vectors count", "Why it matters that only dot products are left"],
 refs=[CS229 + " (chapter 6)", MML + " (chapter 12)", "scikit-learn, Support Vector Machines: https://scikit-learn.org/stable/modules/svm.html"], tags=["support vector machine", "svm dual", "soft margin", "hinge loss", "lagrange multipliers"],
 lines=[
 ("goal","We want the widest road. That means the smallest weights.",.7,"The problem"),
 ("rule","But there is a rule. Every point must stay on its own side, off the road.",.9),
 ("bad","Now one blue point turns up in the wrong place. To obey the rule, the road shrinks to a sliver.",1.1,"Letting points break the rule"),
 ("soft","So let points break the rule, for a price. The further onto the road, or past it, the more they pay.",1),
 ("knob","A knob called C sets the price. High, and the road bends to please every point. Low, and it stays wide, and lets a few go.",1.2),
 ("dual","Now look at the same problem from the other side. Give every point a pull on the line.",.8,"The dual"),
 ("zero","Most points pull with zero. Only the support vectors pull at all.",1),
 ("build","The weights are just these points, added up. A quarter of four, four, minus a quarter of two, two. That gives one half, one half.",1.2),
 ("dots","So how do we score a new point? Take its dot product with each support vector, times the pull, and add them up.",1,"Only dot products"),
 ("only","Look at what is left. The data only ever appears inside dot products. That small fact opens a very big door.",1.1),
 ("ml","For years, this was one of the best classifiers around. It is still a strong choice when the data is small.",.9,"Why ML cares"),
 ("quiz","Your turn. You train on a thousand points, and thirty are support vectors. How many do you need to keep?",4.5,"Your turn"),
 ("answer","Thirty. The other pulls are zero.",.8),
 ("end","The dual builds the line from a few points, using only dot products.",1)])
script("14.3-kernel-trick", title="The kernel trick", yt="The Kernel Trick: Bend Space Without Going There | ML Math 14.3",
 about="Some data cannot be split by a straight line. Lift it into a higher space and suddenly it can. This lesson does the lifting by eye, then shows the trick: you can get the dot products of the higher space without ever going there.",
 learn=["How lifting data makes a straight cut possible", "What a kernel is", "Why the shortcut gives exactly the same number", "The bell kernel, and its endless features", "Kernels as measures of similarity"],
 refs=[CS229 + " (chapter 5)", MML + " (chapter 12)", HOF], tags=["kernel trick", "kernel methods", "rbf kernel", "polynomial kernel", "feature map"],
 lines=[
 ("line","Blue in the middle, red on both sides. One cut cannot separate them.",.8,"When a line is not enough"),
 ("lift","So lift them. Give every point a height, equal to its square.",.9,"Lift it"),
 ("cut","Now one straight cut does it. Back on the ground, that is two cuts.",1),
 ("ring","The same works for a ring around a blob. Lift each point by its distance from the centre, squared, and slide a flat sheet in between.",1.2),
 ("cost","But lifting gets expensive. With many inputs, there can be millions of new features, or endlessly many.",.9,"The trick"),
 ("trick","Here is the trick. Remember, we only need dot products.",.8),
 ("long","Take one, two, and three, one. The long way. Lift both, to three numbers each, then take the dot product. Twenty five.",1.1),
 ("short","The short way. Take the plain dot product, five, and square it. Twenty five. The same number, and we never left the ground.",1.2),
 ("kern","A function that does this is called a kernel. It takes two points, and says how alike they are.",.9,"Kernels"),
 ("bell","The favourite is this bell. Close points score near one. Far points score near zero. Behind it is a space with endless dimensions.",1.2),
 ("ml","Put it inside a support vector machine, and the border can bend around any shape.",1,"Why ML cares"),
 ("quiz","Your turn. The kernel is the dot product, squared. Two points have a dot product of three. What does the kernel say?",4,"Your turn"),
 ("answer","Nine.",.9),
 ("end","A kernel is a dot product in a space you never have to visit.",1)])
script("14.4-mercer-and-rkhs", title="Mercer’s theorem and reproducing kernel Hilbert spaces", yt="What Makes a Valid Kernel? Mercer and RKHS, Visually | ML Math 14.4",
 about="Can any similarity score be a kernel? No, and a single small table shows why. This lesson finds the test that every kernel must pass, says what Mercer's theorem promises, and then meets the space of functions that a kernel builds, where smooth functions are short and wiggly ones are long.",
 learn=["Why some similarity scores are impossible", "The test: no negative eigenvalues, for any set of points", "What Mercer's theorem says", "How a kernel builds a space of functions", "Why the length of a function measures how wiggly it is"],
 refs=[HOF, CONN, CS229 + " (chapter 5)"], tags=["mercer theorem", "rkhs", "reproducing kernel hilbert space", "positive semidefinite", "kernel"],
 lines=[
 ("table","Take a few points, and score how alike each pair is. You get a table. Brighter means more alike.",.8,"The table of similarities"),
 ("any","Can you fill it in any way you like? Let us try.",.7),
 ("weird","Two points. Each scores one with itself, and two with the other. More like each other than like themselves.",1,"A score that cannot be"),
 ("length","If these are dot products, we can work out the squared distance between them. One, plus one, minus two times two. Minus two.",1),
 ("never","A squared distance below zero. No space has that. So this is not a kernel.",1),
 ("test","So here is the test. For any points you pick, the table must have no negative eigenvalues.",.9,"The test"),
 ("mercer","And if it always passes, there is a space, somewhere, in which the kernel is a plain dot product. That is the promise behind Mercer’s theorem.",1.2),
 ("bumps","A kernel also builds functions. Put a bump on a point. Scale it. Add another. Every mix of bumps is a function.",.9,"A space of functions"),
 ("space","All of these together make a space, with lengths and angles. Its long name is a reproducing kernel Hilbert space.",1.1),
 ("calm","In that space, length means wiggliness. This calm function has a squared length of one point two.",.9,"Length means wiggliness"),
 ("wild","This one has to turn sharply between the same two points. Five point one.",1.1),
 ("ml","So when we ask for a short function, we are asking for a smooth one.",.9,"Why ML cares"),
 ("quiz","Your turn. Each point scores one with itself, and three with the other. Can that be a kernel?",4,"Your turn"),
 ("answer","No. One, plus one, minus six, is below zero.",.9),
 ("end","A valid kernel is a dot product, for every set of points.",1)])
script("14.5-kernel-ridge-regression", title="The representer theorem and kernel ridge regression", yt="Kernel Ridge Regression: One Bump per Data Point | ML Math 14.5",
 about="Out of infinitely many functions, which one fits your data best? The representer theorem gives a surprising answer: put one bump on each data point, and choose the heights. This lesson builds the fit bump by bump, turns the smoothness knob, and shows what it costs.",
 learn=["What the representer theorem says", "Fitting a curve with one bump per data point", "What the smoothing term does", "The one-line formula for the weights", "Why it gets slow with a lot of data"],
 refs=[HOF, CS229 + " (chapter 5)", "scikit-learn, Kernel ridge regression: https://scikit-learn.org/stable/modules/kernel_ridge.html"], tags=["representer theorem", "kernel ridge regression", "kernel regression", "regularization"],
 lines=[
 ("dots","Seven points. We want a smooth curve through them, or close to them.",.7,"Endless curves"),
 ("endless","There are endless curves to choose from. Searching them all sounds hopeless.",.9),
 ("score","So score each curve. Add up its misses, and add a price for being wiggly.",.9),
 ("rep","Now the surprise. The best curve of all is always a sum of bumps, with one bump on each data point.",1,"The representer theorem"),
 ("why","Why? Anything else you add makes the curve longer in its space, but cannot help it hit the points.",1.1),
 ("sum","So the search shrinks from endless curves to seven numbers. The height of each bump.",.9),
 ("form","And there is a formula. Take the table of similarities, add a little to its diagonal, and solve for the heights.",1.1,"Kernel ridge regression"),
 ("low","That little extra is a knob. Near zero, the curve chases every point.",1,"The smoothing knob"),
 ("high","Turn it up, and the curve relaxes. Too far, and it goes nearly flat, and misses the pattern.",1.2),
 ("cost","There is a price. The table has a row for every data point. Twice the data, and solving takes about eight times the work.",1.1,"What it costs"),
 ("quiz","Your turn. You have two hundred data points. How many bump heights do you solve for?",4,"Your turn"),
 ("answer","Two hundred. One for each point.",.9),
 ("end","The best smooth curve is a sum of bumps, one for each data point.",1)])
script("14.6-gaussian-processes", title="Gaussian processes", yt="Gaussian Processes: Curves That Know What They Don’t Know | ML Math 14.6",
 about="Most models give you a single answer. A Gaussian process gives you an answer and tells you how sure it is. This lesson starts with a crowd of possible curves, throws away the ones that miss the data, and reads the best guess and the doubt from what is left.",
 learn=["A Gaussian process as a crowd of possible curves", "What the kernel decides before any data", "How each data point removes curves", "The mean and the band of doubt", "How the doubt is used to choose the next experiment"],
 refs=[GPML, "Görtler, Kehlbeck and Deussen, A Visual Exploration of Gaussian Processes: https://distill.pub/2019/visual-exploration-gaussian-processes/", "Peter Frazier, A Tutorial on Bayesian Optimization: https://arxiv.org/abs/1807.02811", CONN], tags=["gaussian process", "gp regression", "uncertainty", "bayesian optimization", "kernel"],
 lines=[
 ("crowd","Before you see any data, imagine every curve that could be the answer. Here are a few of them.",.8,"A crowd of curves"),
 ("prior","The kernel decides what they look like. It says that nearby inputs should have nearby outputs.",.9),
 ("short","A narrow kernel makes nervous curves. A wide one makes calm curves.",1.1),
 ("one","Now you measure one point. Throw away every curve that misses it.",1,"Data removes curves"),
 ("more","Measure another. And another. The crowd gets thinner where you have looked.",1.1),
 ("mean","The middle of the crowd is your best guess. It is the same curve that kernel ridge regression gives.",1.1,"A guess, and a doubt"),
 ("band","The width of the crowd is your doubt. Pinched at the data, and wide where you have not looked.",1.1),
 ("gauss","Why Gaussian? Pick any inputs you like, and the heights of the curves there follow a bell curve, all together.",1.1,"Why Gaussian"),
 ("next","So where should you measure next? Perhaps where the best possible value is highest. High guess, or high doubt.",1.1,"Where to look next"),
 ("ml","This is called Bayesian optimization. It is used to tune models when every single try is expensive.",1,"Why ML cares"),
 ("quiz","Your turn. You measured a point exactly, with no noise. How wide is the band there?",4,"Your turn"),
 ("answer","Zero. Every curve left passes through it.",.9),
 ("end","A Gaussian process gives you a guess, and tells you how sure it is.",1)])
script("14.7-random-features-nystrom", title="Random features and Nyström approximation", yt="Making Kernels Fast: Random Features and Nyström | ML Math 14.7",
 about="Kernel methods need a table with a row and a column for every data point, and that table soon gets too big. This lesson shows two ways out: build the bell from a handful of random waves, or keep only a few columns of the table.",
 learn=["Why the kernel table gets out of hand", "How random waves add up to a bell", "What random features give you", "How the error shrinks as you add waves", "The Nyström idea: a few landmark points stand in for all"],
 refs=["Rahimi and Recht, Random Features for Large-Scale Kernel Machines: https://papers.nips.cc/paper/3182-random-features-for-large-scale-kernel-machines", "Williams and Seeger, Using the Nyström Method to Speed Up Kernel Machines: https://papers.nips.cc/paper/1866-using-the-nystrom-method-to-speed-up-kernel-machines", "scikit-learn, Kernel approximation: https://scikit-learn.org/stable/modules/kernel_approximation.html"], tags=["random fourier features", "nystrom method", "kernel approximation", "large scale kernels"],
 lines=[
 ("big","A kernel method needs a table. One row and one column for every data point.",.7,"The table gets too big"),
 ("huge","With a hundred thousand points, that is ten billion numbers. About eighty gigabytes.",1),
 ("idea","Here is the first way out. The bell kernel is hiding something. It is made of waves.",.8,"Way one: random waves"),
 ("wave","Take a wave with a random speed. On its own, it looks nothing like a bell.",.9),
 ("few","Average five of them. In the middle they all agree. Further out, they start to cancel.",1),
 ("lots","Average two hundred. There is the bell.",1.2),
 ("feat","So give each point a short list of numbers, one for each wave. The dot product of two lists is nearly the kernel.",1),
 ("fast","Now you can use a plain linear model on those lists. No giant table at all.",1),
 ("err","How good is it? Use four times as many waves, and the typical error halves.",1.1),
 ("nys","The second way out is named after Nyström. Pick a few landmark points, and compare everyone only with them.",.9,"Way two: landmarks"),
 ("thin","That gives one thin strip of the table. If the points are alike enough, the strip can rebuild nearly all the rest.",1.2),
 ("quiz","Your turn. You go from one hundred waves to four hundred. What happens to the typical error?",4,"Your turn"),
 ("answer","It halves.",.9),
 ("end","Do not store the whole table. A few waves, or a few points, will do.",1)])
script("14.8-mmd", title="Comparing distributions with kernels", yt="MMD: Are These Two Piles of Data the Same? | ML Math 14.8",
 about="You have two piles of data. Did they come from the same place? Comparing averages is not enough. This lesson puts a bump on every point, compares the two landscapes, and turns the gap into one number, called the maximum mean discrepancy.",
 learn=["Why comparing averages can fail", "Turning a pile of points into a landscape", "What the maximum mean discrepancy measures", "How to work it out from three averages", "Where it is used in machine learning"],
 refs=["Gretton et al., A Kernel Two-Sample Test: https://jmlr.org/papers/v13/gretton12a.html", "Bińkowski et al., Demystifying MMD GANs: https://arxiv.org/abs/1801.01401", HOF], tags=["maximum mean discrepancy", "mmd", "two sample test", "kernel embedding", "generative models"],
 lines=[
 ("piles","Two piles of data. Did they come from the same place?",.7,"Two piles of data"),
 ("means","You could compare the averages. Here, they are the same.",.9),
 ("fool","But look. One is spread out, and one is not. The averages missed it.",1),
 ("bump","So put a small bump on every red point, and average them. You get a landscape.",1,"From points to landscapes"),
 ("both","Do the same for blue. Now compare the two landscapes.",1),
 ("gap","Where do they differ? This is the gap. Red has more out here. Blue has more in the middle.",1.1,"The gap"),
 ("mmd","Measure the length of that gap, in the space the kernel built. That one number is the maximum mean discrepancy. M M D.",1.1),
 ("zero","With a bell kernel, it is zero only when the two distributions are truly the same.",1),
 ("three","And you never have to build that space. The squared gap needs just three averages.",.8,"Three averages"),
 ("parts","How alike are the reds to each other? The blues to each other? Add those, and take away twice how alike red is to blue.",1.2),
 ("ml","It is used to check whether made up images match real ones, and whether new data has drifted from the old.",1,"Why ML cares"),
 ("quiz","Your turn. Red scores point eight with itself. So does blue. Across, they score point eight too. What is the squared gap?",4.5,"Your turn"),
 ("answer","Zero. As alike across as within.",.9),
 ("end","Turn each pile into a landscape, and measure the gap between them.",1)])

r = lambda s: f"<span class='red'>{s}</span>"
b = lambda s: f"<span class='blue'>{s}</span>"
g = lambda s: f"<span class='shade'>{s}</span>"
Q = "quiz-0.4"

PRE = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PAPER = "#f4efe4", RULE = "#d9d1c0", TR = "#eab4a6", TB = "#adc3dd", TG = "#f3d595", GREY = "#8b8a86", WHITE = "#fffdf7";
const mid = (x, y, text, cls = "", parent = "art") => add("text", { x, y, text, class: cls, "text-anchor": "middle" }, parent), sum = (a) => a.reduce((s, v) => s + v, 0);
const k0 = (a, b, s = 1) => Math.exp(-((a - b) ** 2) / 2 / s / s);
// Solves A x = b by elimination.
const solve = (A, b) => { const n = b.length, M = A.map((r, i) => [...r, b[i]]); for (let i = 0; i < n; i++) { let p = i; for (let j = i + 1; j < n; j++) if (Math.abs(M[j][i]) > Math.abs(M[p][i])) p = j; [M[i], M[p]] = [M[p], M[i]]; for (let j = i + 1; j < n; j++) { const f = M[j][i] / M[i][i]; for (let c = i; c <= n; c++) M[j][c] -= f * M[i][c]; } } const x = Array(n).fill(0); for (let i = n - 1; i >= 0; i--) x[i] = (M[i][n] - sum(x.map((v, j) => (j > i ? v * M[i][j] : 0)))) / M[i][i]; return x; };
// Random numbers that are the same every time.
const uni = (i, s = 0) => { let h = (i * 374761393 + s * 668265263 + 1274126177) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); h = Math.imul(h ^ (h >>> 15), 2246822519); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const nrm = (i, s = 0) => Math.sqrt(-2 * Math.log(uni(i, s) + 1e-12)) * Math.cos(6.283185307 * uni(i, s + 7919));
const area = (P, f, a, b, n = 160) => { let d = `M${P.X(a)} ${P.Y(0)}`; for (let i = 0; i <= n; i++) { const x = a + ((b - a) * i) / n; d += `L${P.X(x).toFixed(1)} ${P.Y(f(x)).toFixed(1)}`; } return d + `L${P.X(b)} ${P.Y(0)}Z`; };
const col = (a, b, s) => { const h = (c, i) => parseInt(c.slice(1 + 2 * i, 3 + 2 * i), 16); return `rgb(${[0, 1, 2].map((i) => Math.round(h(a, i) + (h(b, i) - h(a, i)) * clamp(s))).join(",")})`; };
// A table drawn as shades: 0 is paper, 1 is full colour.
const heat = (parent, x, y, w, vals, c = RED) => { const g = add("g", {}, parent), m = vals[0].length, s = w / m; const cells = vals.map((r, i) => r.map((v, j) => add("rect", { x: (x + j * s).toFixed(2), y: (y + i * s).toFixed(2), width: (s - (m > 12 ? 1 : 6)).toFixed(2), height: (s - (m > 12 ? 1 : 6)).toFixed(2), fill: col("#e9e2d2", c, v) }, g))); return { g, cells, s }; };
let count = 0;
const clip = (parent, [x, y, w, h]) => { const id = "clip" + count++; add("rect", { x, y, width: w, height: h }, add("clipPath", { id }, parent)); return add("g", { "clip-path": `url(#${id})` }, parent); };
const REDS = [[4, 4], [3.2, 5.4], [5, 6], [6, 4.5], [5, 4.8], [6.2, 6.3]], BLUES = [[2, 2], [1, 2.4], [2.4, 0.8], [0.8, 1], [0.6, 2.9], [2.9, 0.5]];
// Two groups of points and a road between them: w·x + c is 0 in the middle and ±1 at the edges.
const field = (parent) => {
  const g = add("g", {}, parent), P = plane({ x: [0, 8], y: [0, 8], parent: g }), U = 930 / 8, inn = clip(g, [95, 75, 930, 930]), rd = add("line", { stroke: TG, "stroke-opacity": 0.8 }, inn), e1 = add("line", { stroke: RED, "stroke-width": 5, "stroke-dasharray": "18 14" }, inn), e2 = add("line", { stroke: BLUE, "stroke-width": 5, "stroke-dasharray": "18 14" }, inn), md = add("line", { stroke: INK, "stroke-width": 9 }, inn);
  const pts = [...REDS.map((p) => [p, RED]), ...BLUES.map((p) => [p, BLUE])].map(([[x, y], fill]) => ({ x, y, fill, e: add("circle", { cx: P.X(x), cy: P.Y(y), r: 21, fill }, g) }));
  const ln = (e, w, c, o) => { const n = Math.hypot(...w), px = (-c * w[0]) / n / n, py = (-c * w[1]) / n / n, dx = (-w[1] / n) * 14, dy = (w[0] / n) * 14; set(e, { x1: P.X(px - dx), y1: P.Y(py - dy), x2: P.X(px + dx), y2: P.Y(py + dy), o }); };
  return { g, P, U, inn, pts, ln, road: (w, c, o = 1, line = 1) => { ln(rd, w, c, o); set(rd, { "stroke-width": (2 / Math.hypot(...w)) * U }); ln(e1, w, c - 1, o); ln(e2, w, c + 1, o); ln(md, w, c, line); } };
};
'''


def lesson(slug, title, first, side, quiz, answer, end, nxt, js):
    page(slug, title, first, side, quiz, answer, end, nxt, PRE + js)


# ---------------------------------------------------------------- 14.1
lesson("14.1-maximum-margin", "The maximum margin", "fresh-0.3",
 d(330,"say","A new point, and this line gets it wrong.","fresh:arrives-0.3","road-0.3") + d(330,"say","build a road, as wide as you can","road","best-0.3") + d(330,"say","the widest road","best","touch-0.3")
 + d(330,"say","support vectors","touch:support-0.3","score-0.3") + d(430,"mid q","the points at the edge","touch:support","score-0.3") + d(590,"say","the rest do not matter","others:road","score-0.3")
 + d(330,"eq","<i>w</i> · <i>x</i> + <i>b</i>","score","ml-0.3") + d(530,"mid q","width of the road","width","ml-0.3") + d(600,"eq","2 / ‖<i>w</i>‖","width:two","ml-0.3") + d(740,"eq","2 / 0.71 = "+g("2.8"),"num:two","ml-0.3")
 + d(330,"say","room for error","ml",Q),
 [(385,"eq","‖<i>w</i>‖ = ½")], [(640,"eq","2 / ½ = "+g("4"),"answer:four")],
 "Do not just separate: leave the widest road", "14.2 The support vector machine", r'''
const F = field("art"), { P, U } = F, dirs = (a) => [Math.cos(a * R), Math.sin(a * R)], proj = (n, S, f) => f(...S.map(([x, y]) => x * n[0] + y * n[1]));
const cand = [[25, 4.03], [45, 4.24], [68, 4.95]].map(([a, c]) => { const e = add("line", { stroke: INK, "stroke-width": 9 }, F.inn); F.ln(e, dirs(a), -c, 1); return e; }), nw = add("circle", { cx: P.X(4.6), cy: P.Y(3.25), r: 25, fill: RED, stroke: INK, "stroke-width": 7 }, F.g);
const halo = [...REDS, ...BLUES].map(([x, y]) => add("circle", { cx: P.X(x), cy: P.Y(y), r: 1.3 * U, fill: "none", stroke: GREY, "stroke-width": 4, "stroke-dasharray": "10 10" }, F.g)), ring = [[4, 4], [2, 2]].map(([x, y]) => add("circle", { cx: P.X(x), cy: P.Y(y), r: 40, fill: "none", stroke: INK, "stroke-width": 9 }, F.g));
const lab = [["0", 5.4, 0.6, ""], ["+1", 7.2, 0.8, "red"], ["−1", 3.62, 0.38, "blue"]].map(([s, x, y, c]) => mid(P.X(x), P.Y(y) + 18, s, "lg " + c, F.g)), wide = add("path", { fill: INK }, F.g);
const Z = add("g", {}), S = plane({ x: [0, 8], y: [0, 8], parent: Z }), zr = add("rect", { x: S.X(2), y: 75, width: 4 * U, height: 930, fill: TG, "fill-opacity": 0.8 }, Z); [[2, BLUE], [4, INK], [6, RED]].forEach(([x, c]) => add("line", { x1: S.X(x), x2: S.X(x), y1: 75, y2: 1005, stroke: c, "stroke-width": c === INK ? 9 : 5, ...(c === INK ? {} : { "stroke-dasharray": "18 14" }) }, Z)); [[2, 5.5, BLUE], [1.1, 3], [0.7, 6.6], [1.4, 1.2]].forEach(([x, y]) => add("circle", { cx: S.X(x), cy: S.Y(y), r: 21, fill: BLUE }, Z)); [[6, 2.4], [7.2, 5.5], [6.7, 1], [6.9, 6.9]].forEach(([x, y]) => add("circle", { cx: S.X(x), cy: S.Y(y), r: 21, fill: RED }, Z)); const za = add("path", { fill: INK }, Z), zn = mid(S.X(4), S.Y(4) - 50, "4", "xl shade", Z);
lesson((t) => {
  set(F.g, { o: show(0.1, "quiz-0.4") }); ["many:this", "many:this#2", "many:this#3"].forEach((m, i) => set(cand[i], { o: go(i === 1 ? "two:draw" : m) * (i === 2 ? 1 : 1 - 0.75 * go("fresh")) * (1 - go("road-0.1")) }));
  set(nw, { o: show("fresh:red", "road-0.1"), r: 25 + 10 * show("fresh:wrong", "fresh:standing") });
  const a = track(66, ["widen:turn", 1.4, 24], ["widen:wider", 1.4, 45]), n = dirs(a), hi = proj(n, REDS, Math.min), lo = proj(n, BLUES, Math.max), s = 0.12 + 0.88 * go("widen", 1.8), h = ((hi - lo) / 2) * s, c = (hi + lo) / 2, on = go("road:build"); F.road([n[0] / h, n[1] / h], -c / h, on, on);
  ring.forEach((e) => set(e, { o: show("touch:points", "ml:room") })); const mv = show("others:move", "score-0.3", 0.8); F.pts.forEach(({ x, y, e }, i) => { const free = i !== 0 && i !== 6, j = free ? 0.28 * mv : 0, q = t * 2 + i * 1.7, sg = i < 6 ? 1 : -1, ox = j * (Math.cos(q) + sg), oy = j * (Math.sin(q) + sg), k = go("ml:wobble", 0.6) * 0.45; set(e, { cx: P.X(x + ox + k * Math.cos(q * 1.4)), cy: P.Y(y + oy + k * Math.sin(q * 1.4)) }); });
  lab.forEach((e, i) => set(e, { o: go(["score:zero", "score:plus", "score:minus"][i]) * (1 - go("ml")) })); const wd = go("width", 0.9), m = 3, dd = 1 * wd; set(wide, { d: wd > 0.02 ? arrow(P.X(m), P.Y(m), P.X(m + dd), P.Y(m + dd), 14) + arrow(P.X(m), P.Y(m), P.X(m - dd), P.Y(m - dd), 14) : "", o: 1 - go("ml") }); halo.forEach((e) => set(e, { o: 0.8 * go("ml:room") }));
  set(Z, { o: go("quiz", 0.4) }); const q = go("answer:four", 0.8); set(za, { d: q > 0.02 ? arrow(S.X(4), S.Y(4), S.X(4 + 2 * q), S.Y(4), 16) + arrow(S.X(4), S.Y(4), S.X(4 - 2 * q), S.Y(4), 16) : "" }); set(zn, { o: q });
});''')

# ---------------------------------------------------------------- 14.2
lesson("14.2-support-vector-machine", "The support vector machine", "rule-0.3",
 d(330,"mid q","make this small","rule","dual-0.3") + d(400,"eq","½ ‖<i>w</i>‖<sup>2</sup>","rule","dual-0.3") + d(530,"mid q","with every point off the road","rule:every","soft-0.3") + d(530,"eq","+ "+g("<i>C</i> × fines"),"soft:price","dual-0.3")
 + d(700,"say","high <i>C</i>: bend","knob:high","knob:low-0.4") + d(700,"say","low <i>C</i>: stay wide","knob:low","dual-0.3")
 + d(330,"say","one pull per point","dual","build-0.3") + d(430,"say","most are zero","zero:zero","build-0.3")
 + d(330,"eq","<i>w</i> = "+r("¼ (4, 4)"),"build","dots-0.3") + d(440,"eq","<span style='padding-left:110px'>− "+b("¼ (2, 2)")+"</span>","build:minus","dots-0.3") + d(590,"eq","= (½, ½)","build:half","dots-0.3")
 + d(300,"mid q","score of (5.5, 3)","dots:score","ml-0.3") + d(375,"eq",r("¼ × 34"),"dots:dot","ml-0.3") + d(480,"eq","− "+b("¼ × 17"),"dots:pull","ml-0.3") + d(585,"eq","− 3 = "+r("1.25"),"dots:add","ml-0.3") + d(760,"say","only dot products","only:dot","ml-0.3")
 + d(330,"say","strong when data is small","ml",Q),
 [(385,"say","1000 points,<br>30 support vectors")], [(640,"eq",r("30"),"answer")],
 "A few points, and only dot products", "14.3 The kernel trick", r'''
const F = field("art"), { P } = F, odd = add("circle", { cx: P.X(3.4), cy: P.Y(3.7), r: 23, fill: BLUE, stroke: INK, "stroke-width": 6 }, F.g), fines = F.pts.map(() => add("line", { stroke: GOLD, "stroke-width": 11, "stroke-linecap": "round" }, F.g)), fo = add("line", { stroke: GOLD, "stroke-width": 11, "stroke-linecap": "round" }, F.g);
const pull = [[4, 4, RED, 1], [2, 2, BLUE, -1]].map(([x, y, c, s]) => ({ x, y, s, r: add("circle", { cx: P.X(x), cy: P.Y(y), r: 42, fill: "none", stroke: c, "stroke-width": 9 }, F.g), n: mid(P.X(x) + (s > 0 ? 88 : -20), P.Y(y) + (s > 0 ? 18 : 105), "¼", "lg " + (s > 0 ? "red" : "blue"), F.g) })), zs = F.pts.map(({ x, y }, i) => (i === 0 || i === 6 ? null : mid(P.X(x) + 48, P.Y(y) + 14, "0", "sm q", F.g)));
const links = pull.map(({ x, y, s }) => add("line", { x1: P.X(5.5), y1: P.Y(3), x2: P.X(x), y2: P.Y(y), stroke: s > 0 ? RED : BLUE, "stroke-width": 7, "stroke-dasharray": "16 12" }, F.g)), nw = add("circle", { cx: P.X(5.5), cy: P.Y(3), r: 30, fill: PAPER, stroke: INK, "stroke-width": 9 }, F.g), nq = mid(P.X(5.5), P.Y(3) + 16, "?", "sm bare", F.g);
const M = add("g", {}); add("rect", { x: 95, y: 330, width: 930, height: 400, fill: WHITE, stroke: RULE, "stroke-width": 5, rx: 14 }, M); ["from sklearn.svm import SVC", "", "model = SVC(kernel=\"linear\", C=1.0)", "model.fit(X, y)"].forEach((s, i) => add("text", { x: 135, y: 425 + i * 80, class: "mono", text: s }, M).style.fontSize = "38px");
const Z = add("g", {}), dots = Array.from({ length: 1000 }, (_, i) => add("circle", { cx: 116 + (i % 40) * 23, cy: 230 + Math.floor(i / 40) * 25, r: 8, fill: GREY }, Z)), keep = new Set(); for (let i = 0; keep.size < 30; i++) keep.add(Math.floor(uni(i, 5) * 1000));
const W = { base: [0.5, 0.5, -3], tight: [2.5926, 1.4815, -15.296], c1: [0.2767, 0.4118, -2.36], hard: [0.6173, 0.3704, -2.975], low: [0.3015, 0.2889, -2.019] }, to = (a, b, s) => { const na = Math.hypot(a[0], a[1]), nb = Math.hypot(b[0], b[1]), A = a.map((v) => v / na), B = b.map((v) => v / nb), h = 1 / na + (1 / nb - 1 / na) * s, D = A.map((v, i) => v + (B[i] - v) * s), n = Math.hypot(D[0], D[1]); return D.map((v) => v / n / h); };
lesson((t) => {
  set(F.g, { o: show(0.1, "ml-0.3") }); const back = go("dual-0.2", 0.8); let w = to(W.base, W.tight, go("bad:road-0.3", 1.6)); w = to(w, W.c1, go("soft:break-0.4", 1.4)); w = to(w, W.hard, go("knob:high-0.2", 1.1)); w = to(w, W.low, go("knob:low-0.3", 1.1)); w = to(w, W.base, back); F.road([w[0], w[1]], w[2]);
  set(odd, { o: go("bad:blue") * (1 - back) }); const fn = (e, x, y, s, o) => { const v = 1 - s * (w[0] * x + w[1] * y + w[2]), n2 = w[0] ** 2 + w[1] ** 2, q = Math.max(0, v); set(e, { x1: P.X(x), y1: P.Y(y), x2: P.X(x + (s * q * w[0]) / n2), y2: P.Y(y + (s * q * w[1]) / n2), o: q > 0.02 ? o : 0 }); }, on = go("soft:pay-0.4") * (1 - back); F.pts.forEach(({ x, y }, i) => fn(fines[i], x, y, i < 6 ? 1 : -1, on)); fn(fo, 3.4, 3.7, -1, on);
  const live = show("dual:give", "dots-0.2"); zs.forEach((e, i) => e && set(e, { o: go(`zero:zero+${(i * 0.06).toFixed(2)}`) * live })); F.pts.forEach(({ e }, i) => set(e, { o: i === 0 || i === 6 ? 1 : 1 - 0.65 * go("zero:only") })); pull.forEach(({ r, n }) => { set(r, { o: go("zero:only") }); set(n, { o: go("zero:pull#2") }); });
  links.forEach((e, i) => set(e, { o: go(`dots:each+${i * 0.3}`) })); set(nw, { o: go("dots:new"), fill: t > at("dots:add") + 0.5 ? RED : PAPER }); set(nq, { o: go("dots:new") * (1 - go("dots:add+0.3", 0.2)) });
  set(M, { o: show("ml-0.2", "quiz-0.4") }); set(Z, { o: go("quiz", 0.4) }); const a = go("answer", 0.6); dots.forEach((e, i) => { const k = keep.has(i); set(e, { o: k ? 1 : 1 - 0.75 * a, fill: k && a > 0.3 ? RED : GREY, r: k ? 8 + 5 * a : 8 }); });
});''')

# ---------------------------------------------------------------- 14.3
lesson("14.3-kernel-trick", "The kernel trick", "lift-0.3",
 d(330,"say","height = <i>x</i><sup>2</sup>","lift","ring-0.3") + d(430,"say",g("one straight cut"),"cut:one","ring-0.3") + d(330,"say","height = distance squared","ring","cost-0.3") + d(330,"say","new features from 100 inputs","cost","trick-0.3")
 + d(330,"say","we only need<br>dot products","trick","long-0.3") + d(330,"mid q","the long way: lift first","long:long","kern-0.3") + d(400,"eq","9 + 12 + 4 = "+g("25"),"long:dot","kern-0.3") + d(590,"mid q","the short way: stay on the ground","short","kern-0.3") + d(725,"eq","5<sup>2</sup> = "+g("25"),"short:square","kern-0.3")
 + d(330,"say","a kernel: how alike are two points?","kern","bell-0.3") + d(330,"mid q","distance <span id='bd'></span>","bell","ml-0.3") + d(400,"eq","alike: <span id='bk' class='red'></span>","bell","ml-0.3") + d(570,"say","behind it: endless dimensions","bell:endless","ml-0.3")
 + d(330,"say","the border can bend","ml",Q),
 [(385,"say","The dot product is 3.")], [(640,"eq","3<sup>2</sup> = "+g("9"),"answer")],
 "A dot product in a space you never visit", "14.4 Mercer’s theorem", r'''
const A = add("g", {}), P = plane({ x: [-3.2, 3.2], y: [-0.8, 9.6], step: [1, 0], parent: A }), xs = [-2.8, -2.4, -2.1, -1.8, -1, -0.6, -0.2, 0.3, 0.7, 1.1, 1.75, 2.2, 2.5, 2.9], par = add("path", { d: P.path((x) => x * x, -3.1, 3.1), fill: "none", stroke: RULE, "stroke-width": 9 }, A), cut = add("line", { x1: 95, y1: P.Y(2.2), y2: P.Y(2.2), stroke: GOLD, "stroke-width": 13 }, A), gc = [-1, 1].map((s) => add("path", { d: `M${P.X(s * Math.sqrt(2.2))} ${P.Y(2.2)}V${P.Y(-0.6)}`, stroke: GOLD, "stroke-width": 8, "stroke-dasharray": "16 12" }, A)), dt = xs.map((x) => ({ x, e: add("circle", { cx: P.X(x), r: 21, fill: Math.abs(x) < 1.4 ? BLUE : RED }, A) }));
const B = add("g", {}), iso = (x, y, z) => [560 + (x - y) * 88, 800 + (x + y) * 42 - z * 150], fl = add("path", { fill: "#e9e2d2" }, B), rb = [], poly = (z, s) => "M" + [[-s, -s], [s, -s], [s, s], [-s, s]].map(([x, y]) => iso(x, y, z).map((v) => v.toFixed(1)).join(" ")).join("L") + "Z"; fl.setAttribute("d", poly(0, 2.7));
for (let i = 0; i < 26; i++) { const q = 6.283 * uni(i, 1), r = 0.95 * Math.sqrt(uni(i, 2)); rb.push([r * Math.cos(q), r * Math.sin(q), BLUE]); } for (let i = 0; i < 40; i++) { const q = 0.157 * i, r = 1.85 + 0.4 * uni(i, 3); rb.push([r * Math.cos(q), r * Math.sin(q), RED]); } rb.sort((a, b) => a[0] + a[1] - b[0] - b[1]);
const lowG = add("g", {}, B), sheet = add("path", { fill: GOLD, "fill-opacity": 0.45, stroke: GOLD, "stroke-width": 5 }, B), highG = add("g", {}, B), bb = rb.map(([x, y, c]) => ({ x, y, e: add("circle", { r: 15, fill: c, stroke: PAPER, "stroke-width": 3 }, c === BLUE ? lowG : highG) }));
const C = add("g", {}), rows = [["pairs", 5050, "5,050"], ["threes", 171700, "171,700"], ["fours", 4421275, "4,421,275"]].map(([s, v, l], i) => { const y = 230 + i * 250, g = add("g", {}, C); add("text", { x: 130, y, class: "lg", text: s }, g); add("rect", { x: 130, y: y + 35, width: Math.max(4, (870 * v) / 4421275), height: 80, fill: RED }, g); add("text", { x: 1000, y, "text-anchor": "end", class: "lg red", text: l }, g); return g; });
const D = add("g", {}); add("rect", { x: 95, y: 90, width: 930, height: 400, rx: 20, fill: "#e4ebf3" }, D); add("rect", { x: 95, y: 640, width: 930, height: 330, rx: 20, fill: "#e9e2d2" }, D); add("text", { x: 125, y: 150, class: "sm q bare", text: "the higher space" }, D); add("text", { x: 125, y: 945, class: "sm q bare", text: "the ground" }, D);
const cell = (x, y, s, c, p) => { add("rect", { x: x - 65, y: y - 60, width: 130, height: 110, rx: 12, fill: c }, p); mid(x, y + 14, s, "on", p); }, gnd = [[["1", "2"], RED, 210], [["3", "1"], BLUE, 760]].map(([v, c, x]) => { const g = add("g", {}, D); v.forEach((s, i) => cell(x + i * 145, 755, s, c, g)); return g; }), sky = [[["1", "2.83", "4"], RED, 250], [["9", "4.24", "1"], BLUE, 400]].map(([v, c, y]) => { const g = add("g", {}, D); v.forEach((s, i) => cell(415 + i * 145, y, s, c, g)); return g; }), ups = [[282, 390], [832, 730]].map(([a, b]) => add("path", { d: arrow(a, 680, b, 505, 14), fill: GREY }, D)), dp = mid(557, 780, "·", "xl bare", D), five = mid(557, 890, "5", "xl shade bare", D);
const E = add("g", {}), K = plane({ x: [-4, 4], y: [-0.1, 1.15], step: [1, 0.5], parent: E }); add("path", { d: K.path((x) => k0(x, 0), -4, 4), fill: "none", stroke: RED, "stroke-width": 14 }, E); const kd = add("circle", { r: 26, fill: INK }, E), kv = add("line", { stroke: GOLD, "stroke-width": 9 }, E), kc = add("circle", { cx: K.X(0), cy: K.Y(0), r: 20, fill: BLUE }, E);
const H = add("g", {}), al = [[2, 2, 1], [4, 2.6, 1], [6.1, 3.1, 1]], pr = [], pb = []; for (let i = 0; i < 90 && pr.length < 34; i++) { const x = 0.5 + 7 * uni(i, 11), y = 0.5 + 7 * uni(i, 12), q = 4 + 1.7 * Math.sin(0.95 * x); if (Math.abs(y - q) > 0.75) (y > q ? pr : pb).push([x, y]); }
const fx = (x, y) => sum(pr.map(([a, b]) => k0(x, a, 0.95) * k0(y, b, 0.95))) / pr.length - sum(pb.map(([a, b]) => k0(x, a, 0.95) * k0(y, b, 0.95))) / pb.length; { let da = "", dc = ""; const n = 62, s = 15; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = fx(((i + 0.5) / n) * 8, 8 - ((j + 0.5) / n) * 8), q = `M${95 + i * s} ${75 + j * s}h${s}v${s}h${-s}Z`; if (v > 0) da += q; else dc += q; } add("path", { d: da, fill: "#f0cabf", "shape-rendering": "crispEdges" }, H); add("path", { d: dc, fill: "#c4d3e5", "shape-rendering": "crispEdges" }, H); } const HP = [pr, pb].map((S, i) => S.map(([x, y]) => add("circle", { cx: 95 + x * 116.25, cy: 1005 - y * 116.25, r: 18, fill: i ? BLUE : RED }, H)));
const Z = add("g", {}), z9 = Array.from({ length: 9 }, (_, i) => add("rect", { x: 260 + (i % 3) * 200, y: 240 + Math.floor(i / 3) * 200, width: 185, height: 185, rx: 14, fill: i < 3 ? RED : GOLD }, Z));
lesson((t) => {
  set(A, { o: show(0.1, "ring-0.3") }); const u = go("lift:height", 1.4); dt.forEach(({ x, e }) => set(e, { cy: P.Y(x * x * u) })); set(par, { o: u * 0.9 }); set(cut, { x2: 95 + 930 * go("cut:straight", 0.8), o: go("cut:straight", 0.2) }); gc.forEach((e) => set(e, { o: go("cut:two") }));
  set(B, { o: show("ring-0.2", "cost-0.3") }); const v = go("ring:lift", 1.5); bb.forEach(({ x, y, e }) => { const [a, b] = iso(x, y, (x * x + y * y) * v * 0.75); set(e, { cx: a, cy: b }); }); const sl = go("ring:slide", 1); set(sheet, { d: poly(1.35, 2.7), o: sl, transform: `translate(${-500 * (1 - sl)} 0)` });
  set(C, { o: show("cost-0.2", "trick-0.3") }); rows.forEach((e, i) => set(e, { o: go(["cost", "cost:inputs", "cost:millions"][i]) }));
  set(D, { o: show("trick-0.2", "kern-0.3") }); gnd.forEach((e, i) => set(e, { o: go(["long:one", "long:three"][i]) })); ups.forEach((e) => set(e, { o: go("long:lift") })); sky.forEach((e, i) => set(e, { o: go(`long:three#2+${i * 0.2}`) * (1 - 0.6 * go("short")) })); set(dp, { o: go("short:plain") }); set(five, { o: go("short:five") });
  set(E, { o: show("kern-0.2", "ml-0.3") }); const x = track(2.6, ["kern:alike-0.6", 1, 1.2], ["bell:close", 1, 0.25], ["bell:far", 1.2, 3.2]); set(kd, { cx: K.X(x), cy: K.Y(k0(x, 0)) }); set(kv, { x1: K.X(0), x2: K.X(x), y1: K.Y(0), y2: K.Y(0) }); $("bd").textContent = fix(x, 1); $("bk").textContent = fix(k0(x, 0), 2);
  set(H, { o: show("ml-0.2", "quiz-0.4") });
  set(Z, { o: go("quiz", 0.4) }); z9.forEach((e, i) => set(e, { o: i < 3 ? 1 : go(`answer+${(i * 0.05).toFixed(2)}`) }));
});''')

# ---------------------------------------------------------------- 14.4
lesson("14.4-mercer-and-rkhs", "Mercer and RKHS", "table:table-0.3",
 d(330,"say","how alike is each pair?","table:table","weird-0.3") + d(330,"say","alike with itself: 1<br>with the other: 2","weird:one-0.2","length-0.3") + d(330,"mid q","squared distance","length","test-0.3") + d(400,"eq","1 + 1 − 2 × 2","length:one","test-0.3") + d(505,"eq","= "+r("−2"),"length:minus#2","test-0.3") + d(670,"say","impossible","never:space-0.3","test-0.3")
 + d(330,"say","no negative eigenvalues","test","mercer-0.3") + d(330,"say","always passes?<br>Then it is a dot product, somewhere.","mercer:always","bumps-0.3")
 + d(330,"say","mix bumps,<br>get a function","bumps","space-0.3") + d(330,"say","reproducing kernel Hilbert space","space","calm-0.3")
 + d(330,"mid q","squared length","calm","ml-0.3") + d(400,"eq",b("1.2"),"calm:one","ml-0.3") + d(530,"eq",r("5.1"),"wild:five","ml-0.3") + d(330,"say","short = smooth","ml",Q),
 [(385,"say","Can this be a kernel?")], [(640,"eq","1 + 1 − 6 = "+r("−4"),"answer:one")],
 "A valid kernel is a dot product, somewhere", "14.5 Kernel ridge regression", r'''
const xs = [0, 0.5, 1.1, 2.6, 3.4], A = add("g", {}), H = heat(A, 260, 300, 660, xs.map((a) => xs.map((b) => k0(a, b, 0.9))));
xs.forEach((x, i) => { const cx = 260 + i * 132 + 63; add("circle", { cx, cy: 245, r: 24, fill: INK }, A); add("circle", { cx: 205, cy: 300 + i * 132 + 63, r: 24, fill: INK }, A); }); const ax = add("g", {}, A); add("line", { x1: 260, x2: 920, y1: 140, y2: 140, stroke: INK, "stroke-width": 5 }, ax); xs.forEach((x) => add("circle", { cx: 290 + x * 176, cy: 140, r: 20, fill: RED }, ax));
const two = (parent, off, y0, s = 200) => { const g = add("g", {}, parent); [[1, off], [off, 1]].forEach((r, i) => r.forEach((v, j) => { add("rect", { x: 560 - s + j * s, y: y0 + i * s, width: s - 12, height: s - 12, rx: 12, fill: i === j ? TG : TR }, g); mid(560 - s + j * s + s / 2 - 6, y0 + i * s + s / 2 + 36, v, "xl bare", g); })); ["a", "b"].forEach((c, i) => { mid(560 - s + i * s + s / 2 - 6, y0 - 26, c, "", g); mid(560 - s - 45, y0 + i * s + s / 2 + 14, c, "", g); }); return g; };
const B = add("g", {}); two(B, 2, 230, 220); const dist = add("g", {}, B); add("line", { x1: 330, x2: 790, y1: 850, y2: 850, stroke: INK, "stroke-width": 8, "stroke-dasharray": "18 14" }, dist); [["a", 330], ["b", 790]].forEach(([c, x]) => { add("circle", { cx: x, cy: 850, r: 24, fill: INK }, dist); mid(x, 930, c, "", dist); }); const q1 = mid(560, 825, "squared: −2", "red", dist), no = add("path", { d: "M500 790L620 910M620 790L500 910", stroke: RED, "stroke-width": 18, "stroke-linecap": "round" }, dist);
const C = add("g", {}), ev = [[0.61, [1.61, 0.39], 250], [2, [3, -1], 700]].map(([o, e, y], k) => { const g = add("g", {}, C); two2(g, o, y); const bs = e.map((v, i) => { const x = 640 + i * 190, z = y + 60; return [add("rect", { x, width: 120, y: v > 0 ? z - v * 75 + 0 : z, height: Math.abs(v) * 75, fill: v > 0 ? BLUE : RED }, g), mid(x + 60, v > 0 ? z - v * 75 - 20 : z + 75 + 56, fix(v, k ? 0 : 2), v > 0 ? "" : "red", g)]; }); add("line", { x1: 610, x2: 1000, y1: y + 60, y2: y + 60, stroke: INK, "stroke-width": 5 }, g); return g; });
function two2(g, off, y) { [[1, off], [off, 1]].forEach((r, i) => r.forEach((v, j) => { add("rect", { x: 170 + j * 150, y: y - 110 + i * 150, width: 140, height: 140, rx: 10, fill: i === j ? TG : TR }, g); mid(240 + j * 150, y - 22 + i * 150, v, "lg bare", g); })); }
mid(805, 130, "eigenvalues", "q", C);
const M = add("g", {}); add("rect", { x: 110, y: 250, width: 300, height: 520, rx: 24, fill: "#e9e2d2" }, M); add("rect", { x: 640, y: 170, width: 380, height: 680, rx: 24, fill: "#e4ebf3" }, M); mid(260, 840, "your points", "", M); mid(830, 920, "some space", "blue", M); const mp = [[180, 380, 800, 330], [300, 480, 920, 520], [210, 640, 760, 640]].map(([a, b, c, e]) => ({ a, b, c, e, r: add("path", { fill: BLUE }, M), l: add("path", { d: `M${a} ${b}Q${(a + c) / 2} ${Math.min(b, e) - 110} ${c} ${e}`, fill: "none", stroke: GREY, "stroke-width": 5, "stroke-dasharray": "12 12" }, M), k: add("circle", { cx: a, cy: b, r: 22, fill: INK }, M) })); add("circle", { cx: 700, cy: 780, r: 12, fill: INK }, M);
const D = add("g", {}), P = plane({ x: [-3, 6], y: [-1.6, 2.6], step: [1, 1], parent: D }), cs = [[-0.6, 1.2], [1.6, 1.7], [3.4, -1.1]], bp = cs.map(() => add("path", { fill: "none", stroke: GOLD, "stroke-width": 8, "stroke-dasharray": "14 12" }, D)), bd = cs.map(([c]) => add("circle", { cx: P.X(c), cy: P.Y(0), r: 20, fill: INK }, D)), sm = add("path", { fill: "none", stroke: RED, "stroke-width": 14, "stroke-linejoin": "round" }, D);
const E = add("g", {}), W = plane({ x: [-3, 4], y: [-1.9, 1.9], step: [1, 1], parent: E }), kk = Math.exp(-0.5), ca = 1 / (1 + kk), wa = 1 / (1 - kk), calm = (x) => ca * (k0(x, 0) + k0(x, 1)), wild = (x) => wa * (k0(x, 0) - k0(x, 1)), f1 = add("path", { fill: "none", stroke: BLUE, "stroke-width": 14 }, E), f2 = add("path", { fill: "none", stroke: RED, "stroke-width": 14 }, E), ep = [[0, 1, INK], [1, 1, BLUE], [1, -1, RED]].map(([x, y, c]) => add("circle", { cx: W.X(x), cy: W.Y(y), r: 25, fill: c, stroke: PAPER, "stroke-width": 5 }, E));
const Z = two("art", 3, 330, 220);
lesson((t) => {
  set(A, { o: show(0.1, "weird-0.3") }); H.cells.forEach((r, i) => r.forEach((e, j) => set(e, { o: go(`table:score+${((i + j) * 0.12).toFixed(2)}`) })));
  set(B, { o: show("weird-0.2", "test-0.3") }); set(dist, { o: go("length:squared") }); set(q1, { o: show("length:minus#2", "never:space") }); set(no, { o: go("never:space") });
  set(C, { o: show("test-0.2", "mercer-0.3") }); set(ev[0], { o: go("test") }); set(ev[1], { o: go("test:negative") });
  set(M, { o: show("mercer-0.2", "bumps-0.3") }); mp.forEach(({ c, e, r, l }, i) => { const s = go(`mercer:space+${i * 0.25}`, 0.8); set(l, { o: s }); set(r, { d: s > 0.05 ? arrow(700, 780, 700 + (c - 700) * s, 780 + (e - 780) * s, 13) : "" }); });
  set(D, { o: show("bumps-0.2", "calm-0.3") }); const hs = [track(0, ["bumps:bump", 0.8, 1], ["bumps:scale", 0.7, 1.2], ["space:lengths", 1, 0.5], ["space:name", 1, 1.3]), track(0, ["bumps:another", 0.8, 1.7], ["space:lengths", 1, -0.9], ["space:name", 1, 1.4]), track(0, ["bumps:mix", 0.8, -1.1], ["space:lengths", 1, 1.6], ["space:name", 1, 0.6])]; cs.forEach(([c], i) => { set(bp[i], { d: P.path((x) => hs[i] * k0(x, c, 0.8), -3, 6), o: Math.abs(hs[i]) > 0.01 ? 0.9 : 0 }); set(bd[i], { o: go(["bumps:point", "bumps:another", "bumps:mix"][i]) }); }); set(sm, { d: P.path((x) => sum(cs.map(([c], i) => hs[i] * k0(x, c, 0.8))), -3, 6), o: go("bumps:another") });
  set(E, { o: show("calm-0.2", "quiz-0.4") }); const a = line("calm:calm", 1.3), b = line("wild", 1.3), fd = go("ml:short"); set(f1, { d: W.path(calm, -3, -3 + 7 * a) }); set(f2, { d: W.path(wild, -3, -3 + 7 * b), o: 1 - 0.75 * fd }); set(ep[1], { o: go("calm") }); set(ep[2], { o: go("wild") * (1 - 0.75 * fd) });
  set(Z, { o: go("quiz", 0.4) });
});''')

# ---------------------------------------------------------------- 14.5
lesson("14.5-kernel-ridge-regression", "Kernel ridge regression", "endless-0.3",
 d(330,"say","endless curves","endless:endless","score-0.3") + d(330,"mid q","score of a curve","score","rep-0.3") + d(400,"say",g("misses")+" + λ × "+r("wiggles"),"score:misses-0.2","rep-0.3")
 + d(330,"say","one bump on each data point","rep","form-0.3") + d(560,"say","7 numbers to find","sum:seven","form-0.3")
 + d(330,"mid q","the bump heights","form","cost-0.3") + d(400,"eq","(<i>K</i> + λ<i>I</i>)<sup>−1</sup> <i>y</i>","form:solve-0.5","cost-0.3") + d(590,"mid q","λ = <span id='lm'></span>","low","cost-0.3")
 + d(330,"say","twice the data,<br>8 times the work","cost",Q),
 [(385,"say","200 data points")], [(640,"eq",r("200")+" heights","answer:two")],
 "One bump for each data point", "14.6 Gaussian processes", r'''
const X = [0.7, 1.6, 2.9, 4.1, 5.3, 6.6, 8.2], Y = [1.2, 2.7, 2.2, 3.9, 5.1, 3.7, 4.3], M0 = 3.3, S = 0.95, G = X.map((a) => X.map((b) => k0(a, b, S))), fit = (l) => solve(G.map((r, i) => r.map((v, j) => v + (i === j ? l : 0))), Y.map((v) => v - M0)), ev = (w) => (x) => M0 + sum(w.map((v, i) => v * k0(x, X[i], S)));
const A = add("g", {}), P = plane({ x: [0, 9], y: [0, 7], parent: A }), inn = clip(A, [95, 75, 930, 930]), rf = (k) => { const ws = [0, 1, 2, 3, 4, 5].map((i) => [1.1 * nrm(i, 20 + k), 6.28 * uni(i, 40 + k), 1.1 * nrm(i, 60 + k)]); return (x) => sum(ws.map(([a, b, c]) => c * Math.cos(a * 1.5 * x + b))); }, w0 = fit(0.001), alt = [1, 2, 3, 4, 5].map((k) => { const f = rf(k), c = solve(G.map((r, i) => r.map((v, j) => v + (i === j ? 1e-6 : 0))), X.map(f)); const h = (x) => ev(w0)(x) + f(x) - sum(c.map((v, i) => v * k0(x, X[i], S))); return add("path", { d: P.path(h, 0, 9, 220), fill: "none", stroke: [BLUE, GOLD, GREY, INK, "#7f97b5"][k - 1], "stroke-width": 7 }, inn); });
const bumps = X.map(() => add("path", { "fill-opacity": 0.35 }, inn)), base = add("line", { x1: 95, x2: 1025, y1: P.Y(M0), y2: P.Y(M0), stroke: GREY, "stroke-width": 5, "stroke-dasharray": "16 12" }, A), miss = X.map(() => add("line", { stroke: GOLD, "stroke-width": 13, "stroke-linecap": "round" }, A)), cv = add("path", { fill: "none", stroke: RED, "stroke-width": 14, "stroke-linejoin": "round" }, inn), pts = X.map((x, i) => add("circle", { cx: P.X(x), cy: P.Y(Y[i]), r: 23, fill: INK, stroke: PAPER, "stroke-width": 5 }, A));
const T = add("g", {}), H = heat(T, 215, 215, 690, G), dg = X.map((_, i) => add("rect", { x: 215 + i * H.s + 2, y: 215 + i * H.s + 2, width: H.s - 10, height: H.s - 10, fill: "none", stroke: GOLD, "stroke-width": 14 }, T)), tl = mid(557, 975, "the table of similarities, K", "q", T);
const C = add("g", {}), tb = [[170, 200], [500, 400]].map(([x, s]) => { const g = add("g", {}, C), n = s / 50; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) add("rect", { x: x + j * 50, y: 480 - s + i * 50, width: 46, height: 46, fill: i === j ? RED : TR }, g); return g; }), wk = [[170, 1], [500, 8]].map(([x, n]) => { const g = add("g", {}, C); for (let i = 0; i < n; i++) add("rect", { x: x + (i % 4) * 105, y: 660 + Math.floor(i / 4) * 105, width: 92, height: 92, rx: 10, fill: GOLD }, g); return g; }); mid(270, 560, "n points", "q", C); mid(700, 560, "2n points", "q", tb[1]); const wl = mid(560, 950, "work to solve", "shade", C);
const Z = add("g", {}), zd = Array.from({ length: 200 }, (_, i) => { const cx = 130 + (i % 20) * 45, cy = 260 + Math.floor(i / 20) * 60; return [add("circle", { cx, cy, r: 13, fill: INK }, Z), add("path", { d: `M${cx - 20} ${cy + 14}Q${cx - 8} ${cy + 12} ${cx} ${cy - 24}Q${cx + 8} ${cy + 12} ${cx + 20} ${cy + 14}Z`, fill: RED }, Z)]; });
lesson((t) => {
  set(A, { o: show(0.1, "form-0.3") + show("low-0.2", "cost-0.3") }); pts.forEach((e, i) => set(e, { o: go(0.4 + i * 0.2) })); alt.forEach((e, i) => set(e, { o: 0.85 * show(`endless+${i * 0.35}`, "score-0.1") }));
  const lg = track(-0.3, ["rep", 1.2, -2], ["low:near-0.4", 1.2, -5], ["high:up", 1.4, -0.2], ["high:far", 1.8, 1.6]), l = 10 ** lg, w = fit(l), sh = X.map((_, i) => go(`rep:sum+${(i * 0.3).toFixed(1)}`, 0.7)), f = ev(w); const part = t > at("rep") && t < at("form");
  set(cv, { d: P.path(f, 0, 9, 220), o: go("score:score") }); miss.forEach((e, i) => set(e, { x1: P.X(X[i]), x2: P.X(X[i]), y1: P.Y(Y[i]), y2: P.Y(f(X[i])), o: show("score:misses", "rep-0.1") + show("high:far", "cost-0.3") })); bumps.forEach((e, i) => { const h = w[i] * sh[i]; const lo = Math.max(0, X[i] - 2.9), hi = Math.min(9, X[i] + 2.9); set(e, { d: P.path((x) => M0 + h * k0(x, X[i], S), lo, hi, 80) + `L${P.X(hi)} ${P.Y(M0)}L${P.X(lo)} ${P.Y(M0)}Z`, fill: h > 0 ? RED : BLUE, o: (part ? 1 : 0) * go("rep:sum") }); }); set(base, { o: part ? go("rep:sum") : 0 });
  set(T, { o: show("form-0.2", "low-0.3") }); dg.forEach((e, i) => set(e, { o: go(`form:diagonal+${i * 0.08}`) })); const lr = Number(l.toPrecision(1)); $("lm").textContent = lr >= 1 ? String(lr) : lr.toFixed(Math.max(1, -Math.floor(Math.log10(lr) + 1e-9)));
  set(C, { o: show("cost-0.2", "quiz-0.4") }); set(tb[1], { o: go("cost:twice") }); wk.forEach((g, i) => set(g, { o: go(i ? "cost:eight" : "cost:solving") })); set(wl, { o: go("cost:solving") });
  set(Z, { o: go("quiz", 0.4) }); zd.forEach(([d0, p], i) => { set(p, { o: go(`answer+${(i * 0.004).toFixed(3)}`) }); });
});''')

# ---------------------------------------------------------------- 14.6
lesson("14.6-gaussian-processes", "Gaussian processes", "prior-0.3",
 d(330,"say","the kernel sets how curves look","prior:kernel","one-0.3") + d(560,"mid q","narrow kernel: nervous","short:narrow","short:wide-0.4") + d(560,"mid q","wide kernel: calm","short:wide","one-0.3")
 + d(330,"say","keep only the curves that hit the data","one:throw","mean-0.3") + d(330,"say",r("best guess"),"mean:best","next-0.3") + d(430,"say",g("doubt"),"band:doubt","next-0.3") + d(590,"say","at any input:<br>a bell curve","gauss","next-0.3")
 + d(330,"say","look where the best case is highest","next",Q) + d(590,"mid q","Bayesian optimization","ml:bayesian",Q),
 [(385,"say","Measured exactly.<br>The band there?")], [(640,"eq",g("0 wide"),"answer:zero")],
 "A guess, and how sure it is", "14.7 Random features", r'''
const X = [2.2, 5.1, 6.6, 1], Y = [0.9, -0.7, 0.35, -0.2], NX = 8.6, NY = 1.1, xs = Array.from({ length: 121 }, (_, i) => (i * 10) / 120), N = 14, D = 80;
const fn = (k, l) => { const w = Array.from({ length: D }, (_, i) => [nrm(i, 100 + k) / l, 6.2832 * uni(i, 300 + k), nrm(i, 500 + k) * Math.sqrt(2 / D)]); return (x) => sum(w.map(([a, b, c]) => c * Math.cos(a * x + b))); };
const A = add("g", {}), P = plane({ x: [0, 10], y: [-2.9, 2.9], step: [1, 1], parent: A }), inn = clip(A, [95, 75, 930, 930]), str = (ys) => ys.map((v, i) => `${i ? "L" : "M"}${P.X(xs[i]).toFixed(1)} ${P.Y(v).toFixed(1)}`).join("");
// What n measurements do: the mean, the spread, and how a prior curve is corrected.
const post = (n, px = X, py = Y) => { const x = px.slice(0, n), K = x.map((a, i) => x.map((b, j) => k0(a, b) + (i === j ? 1e-6 : 0))), al = solve(K, py.slice(0, n)), mean = xs.map((q) => sum(x.map((a, i) => al[i] * k0(q, a)))), sd = xs.map((q) => { const v = x.map((a) => k0(q, a)), s = solve(K, v); return Math.sqrt(Math.max(0, 1 - sum(v.map((a, i) => a * s[i])))); }); return { mean, sd, fixf: (f) => { const c = solve(K, x.map((a, i) => py[i] - f(a))); return xs.map((q) => f(q) + sum(x.map((a, i) => c[i] * k0(q, a)))); } }; };
const pal = [RED, BLUE, GOLD, GREY, INK, "#7f97b5", "#c98d6a"], fs = Array.from({ length: N }, (_, k) => fn(k, 1)), lay = (rows, w = 5) => { const g = add("g", {}, inn); rows.forEach((ys, k) => add("path", { d: str(ys), fill: "none", stroke: pal[k % 7], "stroke-width": w, "stroke-opacity": 0.75 }, g)); return g; };
const posts = [1, 2, 3, 4].map((n) => post(n)), g0 = lay(fs.map((f) => xs.map(f))), gN = lay(fs.map((_, k) => xs.map(fn(k, 0.35)))), gW = lay(fs.map((_, k) => xs.map(fn(k, 3)))), gs = posts.map((p) => lay(fs.map((f) => p.fixf(f)))), P5 = post(5, [...X, NX], [...Y, NY]);
const band = add("path", { fill: GOLD, "fill-opacity": 0.4 }, inn), mean = add("path", { fill: "none", stroke: RED, "stroke-width": 14 }, inn), sl = add("path", { fill: "none", stroke: BLUE, "stroke-width": 11 }, inn), sll = add("line", { y1: 75, y2: 1005, stroke: BLUE, "stroke-width": 5, "stroke-dasharray": "14 12" }, inn), upper = add("path", { fill: "none", stroke: INK, "stroke-width": 9 }, inn), ar = add("path", { fill: INK }, inn), pts = [...X, NX].map((x, i) => add("circle", { cx: P.X(x), cy: P.Y([...Y, NY][i]), r: 24, fill: i < 4 ? INK : BLUE, stroke: PAPER, "stroke-width": 5 }, A));
const ring = add("circle", { cx: P.X(5.1), cy: P.Y(-0.7), r: 55, fill: "none", stroke: RED, "stroke-width": 10 }, A);
lesson((t) => {
  const nar = show("short:narrow", "short:wide", 0.6), wid = show("short:wide", "one-0.1", 0.6), ms = ["one:measure+0.6", "more:another", "more:another#2", "more:crowd-0.4"], on = ms.map((m) => go(m, 0.8)), thin = go("mean:middle", 0.8); set(A, { o: show(0.1, 9999) });
  set(g0, { o: go(0.3, 1) * (1 - nar) * (1 - wid) * (1 - go("one:throw-0.3", 0.9)) }); set(gN, { o: nar }); set(gW, { o: wid }); gs.forEach((g, i) => set(g, { o: (i ? on[i] : go("one:throw", 0.9)) * (i < 3 ? 1 - on[i + 1] : 1) * (1 - 0.72 * thin) * (1 - 0.6 * go("next")) })); [...X, NX].forEach((_, i) => set(pts[i], { o: i < 4 ? go(["one:one", "more:another", "more:another#2", "more:crowd-0.4"][i]) : go("ml:tune-0.5") * (1 - go("quiz-0.3")) }));
  const u = go("ml:tune", 1.2) * (1 - go("quiz-0.3")), p = posts[3], mn = p.mean.map((v, i) => v + (P5.mean[i] - v) * u), sd = p.sd.map((v, i) => v + (P5.sd[i] - v) * u); set(mean, { d: str(mn), o: thin }); set(band, { d: str(mn.map((v, i) => v + 2 * sd[i])) + xs.map((_, i) => { const j = 120 - i; return `L${P.X(xs[j]).toFixed(1)} ${P.Y(mn[j] - 2 * sd[j]).toFixed(1)}`; }).join("") + "Z", o: go("band:width") });
  const q = track(3.6, ["gauss:heights", 1.5, 6.1], ["gauss:follow", 1.5, 8.4]), qi = Math.round(q * 12), so = show("gauss:inputs", "next-0.2"), m = mn[qi], s = Math.max(0.05, sd[qi]); let d = ""; for (let i = 0; i <= 60; i++) { const z = -3 + i * 0.1; d += `${i ? "L" : "M"}${(P.X(q) + 130 * Math.exp((-z * z) / 2)).toFixed(1)} ${P.Y(m + z * s).toFixed(1)}`; } set(sl, { d, o: so * go("gauss:bell-0.6") }); set(sll, { x1: P.X(q), x2: P.X(q), o: so });
  const no = show("next:possible-0.5", "ml:tune-0.4"), best = p.mean.map((v, i) => v + 2 * p.sd[i]).reduce((b, v, i, a) => (v > a[b] ? i : b), 0); set(upper, { d: str(p.mean.map((v, i) => v + 2 * p.sd[i])), o: no }); const by = P.Y(p.mean[best] + 2 * p.sd[best]); set(ar, { d: arrow(P.X(xs[best]), by - 170, P.X(xs[best]), by - 14, 20), o: show("next:highest", "ml:tune-0.4") });
  set(ring, { o: go("quiz", 0.4) });
});''')

# ---------------------------------------------------------------- 14.7
lesson("14.7-random-features-nystrom", "Random features and Nyström", "huge-0.3",
 d(330,"mid q","100,000 points","huge:hundred","idea-0.3") + d(400,"eq","10<sup>10</sup> numbers","huge:ten","idea-0.3") + d(530,"eq",r("80 GB"),"huge:eighty","idea-0.3")
 + d(330,"say",r("the bell kernel"),"idea:bell","feat-0.3") + d(480,"eq","<span id='nw' class='blue'></span>","wave:wave","feat-0.3")
 + d(330,"say","one number for each wave","feat","fast-0.3") + d(560,"say","list · list ≈ kernel","feat:dot","fast-0.3") + d(330,"say","a plain linear model, no giant table","fast:plain","err-0.3")
 + d(330,"say","4 times the waves:<br>half the error","err","nys-0.3") + d(330,"say",r("landmarks"),"nys",Q) + d(430,"say","compare with these only","nys:compare","thin-0.3") + d(430,"say","one thin strip of the table","thin","thin:rebuild-0.5") + d(430,"say","rebuild the rest from the strip","thin:rebuild-0.3",Q),
 [(385,"say","From 100 waves<br>to 400")], [(640,"eq","error ÷ 2","answer:halves")],
 "A few waves, or a few points, will do", "14.8 Comparing distributions", r'''
const T0 = add("g", {}), bigs = [4, 8, 16, 32].map((n) => { const g = add("g", {}, T0), s = 760 / n; let a = "", b = ""; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const q = `M${(180 + j * s).toFixed(1)} ${(160 + i * s).toFixed(1)}h${(s * 0.9).toFixed(1)}v${(s * 0.9).toFixed(1)}h${(-s * 0.9).toFixed(1)}Z`; if (i === j) a += q; else b += q; } add("path", { d: b, fill: TR }, g); add("path", { d: a, fill: RED }, g); return g; });
const A = add("g", {}), P = plane({ x: [-6, 6], y: [-1.15, 1.15], step: [1, 0.5], parent: A }), ws = Array.from({ length: 200 }, (_, i) => nrm(i, 900)), avg = (n, o = 0) => (x) => sum(ws.slice(o, o + n).map((w) => Math.cos(w * x))) / n; add("path", { d: P.path((x) => k0(x, 0), -6, 6), fill: "none", stroke: TR, "stroke-width": 22 }, A);
const one = [0, 1, 2, 3, 4].reduce((a, i) => (Math.abs(Math.abs(ws[i]) - 1.5) < Math.abs(Math.abs(ws[a]) - 1.5) ? i : a), 0), sets = [[1, one], [5, 0], [200, 0]].map(([n, o]) => add("path", { d: P.path(avg(n, o), -6, 6, 400), fill: "none", stroke: BLUE, "stroke-width": 11 }, A)), solo = [0, 1, 2, 3, 4].map((o) => add("path", { d: P.path(avg(1, o), -6, 6, 400), fill: "none", stroke: GREY, "stroke-width": 4 }, A));
const F = add("g", {}), lst = [["x", RED, 0.4, 300], ["z", BLUE, 1.1, 560]].map(([s, c, x, y], k) => { const g = add("g", {}, F); mid(150, y + 68, s, "lg", g).style.fontStyle = "italic"; Array.from({ length: 8 }, (_, i) => { const v = Math.cos(ws[i + 20] * x + 6.28 * uni(i, 77)); add("rect", { x: 220 + i * 98, y, width: 88, height: 100, rx: 10, fill: col(PAPER, c, 0.15 + 0.4 * (v + 1)) }, g); }); return g; }); mid(612, 780, "… one number for each wave", "q", F);
const V = add("g", {}); const tall = [[170, 200, RED], [560, 440, GREY]]; { let a = "", b = ""; for (let i = 0; i < 28; i++) { for (let j = 0; j < 5; j++) a += `M${170 + j * 26} ${160 + i * 26}h23v23h-23Z`; for (let j = 0; j < 20; j++) b += `M${480 + j * 26} ${160 + i * 26}h23v23h-23Z`; } add("path", { d: a, fill: RED }, V); } const big = add("g", {}, V); { let b = ""; for (let i = 0; i < 20; i++) for (let j = 0; j < 20; j++) b += `M${480 + j * 26} ${264 + i * 26}h23v23h-23Z`; add("path", { d: b, fill: RULE }, big); add("path", { d: "M480 264L1000 784M1000 264L480 784", stroke: RED, "stroke-width": 18, "stroke-linecap": "round" }, big); } mid(235, 960, "short lists", "", V); mid(740, 960, "giant table", "q", big);
const E = add("g", {}), Pe = plane({ x: [0, 500], y: [0, 1.6], step: [100, 0.5], box: [190, 90, 810, 790], parent: E }), ef = (n) => 10 / Math.sqrt(n); add("path", { d: Pe.path(ef, 40, 500), fill: "none", stroke: RED, "stroke-width": 14 }, E); [100, 200, 300, 400].forEach((v) => mid(Pe.X(v), 940, v, "sm q", E)); mid(595, 1005, "number of waves", "q", E); add("text", { x: 380, y: 130, class: "q", text: "typical error" }, E); const ed = add("circle", { r: 26, fill: INK }, E), el = add("path", { fill: "none", stroke: GOLD, "stroke-width": 9, "stroke-dasharray": "16 12" }, E), el2 = add("path", { fill: "none", stroke: GOLD, "stroke-width": 9, "stroke-dasharray": "16 12", d: `M${Pe.X(0)} ${Pe.Y(1)}H${Pe.X(100)}V${Pe.Y(0)}` }, E);
const n = 26, S = 0.9, ps = Array.from({ length: n }, (_, i) => (i * 8) / (n - 1) + 0.12 * nrm(i, 40)).sort((a, b) => a - b), LM = [2, 7, 12, 18, 23], Km = ps.map((a) => ps.map((b) => k0(a, b, S))), Wm = LM.map((i) => LM.map((j) => Km[i][j] + (i === j ? 1e-9 : 0))), Kn = ps.map((_, i) => { const c = solve(Wm, LM.map((l) => Km[i][l])); return ps.map((_, j) => sum(c.map((v, q) => v * Km[j][LM[q]]))); });
const Y0 = add("g", {}), NX = (x) => 150 + x * 102, npt = ps.map((x, i) => ({ x, i, y: 330 + 130 * nrm(i, 41) * 0.6, lm: LM.includes(i) })), nl = npt.map((p) => LM.map((l) => add("line", { x1: NX(p.x), y1: p.y, x2: NX(npt[l].x), y2: npt[l].y, stroke: RED, "stroke-width": 3, "stroke-opacity": Km[p.i][l] }, Y0))).flat(), nd = npt.map((p) => add("circle", { cx: NX(p.x), cy: p.y, r: 19, fill: BLUE }, Y0));
const Y1 = add("g", {}), Hn = heat(Y1, 200, 160, 750, Kn);
lesson((t) => {
  set(T0, { o: show(0.1, "idea-0.3") }); const lv = ["big", "big:row", "big:every", "huge"].map((m, i) => (i ? go(m) : 1)); bigs.forEach((g, i) => set(g, { o: lv[i] * (i < 3 ? 1 - lv[i + 1] : 1) }));
  set(A, { o: show("idea-0.2", "feat-0.3") }); const a = ["wave", "few:average", "lots:average"].map((m) => go(m)); sets.forEach((e, i) => set(e, { o: a[i] * (i < 2 ? 1 - a[i + 1] : 1) })); solo.forEach((e) => set(e, { o: 0.6 * a[1] * (1 - a[2]) })); $("nw").textContent = t < at("few:average") ? "1 wave" : t < at("lots:average") ? "5 waves" : "200 waves";
  set(F, { o: show("feat-0.2", "fast-0.3") }); lst.forEach((g, i) => set(g, { o: go(i ? "feat:short" : "feat") })); set(V, { o: show("fast-0.2", "err-0.3") }); set(big, { o: go("fast:no") });
  const z = t > at("quiz-0.4"); set(E, { o: show("err-0.2", "nys-0.3") + go("quiz", 0.4) }); const x = z ? track(100, ["answer", 1.2, 400]) : track(100, ["err:four", 1.4, 400]); set(ed, { cx: Pe.X(x), cy: Pe.Y(ef(x)) }); set(el, { d: `M${Pe.X(0)} ${Pe.Y(ef(x))}H${Pe.X(x)}V${Pe.Y(0)}` });
  set(Y0, { o: show("nys-0.2", "thin-0.3") }); nd.forEach((e, i) => { const l = npt[i].lm, s = l ? go("nys:landmark") : 0; set(e, { r: 19 + 15 * s, fill: s > 0.5 ? RED : BLUE }); }); nl.forEach((e, i) => set(e, { o: go(`nys:compare+${(Math.floor(i / 5) * 0.03).toFixed(2)}`) }));
  set(Y1, { o: show("thin-0.2", "quiz-0.4") }); const rb = go("thin:rebuild", 0.1); Hn.cells.forEach((r, i) => r.forEach((e, j) => set(e, { o: LM.includes(j) ? go("thin:strip") : 0.1 + 0.9 * go(`thin:rebuild+${(Math.min(...LM.map((l) => Math.abs(l - j))) * 0.25).toFixed(2)}`, 0.5) * (rb > 0 ? 1 : 0) })));
});''')

# ---------------------------------------------------------------- 14.8
lesson("14.8-mmd", "Comparing distributions", "means-0.3",
 d(330,"say","same average","means:same","bump-0.3") + d(430,"say","different spread","fool:spread","bump-0.3") + d(330,"say",f"average the {r('red')} bumps","bump:average","gap-0.3") + d(430,"say",f"average the {b('blue')} bumps","both:blue","gap-0.3")
 + d(330,"say","red − blue","gap","three-0.3") + d(480,"say","the size of this gap: MMD","mmd:number-0.3","three-0.3") + d(710,"mid q","zero only when they are the same","zero:zero","three-0.3")
 + d(250,"mid q","the squared gap","three","ml-0.3") + d(330,"say",r("red with red"),"parts:reds","ml-0.3") + d(430,"say","+ "+b("blue with blue"),"parts:blues","ml-0.3") + d(530,"say","− 2 × "+g("red with blue"),"parts:twice","ml-0.3")
 + d(330,"mid q","squared gap","ml",Q) + d(400,"eq","<span id='mm' class='shade'></span>","ml",Q),
 [(385,"say","0.8, 0.8,<br>and 0.8 across")], [(640,"eq","1.6 − 1.6 = "+g("0"),"answer")],
 "Turn piles into landscapes, measure the gap", "15.1 Nearest neighbours", r'''
const n = 16, raw = (s, k) => { const v = Array.from({ length: n }, (_, i) => nrm(i, k)), m = sum(v) / n, q = Math.sqrt(sum(v.map((x) => (x - m) ** 2)) / n); return v.map((x) => ((x - m) / q) * s).sort((a, b) => a - b); }, RD = raw(2.1, 3), BL = raw(0.75, 8), S = 0.6, land = (D) => (x) => sum(D.map((d) => k0(x, d, S))) / n, fr = land(RD), fb = land(BL), av = (A, B) => sum(A.map((a) => sum(B.map((b) => k0(a, b, S))))) / n / n;
const A = add("g", {}), P = plane({ x: [-5.5, 5.5], y: [-0.42, 0.72], step: [1, 0], parent: A }), la = add("path", { d: area(P, fr, -5.5, 5.5), fill: RED, "fill-opacity": 0.35, stroke: RED, "stroke-width": 9 }, A), lb = add("path", { d: area(P, fb, -5.5, 5.5), fill: BLUE, "fill-opacity": 0.35, stroke: BLUE, "stroke-width": 9 }, A), gp = add("path", { d: area(P, (x) => Math.max(0, fr(x) - fb(x)), -5.5, 5.5, 400), fill: RED }, A), gn = add("path", { d: area(P, (x) => Math.min(0, fr(x) - fb(x)), -5.5, 5.5, 400), fill: BLUE }, A);
const small = RD.map((d) => add("path", { d: P.path((x) => 0.2 * k0(x, d, S), -5.5, 5.5), fill: "none", stroke: RED, "stroke-width": 5, "stroke-opacity": 0.6 }, A)), dr = RD.map((x, i) => add("circle", { cx: P.X(x), fill: RED, r: 17, "fill-opacity": 0.85 }, A)), db = BL.map((x, i) => add("circle", { cx: P.X(x), fill: BLUE, r: 17, "fill-opacity": 0.85 }, A)), mt = [0.34, 0.12].map((y) => add("path", { d: `M${P.X(0)} ${P.Y(y - 0.09)}V${P.Y(y + 0.09)}`, stroke: INK, "stroke-width": 12 }, A)), sp = [[2.1, 0.34], [0.75, 0.12]].map(([s, y]) => add("path", { d: arrow(P.X(0), P.Y(y - 0.075), P.X(s), P.Y(y - 0.075), 9) + arrow(P.X(0), P.Y(y - 0.075), P.X(-s), P.Y(y - 0.075), 9), fill: GOLD }, A)), tx = [mid(P.X(-2.9), P.Y(-0.12), "more red", "red", A), mid(P.X(2.6), P.Y(-0.24), "more blue", "blue", A)];
const T = add("g", {}), hs = [[RD, RD, RED, 110, 150, "red with red"], [BL, BL, BLUE, 590, 150, "blue with blue"], [RD, BL, GOLD, 350, 600, "red with blue"]].map(([a, b, c, x, y, s]) => { const g = heat(T, x, y, 360, a.map((p) => b.map((q) => k0(p, q, S))), c).g; mid(x + 180, y - 24, s, c === RED ? "red" : c === BLUE ? "blue" : "shade", g); return g; });
const D = add("g", {}), Pd = plane({ x: [-5.5, 5.5], y: [-0.1, 0.72], step: [1, 0], parent: D }), d1 = add("path", { d: area(Pd, fb, -5.5, 5.5), fill: BLUE, "fill-opacity": 0.4, stroke: BLUE, "stroke-width": 9 }, D), d2 = add("path", { fill: RED, "fill-opacity": 0.4, stroke: RED, "stroke-width": 9 }, D), dl = [mid(Pd.X(0), 0, "real", "blue", D), mid(0, 0, "new", "red", D)]; set(dl[0], { y: Pd.Y(0) + 72 }); set(dl[1], { y: 180 });
const Z = add("g", {}); [[RED, 200], [BLUE, 480], [GOLD, 760]].forEach(([c, x], i) => { add("rect", { x: x - 20, y: 360, width: 230, height: 230, rx: 16, fill: c }, Z); mid(x + 95, 508, "0.8", "xl " + (i === 2 ? "bare" : "on"), Z).style.fontSize = "100px"; mid(x + 95, 660, ["red", "blue", "across"][i], "", Z); });
lesson((t) => {
  set(A, { o: show(0.1, "three-0.3") }); const dn = go("bump", 0.9), gg = go("gap", 0.8), out = 1 - gg; dr.forEach((e, i) => set(e, { cy: P.Y(0.34 * (1 - dn)) + 0, o: go(0.3 + i * 0.05) * (1 - 0.6 * go("bump:average")) * out })); db.forEach((e, i) => set(e, { cy: P.Y(0.12 + (-0.06 - 0.12) * dn), o: go(0.9 + i * 0.05) * (1 - 0.75 * dn + 0.75 * go("both:blue")) * out }));
  mt.forEach((e) => set(e, { o: show("means:averages", "bump-0.1") })); sp.forEach((e, i) => set(e, { o: show(i ? "fool:one#2" : "fool:spread", "bump-0.1") })); small.forEach((e, i) => set(e, { o: show(`bump:bump+${(i * 0.06).toFixed(2)}`, "bump:average+0.3") })); set(la, { o: go("bump:average", 0.8) * (1 - 0.85 * gg) }); set(lb, { o: go("both:blue", 0.8) * (1 - 0.85 * gg) }); [gp, gn].forEach((e) => set(e, { o: gg })); tx.forEach((e, i) => set(e, { o: go(i ? "gap:blue" : "gap:red") }));
  set(T, { o: show("three-0.2", "ml-0.3") }); hs.forEach((g, i) => set(g, { o: go(["parts:reds", "parts:blues", "parts:twice"][i]) + 0.35 * go(`three+${i * 0.2}`) * (1 - go(["parts:reds", "parts:blues", "parts:twice"][i])) }));
  set(D, { o: show("ml-0.2", "quiz-0.4") }); const s = track(2.6, ["ml:match", 1.6, 0], ["ml:drifted", 1.8, 2.2]), M = BL.map((x) => x + s), f = land(M); set(d2, { d: area(Pd, f, -5.5, 5.5) }); set(dl[1], { x: Pd.X(s), y: Pd.Y(0.67) }); $("mm").textContent = fix(2 * av(BL, BL) - 2 * av(BL, M), 2);
  set(Z, { o: go("quiz", 0.4) });
});''')
