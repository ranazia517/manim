"""Module 25, high-dimensional probability: words and pictures of its five lessons."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parents[1]), str(Path(__file__).parent)]
from build import *
from drawing import *

HDP = "Roman Vershynin, High-Dimensional Probability (free draft): https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html"
NRM = "Roman Vershynin, Introduction to the Non-Asymptotic Analysis of Random Matrices: https://arxiv.org/abs/1011.3027"

script("25.1-sub-gaussian-and-sub-exponential", title="Sub-Gaussian and sub-exponential variables", yt="Sub-Gaussian and Sub-Exponential Tails | ML Math 25.1",
 about="How likely is something extreme? For some random numbers, a big surprise is almost impossible. For others it is only rare. This lesson compares light and heavier tails, shows why averages of bounded things behave so well, and names the two classes that expert proofs are built on.",
 learn=["What a tail is, and why its speed matters", "What sub-Gaussian means", "What sub-exponential means, with a squared Gaussian as example", "What Hoeffding and Bernstein bounds say about averages"],
 refs=[HDP + " (chapter 2)", NRM], tags=["sub-Gaussian", "sub-exponential", "Hoeffding inequality", "Bernstein inequality", "concentration"],
 lines=[
 ("flip","Flip a fair coin a hundred times. You expect fifty heads. How likely are sixty or more?",.6,"How likely is a surprise?"),
 ("small","About three percent. With a thousand flips, six hundred or more has a chance below one in a hundred million.",1.2),
 ("tail","The far end of a distribution is called its tail. What matters is how fast it dies.",1.1,"Tails"),
 ("two","Here are two curves with the same spread. Close to the middle they are alike. Now look at the tails on a logarithmic scale.",1.4),
 ("gap","The Gaussian falls like a parabola, the other one like a straight line. At six standard deviations, they differ by a factor of a hundred thousand.",1.5),
 ("subg","If a tail dies at least as fast as a Gaussian, we call the variable sub-Gaussian. Everything bounded is in this class, a coin flip too.",1.2,"Sub-Gaussian"),
 ("sube","If it dies like e to the minus t, or faster, it is sub-exponential. Square a Gaussian, and you land here.",1.3,"Sub-exponential"),
 ("why","Why care? Because the class survives when you add. The sum of independent sub-Gaussian variables is sub-Gaussian again.",1.1,"Adding up"),
 ("hoeff","So the average of many bounded numbers has a tiny tail. This is Hoeffding's bound. The number of samples sits in the exponent.",1.4),
 ("bern","For sub-exponential variables, Bernstein's bound has two parts. Near the middle it is Gaussian. Far out it is exponential.",1.3),
 ("quiz","Your turn. A number always lies between minus one and one. Is it sub-Gaussian?",4.5,"Your turn"),
 ("answer","Yes. Beyond one, its tail is exactly zero.",1),
 ("end","Know how fast the tail dies, and you can bound the surprise.",1)])
script("25.2-random-projections", title="Random projections", yt="Random Projections: The Johnson-Lindenstrauss Lemma | ML Math 25.2",
 about="Throw your data onto a few random directions, and the distances between the points hardly change. It sounds impossible. This lesson runs the experiment, shows why it works, and explains a surprise: the number of directions you need does not depend on how many features you had.",
 learn=["How to project with a random matrix", "Why a random projection keeps lengths", "What the Johnson-Lindenstrauss lemma says", "What sets the number of dimensions"],
 refs=["Dasgupta and Gupta, An Elementary Proof of a Theorem of Johnson and Lindenstrauss: https://cseweb.ucsd.edu/~dasgupta/papers/jl.pdf", HDP + " (chapter 5)"], tags=["Johnson-Lindenstrauss", "random projection", "dimensionality reduction"],
 lines=[
 ("many","Sixty points, and every point has a thousand features. We want far fewer numbers, but the same distances.",.6,"Too many features"),
 ("rand","Here is a bold idea. Do not look at the data at all. Fill a matrix with random numbers, and multiply.",1.1,"Just use chance"),
 ("ten","Compare every distance after with the same distance before. A ratio of one is perfect. With ten random directions, it is rough.",1.4,"The experiment"),
 ("more","With one hundred, better. With four hundred, nearly every distance is right within ten percent.",1.5),
 ("why","Why does it work? Take one difference between two points. Each random direction measures its length once, with a lot of noise.",1.1,"Why it works"),
 ("avg","The average of many noisy measurements is very close to the truth. Its tail is tiny, as in the last lesson.",1.2),
 ("pairs","There are many pairs, and all must come out well. But the chance to fail falls so fast that it pays for all of them.",1.2),
 ("jl","This is the Johnson Lindenstrauss lemma. The number of directions grows with the logarithm of the number of points.",1.2,"The lemma"),
 ("free","Look at what is missing. The number of features does not appear. A thousand or a billion, it is the same.",1.2),
 ("eps","The error does appear, and it is squared. Precision is expensive.",1),
 ("quiz","Your turn. You want half the error. How many times more directions do you need?",4.5,"Your turn"),
 ("answer","Four times. The error is squared.",1),
 ("end","A few random directions keep all the distances.",1)])
script("25.3-matrix-concentration", title="Matrix concentration", yt="Matrix Concentration Inequalities, Visually | ML Math 25.3",
 about="Averages of random numbers settle down. So do averages of random matrices, and that is why a covariance measured from data can be trusted. This lesson watches an ellipse settle, measures the error in its worst direction, and shows the small price for having many directions.",
 learn=["What it means that a random matrix concentrates", "Why the error is measured in the worst direction", "How checking many directions costs only a logarithm", "What the matrix Bernstein inequality says"],
 refs=["Joel Tropp, An Introduction to Matrix Concentration Inequalities: https://arxiv.org/abs/1501.01571", HDP + " (chapters 4 and 5)"], tags=["matrix concentration", "matrix Bernstein", "covariance estimation", "spectral norm"],
 lines=[
 ("cloud","Here is a cloud of points. Its covariance is a matrix, and we can draw it as an ellipse.",.6,"A matrix from data"),
 ("few","But we only see samples. With ten points, the ellipse we measure is off. Take another ten, and it is off in another way.",1.6),
 ("settle","With a hundred, it is close. With a thousand, it hardly moves. The random matrix has settled near the true one.",1.8,"It settles down"),
 ("sum","This matrix is an average. Every point adds one small matrix of its own.",1.1),
 ("norm","How far off is it? Look in every direction, and take the worst one. This is the spectral norm of the error.",1.7,"The worst direction"),
 ("one","In one fixed direction, the error is an average of plain numbers. We already know that its tail is tiny.",1.1),
 ("net","But there are endless directions. So check a net of a few, close enough together. In between, not much can happen.",1.5,"Many directions"),
 ("bern","The matrix Bernstein inequality says it in one line. It is the bound for numbers, times the dimension.",1.2,"Matrix Bernstein"),
 ("log","The exponent beats that factor quickly. In the end, the dimension costs only its logarithm.",1.1),
 ("quiz","Your turn. In one direction, the chance of trouble is one in a million. You check a thousand directions. What is the chance of any trouble, at most?",5,"Your turn"),
 ("answer","A thousand times one millionth. One in a thousand.",1),
 ("end","Averages of matrices settle down too, in every direction at once.",1)])
script("25.4-random-matrix-theory", title="Random matrix theory", yt="Random Matrix Theory: Wigner and Marchenko-Pastur | ML Math 25.4",
 about="Fill a big matrix with noise and compute its eigenvalues. You might expect a mess, but you get a perfect half circle. This lesson shows that law, its cousin for data matrices, and how it tells you which principal components are only noise.",
 learn=["Why eigenvalues of noise form a semicircle", "Why the kind of noise does not matter", "What the Marchenko-Pastur law says about covariance matrices", "How to tell signal from noise in PCA"],
 refs=["Terence Tao, Topics in Random Matrix Theory (free draft): https://terrytao.files.wordpress.com/2011/02/matrix-book.pdf", NRM, HDP + " (chapter 4)"], tags=["random matrix theory", "Wigner semicircle", "Marchenko-Pastur", "eigenvalues", "PCA"],
 lines=[
 ("noise","Take a large symmetric matrix, and fill it with random numbers. Pure noise.",.6,"A matrix of noise"),
 ("eig","Now compute its eigenvalues, three hundred of them, and count where they fall.",1.2),
 ("semi","They do not spread out like a bell. They fill a half circle, with sharp edges at minus two and two. This is Wigner's semicircle law.",1.8,"The semicircle"),
 ("coin","Use coin flips in place of Gaussian numbers, and the picture is the same. Only the variance matters.",1.6),
 ("data","Data gives another matrix. Take twelve hundred samples with three hundred features, all independent, all with variance one.",1.1,"Noise in data"),
 ("true","The true covariance is the identity, so every true eigenvalue is one. But look at what we measure.",1.5),
 ("mp","They spread from a quarter to two and a quarter. This shape is the Marchenko Pastur law.",1.4,"Marchenko-Pastur"),
 ("ratio","The width depends on one ratio, features divided by samples. With more samples, everything pulls together around one.",1.8),
 ("signal","This is a warning for principal components. An eigenvalue of two looks important, but here it is pure noise.",1.2,"Signal or noise?"),
 ("spike","Add one real pattern to the data, and one eigenvalue jumps out, past the edge. That one you can trust.",1.3),
 ("quiz","Your turn. The edge is at one plus the root of the ratio, all squared. You have one hundred features, and ten thousand samples. Where is the edge?",5.5,"Your turn"),
 ("answer","The ratio is one hundredth, and its root is one tenth. One point one squared is one point two one.",1),
 ("end","Noise has a shape. What sticks out of it is signal.",1)])
script("25.5-compressed-sensing", title="Compressed sensing and sparse recovery", yt="Compressed Sensing: Few Measurements, Exact Recovery | ML Math 25.5",
 about="One hundred unknowns, but only thirty measurements. School algebra says it cannot be solved. But if most of the unknowns are zero, it can, and exactly. This lesson shows the trick with a diamond and a line, and why random measurements are the right ones.",
 learn=["Why too few equations have endless solutions", "How sparsity picks out one of them", "Why the l1 norm finds it and least squares does not", "How many random measurements are enough"],
 refs=["Candès, Romberg and Tao, Robust Uncertainty Principles: https://arxiv.org/abs/math/0409186", "Candès and Tao, Decoding by Linear Programming: https://arxiv.org/abs/math/0502327", HDP + " (chapter 10)"], tags=["compressed sensing", "sparse recovery", "l1 minimization", "basis pursuit"],
 lines=[
 ("signal","This signal has one hundred numbers, and only four of them are not zero. We do not know which four.",.6,"A sparse signal"),
 ("meas","We cannot see it directly. We get thirty measurements, and each one is a random mix of all the numbers.",1.2),
 ("under","Thirty equations, one hundred unknowns. There are endless solutions. Which one is right?",1.2,"Too few equations"),
 ("ls","Take the shortest one, by least squares. It fits all the measurements, but it is smeared over everything. Wrong.",1.5),
 ("l1","Now minimise the sum of the sizes instead. There they are, the four numbers, exactly.",1.8,"The l1 trick"),
 ("line","Why? Make it small. Two unknowns, one equation. All the solutions lie on a line.",1.2,"Why it works"),
 ("circle","Least squares grows a circle until it touches the line. It touches somewhere in the middle, and both numbers are used.",1.6),
 ("diamond","The sum of the sizes grows a diamond. A diamond has corners, and it touches first with a corner. One number is exactly zero.",1.6),
 ("random","Random measurements work well, because no sparse signal can hide from them.",1.1,"How many measurements?"),
 ("count","You need roughly the number of nonzero values, times a logarithm. Far fewer than all of them. This idea makes some hospital scans much faster.",1.4),
 ("quiz","Your turn. Two x plus y equals two. Which solution has the smallest sum of sizes?",5,"Your turn"),
 ("answer","x equals one, and y equals zero. The sum is one. With x at zero, it would be two.",1),
 ("end","If the answer is simple, a few random questions will find it.",1)])

# Numbers that take a real computation: distances after a random projection,
# eigenvalues of noise, and the recovery of a sparse signal.
import json
import numpy as np

js = lambda a, n=3: json.dumps([round(float(v), n) for v in a], separators=(",", ":"))


def projections():
    r = np.random.default_rng(4)
    x, (i, j) = r.normal(size=(60, 1000)), np.triu_indices(60, 1)
    ratio = lambda g: np.linalg.norm((x[i] - x[j]) @ g, axis=1) / np.linalg.norm(x[i] - x[j], axis=1)
    out = [ratio(r.normal(size=(1000, k)) / k**0.5) for k in (10, 100, 400)]
    within = [round(100 * float(np.mean(abs(q - 1) < 0.1))) for q in out]
    bins = [np.histogram(q, 50, (0, 2))[0] / len(i) for q in out]
    return "const share = [" + ",".join(js(b, 4) for b in bins) + "], within = " + str(within) + ", off = " + js(out[2] - 1, 2) + ";"


def spectra():
    r = np.random.default_rng(3)
    n = 300
    sym = lambda a: np.linalg.eigvalsh((np.triu(a) + np.triu(a, 1).T) / n**0.5)
    cov = lambda a: np.linalg.eigvalsh(a.T @ a / len(a))
    h = lambda e, lo, hi, m: js(np.histogram(e, m, (lo, hi))[0] / n / ((hi - lo) / m))
    gauss, coin = sym(r.normal(size=(n, n))), sym(r.choice([-1.0, 1.0], (n, n)))
    a, b, c = (cov(r.normal(size=(m, n))) for m in (1200, 4800, 30000))
    x = r.normal(size=(1200, n)) + 1.5 * np.outer(r.normal(size=1200), np.ones(n) / n**0.5)
    s = cov(x)
    print("edges:", [(round(float(e[0]), 2), round(float(e[-1]), 2)) for e in (gauss, coin, a, b, c)], "spike:", s[-2:])
    return f"const wig = [{h(gauss, -2.6, 2.6, 26)},{h(coin, -2.6, 2.6, 26)}], mar = [{h(a, 0, 4, 40)},{h(b, 0, 4, 40)},{h(c, 0, 4, 40)}], spike = {s[-1]:.3f};"


def sparse():
    r = np.random.default_rng(0)
    x, where = np.zeros(100), r.choice(100, 4, replace=False)
    x[where] = r.choice([-1, 1], 4) * r.uniform(0.6, 1.3, 4)
    a = r.normal(size=(30, 100))
    b, inv = a @ x, np.linalg.pinv(a)
    least = z = inv @ b
    u = 0 * z
    for _ in range(6000):  # basis pursuit by ADMM
        v = z - u - inv @ (a @ (z - u) - b)
        z = np.sign(v + u) * np.maximum(abs(v + u) - 0.05, 0)
        u = u + v - z
    print("l1 error:", float(abs(z - x).max()))
    return f"const xs = {js(x)}, ls = {js(least)}, l1 = {js(z)}, ms = {js(b / abs(b).max())};"


HIGH = KIT + r"""
const segm = (x1, y1, x2, y2, k = 1) => `M${x1} ${y1}L${x1 + (x2 - x1) * k} ${y1 + (y2 - y1) * k}`, PALE = "#e9e1d0";
const mix = (a, b, t) => { const h = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)); return `rgb(${blend(h(a), h(b), clamp(t)).map(Math.round).join()})`; }, hue = (v) => (v > 0 ? mix(PALE, RED, v) : mix(PALE, BLUE, -v));
// A block of random numbers, as coloured cells.
const speckle = (x, y, nx, ny, s, D, parent, sym) => { const g = add("g", {}, parent), v = []; for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const c = sym && i < j ? v[i * nx + j] : D.n() / 2; v.push(c); add("rect", { x: x + i * s + 1, y: y + j * s + 1, width: s - 2, height: s - 2, fill: hue(c) }, g); } return g; };
// The chance that a Gaussian is further than t from zero.
const erfc = (z) => { if (z < 2) { let s = z, a = z; for (let k = 1; k < 60; k++) { a *= (-z * z) / k; s += a / (2 * k + 1); } return 1 - (2 / Math.sqrt(Math.PI)) * s; } let f = 0; for (let k = 60; k > 0; k--) f = k / 2 / (z + f); return Math.exp(-z * z) / Math.sqrt(Math.PI) / (z + f); };
"""

# ---------------------------------------------------------------- 25.1
page("25.1-sub-gaussian-and-sub-exponential", "Sub‑Gaussian<br>tails", "small-0.3",
 d(330,"say","100 flips: 3%","small","tail-0.3") + d(450,"say",red("1000 flips: below 1 in 100 million"),"small:chance","tail-0.3")
 + d(330,"say","how fast does the tail die?","tail:tail","gap-0.3") + d(530,"mid",blue("Gaussian")+"<br>"+red("exponential, both sides"),"two:two","subg-0.3")
 + d(330,"say","at 6: 100,000 times apart","gap:six","subg-0.3")
 + d(330,"eq",f"P(|{X}| > {i_('t')}) ≤ 2{i_('e')}<sup>−t²/K²</sup>","subg:sub-gaussian","sube-0.3","font-size:80px") + d(470,"mid q","sub-Gaussian: below a Gaussian","subg:variable","sube-0.3")
 + d(330,"eq",f"P(|{X}| > {i_('t')}) ≤ 2{i_('e')}<sup>−t/K</sup>","sube:minus","why-0.3","font-size:80px") + d(470,"mid q","sub-exponential: below a line","sube:sub-exponential","why-0.3")
 + d(330,"say","sums stay in the class","why:survives","hoeff-0.3")
 + d(330,"eq",f"P ≤ {i_('e')}<sup>−2nt²</sup>","hoeff:bound","bern-0.3") + d(470,"mid q","for numbers between 0 and 1","hoeff:bound","bern-0.3") + d(560,"say","<span id='nn'></span>","hoeff:samples","bern-0.3")
 + d(330,"mid",blue("near: like e<sup>−t²</sup>"),"bern:middle","quiz-0.4") + d(420,"mid",red("far: like e<sup>−t</sup>"),"bern:far","quiz-0.4"),
 [(400,"say",f"−1 ≤ {X} ≤ 1")], [(640,"say","yes: the tail is zero","answer")],
 "Know how fast the tail dies, and you can bound the surprise", "25.2 Random projections", HIGH + r"""
const lgf = [0]; for (let i = 1; i <= 1000; i++) lgf.push(lgf[i - 1] + Math.log(i)); const pmf = (n, k) => Math.exp(lgf[n] - lgf[k] - lgf[n - k] - n * Math.LN2);
const A = add("g", {}), bx = (p) => 560 + (p - 0.5) * 2200, bars = Array.from({ length: 41 }, (_, i) => add("rect", { x: bx((30 + i) / 100) - 9, width: 18, fill: i >= 30 ? RED : INK }, A)), thin = pen(BLUE, 9, A), cut = pen(GOLD, 7, A, { "stroke-dasharray": "4 15" }); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, A); [0.3, 0.4, 0.5, 0.6, 0.7].forEach((p) => word(bx(p), 945, Math.round(p * 100) + "%", "sm q", A)); word(560, 1015, "share of heads", "sm q", A);
const B = add("g", {}), P = plain({ x: [-7, 7], y: [0, 0.75], box: [95, 90, 930, 800], parent: B }), ga = pen(BLUE, 10, B), la = pen(RED, 10, B); add("line", { x1: 95, x2: 1025, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, B); [-6, -3, 0, 3, 6].forEach((v) => word(P.X(v), 955, L.fix(v), "sm q", B)); const hot = [-1, 1].map(() => add("path", { fill: GOLD, "fill-opacity": 0.4 }, B)); word(560, 1030, "standard deviations from the mean", "sm q", B); const G = (x, s = 1) => Math.exp((-x * x) / 2 / s / s) / 2.5066 / s, La = (x) => Math.SQRT1_2 * Math.exp(-Math.SQRT2 * Math.abs(x));
// Tails on a logarithmic scale.
const C = add("g", {}), Z = plain({ x: [0, 7], y: [-12, 0.5], box: [230, 90, 790, 800], parent: C }); [0, -3, -6, -9, -12].forEach((v, i) => { add("line", { x1: 230, x2: 1020, y1: Z.Y(v), y2: Z.Y(v), stroke: SOFT, "stroke-width": 3 }, C); word(212, Z.Y(v) + 15, ["1", "10⁻³", "10⁻⁶", "10⁻⁹", "10⁻¹²"][i], "sm q", C, "end"); }); add("path", { d: "M230 90V890H1025", fill: "none", stroke: INK, "stroke-width": 5 }, C); [0, 2, 4, 6].forEach((v) => word(Z.X(v), 955, v, "sm q", C)); word(625, 1030, "how far out", "sm q", C); word(255, 78, "chance to be further out", "sm q", C, "start"); const lg = (f) => (x) => Math.log10(Math.max(1e-300, f(x))), c1 = pen(BLUE, 10, C), c2 = pen(RED, 10, C), gap = pen(GOLD, 10, C), c3 = pen(INK, 10, C), gl = word(Z.X(6) + 22, 0, "× 10⁵", "sm", C, "start"), cl = word(Z.X(1.12), Z.Y(-10.7), "a coin: ±1", "sm", C, "start"), sl = word(Z.X(6.9), Z.Y(-1.2), "Gaussian squared", "sm", C, "end");
const tG = (x) => erfc(x / Math.SQRT2), tL = (x) => Math.exp(-Math.SQRT2 * x), tS = (x) => erfc(Math.sqrt(x / 2)), bern = (x) => -(1.1 * x * x) / (1 + 0.9 * x);
const D = add("g", {}), V = plain({ x: [-6, 6], y: [0, 0.45], box: [95, 90, 930, 800], parent: D }), s1 = pen(BLUE, 8, D), s2 = pen(GOLD, 8, D), s3 = pen(RED, 12, D), tail = add("path", { fill: RED, "fill-opacity": 0.6 }, D), th = pen(INK, 6, D, { "stroke-dasharray": "4 15" }); add("line", { x1: 95, x2: 1025, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, D); const dl = word(560, 965, "", "sm q", D);
const Q = add("g", {}), qb = add("path", { d: "M330 890V430Q560 180 790 430V890Z", fill: BLUE, "fill-opacity": 0.3, stroke: BLUE, "stroke-width": 9 }, Q), qz0 = [segm(120, 890, 330, 890), segm(790, 890, 1000, 890)].map((q) => pen(RED, 16, Q, { d: q })); add("line", { x1: 95, x2: 1025, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, Q); word(330, 960, "−1", "sm q", Q); word(790, 960, "1", "sm q", Q); const q00 = [225, 895].map((x) => word(x, 850, "0", "red", Q)); Q.appendChild(qz0[0]); Q.appendChild(qz0[1]);
const area = (P, f, a, b) => `M${P.X(a)} ${P.Y(0)}` + Array.from({ length: 41 }, (_, i) => { const x = a + ((b - a) * i) / 40; return `L${P.X(x).toFixed(1)} ${P.Y(f(x)).toFixed(1)}`; }).join("") + `L${P.X(b)} ${P.Y(0)}Z`;
lesson((t) => {
  set(A, { o: 1 - go("tail-0.3", 0.3) }); const big = go("small:thousand", 0.6); bars.forEach((e, i) => { const k = go(0.2 + 0.02 * i, 0.5), H = 8800 * pmf(100, 30 + i) * k; set(e, { y: 878 - H, height: H, fill: i >= 30 && t > at("flip:sixty") ? RED : INK, o: 1 - 0.72 * big }); }); set(cut, { d: `M${bx(0.595)} 200V880`, o: go("flip:sixty", 0.4) }); let s = ""; for (let k = 400; k <= 600; k += 2) s += (s ? "L" : "M") + bx(k / 1000).toFixed(1) + " " + (878 - 28000 * pmf(1000, k)).toFixed(1); set(thin, { d: s, o: big });
  set(B, { o: show("tail-0.1", "two:tails-0.2") }); const gr = -7 + 14 * line("tail", 1.4); ga.setAttribute("d", P.path(G, -7, gr, 300)); la.setAttribute("d", P.path(La, -7, -7 + 14 * line("two:two-0.2", 1.2), 300)); set(la, { o: t > at("two:two-0.2") ? 1 : 0 }); hot.forEach((e, i) => set(e, { d: i ? area(P, G, 2, 7) : area(P, G, -7, -2), o: show("tail:tail", "two-0.2") }));
  const br = t > at("bern-0.2"); set(C, { o: show("two:tails", "why-0.3") + (br ? show("bern-0.1", "quiz-0.4") : 0) }); const ph = t > at("sube-0.2") ? 2 : t > at("subg-0.2") ? 1 : 0, p = line("two:tails+0.2", 2);
  c1.setAttribute("d", Z.path(br ? (x) => -1.1 * x * x : lg(tG), 0, 7 * (br ? line("bern:gaussian-0.3", 1) : p), 300)); set(c1, { o: br ? 0.9 : ph === 2 ? 1 - 0.8 * go("sube", 0.4) : 1, "stroke-width": br ? 6 : 10 }); c2.setAttribute("d", Z.path(br ? bern : lg(tL), 0, 7 * (br ? line("bern:bound", 2) : p), 300)); set(c2, { o: ph === 1 ? 1 - 0.8 * go("subg", 0.4) : 1 });
  const g6 = go("gap:six", 0.6), y1 = Z.Y(lg(tG)(6)), y2 = Z.Y(lg(tL)(6)); set(gap, { d: segm(Z.X(6), y2 + 8, Z.X(6), y1 - 8, g6), o: ph || br || !g6 ? 0 : 1 }); set(gl, { y: (y1 + y2) / 2 + 60, o: ph || br ? 0 : g6 }); set(c3, { d: ph === 2 ? Z.path(lg(tS), 0, 7 * line("sube:square", 1.4), 300) : `M${Z.X(0)} ${Z.Y(0)}H${Z.X(1)}V${Z.Y(0) + (Z.Y(-12) - Z.Y(0)) * go("subg:coin-0.4", 0.7)}`, o: br ? 0 : ph === 2 ? go("sube:square", 0.2) : ph === 1 ? go("subg:everything", 0.4) : 0 }); set(cl, { o: ph === 1 && !br ? go("subg:coin") : 0 }); set(sl, { o: ph === 2 && !br ? go("sube:gaussian") : 0 });
  set(D, { o: show("why-0.1", "bern-0.3") }); const hf = t > at("hoeff-0.2"), n = 1 + 19 * line("hoeff:average", at("hoeff.end") - at("hoeff:average")) , sd = hf ? 2.2 / Math.sqrt(n) : 0; s1.setAttribute("d", V.path((x) => G(x, 1), -6, 6, 240)); s2.setAttribute("d", V.path((x) => G(x, 1.3), -6, 6, 240)); set(s1, { o: hf ? 0 : go("why") }); set(s2, { o: hf ? 0 : go("why:care") }); s3.setAttribute("d", V.path((x) => (hf ? 0.18 * Math.exp((-x * x) / 2 / sd / sd) * 2.2 : G(x, 1.64)), -6, 6, 300)); set(s3, { o: hf ? 1 : go("why:sum-0.3") }); const gh = (x) => 0.396 * Math.exp((-x * x) / 2 / (sd || 1) ** 2); set(tail, { d: area(V, gh, 2, 6), o: hf ? go("hoeff:tiny-0.6") : 0 }); set(th, { d: `M${V.X(2)} 260V890`, o: hf ? go("hoeff:tiny-0.6") : 0 }); set(dl, { text: hf ? "the average of n numbers" : "thin: two variables, thick: their sum" }); $("nn").innerHTML = `<i>n</i> = ${Math.round(n)}`;
  set(Q, { o: go("quiz", 0.4) }); set(qb, { o: go("quiz:number", 0.5) }); [...qz0, ...q00].forEach((e) => set(e, { o: go("answer:zero-0.4", 0.4) }));
});""")

# ---------------------------------------------------------------- 25.2
page("25.2-random-projections", "Random projections", "rand-0.3",
 d(330,"say","multiply by random numbers","rand:random","ten-0.3")
 + d(330,"say","ratio = after ÷ before","ten:ratio","why-0.3") + d(500,"say","<span id='kk'>10</span> directions","ten:ten","why-0.3") + d(620,"say",red("within 10%: <span id='ww'>32</span>%"),"ten:rough","why-0.3")
 + d(330,"say","one direction, one noisy measurement","why:random","pairs-0.3") + d(530,"say",red("the average is steady"),"avg:average","pairs-0.3")
 + d(330,"say","60 points, 1770 pairs","pairs","jl-0.3") + d(450,"mid q","all close at the same time","pairs:well","jl-0.3")
 + d(330,"eq",f"{i_('k')} ≈ {frac('<span style="display:inline-block;padding-bottom:16px">C log n</span>','ε'+sq)}","jl:number","quiz-0.4") + d(560,"mid","<i>n</i>: points, ε: error","jl:grows","quiz-0.4") + d(640,"mid",red("features: not in it"),"free:features","quiz-0.4"),
 [(400,"say","ε becomes ε ÷ 2")], [(640,"eq",f"2{sq} = 4","answer")],
 "A few random directions keep all the distances", "25.3 Matrix concentration", HIGH + projections() + r"""
const R0 = dice(7), A = add("g", {}), dx = speckle(95, 90, 30, 18, 15.5, R0, A), mg = speckle(610, 90, 5, 30, 15.5, R0, A), res = speckle(790, 90, 5, 18, 15.5, R0, A), lab = [word(328, 420, "60 points", "sm q", A), word(328, 475, "1000 features", "sm q", A), word(649, 610, "random", "sm q", A), word(870, 420, "few numbers", "sm q", A), word(588, 245, "×", "", A), word(738, 245, "=", "", A)];
const pts = Array.from({ length: 9 }, () => [100 + 380 * R0.u(), 640 + 340 * R0.u()]), dd = pts.map((p) => put(disc(INK, 15, A), p)), dl = pen(GOLD, 8, A, { d: segm(...pts[0], ...pts[4]) });
const B = add("g", {}), X = (r) => 110 + r * 450, bars = share[0].map((_, i) => add("rect", { x: X(i * 0.04) + 1, width: 16, fill: Math.abs(i - 24.5) < 2.6 ? RED : BLUE }, B)); add("rect", { x: X(0.9), y: 120, width: 90, height: 760, fill: GOLD, "fill-opacity": 0.2 }, B); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, B); [0, 0.5, 1, 1.5, 2].forEach((v) => word(X(v), 945, v, "sm q", B)); word(560, 1020, "distance after ÷ distance before", "sm q", B); word(X(1), 95, "within 10%", "sm q", B);
const C = add("g", {}), v0 = [330, -170], o0 = [230, 420]; const dv = shape(RED, C), dr = pen(GOLD, 6, C), sh = pen(BLUE, 16, C), M = 60, rn = dice(21), sam = Array.from({ length: M }, () => rn.n() ** 2), run1 = sam.map((_, i) => sam.slice(0, i + 1).reduce((a, b) => a + b, 0) / (i + 1)), mx = (i) => 130 + i * 14.8, my = (v) => 990 - Math.min(5, v) * 65, sd = sam.map((v, i) => put(disc("#a89f8b", 9, C), [mx(i), my(v)])), av = pen(RED, 11, C), tr = pen(INK, 5, C, { "stroke-dasharray": "4 14", d: `M120 ${my(1)}H1015` }), tl = word(1015, 625, "squared length, one dot per direction", "sm q", C, "end"); add("line", { x1: 110, x2: 1020, y1: 995, y2: 995, stroke: INK, "stroke-width": 4 }, C);
const D = add("g", {}), cells = []; { let k = 0; for (let i = 0; i < 60; i++) for (let j = i + 1; j < 60; j++) cells.push([i + j, add("rect", { x: 110 + j * 15, y: 90 + i * 15, width: 13, height: 13, fill: hue(off[k++] / 0.4) }, D)]); } word(110, 800, "each cell: one pair", "sm q", D, "start"); word(110, 855, "red: too long, blue: too short", "sm q", D, "start");
const E = add("g", {}), Z = plain({ x: [0, 1000], y: [0, 8], box: [170, 110, 830, 780], parent: E }), lc = pen(RED, 11, E), ld = disc(RED, 24, E), ln = pen(INK, 6, E, { "stroke-dasharray": "4 14" }); add("path", { d: "M170 100V890H1010", fill: "none", stroke: INK, "stroke-width": 5 }, E); word(1000, 955, "number of points", "sm q", E, "end"); word(195, 95, "directions needed", "sm q", E, "start"); const nx = word(560, 1030, "", "sm", E);
const F = add("g", {}), eb = [1, 2, 4].map((q, i) => { const x = 260 + i * 290; word(x, 960, ["error 40%", "20%", "10%"][i], "sm q", F); return [add("rect", { x: x - 80, width: 160, rx: 8, fill: [BLUE, BLUE, RED][i] }, F), q * q]; }), ew = [260, 550, 840].map((x, i) => word(x, 0, ["1", "4", "16"][i], "", F)); add("line", { x1: 120, x2: 1000, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, F);
lesson((t) => {
  set(A, { o: 1 - go("ten-0.3", 0.3) }); set(dx, { o: go("many:thousand", 0.6) }); [0, 1].forEach((i) => set(lab[i], { o: go("many:thousand", 0.6) })); set(mg, { o: go("rand:matrix") }); set(lab[2], { o: go("rand:matrix") }); set(lab[4], { o: go("rand:matrix") }); [res, lab[3], lab[5]].forEach((e) => set(e, { o: go("rand:multiply") })); dd.forEach((e, i) => { set(e, { o: go(0.1 + 0.08 * i, 0.3) }); }); pulse(dd[0], "many:distances", "rand:data"); pulse(dd[4], "many:distances", "rand:data"); set(dl, { o: go("many:distances-0.3") });
  set(B, { o: show("ten-0.1", "why-0.3") }); const a = go("ten:ten-0.2", 0.9), b = go("more:hundred#1", 1), c = go("more:hundred#2", 1); bars.forEach((e, i) => { const v = ((share[0][i] * a) * (1 - b) + share[1][i] * b) * (1 - c) + share[2][i] * c, H = Math.max(0, v * 1330); set(e, { y: 878 - H, height: H }); }); const ph = t > at("more:hundred#2") ? 2 : t > at("more:hundred#1") ? 1 : 0; $("kk").textContent = [10, 100, 400][ph]; $("ww").textContent = within[ph];
  set(C, { o: show("why-0.1", "pairs-0.3") }); const L0 = Math.hypot(...v0); set(dv, { d: arrow(...o0, o0[0] + v0[0], o0[1] + v0[1], 15) }); const m = Math.min(M, M * line("why:direction-0.4", at("avg:truth") - at("why:direction") + 0.4)), k = Math.min(M - 1, Math.floor(m)), g = Math.sign(k % 2 || -1) * Math.sqrt(Math.min(1, sam[k] / 6)), th = Math.atan2(-v0[1], v0[0]) + Math.acos(g) * (k % 3 ? 1 : -1), dot = v0[0] * Math.cos(th) - v0[1] * Math.sin(th), on = go("why:random", 0.3); set(dr, { d: `M${o0[0] - 250 * Math.cos(th)} ${o0[1] + 250 * Math.sin(th)}L${o0[0] + 250 * Math.cos(th)} ${o0[1] - 250 * Math.sin(th)}`, o: on }); set(sh, { d: segm(...o0, o0[0] + dot * Math.cos(th), o0[1] - dot * Math.sin(th)), o: on }); sd.forEach((e, i) => set(e, { o: i < m ? 1 : 0 })); av.setAttribute("d", "M" + run1.slice(0, Math.max(1, Math.floor(m))).map((v, i) => `${mx(i)} ${my(v).toFixed(1)}`).join("L")); set(av, { o: go("avg", 0.4) }); set(tr, { o: go("avg:truth") }); set(tl, { o: on });
  set(D, { o: show("pairs-0.1", "jl-0.3") }); cells.forEach(([s, e]) => set(e, { o: go(at("pairs") + s * 0.016, 0.3) }));
  set(E, { o: show("jl-0.1", "eps-0.3") }); const lgn = (x) => Math.log(Math.max(1, x)), u = 1000 * line("jl:grows-0.4", 2.4); lc.setAttribute("d", Z.path(lgn, 1, Math.max(1.01, u), 300)); put(ld, [Z.X(Math.max(1, u)), Z.Y(lgn(u))], u > 1 ? 1 : 0); pulse(ld, "free:same"); const fe = t < at("free:thousand") ? 3 : t < at("free:billion") ? 3 : 9; set(nx, { text: "features: " + (10 ** fe).toLocaleString("en-US") + ", directions: the same", o: go("free:features-0.3") }); set(ln, { d: `M170 ${Z.Y(lgn(1000))}H1000`, o: go("free:same") });
  const qz = t > at("quiz-0.2"); set(F, { o: go("eps-0.1", 0.4) }); eb.forEach(([e, v], i) => { const k = qz ? (i === 0 ? go("quiz", 0.3) : i === 1 ? go("answer", 0.7) : 0) : go(["eps", "eps:squared", "eps:precision"][i], 0.6), H = 46 * v * (qz ? 2.4 : 1) * k; set(e, { y: 888 - H, height: H }); set(ew[i], { y: 865 - H, o: k }); });
});""")

# ---------------------------------------------------------------- 25.3
page("25.3-matrix-concentration", "Matrix concentration", "few-0.3",
 d(330,"say",red("measured from <span id='nn'>10</span> points"),"few:ten","sum-0.3") + d(530,"mid q","black: the true ellipse","few:off","sum-0.3")
 + d(330,"eq",f"{frac('1','n')} ∑ {i_('x x')}<sup>T</sup>","sum:average","norm-0.3") + d(530,"mid","one small matrix per point","sum:point","norm-0.3")
 + d(330,"say","the worst direction","norm:worst","net-0.3") + d(450,"eq","‖ measured − true ‖","norm:spectral","one-0.3","font-size:72px") + d(450,"mid","one direction: plain numbers","one:fixed","net-0.3")
 + d(330,"say","check a net of directions","net:check","bern-0.3")
 + d(330,"eq",f"P(error > {i_('t')}) ≤","bern:says","quiz-0.4","font-size:72px") + d(440,"eq",f"{red('2'+i_('d'))} {i_('e')}<sup>−cnt²</sup>","bern:bound","quiz-0.4") + d(580,"mid",red("<i>d</i>: the dimension"),"bern:dimension","quiz-0.4") + d(660,"mid q","for small <i>t</i>","bern:dimension+0.5","quiz-0.4"),
 [(385,"mid","1 in 1,000,000 for each,<br>1000 directions")], [(640,"eq",frac("1000","1000000"),"answer"), (830,"say","= 1 in 1000","answer:one#2")],
 "Averages of matrices settle down, in every direction", "25.4 Random matrix theory", HIGH + r"""
const A = add("g", {}), P = plain({ x: [-4, 4], y: [-4, 4], parent: A }), D = dice(5), S0 = [[2.1, 1.1], [1.1, 1.1]], c1 = Math.sqrt(S0[0][0]), c2 = S0[0][1] / c1, c3 = Math.sqrt(S0[1][1] - c2 * c2), draw = (n) => Array.from({ length: n }, () => { const a = D.n(), b = D.n(); return [c1 * a, c2 * a + c3 * b]; }), cov = (p) => p.reduce((s, [a, b]) => [s[0] + (a * a) / p.length, s[1] + (a * b) / p.length, s[2] + (b * b) / p.length], [0, 0, 0]), S = [S0[0][0], S0[0][1], S0[1][1]];
// The ellipse of a covariance [a, b, c], drawn at 1.6 standard deviations.
const oval = ([a, b, c], k = 1.6) => { const l1 = Math.sqrt(Math.max(1e-9, a)), m = b / l1, l2 = Math.sqrt(Math.max(1e-9, c - m * m)); let s = ""; for (let i = 0; i <= 90; i++) { const u = (i * Math.PI) / 45, x = Math.cos(u), y = Math.sin(u); s += (i ? "L" : "M") + P.X(k * l1 * x).toFixed(1) + " " + P.Y(k * (m * x + l2 * y)).toFixed(1); } return s + "Z"; };
const sets = [draw(10), draw(10), draw(100), draw(1000)], cv = sets.map(cov), all = draw(350), dots = all.map((p) => put(disc("#a89f8b", 9, A), [P.X(p[0]), P.Y(p[1])], 0)), sam = sets[2].map(() => disc(BLUE, 13, A)), me = pen(RED, 11, A), tru = pen(INK, 9, A, { d: oval(S) }), ax = pen(GOLD, 9, A), gp = pen(BLUE, 17, A); 
const eb = add("rect", { x: 130, y: 1000, height: 34, rx: 6, fill: GOLD }, A), wm = pen(RED, 9, A), el = word(130, 985, "error in this direction", "sm q", A, "start"); const seq = Array.from({ length: 41 }, (_, k) => cov(sets[2].slice(0, k + 1))), arm = pen(GOLD, 12, A);
const B = add("g", {}); add("circle", { cx: 560, cy: 540, r: 380, fill: "none", stroke: INK, "stroke-width": 7 }, B); const nt = Array.from({ length: 16 }, (_, i) => { const a = (i * Math.PI) / 8, x = 560 + 380 * Math.cos(a), y = 540 - 380 * Math.sin(a); return [add("circle", { cx: x, cy: y, r: 78, fill: GOLD, "fill-opacity": 0.22, stroke: GOLD, "stroke-width": 4 }, B), pen(SOFT, 5, B, { d: segm(560, 540, x, y) }), put(disc(RED, 22, B), [x, y])]; }), go1 = disc(BLUE, 24, B);
const C = add("g", {}), Z = plain({ x: [0, 100], y: [-12, 4], box: [230, 100, 780, 790], parent: C }), w1 = pen(BLUE, 11, C), wd = pen(RED, 11, C), dg = pen(GOLD, 9, C); [[0, "1"], [-4, "10⁻⁴"], [-8, "10⁻⁸"], [-12, "10⁻¹²"]].forEach(([v, s]) => { add("line", { x1: 230, x2: 1010, y1: Z.Y(v), y2: Z.Y(v), stroke: v ? SOFT : INK, "stroke-width": 3 }, C); word(212, Z.Y(v) + 15, s, "sm q", C, "end"); }); add("path", { d: "M230 100V890H1015", fill: "none", stroke: INK, "stroke-width": 5 }, C); word(620, 965, "samples", "sm q", C); word(255, 88, "bound on the chance of trouble", "sm q", C, "start"); const l1 = word(Z.X(30), Z.Y(-7.4), "one number", "sm blue", C), l2 = word(Z.X(58), Z.Y(-2.2), "a matrix, d = 1000", "sm red", C, "start"), l3 = word(0, 0, "+ log d", "sm", C, "start");
const Q = add("g", {}), qc = Array.from({ length: 1000 }, (_, i) => add("rect", { x: 95 + (i % 40) * 23.3, y: 190 + Math.floor(i / 40) * 23.3, width: 20, height: 20, fill: INK }, Q)); word(560, 850, "1000 directions", "sm q", Q);
lesson((t) => {
  set(A, { o: 1 - go("net-0.3", 0.3) }); dots.forEach((e, i) => set(e, { o: go((0.1 + 0.002 * i).toFixed(3), 0.3) * (1 - 0.75 * go("few", 0.5)) })); set(tru, { o: go("cloud:ellipse-0.5") });
  const ph = t < at("few:another") ? 0 : t < at("settle:hundred") ? 1 : t < at("settle:thousand") ? 2 : 3, ad = t > at("sum-0.2") && t < at("norm-0.1"), k = Math.min(40, 40 * line("sum:average", at("sum.end") - at("sum:average"))), kk = Math.floor(k); const from = [cv[0], cv[0], cv[1], cv[2]][ph], q = [1, go("few:another", 0.6), go("settle:hundred", 0.8), go("settle:thousand", 0.8)][ph]; let M = blend(from, cv[ph], q); if (ad) M = kk < 40 ? blend(seq[kk], seq[kk + 1], k - kk) : seq[40]; if (t >= at("norm-0.1")) M = cv[0]; me.setAttribute("d", oval(M)); set(me, { o: go("few:ellipse", 0.5) }); $("nn").textContent = [10, 10, 100, 1000][ph];
  const src = ad ? 2 : t > at("norm-0.1") ? 0 : ph; sam.forEach((e, i) => { const p = src === 3 ? all[i] : sets[src][i]; if (!p) return set(e, { o: 0 }); put(e, [P.X(p[0]), P.Y(p[1])], ad ? (i <= k ? 0.9 : 0) : t > at("one-0.2") || t < at("norm-0.1") ? go(at("few:samples") + 0.03 * (i % 30), 0.3) : 0.25); }); { const p = sets[2][Math.min(40, kk)]; set(arm, { d: `M${P.X(-p[0])} ${P.Y(-p[1])}L${P.X(p[0])} ${P.Y(p[1])}`, o: ad && k < 40 ? go("sum:average", 0.3) : 0 }); }
  const nm = t > at("norm-0.1"), E = cv[0].map((v, i) => v - S[i]), err = (a) => Math.abs(E[0] * Math.cos(a) ** 2 + 2 * E[1] * Math.cos(a) * Math.sin(a) + E[2] * Math.sin(a) ** 2); let best = 0; for (let i = 0; i < 180; i++) if (err(i * R) > err(best)) best = i * R; const sp = line("norm:look-0.2", at("norm:worst") - at("norm:look")) * Math.PI, a = t < at("norm:worst") ? sp : t < at("one-0.1") ? Math.PI + (best - Math.PI) * go("norm:worst", 0.7) : best + (0.9 - best) * go("one", 0.6); set(ax, { d: `M${P.X(-3.9 * Math.cos(a))} ${P.Y(-3.9 * Math.sin(a))}L${P.X(3.9 * Math.cos(a))} ${P.Y(3.9 * Math.sin(a))}`, o: nm ? go("norm", 0.4) : 0 }); set(eb, { width: 260 * err(a) + 4, o: nm ? go("norm:look", 0.4) : 0 }); set(el, { o: nm ? go("norm:look", 0.4) : 0 }); set(wm, { d: `M${134 + 260 * err(best)} 990V1044`, o: nm ? go("norm:worst") : 0 });
  const pr = nm ? go("one:average-0.4", 0.7) : 0; set(gp, { d: sets[0].map((p) => { const z = p[0] * Math.cos(a) + p[1] * Math.sin(a); return segm(P.X(p[0]), P.Y(p[1]), P.X(z * Math.cos(a)), P.Y(z * Math.sin(a)), pr); }).join(""), "stroke-width": 5, o: pr ? 0.8 : 0 });
  set(B, { o: show("net-0.1", "bern-0.3") }); nt.forEach(([c, l, p], i) => { const o = go("net:few+" + (0.06 * i).toFixed(2), 0.3); set(l, { o }); set(p, { o }); set(c, { o: go("net:close+" + (0.05 * i).toFixed(2), 0.3) }); }); const g2 = (t - at("net:endless")) * 1.2; put(go1, [560 + 380 * Math.cos(g2), 540 - 380 * Math.sin(g2)], go("net:endless", 0.3));
  set(C, { o: show("bern-0.1", "quiz-0.4") }); const f1 = (x) => 0.3 - 0.16 * x, sh = 3; w1.setAttribute("d", Z.path(f1, 0, 77 * line("bern:numbers-0.6", 1), 100)); set(l1, { o: go("bern:numbers") }); wd.setAttribute("d", Z.path((x) => f1(x) + sh, 0, 96 * line("bern:dimension-0.4", 1.1), 100)); set(wd, { o: t > at("bern:dimension-0.4") ? 1 : 0 }); set(l2, { o: go("bern:dimension") }); const xq = 30 + 30 * line("log:quickly-0.6", 1.8), yq = Z.Y(f1(xq)); set(dg, { d: `M${Z.X(xq)} ${yq}H${Z.X(xq + sh / 0.16)}`, o: go("log", 0.4) }); set(l3, { x: Z.X(xq + sh / 0.16) + 22, y: yq + 12, o: go("log:logarithm-0.3") }); set(l1, { o: go("bern:numbers") * (1 - go("log", 0.3)) });
  set(Q, { o: go("quiz", 0.4) }); const n = 1000 * line("answer", 1.8); qc.forEach((e, i) => set(e, { fill: i < n ? RED : INK, o: go(at("quiz:check") + 0.0008 * i, 0.2) }));
});""")

# ---------------------------------------------------------------- 25.4
page("25.4-random-matrix-theory", "Random matrix theory", "eig-0.3",
 d(330,"say","300 eigenvalues","eig:eigenvalues","coin-0.3") + d(450,"say",red("a half circle"),"semi:half","coin-0.3") + d(570,"mid q","Wigner's semicircle law","semi:wigner's","coin-0.3")
 + d(330,"say",blue("Gaussian")+" or "+red("coin flips"),"coin:coin","data-0.3") + d(450,"say","the same shape","coin:same","data-0.3")
 + d(330,"say","1200 samples<br>300 features","data:twelve","mp-0.3") + d(530,"say",red("truth: all are 1"),"true:true","mp-0.3")
 + d(330,"say","from 0.25 to 2.25","mp:quarter","ratio:samples-0.3") + d(450,"eq",f"(1 ± √({i_('d')} ÷ {i_('n')})){sq}","mp:marchenko","signal-0.3","font-size:84px") + d(620,"say","<span id='nn'>1200</span> samples","ratio:samples","signal-0.3")
 + d(330,"say","2 is still noise","signal:two","quiz-0.4") + d(450,"say",red("this one is a pattern"),"spike:jumps","quiz-0.4"),
 [(385,"mid","edge = (1 + √(<i>d</i> ÷ <i>n</i>))"+sq+"<br><i>d</i> = 100, &nbsp;<i>n</i> = 10,000")], [(640,"eq",f"(1 + 0.1){sq} = 1.21","answer:tenth")],
 "Noise has a shape. What sticks out is signal", "25.5 Compressed sensing", HIGH + spectra() + r"""
const A = add("g", {}), sp0 = speckle(140, 110, 30, 30, 28, dice(8), A, true), axis = pen(GOLD, 6, A, { d: "M140 110L980 950", "stroke-dasharray": "4 16" }); word(560, 1015, "mirrored at the diagonal", "sm q", A);
const B = add("g", {}), P = plain({ x: [-2.6, 2.6], y: [0, 0.42], box: [95, 130, 930, 750], parent: B }), wb = wig[0].map((_, i) => add("rect", { x: P.X(-2.6 + 0.2 * i) + 2, width: 930 / 26 - 4 }, B)), wo = pen(RED, 11, B), cb = wig[1].map((_, i) => add("rect", { x: P.X(-2.6 + 0.2 * i) + 8, width: 930 / 26 - 16, fill: RED, "fill-opacity": 0.75 }, B)); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, B); [-2, -1, 0, 1, 2].forEach((v) => word(P.X(v), 945, L.fix(v), "sm q", B)); word(560, 1020, "eigenvalue", "sm q", B); const semi = (x) => Math.sqrt(Math.max(0, 4 - x * x)) / (2 * Math.PI);
const C = add("g", {}), cl = speckle(135, 90, 12, 34, 26, dice(4), C), ct = [word(560, 330, "300 features", "sm q", C, "start"), word(560, 520, "1200 samples", "sm q", C, "start")];
const D = add("g", {}), Z = plain({ x: [0, 4], y: [0, 1.5], box: [95, 130, 930, 750], parent: D }), mb = mar[0].map((_, i) => add("rect", { x: Z.X(0.1 * i) + 2, width: 93 / 4 - 4, fill: BLUE }, D)), mo = pen(INK, 9, D), one = pen(RED, 14, D); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, D); [0, 1, 2, 3, 4].forEach((v) => word(Z.X(v) + (v ? 0 : 12) - (v === 4 ? 12 : 0), 945, v, "sm q", D)); word(560, 1020, "eigenvalue of the measured covariance", "sm q", D); const two = pen(GOLD, 7, D, { "stroke-dasharray": "4 15", d: `M${Z.X(2)} 420V880` }), tw = word(Z.X(2), 390, "noise", "sm", D), sk = add("rect", { x: Z.X(spike) - 11, width: 22, fill: RED }, D), sw = word(Z.X(spike), 560, "signal", "sm red", D), eg = pen(INK, 6, D, { "stroke-dasharray": "4 15", d: `M${Z.X(2.25)} 300V880` }), ew = word(Z.X(2.25) + 20, 330, "edge", "sm q", D, "start"), qe = pen(RED, 8, D), qw = word(0, 200, "1.21", "red", D, "start");
const mpd = (g) => (x) => { const a = (1 - Math.sqrt(g)) ** 2, b = (1 + Math.sqrt(g)) ** 2; return x <= a || x >= b ? 0 : Math.min(3, Math.sqrt((b - x) * (x - a)) / (2 * Math.PI * g * x)); };
lesson((t) => {
  set(A, { o: 1 - go("eig-0.3", 0.3) }); [...sp0.children].forEach((e, i) => set(e, { o: go(at("noise:random") - 0.9 + 0.022 * ((i % 30) + Math.floor(i / 30)), 0.3) })); set(axis, { o: go("noise:symmetric") });
  set(B, { o: show("eig-0.1", "data-0.3") }); wb.forEach((e, i) => { const k = go(at("eig:count") - 0.3 + 0.05 * i, 0.5), H = (wig[0][i] / 0.42) * 750 * k; set(e, { y: 878 - H, height: H, fill: BLUE }); }); wo.setAttribute("d", P.path(semi, -2, -2 + 4 * line("semi:fill", 1.8), 200)); set(wo, { o: t > at("semi:fill") ? 1 - 0.65 * go("coin", 0.4) : 0, stroke: INK }); cb.forEach((e, i) => { const H = (wig[1][i] / 0.42) * 750 * go("coin:flips+" + (0.04 * i).toFixed(2), 0.5); set(e, { y: 878 - H, height: H }); });
  set(C, { o: show("data-0.1", "true-0.3") }); set(cl, { o: go("data", 0.5) }); set(ct[0], { o: go("data:features") }); set(ct[1], { o: go("data:samples-0.3") });
  const qz = t > at("quiz-0.2"), T1 = go("ratio:more", 1.1), T2 = go("ratio:pulls", 1.1), back = go("signal", 0.6), w = [1 - T1 + T1 * back, T1 * (1 - T2) * (1 - back), T2 * (1 - back)], rise = go("true:measure", 1.2) * (qz ? 0 : 1); set(D, { o: show("true-0.1", "quiz-0.4") + go("quiz-0.1", 0.4) }); mb.forEach((e, i) => { const v = Math.min(1.5, w[0] * mar[0][i] + w[1] * mar[1][i] + w[2] * mar[2][i]), H = (v / 1.5) * 750 * rise; set(e, { y: 878 - H, height: H }); });
  set(one, { d: `M${Z.X(1)} 880V${880 - 680 * go("true:one", 0.7)}`, o: qz ? 0 : go("true:one", 0.2) * (1 - 0.65 * go("mp", 0.4)) * (1 - go("signal", 0.3)) }); mo.setAttribute("d", qz ? Z.path(mpd(0.01), 0.8, 1.22, 200) : Z.path((x) => Math.min(1.49, mpd(0.25)(x)), 0.25, 0.25 + 2 * line("mp:shape-0.3", 1.4), 240)); set(mo, { o: qz ? 0 : t > at("mp:shape-0.3") ? 1 - T1 + T1 * back : 0 }); $("nn").textContent = T2 > 0.5 ? "30,000" : T1 > 0.5 ? "4800" : "1200";
  const s0 = qz ? 0 : 1; set(two, { o: s0 * show("signal:two", "spike-0.2") }); set(tw, { o: s0 * show("signal:noise-0.3", "spike-0.2") }); set(eg, { o: s0 * go("spike:edge-0.4") }); set(ew, { o: s0 * go("spike:edge-0.4") }); const k = go("spike:jumps", 0.6), X0 = 2.2 + (spike - 2.2) * k; set(sk, { x: Z.X(X0) - 11, y: 878 - 240 * go("spike:eigenvalue", 0.4), height: 240 * go("spike:eigenvalue", 0.4), o: s0 }); set(sw, { x: Z.X(X0), o: s0 * k });
  set(qe, { d: `M${Z.X(1.21)} 240V880`, o: qz ? go("answer:squared") : 0 }); set(qw, { x: Z.X(1.21) - 60, o: qz ? go("answer:squared") : 0 });
});""")

# ---------------------------------------------------------------- 25.5
page("25.5-compressed-sensing", "Compressed sensing", "meas-0.3",
 d(330,"say","30 measurements","meas:thirty","under-0.3") + d(450,"mid q","each one mixes all the numbers","meas:mix","under-0.3")
 + d(330,"say","30 equations, 100 unknowns","under","ls-0.3") + d(330,"say",blue("least squares: smeared"),"ls:squares","l1-0.3")
 + d(330,"eq",f"min ∑ |{i_('x')}|","l1:sum","line-0.3") + d(450,"say",red("exactly right"),"l1:exactly","line-0.3")
 + d(330,"eq",f"{X} + 2{Y} = 2","line:equation","random-0.3") + d(470,"say",blue("circle: both are used"),"circle:circle","random-0.3") + d(590,"say",red("diamond: one is zero"),"diamond:diamond","random-0.3")
 + d(330,"say","random mixes hide nothing","random","count-0.3") + d(330,"eq",f"{i_('m')} ≈ {i_('C k')} log({i_('n')} ÷ {i_('k')})","count:logarithm","quiz-0.4","font-size:72px") + d(450,"mid","<i>k</i>: nonzero values","count:nonzero","quiz-0.4"),
 [(400,"eq",f"2{X} + {Y} = 2")], [(640,"eq",f"{X} = 1, {Y} = 0","answer"), (780,"mid","sum 1, not 2","answer:sum")],
 "If the answer is simple, a few random questions find it", "26.1 Measure theory", HIGH + sparse() + r"""
const A = add("g", {}), sx = (i) => 105 + i * 9.2, stem = (v, y0, H, col, p, r = 8) => v.map((a, i) => { const g = add("g", {}, p); add("line", { x1: sx(i), x2: sx(i), y1: y0, y2: y0 - H * a, stroke: col, "stroke-width": 6 }, g); put(disc(col, Math.abs(a) > 0.004 ? r : 4, g), [sx(i), y0 - H * a]); return g; }); [230, 850].forEach((y) => add("line", { x1: 95, x2: 1025, y1: y, y2: y, stroke: "#a89f8b", "stroke-width": 3 }, A));
const true1 = stem(xs, 230, 110, INK, A, 11), tw = word(105, 85, "the true signal", "sm q", A, "start"), un = add("rect", { x: 85, y: 55, width: 950, height: 315, rx: 18, fill: PALE }, A), uq = word(560, 255, "?", "", A), M = add("g", {}, A), G = speckle(95, 430, 62, 18, 15, dice(3), M), md = ms.map((v, i) => { const g = add("g", {}, A), x = 120 + i * 30; add("line", { x1: x, x2: x, y1: 850, y2: 850 - 90 * v, stroke: GOLD, "stroke-width": 9 }, g); put(disc(GOLD, 11, g), [x, 850 - 90 * v]); return g; }), mw = word(105, 1010, "the measurements", "sm q", A, "start"), gw = word(1025, 745, "random numbers", "sm q", M, "end");
const gl = add("g", {}, A), wl = stem(ls, 230, 110, BLUE, gl, 7), g1 = add("g", {}, A), w1 = stem(l1, 230, 110, RED, g1, 13); const lt = word(105, 85, "", "sm", A, "start");
const B = add("g", {}), P = plane({ x: [-2.4, 2.4], y: [-2.4, 2.4], parent: B }), sol = pen(INK, 10, B), ci = add("circle", { cx: P.X(0), cy: P.Y(0), fill: BLUE, "fill-opacity": 0.12, stroke: BLUE, "stroke-width": 9 }, B), di = add("path", { fill: RED, "fill-opacity": 0.12, stroke: RED, "stroke-width": 9, "stroke-linejoin": "round" }, B), cd = disc(BLUE, 24, B), dd = disc(RED, 26, B), run0 = disc(INK, 20, B), cw = word(P.X(0.4) + 30, P.Y(0.8) - 45, "(0.4, 0.8)", "sm blue", B, "start"), dw = word(P.X(0) + 34, P.Y(1) - 34, "(0, 1)", "sm red", B, "start"), qw = word(P.X(1) + 34, P.Y(0) - 24, "(1, 0)", "sm red", B, "start"); [["x", 2.25, -0.32], ["y", 0.16, 2.2]].forEach(([s, a, b]) => word(P.X(a), P.Y(b), s, "q", B).setAttribute("font-style", "italic"));
const C = add("g", {}), rd = speckle(130, 180, 43, 13, 20, dice(6), C), sig = add("g", {}, C), sc = [4, 13, 27, 38].map((c) => add("rect", { x: 130 + c * 20 - 2, y: 172, width: 24, height: 276, rx: 5, fill: "none", stroke: INK, "stroke-width": 6 }, sig)), sm = Array.from({ length: 13 }, (_, j) => put(disc(GOLD, 11, sig), [560 + (j - 6) * 46, 640 - 60 * Math.sin(j * 1.9 + 0.6)])), sl = word(560, 790, "every sparse signal leaves its own mark", "sm q", sig);
const D = add("g", {}), hb = [[4, "nonzero", RED], [30, "measured", GOLD], [100, "unknowns", INK]].map(([v, s, c], i) => { const x = 270 + i * 290; word(x, 960, s, "sm q", D); return [add("rect", { x: x - 85, width: 170, rx: 8, fill: c }, D), word(x, 0, v, "", D), v]; }); add("line", { x1: 120, x2: 1000, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, D);
lesson((t) => {
  set(A, { o: 1 - go("line-0.3", 0.3) }); true1.forEach((e, i) => { set(e, { o: go(0.1 + 0.008 * i, 0.3) * (t > at("ls:shortest-0.4") ? 0.0 : 1) }); }); const hid = go("meas:cannot", 0.5) * (1 - go("ls:shortest-0.4", 0.4)); set(un, { o: hid }); set(uq, { o: hid }); set(tw, { o: 1 - go("meas:cannot", 0.4) }); set(M, { o: go("meas:random-0.6") }); md.forEach((e, i) => { set(e, { o: go("meas:thirty+" + (0.04 * i).toFixed(2), 0.3) }); }); set(mw, { o: go("meas:thirty") });
  const lo = go("ls:shortest-0.4", 0.4) * (1 - go("l1:sum", 0.5)); wl.forEach((e, i) => set(e, { o: go(at("ls:shortest") + 0.01 * i, 0.3) })); set(gl, { o: lo }); w1.forEach((e, i) => set(e, { o: go(at("l1:there-0.3") + 0.006 * i, 0.4) })); set(g1, { o: go("l1:there-0.3", 0.2) }); set(lt, { text: t < at("l1") ? "least squares" : "smallest sum of sizes", o: t < at("l1") ? go("ls:squares-0.3") : go("l1:sum") });
  const qz = t > at("quiz-0.2"); set(B, { o: show("line-0.1", "random-0.3") + go("quiz-0.1", 0.4) }); const lk = qz ? go("quiz", 0.8) : line("line:solutions-0.3", 1); const f = qz ? (x) => 2 - 2 * x : (x) => 1 - x / 2; const xa = qz ? -0.2 : -2.4, xb = qz ? 2.2 : 2.4; sol.setAttribute("d", `M${P.X(xa)} ${P.Y(f(xa))}L${P.X(xa + (xb - xa) * lk)} ${P.Y(f(xa + (xb - xa) * lk))}`); set(sol, { o: lk ? 1 : 0 }); const u = 1.8 * Math.sin((t - at("line:line")) * 1.6); put(run0, [P.X(u), P.Y(1 - u / 2)], qz ? 0 : show("line:line", "circle"));
  const cr = 0.8944 * line("circle:grows", at("circle:touches") - at("circle:grows") + 0.3), r1 = P.X(1) - P.X(0); set(ci, { r: r1 * cr, o: qz ? 0 : go("circle:circle", 0.2) * (1 - 0.6 * go("diamond", 0.4)) }); put(cd, [P.X(0.4), P.Y(0.8)], qz ? 0 : go("circle:touches", 0.3) * (1 - 0.6 * go("diamond", 0.4))); set(cw, { o: qz ? 0 : go("circle:touches", 0.4) * (1 - go("diamond", 0.4)) });
  const dr = qz ? line("answer", 1) : line("diamond:diamond", at("diamond:touches") - at("diamond:diamond") + 0.3), a = r1 * dr; set(di, { d: `M${P.X(0)} ${P.Y(0) - a}L${P.X(0) + a} ${P.Y(0)}L${P.X(0)} ${P.Y(0) + a}L${P.X(0) - a} ${P.Y(0)}Z`, o: dr > 0 ? 1 : 0 }); const dt = qz ? go("answer+0.9", 0.3) : go("diamond:touches+0.2", 0.3); put(dd, qz ? [P.X(1), P.Y(0)] : [P.X(0), P.Y(1)], dt); set(dw, { o: qz ? 0 : dt }); set(qw, { o: qz ? dt : 0 });
  set(C, { o: show("random-0.1", "count-0.3") }); set(sig, { o: go("random:sparse-0.4") });
  set(D, { o: show("count-0.1", "quiz-0.4") }); hb.forEach(([e, w, v], i) => { const k = go(["count:nonzero", "count:logarithm", "count:all"][i], 0.6), H = 7.2 * v * k; set(e, { y: 888 - H, height: H }); set(w, { y: 865 - H, o: k }); });
});""")
