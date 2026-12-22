"""Module 11, Numerical computation: words and pictures of its eight lessons."""
from matrixkit import *

FNC = "Driscoll and Braun, Fundamentals of Numerical Computation (free): https://fncbook.com/"

script("11.1-floating-point", title="Floating point", yt="Why 0.1 + 0.2 Is Not 0.3: Floating Point | ML Math 11.1",
 about="A computer has only so many bits for each number, so it keeps a fixed set of numbers and rounds everything else. This lesson draws that set, shows where the gaps are, and then fixes the overflow that breaks a naive softmax with the log-sum-exp trick.",
 learn=["Why 0.1 + 0.2 is not exactly 0.3", "Why the gaps between floating point numbers grow", "What overflow and underflow are", "How the log-sum-exp trick keeps softmax safe"],
 refs=[GBC + " (chapter 4.1)", "David Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic: https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html", "Blanchard, Higham and Higham, Accurate Computation of the Log-Sum-Exp and Softmax Functions: https://arxiv.org/abs/1909.03469"], tags=["floating point", "rounding error", "log-sum-exp", "softmax"],
 lines=[
 ("ask","Ask a computer to add zero point one and zero point two. It does not say zero point three.",1.2,"0.1 + 0.2"),
 ("why","A computer has only a few bits for each number. So it can only store some numbers, and it rounds the rest.",.8),
 ("dots","Here is a tiny computer. These are all the numbers it knows, from one to fifteen.",.9,"The numbers it knows"),
 ("gaps","Look at the gaps. After every power of two, they double. Small numbers are packed tight, and big ones are far apart.",.9),
 ("round","Ask it for nine point three, and it lands on the nearest dot: nine. That is rounding.",.9),
 ("lost","Now take eight, and add zero point three. Nothing happens. The step is too small to reach the next dot.",1),
 ("over","And the dots end. Go past the last one, and you get infinity. That is overflow.",.9,"Overflow"),
 ("soft","This bites in machine learning. To turn scores into probabilities, softmax takes e to the power of each score.",.8,"Softmax breaks"),
 ("boom","With scores of one thousand and one thousand and one, both powers are infinity. Infinity over infinity is not a number.",1),
 ("trick","The fix is simple. Subtract the biggest score first. Now the scores are minus one, and zero.",.9,"The log-sum-exp trick"),
 ("safe","The answer is the same, because only the difference counts. Twenty seven percent, and seventy three percent.",1),
 ("lse","The same trick for the log of a sum is called log sum exp. The big machine learning libraries all use it.",.9),
 ("quiz","Your turn. Two scores, both five hundred thousand. What are the two probabilities?",4,"Your turn"),
 ("answer","One half each. Subtract the biggest, and both scores are zero.",.8),
 ("end","A computer rounds every number. Keep yours in the range where the dots are.",1)])

script("11.2-conditioning-and-stability", title="Conditioning and stability", yt="When Tiny Errors Explode: Conditioning and Stability | ML Math 11.2",
 about="Sometimes a tiny change in the input throws the answer far away, and it is nobody's fault but the problem's. Sometimes the problem is fine and the method is bad. This lesson shows both: two nearly parallel lines, and a school formula that loses a quarter of its answer.",
 learn=["What makes a problem ill-conditioned", "How to read a condition number", "What makes an algorithm unstable", "Why subtracting nearly equal numbers is dangerous", "How ML code keeps its matrices well conditioned"],
 refs=[GBC + " (chapter 4.2)", FNC + " (chapter 1)", "Nicholas Higham, What Is a Condition Number?: https://nhigham.com/2020/03/19/what-is-a-condition-number/"], tags=["condition number", "numerical stability", "catastrophic cancellation"],
 lines=[
 ("cross","Two lines cross at a point. The point is the answer to two equations.",.7,"Two lines"),
 ("nudge","Nudge one line a little, and the answer moves a little. This problem is well conditioned.",1),
 ("thin","Now two lines that are almost parallel. They still cross at one, one.",.8,"Almost parallel"),
 ("jump","Make exactly the same nudge. The answer jumps all the way to zero, two.",1.1),
 ("cond","The condition number says how much errors can grow. For the first pair it is one. For this pair, about forty.",.9,"The condition number"),
 ("digits","A rule of thumb: every factor of ten can cost you one correct digit. Forty costs one or two.",.9),
 ("fault","That is the problem's own fault. No method can save you. But sometimes, the method is to blame.",.8,"Stability"),
 ("quad","Take this equation, on a computer that keeps four digits. The small root is a difference of two nearly equal numbers.",.9),
 ("cancel","Sixty two point one zero, minus sixty two point zero six. The matching digits cancel, and only the rounded ones are left.",.9),
 ("bad","It says zero point zero two. The true root is zero point zero one six one.",1),
 ("good","Write the same formula another way, with a sum instead, and all the digits are right. That method is stable.",1),
 ("ml","So libraries avoid such differences. And adding a small number to the diagonal of a matrix makes it better conditioned.",.9,"In ML"),
 ("quiz","Your turn. Your data has six correct digits, and the condition number is one thousand. How many can you trust in the answer?",5,"Your turn"),
 ("answer","About three. A thousand is three factors of ten.",.8),
 ("end","Conditioning is about the problem. Stability is about the method.",1)])

script("11.3-iterative-solvers", title="Iterative solvers and power iteration", yt="Solve Huge Systems by Repeating One Step | ML Math 11.3",
 about="Some matrices are far too big to take apart. But you can still multiply by them. This lesson finds an eigenvector just by multiplying again and again, and then solves a system of equations by walking downhill, first badly and then with conjugate gradients.",
 learn=["How power iteration finds the top eigenvector", "How fast it converges", "Why solving Ax = b is walking down a bowl", "How conjugate gradients avoid the zigzag", "What a Krylov space is"],
 refs=["Jonathan Shewchuk, An Introduction to the Conjugate Gradient Method Without the Agonizing Pain: https://www.cs.cmu.edu/~quake-papers/painless-conjugate-gradient.pdf", FNC + " (chapter 8)", GBC + " (chapter 8.6)"], tags=["power iteration", "conjugate gradient", "krylov", "linear solver"],
 lines=[
 ("big","Some matrices are too big to take apart. But you can still multiply by them. How far can that get you?",.8,"Only multiplying"),
 ("start","Pick any arrow. Multiply it by the matrix. It turns.",.8,"Power iteration"),
 ("again","Shrink it back to length one, and multiply again. And again.",1.4),
 ("settle","It stops turning. It has found the eigenvector with the biggest eigenvalue.",.9),
 ("why","Why? The start is a mix of two eigenvectors. Every step stretches the red part by three point six, and the blue part by only one point four.",1),
 ("name","So red wins. This is power iteration.",.8),
 ("solve","Now a different job: solve A x equals b. The answer sits at the bottom of a bowl.",.9,"Solving by walking"),
 ("zig","Walk straight downhill, stop at the lowest point, and turn. You zigzag, step after step.",1.6),
 ("cg","Conjugate gradients are smarter. The second step remembers the first, and never undoes it.",.9,"Conjugate gradients"),
 ("two","In two dimensions, two steps are enough. In a million, a few hundred often are.",1),
 ("krylov","Both methods only ever see b, A b, A A b, and so on. The space these arrows span is called a Krylov space.",.9,"Krylov methods"),
 ("ml","This works when A is never even written down. All you need is a function that multiplies.",.9),
 ("quiz","Your turn. The two biggest eigenvalues are ten and five. After one step of power iteration, how much of the blue part is left, next to the red?",4.5,"Your turn"),
 ("answer","Half. Five over ten, at every step.",.8),
 ("end","If you can multiply by a matrix, you can solve with it.",1)])

script("11.4-integration-and-interpolation", title="Numerical integration and interpolation", yt="Areas and Curves From a Few Dots | ML Math 11.4",
 about="A computer only sees a function at a few points. From those dots it has to guess the curve between them, and the area below it. This lesson compares strips with straight and curved tops, shows how a single polynomial goes wrong, and ends with why high dimensions need random points.",
 learn=["How the trapezoid rule works", "Why twice the strips gives a quarter of the error", "What Simpson's rule does better", "Why high-degree polynomials wiggle, and splines do not", "Why grids fail in high dimensions"],
 refs=[FNC + " (chapter 5)", MML + " (chapter 5)", "Lloyd N. Trefethen, Six Myths of Polynomial Interpolation and Quadrature: https://people.maths.ox.ac.uk/trefethen/mythspaper.pdf"], tags=["numerical integration", "trapezoid rule", "simpson", "interpolation", "spline"],
 lines=[
 ("hump","How big is the area under this hump? The true answer is two. But suppose you only know the curve at a few dots.",.9,"Area from a few dots"),
 ("trap","Join the dots with straight lines. That gives four strips, and an area of one point nine.",1,"The trapezoid rule"),
 ("more","Take eight strips instead. One point nine seven. Twice the strips, a quarter of the error.",1),
 ("simp","Or stay with four strips, and bend the tops. A parabola through every three dots gives two point zero zero five.",1,"Simpson's rule"),
 ("guess","So a good area needs a good guess of the curve between the dots. That is interpolation.",.8,"Interpolation"),
 ("poly","You might try one single curve through all the dots. Here are eleven dots, on a smooth hill.",.8),
 ("wild","The curve hits every dot. But near the ends, it swings wildly.",1.1),
 ("spline","A spline is calmer. It uses a small curve between each two dots, and joins them smoothly.",1.1),
 ("dims","Now go to more dimensions. Ten dots on a line. A hundred in a square. A thousand in a cube.",1,"Many dimensions"),
 ("curse","In ten dimensions, that is ten billion dots. No computer wants that.",.8),
 ("mc","So machine learning uses random dots, and takes the average. How fast its error shrinks does not depend on the number of dimensions.",1.1),
 ("quiz","Your turn. With ten strips, the trapezoid rule is off by zero point zero eight. How far off is it with twenty?",4.5,"Your turn"),
 ("answer","About zero point zero two. A quarter of the error.",.8),
 ("end","Guess the curve between the dots, and the area follows.",1)])

script("11.5-random-numbers-and-sampling", title="Random numbers and sampling", yt="How Computers Fake Randomness and Sample Any Shape | ML Math 11.5",
 about="A computer cannot roll dice. It follows a recipe that only looks random, and it makes numbers that are spread evenly from zero to one. This lesson turns those even numbers into any shape you like, with two tricks: read the staircase backwards, or throw darts and keep the good ones.",
 learn=["What a seed does", "How a pseudo-random generator works", "How inverse transform sampling works", "How rejection sampling works, and when it wastes darts"],
 refs=["Luc Devroye, Non-Uniform Random Variate Generation (free): http://www.nrbook.com/devroye/", "NumPy, Random Generator: https://numpy.org/doc/stable/reference/random/generator.html", GBC + " (chapter 17)"], tags=["random numbers", "seed", "inverse transform sampling", "rejection sampling"],
 lines=[
 ("recipe","A computer cannot roll dice. It follows a recipe. Times five, plus three, and keep the remainder after sixteen.",.9,"Fake dice"),
 ("hop","Start at one, and hop. Eight, eleven, ten, five. It looks random, but it is not.",1.2),
 ("seed","The start is called the seed. Same seed, same numbers. That is how you repeat an experiment.",1,"The seed"),
 ("flat","Real generators use far bigger numbers. Divide, and you get dots spread evenly between zero and one.",.9),
 ("want","But what if you want waiting times for a bus? Short waits are common, long waits are rare.",.8,"Any shape you like"),
 ("cdf","Draw the curve that says how many waits are shorter than x. It climbs from zero to one.",.8,"Inverse transform"),
 ("inv","Now take an even dot on the side. Go across to the curve, and drop down. That is one waiting time.",1.2),
 ("many","Do it many times. Where the curve is steep, many dots land. The pile has exactly the shape you wanted.",1.4),
 ("no","Sometimes that curve has no formula you can use. Then throw darts.",.7,"Rejection sampling"),
 ("darts","Put a box around the shape, and throw evenly. Keep the darts below the curve, and drop the rest.",1.5),
 ("keep","The ones you keep follow the shape. The price is the darts you throw away.",.9),
 ("ml","In many dimensions, almost every dart misses. That is why we need smarter samplers, like M C M C.",.9,"Why ML needs more"),
 ("quiz","Your turn. The box has an area of two, and the shape inside has an area of one. How many darts do you keep?",4.5,"Your turn"),
 ("answer","Half of them. The area of the shape, over the area of the box.",.8),
 ("end","From even dots, you can build any shape.",1)])

script("11.6-randomised-linear-algebra", title="Randomised linear algebra", yt="Random SVD: Shrink a Giant Matrix by Rolling Dice | ML Math 11.6",
 about="An exact SVD of a giant matrix takes far too long. But most big matrices hold only a little real information, and a handful of random mixes of the columns is enough to catch it. This lesson does it to one photo, step by step, and compares the result with the exact answer.",
 learn=["What a sketch of a matrix is", "Why random mixes catch the important directions", "The steps of the randomised SVD", "How close it gets to the best answer"],
 refs=["Halko, Martinsson and Tropp, Finding Structure with Randomness: https://arxiv.org/abs/0909.4061", "scikit-learn, randomized_svd: https://scikit-learn.org/stable/modules/generated/sklearn.utils.extmath.randomized_svd.html", MML + " (chapter 4.6)"], tags=["randomized svd", "sketching", "low rank", "dimensionality reduction"],
 lines=[
 ("photo","This photo is a matrix. An S V D finds its most important layers. But for a giant matrix, that takes far too long.",.9,"A photo is a matrix"),
 ("idea","Here is a strange shortcut. Mix all the columns together, with random weights. That gives one new column.",1,"Random mixes"),
 ("mix","Do it again, with new random weights. And again. Thirty random columns.",1.2),
 ("sketch","This thin matrix is called a sketch. It looks like noise. But every column is a mix of the real ones.",.9,"The sketch"),
 ("flat","Think of dots that lie almost on a flat sheet. A few random mixes of them lie on the same sheet. So they show you where it is.",1.2,"Why it works"),
 ("ortho","So, step one: sketch. Step two: make the columns of the sketch perpendicular. Call them Q.",.9,"The recipe"),
 ("small","Step three: write the photo in terms of Q. That gives a small, short matrix. Now an exact S V D is cheap.",1),
 ("back","Multiply back, and here is the photo, from twenty layers.",1,"The result"),
 ("err","The best possible error is two percent. The random way gives two and a half. You can hardly tell.",1.1),
 ("ml","This is how machine learning libraries shrink giant tables of data. They look at the matrix only a few times.",.9,"In ML"),
 ("quiz","Your turn. A matrix has a million rows and a million columns. You sketch it with fifty random mixes. How big is the sketch?",4.5,"Your turn"),
 ("answer","A million rows, and only fifty columns.",.8),
 ("end","A few random looks can tell you almost everything about a matrix.",1)])

script("11.7-cost-of-an-algorithm", title="Cost of an algorithm", yt="Big O, Memory and Sparsity: What Makes Code Slow | ML Math 11.7",
 about="Two programs can give the same answer, one in a second and one in a week. This lesson counts the steps in a growing group of friends, shows what big O keeps and what it drops, moves one pair of brackets to save 500 times the work, and stores a giant matrix by leaving out its zeros.",
 learn=["How to read big O", "Why n squared hurts when data grows", "Why the order of matrix products matters", "What a sparse matrix saves"],
 refs=["MIT 6.006, Introduction to Algorithms (free lectures): https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/", "SciPy, Sparse arrays: https://docs.scipy.org/doc/scipy/reference/sparse.html", "Vaswani et al., Attention Is All You Need: https://arxiv.org/abs/1706.03762"], tags=["big o", "time complexity", "sparse matrix", "memory"],
 lines=[
 ("party","Six people meet, and everybody shakes hands with everybody. That is fifteen handshakes.",.9,"Shaking hands"),
 ("double","Twice as many people. Sixty six handshakes. More than four times as many.",1),
 ("bigo","For n people, it is about half of n squared. Big O drops the half, and keeps what matters: the way it grows.",.9,"Big O"),
 ("curves","Saying hello to each person costs n. Finding a name in a sorted list costs only log n. All pairs cost n squared.",1),
 ("grow","For small groups, you hardly notice. For a thousand people, it is ten steps, a thousand steps, or a million.",1.1),
 ("mat","Multiplying two matrices costs n cubed. A matrix times a vector, only n squared.",.9,"Brackets matter"),
 ("order","So the brackets matter. Start on the left, and you pay a billion steps.",.8),
 ("right","Start on the right, and you pay two million. The answer is the same, and five hundred times cheaper.",1.1),
 ("mem","Memory counts too. Who knows whom, among a hundred thousand people? A full table has ten billion entries. That is forty gigabytes.",.9,"Memory and sparsity"),
 ("sparse","But if everyone knows about ten people, almost all of it is zeros. Store only the rest, and it fits in twelve megabytes.",1.1),
 ("ml","In a language model, every word looks at every other word. That is n squared again, and why long texts are expensive.",.9,"In ML"),
 ("quiz","Your turn. A program compares all pairs, and takes one second. You give it ten times the data. How long now?",4.5,"Your turn"),
 ("answer","About a hundred seconds. Ten squared.",.8),
 ("end","Do not ask how fast it is today. Ask how it grows.",1)])

script("11.8-fourier-transform-and-fft", title="Fourier transform and FFT", yt="The Fourier Transform: Unmix Any Signal | ML Math 11.8",
 about="Two notes played together make one messy wave. The Fourier transform winds that wave around a circle, once for every speed, and finds the notes again. This lesson shows the winding, reads the spectrum, and explains the split that makes the fast Fourier transform so fast.",
 learn=["How any signal is a sum of waves", "What the Fourier transform measures", "How to read a spectrum", "Why the FFT is so much faster", "Where Fourier shows up in machine learning"],
 refs=["Brad Osgood, Stanford EE261, The Fourier Transform and its Applications (free lectures): https://see.stanford.edu/Course/EE261", "3Blue1Brown, But what is the Fourier Transform? (the winding picture): https://www.3blue1brown.com/lessons/fourier-transforms", "Radford et al., Robust Speech Recognition via Large-Scale Weak Supervision (Whisper): https://arxiv.org/abs/2212.04356"], tags=["fourier transform", "fft", "spectrum", "signal processing"],
 lines=[
 ("two","Here are two pure waves. A slow one, with three beats a second, and a fast one, with seven.",.8,"Two waves"),
 ("sum","Add them, and you get this. Can you find the two waves again, if you only see the sum?",1),
 ("wind","Here is the trick. Wind the wave around a circle, like thread around a spool.",1.1,"Wind it up"),
 ("miss","At most winding speeds, the bumps spread out all around. Their centre stays in the middle.",1),
 ("hit","But at three turns a second, all the slow bumps land on the same side. The centre jumps away.",1.2),
 ("spec","Try every speed, and note how far the centre moves. Two spikes: at three, and at seven.",1.4,"The spectrum"),
 ("name","That is the Fourier transform. It turns a signal into the waves it is made of.",.9),
 ("cost","Done the plain way, a thousand samples and a thousand speeds cost a million steps.",.9,"The fast way"),
 ("split","But the even and the odd samples can be done apart, and then shared. So split in half. And in half again.",1.1),
 ("fast","Now it takes about ten thousand steps. A hundred times fewer. That is the fast Fourier transform.",1),
 ("ml","Speech models read these spectrums instead of raw sound. And long convolutions run faster this way.",.9,"In ML"),
 ("quiz","Your turn. You have eight samples. How many times can you split them in half, until each stands alone?",4,"Your turn"),
 ("answer","Three times. Eight, four, two, one.",.8),
 ("end","Every signal is a sum of waves. Fourier tells you which ones.",1)])

# ---------------------------------------------------------------- pictures
# Drawing functions this module adds to the shared ones.
MORE = r'''
// A group, or a text, that shows from one moment to another.
const grp = (i, o, g = "art") => add("g", { ...(i ? { "data-in": i } : {}), ...(o ? { "data-out": o } : {}) }, g);
const tx = (g, x, y, text, cls = "", i, o, anchor = "middle") => add("text", { x, y, class: cls, "text-anchor": anchor, text, ...(i ? { "data-in": i } : {}), ...(o ? { "data-out": o } : {}) }, g);
const stroke = (g, col, w = 8, more = {}) => add("path", { fill: "none", stroke: col, "stroke-width": w, "stroke-linejoin": "round", "stroke-linecap": "round", ...more }, g);
const dot = (g, x, y, r, fill, more = {}) => add("circle", { cx: x, cy: y, r, fill, ...more }, g);
const rnd = (seed) => { let s = seed; const u = () => (s = (s * 48271) % 2147483647) / 2147483647; for (let i = 0; i < 9; i++) u(); return u; };
const range = (n) => Array.from({ length: n }, (_, i) => i);
'''


def pic(slug, title, first, side, quiz, answer, end, nxt, js):
    draw(slug, title, first, side, quiz, answer, end, nxt, MORE + js)


EXP = lambda s: f"<i>e</i><sup>{s}</sup>"

# ---------------------------------------------------------------- 11.1
pic("11.1-floating-point", "Floating point", "why-0.3",
 d(330,"say","0.1 never ends in binary","why","dots-0.3") + d(530,"mid q","the bits run out, so the computer rounds","why:rounds","dots-0.3")
 + d(330,"say","all the numbers a tiny computer knows","dots","gaps-0.3")
 + d(330,"say","the gap doubles","gaps:double","round-0.3") + d(440,"mid q","at 2, at 4, at 8","gaps:double","round-0.3")
 + d(330,"eq",f"9.3 → {RED('9')}","round:nearest","lost-0.3") + d(470,"say","rounding","round:rounding","lost-0.3")
 + d(330,"eq",f"8 + 0.3 = {RED('8')}","lost:nothing","over-0.3")
 + d(330,"say","overflow","over:infinity","soft-0.3") + d(440,"mid q","past the last number","over:infinity","soft-0.3")
 + d(330,"say","softmax","soft:softmax","lse-0.3") + d(450,"eq",frac(EXP("score"), "sum of all " + EXP("score")),"soft:power","lse-0.3","font-size:64px")
 + d(700,"eq",frac("∞","∞") + " = NaN","boom:over","trick-0.3") + d(700,"say",RED("subtract the biggest score"),"trick:subtract","lse-0.3")
 + d(330,"say","log-sum-exp","lse","quiz-0.4") + d(460,"mid",f"log({EXP('a')} + {EXP('b')})","lse","quiz-0.4") + d(560,"mid",f"= {OCHRE('<i>m</i>')} + log({EXP('a−' + OCHRE('m'))} + {EXP('b−' + OCHRE('m'))})","lse:log#2","quiz-0.4") + d(660,"mid shade","m = the biggest","lse:log#2","quiz-0.4"),
 [(380,"eq","500,000"),(480,"eq","500,000")], [(660,"big","½, ½","answer")],
 "Keep your numbers where the dots are", "11.2 Conditioning and stability", r'''
// The sum in a terminal.
const T0 = grp(0.3, "why-0.3");
add("rect", { x: 95, y: 330, width: 930, height: 330, rx: 18, fill: INK }, T0);
const c1 = add("text", { class: "mono", x: 145, y: 450, text: ">>> 0.1 + 0.2", style: "font-size: 60px; fill: #f4efe4" }, T0), c2 = add("text", { class: "mono", x: 145, y: 570, text: "0.30000000000000004", style: "font-size: 60px; fill: #f0b429" }, T0);
// 0.1 in binary.
const B = grp("why-0.1", "dots-0.3"), bits = "000110011001100110011001".split("");
tx(B, 95, 330, "0.1 in binary:", "", null, null, "start"); tx(B, 118, 505, "0.", "lg");
const bt = bits.map((b, i) => { const r = i < 12 ? 0 : 1, g = add("g", {}, B), x = 165 + (i % 12) * 71; add("rect", { x, y: 440 + r * 130, width: 63, height: 90, rx: 6, fill: r ? RULE : b === "1" ? RED : "#9a968c" }, g); tx(g, x + 31, 502 + r * 130, b, r ? "bare q" : "on"); return g; });
tx(B, 1025, 760, "… and so on, for ever", "q", "why:rest", null, "end");
// The numbers with three bits after the leading one.
const F = add("g", {}), nums = []; for (let e = 0; e < 4; e++) for (let k = 0; k < 8; k++) nums.push([2 ** e * (1 + k / 8), e]);
const axis = add("line", { y1: 540, y2: 540, x1: 95, x2: 1025, stroke: INK, "stroke-width": 4 }, F);
const ticks = nums.map(([v, e], i) => [v, e, add("line", { stroke: e % 2 ? BLUE : RED, "stroke-width": 5, "stroke-linecap": "round" }, F)]);
const labs = [1, 2, 4, 8, 9, 10, 15].map((v) => [v, tx(F, 0, 660, v, v === 9 || v === 10 ? "sm q" : "")]);
const spans = [[1, 2, "⅛"], [2, 4, "¼"], [4, 8, "½"], [8, 15, "1"]].map(([a, b, s], i) => [a, b, stroke(F, i % 2 ? BLUE : RED, 5), tx(F, 0, 370, s, "lg " + (i % 2 ? "blue" : "red")), i]);
const ball = dot(F, 0, 540, 17, INK), tag = tx(F, 0, 430, ""), hop = add("path", { fill: INK }, F), inf = tx(F, 960, 420, "∞", "xl red", "over:infinity", "soft-0.3");
// Two scores and what softmax makes of them.
const S = grp("soft", "lse-0.3"), S2 = grp("quiz-0.2"), cols = [330, 790];
const bars = (g, i) => ({ r: add("rect", { x: cols[i] - 110, width: 220, rx: 6, fill: i ? RED : BLUE }, g), t: tx(g, cols[i], 0, "", "lg") });
const sc = cols.map((x, i) => tx(S, x, 190, "", "lg " + (i ? "red" : "blue"))), pw = cols.map((x) => tx(S, x, 350, "", "lg")), bs = cols.map((_, i) => bars(S, i));
tx(S, 560, 190, "scores", "sm q"); tx(S, 560, 350, "powers", "sm q", "soft:power");
cols.forEach((x) => tx(S2, x, 190, "500,000", "lg", "quiz+0.3")); const b2 = cols.map((_, i) => bars(S2, i));
// The curve of e to the x, for the last formula.
const E = grp("lse", "quiz-0.4"), EW = plane({ x: [-4, 2], y: [0, 6], parent: E }); stroke(E, INK, 8, { d: EW.path(Math.exp, -4, 1.79) });
const e1 = [stroke(E, BLUE, 12), stroke(E, RED, 12)], safeT = tx(E, EW.X(-2.4), EW.Y(4.6), "no overflow here", "shade", "lse:machine");
const put = (b, h, label, o) => { set(b.r, { y: 1005 - h, height: Math.max(0, h), o }); set(b.t, { y: 975 - h, text: label, o }); };
lesson((t) => {
  set(c2, { o: go("ask:does", 0.1) });
  bt.forEach((g, i) => { g.style.opacity = go(at("why") + 0.1 + i * 0.13, 0.25) * (i > 11 ? 1 - 0.55 * go("why:rounds") : 1); });
  const lo = track(0, ["round", 1.2, 7.4], ["over", 1.2, 0]), hi = track(16, ["round", 1.2, 11], ["over", 1.2, 19]), X = (v) => 95 + ((v - lo) / (hi - lo)) * 930, inn = (x) => (x > 90 && x < 1030 ? 1 : 0);
  F.style.opacity = show("dots-0.1", "soft-0.3");
  ticks.forEach(([v, e, l], i) => { const x = X(v), big = (hi - lo) < 10 ? 60 : 46; set(l, { x1: x, x2: x, y1: 540 - big, y2: 540 + big, o: inn(x) * go(at("dots") + 0.2 + i * 0.05, 0.3) }); });
  labs.forEach(([v, l]) => set(l, { x: X(v), o: inn(X(v)) * (v === 9 || v === 10 ? show("round+0.8", "over") : go("dots:all")) }));
  spans.forEach(([a, b, p, l, i]) => { const o = show(at("gaps") + 0.3 + i * 0.55, "round-0.3"); set(p, { d: `M${X(a) + 4} 440V415H${X(b) - 4}V440`, o }); set(l, { x: X((a + b) / 2), o }); });
  const inR = t < at("lost-0.2"), inL = t < at("over"), v = inR ? 9.3 - 0.3 * go("round:lands", 0.7) : inL ? 8 : 8 + 14 * go("over:past", 1.3);
  const bo = inR ? show("round:nine", "lost-0.3") : show("lost:eight", "over:infinity");
  set(ball, { cx: X(v), o: bo }); set(tag, { x: X(v), text: inR ? (t < at("round:lands+0.4") ? "9.3" : "9") : inL ? "8" : "", o: bo });
  const j = track(0, ["lost:add", 0.8, 0.3], ["lost:nothing", 0.6, 0]); set(hop, { d: j > 0.02 ? arrow(X(8), 760, X(8 + j), 760, 12) : "", o: inL ? 1 : 0 });
  // softmax
  const sub = t > at("trick:subtract"), fixd = t > at("trick:minus"), A = ["1000", "1001"], D = ["−1", "0"], hot = t > at("boom:infinity");
  sc.forEach((e, i) => set(e, { text: fixd ? D[i] : sub ? A[i] + " − 1001" : A[i], class: (sub && !fixd ? "" : "lg ") + (i ? "red" : "blue"), o: fixd ? go("trick:minus", 0.3) : sub ? go("trick:subtract", 0.3) : show("soft", "trick:subtract-0.2", 0.2) }));
  pw.forEach((e, i) => set(e, { text: fixd ? ["0.37", "1"][i] : hot ? "∞" : `exp(${A[i]})`, class: hot ? "lg" : "", o: fixd ? go(at("trick:zero") + 0.2) : hot ? show("boom:infinity", "trick:subtract", 0.3) : show("soft:power", "boom:infinity-0.3", 0.3) }));
  const h = go("safe:twenty", 0.9), p = [0.269, 0.731]; bs.forEach((b, i) => put(b, h * p[i] * 700, ["27%", "73%"][i], go(i ? "safe:seventy" : "safe:twenty")));
  const k = go("answer", 0.9); b2.forEach((b) => put(b, k * 350, "50%", k));
  const y = track(1.7, ["lse:trick", 1.6, 0]); e1.forEach((e, i) => { const q = y - 1 + i, yy = Math.min(6, Math.exp(q)); set(e, { d: `M${EW.X(q)} ${EW.Y(0)}V${EW.Y(yy)}` }); });
});
''')

# ---------------------------------------------------------------- 11.2
pic("11.2-conditioning-and-stability", "<span style='font-size:112px'>Conditioning and stability</span>", "nudge-0.3",
 d(330,"say","small nudge, small move","nudge","thin-0.3") + d(530,"say",BLUE("well conditioned"),"nudge:well","thin-0.3")
 + d(330,"mid","<i>x</i> + <i>y</i> = 2","thin","cond-0.3") + d(420,"mid","<i>x</i> + 1.1<i>y</i> = <span id='rhs'>2.1</span>","thin","cond-0.3") + d(560,"say","answer","thin:one","cond-0.3") + d(660,"eq",RED("(<span id='ans'></span>)"),"thin:one","cond-0.3")
 + d(330,"say","condition number","cond","digits-0.3") + d(470,"eq",BLUE("1") + "<span class='mid q'> first pair</span>","cond:one","digits-0.3") + d(590,"eq",RED("42") + "<span class='mid q'> this pair</span>","cond:forty","digits-0.3")
 + d(330,"say","each factor of ten costs a digit","digits:factor","fault-0.3") + d(560,"eq","42 → 1 or 2","digits:forty","fault-0.3")
 + d(330,"say","a bad problem","fault","quad-0.3") + d(440,"say","or a bad method?","fault:method#2","quad-0.3")
 + d(330,"eq","<i>x</i>² − 62.1<i>x</i> + 1 = 0","quad:equation","ml-0.3","font-size:72px") + d(470,"mid q","four digits only","quad:four","ml-0.3")
 + d(600,"say","unstable method","bad","good-0.3") + d(600,"say",BLUE("stable method"),"good:stable","ml-0.3")
 + d(330,"say","avoid small differences of big numbers","ml","ml:adding-0.4") + d(330,"say","add a little to the diagonal","ml:adding","quiz-0.4") + d(560,"eq",f"<i>A</i> + {OCHRE('<i>λI</i>')}","ml:diagonal","quiz-0.4") + d(700,"say","condition number","ml:diagonal","quiz-0.4") + d(790,"eq","<span id='cn'></span>","ml:diagonal","quiz-0.4"),
 [(380,"say","6 correct digits"),(480,"say","condition number 1000")], [(660,"big","3","answer")],
 "Conditioning: the problem. Stability: the method", "11.3 Iterative solvers and power iteration", r'''
const W = world(0, { x: [-0.6, 2.6], y: [-0.6, 2.6] });
// The line a x + b y = c, inside the frame.
const ln = (col) => { const e = stroke(W.c, col, 8); return ([a, b, c], o = 1) => { const n = a * a + b * b, p = [a * c / n, b * c / n], q = [-b * 6, a * 6]; set(e, { d: poly([W.to([p[0] - q[0], p[1] - q[1]]), W.to([p[0] + q[0], p[1] + q[1]])]), o }); }; };
const g1 = ln("#b9b2a2"), l1 = ln(INK), l2 = ln(BLUE), was = dot(W.c, 0, 0, 13, "#9a968c"), pt = dot(W.c, 0, 0, 20, RED), move = add("path", { fill: RED }, W.c), lab = tx(W.g, 0, 0, "", "red");
const cross = ([a, b, c], [d, e, f]) => { const D = a * e - b * d; return [(c * e - b * f) / D, (a * f - c * d) / D]; };
// How many correct digits are left.
const G = grp("digits", "fault-0.1"), dg = "3.14159".split("").map((c, i) => { const g = add("g", {}, G), x = 130 + i * 125; if (c !== ".") add("rect", { x, y: 420, width: 110, height: 160, rx: 10, fill: i > 4 ? RED : BLUE }, g); tx(g, x + 55, 528, c, c === "." ? "lg" : "lg on"); return g; }), wrong = ["7", "2"].map((c, i) => { const g = add("g", {}, G), x = 130 + (5 + i) * 125; add("rect", { x, y: 420, width: 110, height: 160, rx: 10, fill: RULE }, g); tx(g, x + 55, 528, "?", "lg bare q"); return g; });
tx(G, 560, 700, "digits you can trust in the answer", "q", "digits+0.4");
// Whose fault is it?
const H = grp("fault-0.1", "quad-0.3"); [["problem", BLUE, "fault"], ["method", RED, "fault:method#2"]].forEach(([s, c, i], k) => { const b = add("g", { id: "fb" + k }, H); add("rect", { x: 120 + k * 470, y: 420, width: 410, height: 240, rx: 14, fill: c }, b); tx(b, 325 + k * 470, 562, s, "lg on"); });
// The subtraction, digit under digit.
const X0 = grp("quad", "quad:small-0.2"); tx(X0, 560, 480, "62.1 − √(62.1² − 4)", "lg"); add("rect", { x: 210, y: 520, width: 700, height: 6, fill: INK }, X0); tx(X0, 560, 620, "2", "lg"); tx(X0, 560, 760, "the small root", "q");
const D = grp("quad:small", "ml-0.3"), xs = [430, 520, 575, 630, 720], row = (y, s) => s.split("").map((c, i) => tx(D, xs[i], y, c, "xl"));
const r1 = row(330, "62.10"), r2 = row(490, "62.06"); tx(D, 320, 490, "−", "xl"); add("rect", { x: 260, y: 530, width: 560, height: 6, fill: INK }, D);
const strike = [0, 1].map((k) => stroke(D, "#9a968c", 7)), r3 = [["0", 3], ["4", 4]].map(([c, i]) => tx(D, xs[i], 665, c, "xl red", "cancel:left")), r3z = tx(D, xs[1], 665, "0", "xl red", "cancel:left"), r3d = tx(D, xs[2], 665, ".", "xl red", "cancel:left"); r3z.setAttribute("x", 520);
tx(D, 560, 738, "half of this is the root", "q", "bad-0.2", "good-0.3");
tx(D, 330, 890, "0.02", "xl red", "bad:zero"); tx(D, 330, 965, "computed", "sm q", "bad:zero"); tx(D, 790, 890, "0.0161", "xl", "bad:true"); tx(D, 790, 965, "true", "sm q", "bad:true");
const V = grp("good:another", "ml-0.3"); add("rect", { x: 200, y: 180, width: 700, height: 630, fill: PAPER }, V);
tx(V, 560, 390, "2", "xl"); add("rect", { x: 260, y: 440, width: 600, height: 7, fill: INK }, V); tx(V, 560, 570, "62.10 + 62.06", "lg"); tx(V, 560, 740, "= 0.0161", "xl blue", "good:digits");
// Six digits, and what is left of them.
const Q = grp("quiz-0.2"), six = range(6).map((i) => { const g = add("g", {}, Q), e = add("rect", { x: 110 + i * 153, y: 440, width: 138, height: 190, rx: 12, fill: BLUE }, g); return [g, e, tx(g, 179 + i * 153, 562, "271828"[i], "lg on")]; });
lesson((t) => {
  const m = t > at("ml-0.2"), thin = t > at("thin-0.1"), lam = m ? track(0, ["ml:adding", 2.6, 0.6]) : 0;
  const n1 = track(0, ["nudge:one", 0.9, 0.1]), n2 = track(0, ["jump:nudge", 1.6, 0.1]);
  const A = m ? [1 + lam, 1, 2 + lam] : [1, 1, 2], Bq = m ? [1, 1.1 + lam, 2.1 + lam] : thin ? [1, 1.1, 2.1 + n2] : [1, -1, -n1], B0 = thin ? [1, 1.1, 2.1] : [1, -1, 0];
  W.g.style.opacity = t < at("digits") ? show(0.2, "digits-0.4") : show("ml-0.1", "quiz-0.4");
  const re = thin && !m ? go("thin-0.1", 0.4) : 1;
  g1(B0, m ? 0 : re * (thin ? n2 > 0.001 : n1 > 0.001)); l1(A); l2(Bq, re);
  const p = cross(A, Bq), p0 = [1, 1], P = W.to(p), po = t > 1 ? re * go("cross:point") : 0; set(pt, { cx: P[0], cy: P[1], o: po }); set(was, { cx: W.X(1), cy: W.Y(1), o: m ? 0 : po * (Math.hypot(p[0] - 1, p[1] - 1) > 0.01 ? 1 : 0) });
  $("rhs").textContent = (2.1 + n2).toFixed(1); $("ans").textContent = `${fix(p[0], n2 > 0.001 && n2 < 0.0999 ? 1 : 0)}, ${fix(p[1], n2 > 0.001 && n2 < 0.0999 ? 1 : 0)}`;
  const tr = 2.1 + 2 * lam, dt = (1 + lam) * (1.1 + lam) - 1, s = Math.sqrt(tr * tr - 4 * dt); $("cn").textContent = fix((tr + s) / (tr - s), lam > 0.2 ? 1 : 0);
  set("fb0", { o: 1 - 0.6 * go("fault:method#2") }); set("fb1", { o: 0.3 + 0.7 * go("fault:method#2") });
  dg.forEach((g, i) => { g.style.opacity = i > 4 ? 1 - go(at("digits:forty") + 0.3 * (6 - i), 0.5) : 1; }); wrong.forEach((g, i) => { g.style.opacity = go(at("digits:forty") + 0.3 * (1 - i), 0.5); });
  const can = go("cancel:cancel", 0.6); [r1, r2].forEach((r, k) => { r.forEach((e, i) => { e.style.opacity = (i < 3 ? 1 - 0.65 * can : 1); }); set(strike[k], { d: `M${xs[0] - 40} ${290 + k * 160}h${Math.max(0.1, 185 * can)}`, o: can > 0.01 ? 1 : 0 }); });
  six.forEach(([g, e, x], i) => { const f = i > 2 ? go(at("answer") + 0.25 * (5 - i), 0.5) : 0; set(e, { fill: f > 0.5 ? RULE : BLUE }); set(x, { text: f > 0.5 ? "?" : "271828"[i], class: f > 0.5 ? "lg bare q" : "lg on" }); });
});
''')

# ---------------------------------------------------------------- 11.3
pic("11.3-iterative-solvers", "<span style='font-size:112px'>Iterative solvers and power iteration</span>", "start-0.3",
 d(330,"eq","<i>A</i> = " + mx([["3","1"],["1","2"]]),"start:matrix","why-0.3") + d(600,"say","multiply, shrink, repeat","again","why-0.3") + d(800,"say",RED("top eigenvector"),"settle:eigenvector","why-0.3")
 + d(330,"say","a mix of two eigenvectors","why:mix","solve-0.3") + d(540,"say",RED("red × 3.6"),"why:red","solve-0.3") + d(630,"say",BLUE("blue × 1.4"),"why:blue","solve-0.3") + d(790,"say","power iteration","name:power","solve-0.3")
 + d(330,"eq","<i>Ax</i> = <i>b</i>","solve:solve","krylov-0.3") + d(450,"mid q","answer = the lowest point","solve:bottom","krylov-0.3")
 + d(640,"say",BLUE("steepest descent"),"zig:downhill","cg-0.3") + d(640,"say",RED("conjugate gradients"),"cg","krylov-0.3") + d(810,"say","2 steps","two:two#2","krylov-0.3")
 + d(330,"eq","<i>b, Ab, A</i>²<i>b</i>, …","krylov","quiz-0.4") + d(480,"mid","all mixes of these:","krylov:space","quiz-0.4") + d(550,"say","Krylov space","krylov:krylov","quiz-0.4") + d(740,"say","<i>A</i> can be a function","ml:function","quiz-0.4"),
 [(380,"say","eigenvalues " + RED("10") + " and " + BLUE("5"))], [(660,"big","½","answer")],
 "If you can multiply by a matrix, you can solve with it", "11.4 Numerical integration and interpolation", r'''
// A matrix too big to take apart.
const M0 = grp(0.2, "start-0.3"), u0 = rnd(5); range(28 * 28).forEach((i) => add("rect", { x: 95 + (i % 28) * 28, y: 150 + Math.floor(i / 28) * 28, width: 25, height: 25, fill: INK, "fill-opacity": (0.12 + 0.6 * u0() ** 2).toFixed(2) }, M0));
range(28).forEach((i) => add("rect", { x: 940, y: 150 + i * 28, width: 25, height: 25, fill: RED, "fill-opacity": (0.25 + 0.75 * u0()).toFixed(2) }, M0)); tx(M0, 907, 560, "×", "lg");
const A = [[3, 1], [1, 2]], nrm = (v) => { const l = Math.hypot(...v); return [v[0] / l, v[1] / l]; }, L1 = 3.618034, L2 = 1.381966, e1 = nrm([1.618034, 1]), e2 = [-e1[1], e1[0]];
// Power iteration.
const W = world(3.2), ring = loop(W, RULE, 5), r1 = ray(W, RED), ghosts = range(7).map(() => vec(W, "#c9c1af", 9)), a = vec(W, INK, 15);
const its = [nrm([-0.45, 1])]; for (let k = 0; k < 8; k++) its.push(nrm(ap(A, its[k])));
// The two parts of the start.
const V = world(2.7), q1 = ray(V, RED), q2 = ray(V, BLUE), pr = vec(V, RED), pb = vec(V, BLUE), pa = vec(V, INK), dash = [0, 1].map(() => stroke(V.c, "#9a968c", 4, { "stroke-dasharray": "4 12" }));
const c1 = its[0][0] * e1[0] + its[0][1] * e1[1], c2 = its[0][0] * e2[0] + its[0][1] * e2[1];
// The bowl: rings of equal height, and two walks to the bottom.
const Z = world(5), th = 25, Q = mm(mm(rot(th), diag(1, 7)), rot(-th)), rings = range(7).map((i) => loop(Z, INK, 3)); rings.forEach((f, i) => f(mm(rot(th), diag(1, 1 / Math.sqrt(7))), 0.55, 0.7 + i * 0.95));
const s0 = ap(rot(th), [4.6, 0.66]), dotp = (u, v) => u[0] * v[0] + u[1] * v[1], walk = [s0]; for (let k = 0; k < 14; k++) { const x = walk[k], g = ap(Q, x), al = dotp(g, g) / dotp(g, ap(Q, g)); walk.push([x[0] - al * g[0], x[1] - al * g[1]]); }
const sd = stroke(Z.c, BLUE, 8), cg = stroke(Z.c, RED, 10), goal = dot(Z.c, Z.X(0), Z.Y(0), 15, INK), home = dot(Z.c, ...Z.to(s0), 17, INK), me = dot(Z.c, 0, 0, 14, BLUE), cp = [s0, walk[1], [0, 0]];
const along = (P, s) => { const n = Math.min(P.length - 1, Math.floor(s)), f = s - n, o = P.slice(0, n + 1); if (f > 0 && n + 1 < P.length) o.push([P[n][0] + (P[n + 1][0] - P[n][0]) * f, P[n][1] + (P[n + 1][1] - P[n][1]) * f]); return o; };
// b, Ab, AAb, and the box that multiplies.
const K = world(0, { x: [-1.2, 2.8], y: [-0.7, 3.3] }), kb = [-0.25, 0.75], ks = [kb, ap(A, kb), ap(A, ap(A, kb))], ka = [vec(K, INK), vec(K, BLUE), vec(K, RED)], kt = ["b", "Ab", "AAb"].map((s, i) => tx(K.g, K.X(ks[i][0]) + [-45, -65, 80][i], K.Y(ks[i][1]), s, ["", "blue", "red"][i]));
const BX = grp("ml", "quiz-0.4"); add("rect", { x: 380, y: 400, width: 360, height: 280, rx: 16, fill: INK }, BX); tx(BX, 560, 560, "multiply", "lg on"); add("path", { fill: INK, d: arrow(210, 540, 365, 540) + arrow(755, 540, 900, 540) }, BX); tx(BX, 150, 560, "v", "lg").setAttribute("font-style", "italic"); tx(BX, 965, 560, "Av", "lg").setAttribute("font-style", "italic");
// The quiz: red and blue, before and after.
const U = world(2.6), uo = vec(U, "#c9c1af", 10), ur = vec(U, RED, 16), ub = vec(U, BLUE, 16);
lesson((t) => {
  W.g.style.opacity = show("start-0.1", "why-0.3"); ring(I2, 1);
  const keys = ["start:turns", "again:shrink", "again:again", "again:again+0.9", "again.end+0.3", "again.end+0.9"].map(at);
  // Each step: stretch by A, then shrink back.
  let v = its[0]; const tm = [at("start:multiply"), at("again:multiply"), at("again:again#2"), at("again.end+0.3"), at("again.end+1.0")], sh = [at("again:shrink"), at("again:multiply+0.7"), at("again:again#2+0.7"), at("again.end+0.7"), at("again.end+1.5")];
  for (let k = 0; k < 5; k++) { if (t < tm[k]) break; const w = ap(A, its[k]), f = 1, s = go(tm[k], 0.6), z = go(sh[k], 0.4), tip = [w[0] * f, w[1] * f]; v = [its[k][0] + (tip[0] - its[k][0]) * s, its[k][1] + (tip[1] - its[k][1]) * s]; v = [v[0] + (its[k + 1][0] - v[0]) * z, v[1] + (its[k + 1][1] - v[1]) * z]; }
  a(v, go("start")); ghosts.forEach((g, k) => g(its[k], k < 5 ? go(tm[k] + 0.2) * 0.9 : 0)); r1(e1, go("settle:eigenvector"));
  V.g.style.opacity = show("why-0.1", "solve-0.3");
  const s = track(0, ["why:every", 1.6, 1], ["name", 1.6, 1.75]), u = c1 * L1 ** s, w = c2 * L2 ** s, vr = [e1[0] * u, e1[1] * u], vb = [e2[0] * w, e2[1] * w], sum = [vr[0] + vb[0], vr[1] + vb[1]];
  q1(e1, 0.5); q2(e2, 0.5); pr(vr, go("why:mix")); pb(vb, go("why:mix")); pa(sum); set(dash[0], { d: poly([V.to(vr), V.to(sum)]), o: go("why:mix") }); set(dash[1], { d: poly([V.to(vb), V.to(sum)]), o: go("why:mix") });
  Z.g.style.opacity = show("solve-0.1", "krylov-0.3"); goal.style.opacity = go("solve:bottom");
  const zs = track(0, ["zig:walk", 0.9, 1], ["zig:zigzag", 0.6, 2], ["zig:zigzag+0.6", 0.5, 3], ["zig:zigzag+1.1", 0.5, 4], ["zig:step", 2.2, 13]), cs = track(0, ["cg:second", 0.01, 0], ["cg", 0.9, 1], ["cg:remembers", 1.1, 2]);
  const p1 = along(walk, zs), p2 = along(cp, cs), fade = 1 - 0.65 * go("cg"); set(sd, { d: poly(p1.map(Z.to)), o: zs > 0 ? fade : 0 }); set(cg, { d: poly(p2.map(Z.to)), o: cs > 0 ? 1 : 0 });
  const tip = Z.to(t > at("cg") ? p2[p2.length - 1] : p1[p1.length - 1]); set(me, { cx: tip[0], cy: tip[1], fill: t > at("cg") ? RED : BLUE, o: go("zig") });
  K.g.style.opacity = show("krylov-0.1", "ml-0.3"); [at("krylov:b"), at("krylov:b#2"), at("krylov:b#3")].forEach((x, i) => { ka[i](ks[i], go(x - 0.2)); kt[i].style.opacity = go(x - 0.2); });
  U.g.style.opacity = go("quiz-0.2"); ur([2, 0]); ub([0, 2 - go("answer", 1.2)]); uo([0, 2], go("answer") * 0.9);
});
''')

# ---------------------------------------------------------------- 11.4
pic("11.4-integration-and-interpolation", "<span style='font-size:108px'>Numerical integration and interpolation</span>", "trap-0.3",
 d(330,"say",BLUE("trapezoid rule"),"trap","simp:bend-0.4") + d(470,"eq","4 strips: 1.90","trap:area","simp:bend-0.4") + d(590,"eq","8 strips: 1.97","more:one","simp:bend-0.4") + d(760,"say","twice the strips, ¼ of the error","more:twice","simp:bend-0.4")
 + d(330,"say",RED("Simpson’s rule"),"simp:bend","guess-0.3") + d(470,"eq","4 strips: 2.005","simp:gives","guess-0.3")
 + d(330,"say","what is between the dots?","guess","guess:interpolation-0.4") + d(330,"say","interpolation","guess:interpolation","dims-0.3") + d(490,"say",RED("one curve through all dots"),"poly:one","spline-0.3") + d(700,"mid q","Runge’s phenomenon","wild","spline-0.3") + d(490,"say",BLUE("a spline"),"spline","dims-0.3")
 + d(330,"say","dots needed","dims","mc-0.3") + d(450,"big","<span id='nd'></span>","dims+0.2","mc-0.3","font-size:110px") + d(620,"say","<span id='ndim'></span>","dims+0.2","mc-0.3")
 + d(330,"say","Monte Carlo","mc:random","quiz-0.4") + d(470,"mid","random dots, then the average","mc:random","quiz-0.4") + d(640,"say","error ∝ 1/√<i>n</i>","mc:error","quiz-0.4") + d(750,"mid q","in any number of dimensions","mc:number","quiz-0.4"),
 [(380,"eq","10 strips: 0.08"),(480,"eq","20 strips: ?")], [(660,"big","0.02","answer")],
 "Guess the curve between the dots, and the area follows", "11.5 Random numbers and sampling", r'''
const f = Math.sin, PI = Math.PI;
const W = world(0, { x: [-0.2, 3.35], y: [-0.45, 1.6] }), area = add("path", { fill: GOLD, "fill-opacity": 0.35, d: "M" + W.X(0) + " " + W.Y(0) + "L" + W.path(f, 0, PI).slice(1) + "Z" }, W.c), fillT = add("path", { "fill-opacity": 0.3, "stroke-width": 6, "stroke-linejoin": "round" }, W.c), hump = stroke(W.c, INK, 9, { d: W.path(f, 0, PI) }), hd = range(21).map(() => dot(W.c, 0, 0, 15, INK));
// Strips with straight tops, n of them; h grows them from the ground.
const strips = (n, h, top) => { let d = ""; for (let i = 0; i < n; i++) { const a = PI * i / n, b = PI * (i + 1) / n; d += `M${W.X(a)} ${W.Y(0)}L` + range(13).map((k) => { const x = a + (b - a) * k / 12; return `${W.X(x).toFixed(1)} ${W.Y(h * top(x, a, b)).toFixed(1)}`; }).join("L") + `L${W.X(b)} ${W.Y(0)}Z`; } return d; };
const flatTop = (x, a, b) => f(a) + (f(b) - f(a)) * (x - a) / (b - a);
const lag = (xs, ys) => (x) => xs.reduce((s, xi, i) => s + ys[i] * xs.reduce((p, xj, j) => (i === j ? p : p * (x - xj) / (xi - xj)), 1), 0);
const pq = [0, PI / 4, PI / 2, 3 * PI / 4, PI], P1 = lag(pq.slice(0, 3), pq.slice(0, 3).map(f)), P2 = lag(pq.slice(2), pq.slice(2).map(f)), para = (x) => (x < PI / 2 ? P1(x) : P2(x));
// Eleven dots on a smooth hill.
const H = world(0, { x: [-1.08, 1.08], y: [-0.6, 2.2] }), hill = (x) => 1 / (1 + 25 * x * x), hx = range(11).map((i) => -1 + i / 5), hy = hx.map(hill), pol = lag(hx, hy);
const hillP = stroke(H.c, "#b9b2a2", 8, { d: H.path(hill, -1, 1) }), polP = stroke(H.c, RED, 9), splP = stroke(H.c, BLUE, 9), hdots = hx.map((x, i) => dot(H.c, H.X(x), H.Y(hy[i]), 15, INK));
// Natural cubic spline through the dots.
const m2 = (() => { const n = 10, h = 0.2, c = [0], q = [0], M = Array(11).fill(0); for (let i = 1; i < n; i++) { const r = 6 * (hy[i + 1] - 2 * hy[i] + hy[i - 1]) / (h * h), w = 4 - c[i - 1]; c[i] = 1 / w; q[i] = (r - q[i - 1]) / w; } for (let i = n - 1; i > 0; i--) M[i] = q[i] - c[i] * M[i + 1]; return M; })();
const spl = (x) => { const i = Math.min(9, Math.max(0, Math.floor((x + 1) / 0.2 + 1e-9))), h = 0.2, a = hx[i + 1] - x, b = x - hx[i]; return (m2[i] * a ** 3 + m2[i + 1] * b ** 3) / (6 * h) + (hy[i] / h - m2[i] * h / 6) * a + (hy[i + 1] / h - m2[i + 1] * h / 6) * b; };
// Dots on a line, in a square, in a cube.
const C = grp("dims-0.1", "mc-0.3"), cube = []; for (let z = 9; z >= 0; z--) for (let y = 0; y < 10; y++) for (let x = 0; x < 10; x++) cube.push([x, y, z, dot(C, 150 + x * 62 + z * 30, 940 - y * 62 - z * 24, 11, z ? "#9a968c" : y ? BLUE : RED)]);
// Random dots under the hump.
const N = grp("mc-0.1", "quiz-0.4"), NW = plane({ x: [-0.2, 3.35], y: [-0.45, 1.6], parent: N }), u = rnd(11), mc = range(140).map(() => { const x = u() * PI; return add("line", { x1: NW.X(x), x2: NW.X(x), y1: NW.Y(0), y2: NW.Y(f(x)), stroke: OCHRE_, "stroke-width": 4 }, N); }); stroke(N, INK, 9, { d: NW.path(f, 0, PI) });
lesson((t) => {
  const q = t > at("quiz-0.3");
  W.g.style.opacity = q ? go("quiz-0.2") : show(0.2, "guess:interpolation-0.2");
  const sm = t > at("simp-0.1") && !q, n = q ? (t > at("answer") ? 20 : 10) : t > at("more:eight") && !sm ? 8 : 4;
  const h = q ? (n === 20 ? go("answer") : 1) : sm ? 1 : n === 8 ? go("more:eight", 0.8) : go("trap:join", 1), b = sm ? go("simp:bend", 1) : 0;
  const top = (x, a, c) => { const l = flatTop(x, a, c); return l + (para(x) - l) * b; };
  set(fillT, { d: strips(n, Math.max(0.002, h), top), fill: b > 0.5 ? RED : BLUE, stroke: b > 0.5 ? RED : BLUE, o: q ? 1 : go("trap:join", 0.3) });
  set(area, { o: q ? 0 : show("hump:area", "trap-0.1") }); hd.forEach((e, i) => set(e, { cx: W.X(PI * i / n), cy: W.Y(f(PI * i / n)), o: i <= n ? (q ? 1 : go("hump:dots")) : 0, r: n > 10 ? 10 : 15 }));
  hump.style.opacity = q ? 1 : 1 - 0.55 * show("hump:suppose", "trap:area");
  H.g.style.opacity = show("guess:interpolation-0.2", "dims-0.3"); hillP.style.opacity = go("poly:smooth"); hdots.forEach((e, i) => { e.style.opacity = go(at("poly:eleven") + i * 0.05, 0.3); });
  const a = line("wild", 2.2); set(polP, { d: a > 0 ? H.path(pol, -1, -1 + 2 * a, 400) : "", o: 1 - 0.75 * go("spline") }); const c = line("spline:uses", 2.4); set(splP, { d: c > 0 ? H.path(spl, -1, -1 + 2 * c, 300) : "" });
  if (t < at("poly:eleven")) hdots.forEach((e, i) => { e.style.opacity = go("guess:interpolation"); });
  const sq = go("dims:hundred", 1), cu = go("dims:thousand", 1.2); cube.forEach(([x, y, z, e]) => { e.style.opacity = z ? (cu > z / 10 ? 1 : 0) : y ? (sq > y / 10 ? 1 : 0) : go(at("dims") + 0.2 + x * 0.05, 0.3); });
  const big = t > at("curse:billion"); $("nd").textContent = big ? "10,000,000,000" : t > at("dims:thousand") ? "1,000" : t > at("dims:hundred") ? "100" : "10"; $("nd").style.fontSize = big ? "92px" : "110px"; $("ndim").textContent = big ? "10 dimensions" : t > at("dims:thousand") ? "3 dimensions" : t > at("dims:hundred") ? "2 dimensions" : "1 dimension";
  mc.forEach((e, i) => { e.style.opacity = 0.75 * go(at("mc:random") - 0.3 + i * 0.03, 0.2); });
});
'''.replace("OCHRE_", "GOLD"))

# ---------------------------------------------------------------- 11.5
pic("11.5-random-numbers-and-sampling", "<span style='font-size:116px'>Random numbers and sampling</span>", "hop-0.3",
 d(330,"eq","× 5, + 3","hop","flat-0.3") + d(440,"mid q","keep the remainder after 16","hop","flat-0.3") + d(600,"say","<span id='seq'></span>","hop:eight","flat-0.3","line-height:1.3") + d(840,"say",RED("seed = 1"),"seed","flat-0.3")
 + d(330,"say","even, from 0 to 1","flat:evenly","want-0.3")
 + d(330,"say","waiting for a bus","want:waiting","want:short-0.4") + d(330,"say","short waits common, long waits rare","want:short","cdf-0.3")
 + d(330,"say","share of waits shorter than <i>x</i>","cdf:shorter","no-0.3") + d(540,"say",RED("across, then down"),"inv:across","no-0.3") + d(680,"eq","<i>x</i> = −ln(1 − <i>u</i>)","many","no-0.3","font-size:80px")
 + d(330,"say","rejection sampling","no:throw","ml-0.3") + d(460,"say",BLUE("below: keep"),"darts:keep","ml-0.3") + d(550,"say q","above: drop","darts:drop","ml-0.3") + d(720,"say","kept: <span id='kp'></span>","keep","ml-0.3")
 + d(330,"say","darts that hit a ball in a box","ml","quiz-0.4") + d(560,"say","next: MCMC","ml:smarter","quiz-0.4"),
 [(380,"say","box: area 2"),(480,"say","shape: area 1")], [(660,"big","½","answer")],
 "From even dots, you can build any shape", "11.6 Randomised linear algebra", r'''
// Sixteen numbers on a clock, and the hops between them.
const C = grp(0.2, "flat-0.3"), pos = range(16).map((i) => [560 + 370 * Math.sin(i * 22.5 * R), 540 - 370 * Math.cos(i * 22.5 * R)]), seq = [1]; for (let i = 0; i < 16; i++) seq.push((seq[i] * 5 + 3) % 16);
const hops = range(16).map(() => add("path", { fill: "#b9b2a2" }, C)), beads = pos.map(([x, y], i) => [dot(C, x, y, 46, RULE), tx(C, x, y + 17, i, "bare")]);
// Even dots on a line.
const F = grp("flat-0.1", "want-0.3"), FX = (x) => 130 + x * 860; add("line", { x1: FX(0), x2: FX(1), y1: 700, y2: 700, stroke: INK, "stroke-width": 5 }, F); [["0", 0], ["½", 0.5], ["1", 1]].forEach(([s, x]) => tx(F, FX(x), 780, s));
const u = rnd(21), U = range(260).map(() => u()), pile = Array(20).fill(0), fd = U.slice(0, 200).map((x) => { const b = Math.floor(x * 20), k = pile[b]++; return dot(F, FX((b + 0.5) / 20), 680 - k * 27, 11, BLUE); });
// Waiting times.
const W = world(0, { x: [-0.55, 5], y: [-0.18, 1.12] }), pdf = (x) => Math.exp(-x), cdf = (x) => 1 - Math.exp(-x), pd = stroke(W.c, INK, 9, { d: W.path(pdf, 0, 5) }), cd = stroke(W.c, INK, 9);
const xl = tx(W.g, W.X(4.2), W.Y(-0.12), "waiting time", "sm q"), ax = [["1", 1], ["½", 0.5]].map(([s, y]) => tx(W.g, W.X(-0.35), W.Y(y) + 15, s, "sm"));
const ps = stroke(W.c, INK, 5, { "stroke-dasharray": "4 12" }), un = stroke(W.c, RED, 6, { "stroke-dasharray": "3 13" }), ud = dot(W.c, 0, 0, 15, RED), xd = dot(W.c, 0, 0, 15, RED), bins = Array(25).fill(0), md = U.map((v) => { const x = -Math.log(1 - v), b = Math.floor(x / 0.2), k = b < 25 ? bins[b]++ : 0; return [v, x, b < 25, dot(W.c, W.X((b + 0.5) * 0.2), W.Y(0) - 8 - k * 11, 5.5, RED)]; }), rug = U.map((v) => add("line", { x1: W.X(0), x2: W.X(0) - 22, y1: W.Y(v), y2: W.Y(v), stroke: BLUE, "stroke-width": 3 }, W.c));
// A shape with two hills, in a box of darts.
const D = grp("no-0.1", "ml-0.3"), DW = plane({ x: [0, 6], y: [0, 1.15], step: [0, 0], parent: D }), sh = (x) => 0.92 * Math.exp(-((x - 1.8) ** 2) / 0.7) + 0.6 * Math.exp(-((x - 4.1) ** 2) / 0.9), v = rnd(33), darts = range(420).map(() => { const x = v() * 6, y = v(); return [x, y < sh(x), dot(D, DW.X(x), DW.Y(y), 8, y < sh(x) ? BLUE : "#b9b2a2")]; });
const shp = stroke(D, INK, 9, { d: DW.path(sh, 0, 6, 300) }), box = add("rect", { x: DW.X(0), y: DW.Y(1), width: 930, height: DW.Y(0) - DW.Y(1), fill: "none", stroke: RED, "stroke-width": 7 }, D);
// The share of a box that a ball fills, by dimension.
const M = grp("ml-0.1", "quiz-0.4"), vol = [[2, 0.7854], [3, 0.5236], [5, 0.1645], [10, 0.0025]].map(([n, p], i) => { const x = 130 + i * 228; tx(M, x + 85, 970, n, "", "ml"); return [p, add("rect", { x, width: 170, fill: BLUE, rx: 5 }, M), tx(M, x + 85, 0, p > 0.01 ? Math.round(p * 100) + "%" : "0.25%", "", "ml")]; }); tx(M, 560, 1035, "dimensions", "q");
// The quiz: a triangle that fills half of its box.
const Q = grp("quiz-0.2"), w = rnd(77), qd = range(240).map(() => { const x = w(), y = w(), ok = y < 1 - Math.abs(2 * x - 1); return [ok, dot(Q, 130 + x * 860, 900 - y * 700, 9, ok ? BLUE : "#b9b2a2")]; }); stroke(Q, INK, 9, { d: "M130 900L560 200L990 900Z" }); add("rect", { x: 130, y: 200, width: 860, height: 700, fill: "none", stroke: RED, "stroke-width": 7 }, Q);
lesson((t) => {
  const ts = [at("hop:eight"), at("hop:eleven"), at("hop:ten"), at("hop:five")]; for (let i = 4; i < 16; i++) ts.push(at("hop:looks") + (i - 4) * 0.34);
  let on = 0; hops.forEach((e, i) => { const g = go(ts[i] - 0.3, 0.4), [a, b] = [pos[seq[i]], pos[seq[i + 1]]], l = Math.hypot(b[0] - a[0], b[1] - a[1]), c = (b[0] - a[0]) / l, s = (b[1] - a[1]) / l; if (g > 0.5) on = i + 1; set(e, { d: g > 0.05 ? arrow(a[0] + c * 50, a[1] + s * 50, a[0] + c * (50 + (l - 102) * g), a[1] + s * (50 + (l - 102) * g), 7) : "", o: i === on - 1 ? 1 : 0.55 }); });
  beads.forEach(([c, x], i) => { const k = seq.indexOf(i), hit = k <= on && (k > 0 || t > at("hop:one")); set(c, { fill: i === 1 && t > at("hop:one") ? RED : hit ? BLUE : RULE }); x.setAttribute("class", hit ? "on" : "bare"); });
  $("seq").textContent = seq.slice(1, Math.min(on, 11) + 1).join(", ") + (on > 11 ? ", …" : "");
  fd.forEach((e, i) => { e.style.opacity = go(at("flat:divide") + i * 0.018, 0.2); });
  W.g.style.opacity = show("want-0.1", "no-0.3"); const c = line("cdf:climbs", 1.6);
  set(pd, { d: W.path(pdf, 0, Math.max(0.01, 5 * line("want:waiting", 1.6))), o: 1 - 0.7 * go("cdf") - 0.3 * go("cdf:climbs") }); set(cd, { d: c > 0 ? W.path(cdf, 0, 5 * c) : "" }); ax.forEach((e) => { e.style.opacity = go("cdf"); });
  const u0 = 0.62, x0 = cdf ? -Math.log(1 - u0) : 0, ac = go("inv:across", 0.9), dn = go("inv:drop", 0.8), io = show("inv:even", "no-0.3") * (1 - 0.6 * go("many")); set(un, { d: ac > 0 ? `M${W.X(0)} ${W.Y(u0)}H${W.X(x0 * ac)}` + (dn > 0 ? `V${W.Y(u0 * (1 - dn))}` : "") : "", o: io }); set(ud, { cx: W.X(0), cy: W.Y(u0), o: io }); set(xd, { cx: W.X(x0), cy: W.Y(0), o: dn * io });
  set(ps, { d: poly(range(61).map((i) => [W.X(i / 12), W.Y(0) - 572 * Math.exp(-i / 12)])), o: go("many:shape") });
  md.forEach(([a, b, k, e], i) => { const g = go(at("many:times") - 0.4 + i * 0.02, 0.2); e.style.opacity = k ? g : 0; rug[i].style.opacity = g * 0.7; });
  shp.style.opacity = 1; box.style.opacity = go("darts:box"); darts.forEach(([x, ok, e], i) => { const g = go(at("darts:throw") + i * 0.0075, 0.15); set(e, { fill: t > at("darts:keep") ? (ok ? BLUE : "#b9b2a2") : INK, o: g * (ok ? 1 : 1 - 0.75 * go("darts:drop", 0.8)) }); });
  $("kp").textContent = Math.round(100 * darts.filter((d) => d[1]).length / darts.length) + "%";
  vol.forEach(([p, r, x], i) => { const h = 760 * p * go(at("ml") + 0.2 + i * 0.4, 0.8); set(r, { y: 910 - h, height: Math.max(1.5, h) }); set(x, { y: 885 - h }); });
  qd.forEach(([ok, e], i) => { const g = go(at("answer") - 0.2 + i * 0.006, 0.15); e.style.opacity = g; });
});
''')

# ---------------------------------------------------------------- 11.6
def sketch(folder):
    """The photo of lesson 4.7, its random sketch, and the photo rebuilt from it."""
    import numpy as np
    from PIL import Image
    ink, paper = np.array([34, 37, 43]), np.array([250, 246, 236])
    a = np.asarray(Image.open(ROOT / "4.7-low-rank/assets/full.png").convert("RGB")).astype(float)
    a = ((a - ink) / (paper - ink)).mean(axis=2)
    rng = np.random.default_rng(3)
    omega = rng.normal(size=(128, 30))
    y = a @ omega
    q, _ = np.linalg.qr(y)
    b = q.T @ a
    u, s, v = np.linalg.svd(b, full_matrices=False)
    r = q @ (u[:, :20] * s[:20]) @ v[:20]
    U, S, V = np.linalg.svd(a)
    best = (U[:, :20] * S[:20]) @ V[:20]
    unit = lambda m: 0.5 + m / (2 * np.abs(m).max())
    def save(name, m):
        c = np.clip(m, 0, 1)[..., None]
        Image.fromarray((ink + (paper - ink) * c).round().astype("uint8")).save(folder / f"{name}.png", optimize=True)
    save("full", a), save("omega", unit(omega)), save("sketch", unit(y)), save("q", unit(q)), save("b", 0.5 + b / (2 * np.abs(b).max(axis=1, keepdims=True))), save("random", r), save("best", best)
    err = lambda m: 100 * np.linalg.norm(a - m) / np.linalg.norm(a)
    print(f"11.6: best {err(best):.2f}%, random {err(r):.2f}%")


sketch(ROOT / "11.6-randomised-linear-algebra/assets")
pic("11.6-randomised-linear-algebra", "<span style='font-size:112px'>Randomised linear algebra</span>", "idea-0.3",
 d(330,"say","mix all the columns with random weights","idea:mix","sketch-0.3") + d(600,"say",RED("<span id='nc'>1</span>"),"idea:one","sketch-0.3")
 + d(330,"say","the sketch","sketch:sketch","flat-0.3") + d(460,"eq","<i>Y</i> = <i>A</i> Ω","sketch:sketch","flat-0.3") + d(600,"mid q","Ω is random","sketch:noise","flat-0.3")
 + d(330,"say","dots on a flat sheet","flat","ortho-0.3") + d(470,"say",RED("random mixes stay on the sheet"),"flat:mixes","ortho-0.3")
 + d(330,"say","1. sketch","ortho:sketch","back-0.3") + d(430,"say","2. make " + RED("<i>Q</i>"),"ortho:make","back-0.3") + d(530,"say","3. <i>B</i> = <i>Q</i>" + T + "<i>A</i>","small","back-0.3") + d(630,"say","4. SVD of " + BLUE("<i>B</i>"),"small:exact","back-0.3")
 + d(330,"say","20 layers","back","err-0.3") + d(330,"say","best possible","err","ml-0.3") + d(410,"eq","2.0% off","err:two","ml-0.3") + d(570,"say","random","err:random","ml-0.3") + d(650,"eq",RED("2.5% off"),"err:half","ml-0.3")
 + d(330,"say","PCA on giant tables","ml","quiz-0.4") + d(480,"mid q","svd_solver = “randomized”","ml:libraries","quiz-0.4"),
 [(380,"say","1,000,000 × 1,000,000"),(480,"say","50 random mixes")], [(660,"eq","1,000,000 × 50","answer")],
 "A few random looks can tell you almost everything", "11.7 Cost of an algorithm", r'''
const img = (name, x, y, w, h, g = "art") => add("image", { href: `assets/${name}.png`, x, y, width: w, height: h, preserveAspectRatio: "none", style: "image-rendering: pixelated" }, g);
const edge = (g, x, y, w, h, col = INK) => add("rect", { x, y, width: w, height: h, fill: "none", stroke: col, "stroke-width": 5 }, g);
const P = add("g", {}), full = img("full", 95, 75, 930, 930, P);
// Photo times weights gives the sketch, one column at a time.
const K = grp("idea+0.8", "flat-0.3"), c = 4.6, s = 128 * c, k = 30 * c; img("full", 95, 250, s, s, K); edge(K, 95, 250, s, s); tx(K, 95 + s / 2, 925, "photo");
const om = img("omega", 725, 250, k, s, K), sk = img("sketch", 905, 250, k, s, K), h1 = add("rect", { y: 245, height: s + 10, fill: PAPER }, K), h2 = add("rect", { y: 245, height: s + 10, fill: PAPER }, K), e1 = edge(K, 725, 250, k, s), e2 = edge(K, 905, 250, k, s, RED); tx(K, 725 + k / 2, 925, "weights"); tx(K, 905 + k / 2, 925, "sketch", "red"); tx(K, 704, 565, "×", ""); tx(K, 884, 565, "=", "");
// The first new column, drawn wide.
const K1 = grp("idea+0.8", "mix-0.2"), one = (n, x, col, m) => { const g = grp(m, null, K1), v = add("svg", { x, y: 250, width: 50, height: s, viewBox: "0 0 1 128", preserveAspectRatio: "none" }, g); add("image", { href: `assets/${n}.png`, width: 30, height: 128, preserveAspectRatio: "none", style: "image-rendering: pixelated" }, v); edge(g, x, 250, 50, s, col); }; one("omega", 769, INK, "idea:random"); one("sketch", 949, RED, "idea:gives");
// Dots that lie almost on a flat sheet, and random mixes of them.
const S = grp("flat-0.1", "ortho-0.3"), sheet = add("path", { fill: BLUE, "fill-opacity": 0.13, stroke: BLUE, "stroke-width": 4 }, S), g1 = dice(150, 4), g2 = dice(150, 9), pts = g1.map(([a, b], i) => [Math.max(-2.2, Math.min(2.2, a * 0.95)), Math.max(-2.2, Math.min(2.2, b * 0.95)), g2[i][0] * 0.07]), pd = pts.map(() => dot(S, 0, 0, 9, INK)), rays = range(3).map(() => add("path", { fill: RED }, S)), wt = dice(450, 15), mixes = range(3).map((j) => { let m = [0, 0, 0]; pts.forEach((p, i) => { for (let q = 0; q < 3; q++) m[q] += p[q] * wt[i + j * 150][0]; }); const l = Math.hypot(...m) / 2; return m.map((x) => x / l); });
const proj = ([a, b, z], an) => { const n = [0.35, 1], x = a * Math.cos(an) - b * Math.sin(an), y = a * Math.sin(an) + b * Math.cos(an); return [560 + x * 138, 540 + y * 62 - (z + x * 0.45) * 135]; };
// The four steps.
const O = grp("ortho-0.1", "back-0.3"), y0 = 230, st = [img("sketch", 130, y0, 30 * 5, 128 * 5, O), edge(O, 130, y0, 150, 640)], qi = grp("ortho:make", null, O); img("q", 400, y0, 150, 640, qi); edge(qi, 400, y0, 150, 640, RED); tx(O, 205, 950, "Y", "lg").setAttribute("font-style", "italic"); tx(qi, 475, 950, "Q", "lg red").setAttribute("font-style", "italic"); add("path", { fill: INK, d: arrow(295, 550, 385, 550, 11) }, qi);
const bi = grp("small:gives", null, O); img("b", 620, 475, 400, 94, bi); edge(bi, 620, 475, 400, 94, BLUE); tx(bi, 820, 660, "B", "lg blue").setAttribute("font-style", "italic"); tx(bi, 820, 430, "30 × 128", "sm q");
// The photo again, and both answers side by side.
const Z = add("g", {}), rz = img("random", 95, 75, 930, 930, Z), D = grp("err", "quiz-0.4"), two = [["best", 95, "best possible", ""], ["random", 575, "random", "red"]].map(([n, x, w, q]) => { img(n, x, 270, 450, 450, D); edge(D, x, 270, 450, 450, q ? RED : INK); tx(D, x + 225, 800, w, q); });
// The quiz: a giant square and a thin strip.
const Q = grp("quiz-0.2"); add("rect", { x: 110, y: 170, width: 640, height: 640, fill: INK, rx: 4 }, Q); tx(Q, 430, 505, "1,000,000 × 1,000,000", "on"); const thin = add("rect", { x: 880, y: 170, width: 6, height: 640, fill: RED, "data-in": "answer" }, Q), tl = tx(Q, 883, 890, "50 wide", "red", "answer"); tx(Q, 430, 890, "matrix", "q");
lesson((t) => {
  const z = go("idea-0.1", 1.2), pw = 930 + (s - 930) * z, py = 75 + 175 * z; set(full, { width: pw, height: pw, y: py }); P.style.opacity = t < at("idea+1.2") ? go(0.2) : 0;
  const nc = t < at("mix") ? 0 : Math.min(30, 1 + (t > at("mix:again") ? 1 : 0) + (t > at("mix:again#2") ? 1 : 0) + 27 * line("mix:thirty", 1.6)), nw = nc;
  set(h1, { x: 725 + nw * c, width: Math.max(0, k - nw * c + 3) }); set(h2, { x: 905 + nc * c, width: Math.max(0, k - nc * c + 3) }); $("nc").textContent = Math.floor(nc) <= 1 ? "1 new column" : `${Math.floor(nc)} new columns`;
  [e1, e2].forEach((e) => { e.style.opacity = go("mix-0.1", 0.3); });
  const an = 0.5 + 0.12 * (t - at("flat")); set(sheet, { d: poly([[-2.5, -2.5, 0], [2.5, -2.5, 0], [2.5, 2.5, 0], [-2.5, 2.5, 0]].map((p) => proj(p, an)), "Z") }); pts.forEach((p, i) => { const [x, y] = proj(p, an); set(pd[i], { cx: x, cy: y }); });
  rays.forEach((e, j) => { const g = go(at("flat:random") + j * 0.4, 0.6), a = proj([0, 0, 0], an), b = proj(mixes[j], an); set(e, { d: g > 0.03 ? arrow(...a, a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g, 13) : "" }); });
  Z.style.opacity = show("back-0.1", "err-0.3");
});
''')

# ---------------------------------------------------------------- 11.7
pic("11.7-cost-of-an-algorithm", "Cost of an algorithm", "double-0.3",
 d(330,"eq","<span id='pn'>12</span> people","double","bigo-0.3") + d(450,"eq",RED("<span id='hn'>66</span> handshakes"),"double","bigo-0.3")
 + d(330,"eq",frac("<i>n</i>(<i>n</i> − 1)", "2"),"bigo:n","curves-0.3") + d(560,"eq",RED("O(<i>n</i>²)"),"bigo:big","curves-0.3")
 + d(330,"eq",RED("<i>n</i>²") + "<span class='mid'> all pairs</span>","curves:squared","mat-0.3") + d(450,"eq",BLUE("<i>n</i>") + "<span class='mid'> say hello</span>","curves:n","mat-0.3") + d(570,"eq",OCHRE("log <i>n</i>") + "<span class='mid'> sorted list</span>","curves:log","mat-0.3") + d(760,"say","for 1000 people","grow:thousand","mat-0.3")
 + d(330,"say","matrix × matrix: " + RED("<i>n</i>³"),"mat","mem-0.3") + d(430,"say","matrix × vector: " + BLUE("<i>n</i>²"),"mat:vector","mem-0.3") + d(620,"say",RED("1,000,000,000"),"order:billion","mem-0.3") + d(720,"say",BLUE("2,000,000"),"right:two","mem-0.3")
 + d(330,"say","who knows whom?","mem","mem:full-0.4") + d(330,"say","full table","mem:full","ml-0.3") + d(420,"eq",RED("40 GB"),"mem:forty","ml-0.3") + d(590,"say","only what is not zero","sparse:store","ml-0.3") + d(770,"eq",BLUE("12 MB"),"sparse:twelve","ml-0.3")
 + d(330,"say","attention","ml","quiz-0.4") + d(440,"eq",RED("O(<i>n</i>²)"),"ml:squared","quiz-0.4"),
 [(380,"say","10 × the data"),(480,"say","1 second → ?")], [(660,"big","100 s","answer")],
 "Do not ask how fast it is today. Ask how it grows", "11.8 Fourier transform and FFT", r'''
// People in a circle, and a line for every handshake.
const G = grp(0.2, "curves-0.3"), seat = (i, n) => [560 + 380 * Math.sin((i / n) * 2 * Math.PI), 540 - 380 * Math.cos((i / n) * 2 * Math.PI)];
const pairs = []; for (let i = 0; i < 12; i++) for (let j = 0; j < i; j++) pairs.push([i, j, add("line", { stroke: RED, "stroke-width": 4, "stroke-opacity": 0.75 }, G)]);
const ppl = range(12).map(() => dot(G, 0, 0, 34, INK)), hc = tx(G, 560, 1040, "", "sm q");
// Three ways to grow.
const W = world(0, { x: [0, 10.4], y: [0, 50] , }); W.g.remove(); const CW = grp("curves-0.1", "grow:ten-0.4"), CP = plane({ x: [0, 11], y: [0, 55], step: [1, 5], parent: CW }), cl = [[(x) => x * x, RED, "curves:squared"], [(x) => x, BLUE, "curves:n"], [(x) => Math.log2(Math.max(1, x)), GOLD, "curves:log"]].map(([f, col, m]) => [f, m, stroke(CW, col, 11)]), nx = tx(CW, 990, 985, "n", "q");
// Ten, a thousand and a million, as areas.
const A = grp("grow:ten-0.2", "mat-0.3"), side = Math.sqrt(1e6) * 0.86, sq = add("rect", { x: 95, fill: RED }, A), md = add("rect", { x: 95, y: 95, width: 27.2, height: 27.2, fill: BLUE, stroke: PAPER, "stroke-width": 5 }, A), sm = add("rect", { x: 170, y: 108, width: 2.7, height: 2.7, fill: GOLD }, A), sl = tx(A, 525, 560, "1,000,000 steps", "lg on", "grow:million"); const t1 = tx(A, 145, 205, "1000 steps", "on", "grow:million+0.6", null, "start"); 
const t0 = tx(A, 145, 205, "1000 steps", "blue", "grow:thousand#2", "grow:million", "start"), tt = tx(A, 200, 126, "10 steps", "shade", "grow:ten", "grow:million", "start"), tt2 = tx(A, 200, 126, "10 steps", "on", "grow:million+0.6", null, "start");
// A times B times v, from the left and from the right.
const M = grp("mat-0.1", "mem-0.3"), row = (y) => { const g = add("g", {}, M); return { g, a: block(g, 130, y, 260, 260, "#6d6a63", "A"), b: block(g, 430, y, 260, 260, "#6d6a63", "B"), v: block(g, 740, y, 40, 260, INK, "") }; }, upr = row(130), bot = row(620), mark = (g, x, y, w, col) => stroke(g, col, 12, { d: `M${x} ${y}h${w}v300h${-w}Z` });
const ab = mark(upr.g, 110, 110, 600, RED), bv = mark(bot.g, 410, 600, 390, BLUE), c1 = tx(upr.g, 440, 480, "a thousand cubed", "red", "order:left"), c2 = tx(bot.g, 610, 970, "a thousand squared, twice", "blue", "right:right"); [upr, bot].forEach(({ g }, i) => tx(g, 865, [280, 770][i], "v", "lg").setAttribute("font-style", "italic"));
// A table that is almost all zeros.
const S = grp("mem-0.1", "ml-0.3"), n = 60, cs = 930 / n, u = rnd(8), fullT = add("rect", { x: 95, y: 75, width: 930, height: 930, fill: RED, "fill-opacity": 0.35 }, S), keep = range(150).map(() => { const i = Math.floor(u() * n), j = Math.floor(u() * n); return [[i, j], [j, i]].map(([a, b]) => add("rect", { x: 95 + a * cs + 1, y: 75 + b * cs + 1, width: cs - 2, height: cs - 2, fill: INK }, S)); }).flat(); add("path", { d: range(n + 1).map((i) => `M${95 + i * cs} 75V1005M95 ${75 + i * cs}H1025`).join(""), stroke: PAPER, "stroke-width": 1.5 }, S); add("rect", { x: 95, y: 75, width: 930, height: 930, fill: "none", stroke: INK, "stroke-width": 5 }, S);
// Every word looks at every word.
const T = grp("ml-0.1", "quiz-0.4"), wd = "every word looks at every other word".split(" "), pt = wd.map((_, i) => [170, 160 + i * 128]), pt2 = wd.map((_, i) => [950, 160 + i * 128]); const at2 = []; pt.forEach((a, i) => pt2.forEach((b, j) => at2.push([i, j, add("line", { x1: 345, y1: a[1] - 15, x2: 775, y2: b[1] - 15, stroke: RED, "stroke-width": 3.5, "stroke-opacity": 0.6 }, T)]))); wd.forEach((w, i) => { tx(T, 320, pt[i][1], w, "", null, null, "end"); tx(T, 800, pt2[i][1], w, "", null, null, "start"); });
// The quiz: one square, then a hundred.
const Q = grp("quiz-0.2"), qs = range(100).map((i) => { const x = i % 10, y = Math.floor(i / 10); return [Math.max(x, y), add("rect", { x: 110 + x * 90, y: 90 + y * 90, width: 82, height: 82, rx: 6, fill: i ? RED : INK }, Q)]; }); tx(Q, 151, 225, "1 s", "sm", null, "answer");
lesson((t) => {
  // Six people at first; six more squeeze in.
  const g = go("double", 1), N = 6 + 6 * g; ppl.forEach((e, i) => { const [x, y] = seat(i < 6 ? i * (1 + g) : (i - 6) * 2 + 1, i < 6 ? 6 + 6 * g : 12); set(e, { cx: x, cy: y, o: i < 6 ? 1 : g }); });
  const pos = range(12).map((i) => seat(i < 6 ? i * (1 + g) : (i - 6) * 2 + 1, i < 6 ? 6 + 6 * g : 12)); let k = 0, m = 0;
  pairs.forEach(([i, j, e]) => { const old = i < 6, a = pos[i], b = pos[j], h = old ? line(at("party:everybody") + k++ * 0.14, 0.3) : line(at("double") + 0.8 + m++ * 0.03, 0.3); set(e, { x1: a[0], y1: a[1], x2: a[0] + (b[0] - a[0]) * h, y2: a[1] + (b[1] - a[1]) * h, o: h > 0 ? 1 : 0 }); });
  set(hc, { text: "15 handshakes", o: show("party:fifteen", "double-0.2") });
  cl.forEach(([f, mo, e]) => { const a = line(mo, 1.1); set(e, { d: a > 0 ? CP.path(f, f(1) ? 0 : 1, (f(10) > 55 ? 7.41 : 11) * a || 0.01) : "" }); });
  const z = go("grow:million", 1.1); set(sq, { y: 75, width: Math.max(0.1, side * z), height: Math.max(0.1, side * z) }); md.style.opacity = go("grow:thousand#2"); sm.style.opacity = go("grow:ten");
  set(ab, { o: go("order:left") }); set(bv, { o: go("right:right") }); bot.g.style.opacity = go("right-0.1"); set(upr.g, { transform: `translate(0 ${240 * (1 - go("right-0.6", 0.7))})` }); upr.g.style.opacity = 1 - 0.6 * go("right-0.1");
  fullT.style.opacity = go("mem:full") * (1 - go("sparse:zeros", 0.9)); keep.forEach((e, i) => { e.style.opacity = go(at("mem") + 0.2 + i * 0.012, 0.3); });
  at2.forEach(([i, j, e]) => { e.style.opacity = go(at("ml:every") + i * 0.3 + j * 0.05, 0.25); });
  qs.forEach(([r, e], i) => { e.style.opacity = i ? go(at("answer") - 0.2 + r * 0.12, 0.25) : 1; });
});
''')

# ---------------------------------------------------------------- 11.8
pic("11.8-fourier-transform-and-fft", "<span style='font-size:116px'>Fourier transform and FFT</span>", "sum-0.3",
 d(330,"say","one messy wave","sum:this","wind-0.3")
 + d(330,"say","wind it around a circle","wind:wind","spec-0.3") + d(560,"eq",OCHRE("<span id='sp'></span>"),"wind:circle","spec-0.3") + d(660,"mid q","turns a second","wind:circle","spec-0.3") + d(790,"say",RED("the centre jumps"),"hit:centre","spec-0.3")
 + d(330,"say","how far the centre moves, at each speed","spec","cost-0.3") + d(620,"say",BLUE("3") + " and " + RED("7"),"spec:three","cost-0.3","font-size:110px") + d(800,"say","Fourier transform","name:fourier","cost-0.3")
 + d(330,"say","1000 × 1000","cost:thousand","ml-0.3") + d(420,"eq",RED("1,000,000"),"cost:million","ml-0.3") + d(590,"say","fast Fourier transform","fast:fast","ml-0.3") + d(770,"eq",BLUE("≈ 10,000"),"fast:ten","ml-0.3")
 + d(330,"say","spectrogram","ml:spectrums","quiz-0.4") + d(450,"mid q","time across, pitch up","ml:spectrums","quiz-0.4"),
 [(380,"say","8 samples")], [(660,"big","3","answer")],
 "Every signal is a sum of waves. Fourier tells you which ones", "12.1 The learning problem", r'''
const TAU = 2 * Math.PI, w3 = (x) => Math.cos(TAU * 3 * x), w7 = (x) => 0.7 * Math.cos(TAU * 7 * x), sig = (x) => w3(x) + w7(x);
const wave = (f, y, amp, x0 = 95, w = 930, k = 1, n = 300) => poly(range(n + 1).map((i) => [x0 + (w * i) / n * k, y - amp * f(i / n * k)]));
const V = grp(0.2, "wind-0.3"), a3 = stroke(V, BLUE, 9), a7 = stroke(V, RED, 9), as = stroke(V, INK, 9), secs = tx(V, 560, 1010, "one second", "q");
// The wave on top, and the same wave wound around a circle.
const Z = grp("wind-0.1", "spec-0.3"), strip = stroke(Z, INK, 6, { d: wave((x) => 1.7 + sig(x), 260, 45) }); add("line", { x1: 95, x2: 1025, y1: 260, y2: 260, stroke: RULE, "stroke-width": 4 }, Z);
const cx = 560, cy = 650, sc = 98, wound = stroke(Z, INK, 6), cen = dot(Z, 0, 0, 19, RED), arm = stroke(Z, RED, 8), hub = dot(Z, cx, cy, 8, INK), run = dot(Z, 0, 0, 13, GOLD); add("circle", { cx, cy, r: 340, fill: "none", stroke: RULE, "stroke-width": 4 }, Z);
const N = 720, com = (f) => { let x = 0, y = 0; for (let i = 0; i < N; i++) { const s = i / N, r = 1.7 + sig(s); x += r * Math.cos(TAU * f * s); y -= r * Math.sin(TAU * f * s); } return [x / N, y / N]; };
// How far the centre moves, for every speed.
const S = grp("spec-0.1", "cost-0.3"), SP = plane({ x: [0, 10], y: [0, 0.6], step: [1, 0], box: [95, 200, 930, 640], parent: S }), curve = stroke(S, INK, 9), far = range(451).map((i) => { const f = 1 + i * 0.02; let x = 0, y = 0; for (let j = 0; j < 400; j++) { const s = j / 400; x += sig(s) * Math.cos(TAU * f * s); y += sig(s) * Math.sin(TAU * f * s); } return Math.hypot(x, y) / 400; }); range(10).slice(1).forEach((i) => tx(S, SP.X(i), 910, i, i === 3 ? "blue" : i === 7 ? "red" : "sm q")); tx(S, 560, 990, "turns a second", "q"); const tips = [[3, "blue", "spec:three"], [7, "red", "spec:seven"]].map(([f, c, m]) => dot(S, SP.X(f), SP.Y(f === 3 ? 0.5 : 0.35), 17, c === "blue" ? BLUE : RED, { "data-in": m }));
// Splitting the samples in half, again and again.
const tree = (g, levels, y0, dy, h) => { const out = [], size = 2 ** levels, w = 900 / size; let rows = [range(size)]; for (let l = 0; l <= levels; l++) { const gap = 14; let x = 110; rows.forEach((r, k) => r.forEach((v, i) => { const e = add("g", {}, g), px = 110 + (rows.slice(0, k).reduce((s, q) => s + q.length, 0) + i) * w; add("rect", { x: px + 3 + (l && i === 0 ? 5 : 0), y: y0 + l * dy, width: w - 6 - (l && i === 0 ? 5 : 0) - (l && i === r.length - 1 ? 5 : 0), height: h, rx: 5, fill: v % 2 ? RED : BLUE }, e); if (size < 17) add("text", { x: px + w / 2, y: y0 + l * dy + h / 2 + 16, "text-anchor": "middle", class: size > 8 ? "sm on" : "on", text: v }, e); out.push([l, e]); })); rows = rows.flatMap((r) => [r.filter((_, i) => i % 2 === 0), r.filter((_, i) => i % 2)]); } return out; };
const C = grp("cost-0.1", "ml-0.3"), grid = add("g", {}, C); add("path", { d: range(31).map((i) => `M${95 + i * 31} 75V1005M95 ${75 + i * 31}H1025`).join(""), stroke: RED, "stroke-width": 5 }, grid); add("rect", { x: 260, y: 480, width: 600, height: 120, fill: PAPER }, grid); const gt = tx(grid, 560, 560, "samples × speeds", "lg"), T1 = add("g", {}, C), tr = tree(T1, 4, 110, 185, 110);
// A spectrogram: a tune whose notes go up and down.
const M = grp("ml-0.1", "quiz-0.4"), tune = [3, 5, 8, 7, 5, 10, 12, 8, 7, 3], mel = range(40 * 24).map((q) => { const i = q % 40, j = Math.floor(q / 40), n = tune[Math.floor(i / 4)], v = Math.exp(-((j - n) ** 2) / 1.1) + 0.55 * Math.exp(-((j - 2 * n) ** 2) / 1.3); return [i, add("rect", { x: 95 + i * 23.25, y: 940 - j * 36, width: 22, height: 34, fill: v > 0.5 ? RED : v > 0.2 ? GOLD : v > 0.05 ? "#e6cf9a" : RULE }, M)]; });
const Q = grp("quiz-0.2"), qt = tree(Q, 3, 150, 220, 120);
lesson((t) => {
  // Two waves, then their sum.
  const s = go("sum:add", 1), d1 = line("two:slow", 1.4), d2 = line("two:fast", 1.4);
  const y1 = 280 + 260 * s, y2 = 680 - 140 * s; set(a3, { d: wave((x) => w3(x), y1, 110, 95, 930, Math.max(0.12, d1)), o: 1 - go("sum:get", 0.6) * 0.8 }); set(a7, { d: wave((x) => w7(x), y2, 110, 95, 930, Math.max(0.0001, d2)), o: (d2 > 0 ? 1 : 0) * (1 - go("sum:get", 0.6) * 0.8) }); const sg = line("sum:get", 1.3); set(as, { d: sg > 0 ? wave(sig, 540, 150, 95, 930, sg) : "" });
  const fr = track(0.02, ["wind:around", 2.2, 1], ["miss", 1.4, 1.6], ["miss:winding", 2.6, 2.4], ["hit:three", 1.4, 3]), part = 1; const pts = range(N + 1).map((i) => { const x = i / N, r = (1.7 + sig(x)) * sc, an = -TAU * fr * x; return [cx + r * Math.cos(an), cy + r * Math.sin(an)]; });
  set(wound, { d: poly(pts), o: go("wind:around", 0.5) }); const [mx, my] = com(fr), co = go("miss:centre"); set(cen, { cx: cx + mx * sc * 1, cy: cy + my * sc, o: co }); set(arm, { d: `M${cx} ${cy}L${cx + mx * sc} ${cy + my * sc}`, o: co });
  const rt = ((t - at("wind")) / 3) % 1, ri = Math.max(0, Math.floor(rt * N)); set(run, { cx: pts[ri][0], cy: pts[ri][1], o: go("wind:around") * 0.9 }); $("sp").textContent = fix(fr, 1);
  const a = line("spec", 3.6), n = Math.floor(450 * a); set(curve, { d: n > 1 ? poly(range(n + 1).map((i) => [SP.X(1 + i * 0.02), SP.Y(far[i])])) : "" });
  grid.style.opacity = 1 - go("split-0.1", 0.5); gt.style.opacity = go("cost-0.1"); T1.style.opacity = go("split-0.1", 0.5); const tl = [at("split"), at("split:split"), at("split:again"), at("fast+0.3"), at("fast+0.9")]; tr.forEach(([l, e]) => { e.style.opacity = go(tl[l], 0.5); });
  mel.forEach(([i, e]) => { e.style.opacity = go(at("ml") + i * 0.05, 0.25); });
  qt.forEach(([l, e]) => { e.style.opacity = l ? go(at("answer") - 0.3 + l * 0.6, 0.4) : 1; });
});
''')
