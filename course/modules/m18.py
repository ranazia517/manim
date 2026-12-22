"""Module 18, Neural networks: words and pictures of its lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

UDL = "Simon Prince, Understanding Deep Learning (free PDF): https://udlbook.github.io/udlbook/"
NIE = "Michael Nielsen, Neural Networks and Deep Learning (free online): http://neuralnetworksanddeeplearning.com/"

script("18.1-neuron-to-network", "From one neuron to a network", yt="What Is a Neural Network? From One Neuron Up | ML Math 18.1",
 about="A neuron does two small things: it adds up its inputs with weights, and it bends the result. This lesson builds one neuron by hand, finds a problem it cannot solve, solves it with three, and shows why the bend in the middle is what makes depth worth having.",
 learn=["What one neuron computes", "Why one neuron can only draw one straight border", "How a few neurons solve XOR", "A layer as a matrix and a bend", "Why layers without a bend collapse into one"],
 refs=[GBC + " (chapter 6)", UDL + " (chapters 3 and 4)", NIE + " (chapter 1)"], tags=["neural networks", "artificial neuron", "XOR problem", "hidden layer"], lines=[
 ("neuron","This is a neuron. Two numbers come in. Each one is multiplied by a weight, and they are added up.",.8,"One neuron"),
 ("sum","Two times three, minus one times two. That gives four. Then it adds a number of its own, the bias. Here minus one. Three.",.9),
 ("bend","Now the important part. It bends the result. This bend is called ReLU. Below zero it gives zero, and above zero it changes nothing.",1.1),
 ("border","So a neuron is silent on one side of a straight line, and awake on the other. One neuron, one border.",1,"One border is not enough"),
 ("xor","That is not enough for this. No single line can separate the red points from the blue.",.9),
 ("two","But take two neurons, each with its own border. A third one looks only at what they say. Now the red ones stand alone.",1.2),
 ("layer","Neurons side by side are a layer. All their weights fit in one matrix. So a layer is a matrix, a bias, and a bend.",1,"Layers"),
 ("deep","Feed one layer into the next, and you have a deep network.",.8),
 ("collapse","And why the bend? Without it, two matrices in a row are just one matrix. A hundred layers would do the work of one.",1.1,"Why the bend matters"),
 ("quiz","Your turn. The inputs are three and two. The weights are two and minus four. No bias, and a ReLU. What comes out?",5,"Your turn"),
 ("answer","Zero. Six minus eight is minus two, and the ReLU turns it into zero.",.8),
 ("end","Add up, bend, repeat. That is a neural network.",1)])

script("18.2-activation-functions", "Activation functions", yt="Activation Functions: Sigmoid, ReLU, GELU and Their Slopes | ML Math 18.2",
 about="The bend inside a neuron looks like a detail. It decides whether a deep network can learn at all. This lesson compares sigmoid, tanh, ReLU and GELU by the one thing that matters in training: their slope.",
 learn=["Why the slope of the activation matters", "How the sigmoid makes signals fade", "Why ReLU made deep networks practical", "What a dead neuron is", "What GELU and its relatives do differently"],
 refs=[GBC + " (chapter 6)", UDL + " (chapter 3)", "Hendrycks and Gimpel, Gaussian Error Linear Units: https://arxiv.org/abs/1606.08415", "Glorot, Bordes and Bengio, Deep Sparse Rectifier Neural Networks: https://proceedings.mlr.press/v15/glorot11a.html"], tags=["activation functions", "ReLU", "GELU", "sigmoid", "vanishing gradient"], lines=[
 ("many","Every neuron has a bend. But which one? The choice looks small, and it changed everything.",.8,"Which bend?"),
 ("sig","For years it was the sigmoid. It squeezes any number between zero and one.",.8),
 ("slope","But a network learns through slopes. Look at the slope of the sigmoid. At its best, it is only one quarter. Far out, it is almost zero.",1.1,"Look at the slope"),
 ("fade","And in a deep network, the slopes multiply. After ten layers of one quarter, about one millionth is left. The first layers hear nothing.",1.2),
 ("relu","The ReLU is much simpler. Zero below, and the number itself above. Its slope is one, so the signal passes through whole.",1,"ReLU"),
 ("dead","It has one weakness. Below zero, the slope is zero. A neuron that always lands there stops learning. It is dead.",1.1),
 ("gelu","So people smoothed the corner. The GELU looks like a ReLU, but it dips a little below zero, and it has no sharp corner.",.9,"GELU"),
 ("why","Around zero, there is still some slope, so a sleeping neuron can wake up again.",.9),
 ("ml","Many language models use the GELU or a close relative. For a simple network, start with the ReLU.",.9),
 ("quiz","Your turn. A signal goes back through three ReLU neurons, and all of them are awake. How much of it is left?",4,"Your turn"),
 ("answer","All of it. One, times one, times one.",.8),
 ("end","Do not look at the bend. Look at its slope.",1)])

script("18.3-how-layers-fold-space", "How layers fold space", yt="How Neural Networks Fold Space | ML Math 18.3",
 about="What does a layer do to its input? It turns and stretches the whole plane, then folds it. This lesson watches a grid go through a layer, folds a sheet along a line, and separates a ring from the points inside it.",
 learn=["A layer as a move of the whole space", "How ReLU presses the plane against its axes", "How two ReLUs fold a line in half", "Why a fold lets one cut do the work of many", "How a third dimension separates a ring"],
 refs=["Christopher Olah, Neural Networks, Manifolds, and Topology: https://colah.github.io/posts/2014-03-NN-Manifolds-Topology/", "Montúfar, Pascanu, Cho and Bengio, On the Number of Linear Regions of Deep Neural Networks: https://arxiv.org/abs/1402.1869", UDL + " (chapter 4)"], tags=["neural networks geometry", "folding space", "ReLU network", "linear regions"], lines=[
 ("plane","Do not follow one point through a layer. Follow all of them at once.",.7,"Follow the whole plane"),
 ("mat","First comes the matrix. It turns the plane and stretches it. Straight lines stay straight.",.9),
 ("press","Then the ReLU. Every number below zero becomes zero. So everything on the left is pressed against this axis, and everything below, against that one.",1.2),
 ("fold","Two ReLUs can do something nicer. One for the right side, one for the left. Add them, and the line is folded in half.",1.1,"A fold"),
 ("sheet","Now fold a whole sheet, and points that were far apart lie on top of each other.",.8),
 ("cut","Make one straight cut through the folded sheet. Open it again, and you have two cuts. A single border became a more complicated one.",1.2),
 ("deep","Every layer folds what the last one folded. The next layers cut through all the folds at once.",1),
 ("ring","Here is a ring around some points. No line can separate them. But a layer can lift the ring into a new dimension. Now one flat cut is enough.",1.2,"Untying a ring"),
 ("ml","That is the job of the hidden layers. Move the data, until a straight cut works.",1),
 ("quiz","Your turn. Fold a strip of paper in half three times, and make one hole through it. How many holes, when you open it?",5,"Your turn"),
 ("answer","Eight. Every fold doubles them. Two, four, eight.",.8),
 ("end","Turn, stretch, fold, and then one simple cut.",1)])

script("18.4-universal-approximation", "Universal approximation and why depth helps", yt="Can Neural Networks Learn Any Function? Universal Approximation | ML Math 18.4",
 about="With enough neurons, one hidden layer can come as close as you like to any continuous curve. This lesson builds such a curve out of ramps, says what the theorem does not promise, and then shows why depth gets there with far fewer neurons.",
 learn=["Building a bump out of ramps", "What the universal approximation theorem says", "What it does not say", "How folds multiply the pieces", "Why deep can be much cheaper than wide"],
 refs=["Cybenko, Approximation by superpositions of a sigmoidal function (1989): https://doi.org/10.1007/BF02551274", "Telgarsky, Benefits of depth in neural networks: https://arxiv.org/abs/1602.04485", NIE + " (chapter 4)", UDL + " (chapters 3 and 4)"], tags=["universal approximation theorem", "why deep learning", "depth vs width", "neural networks"], lines=[
 ("curve","Here is a curve. Any curve you like. Can a neural network draw it?",.7,"Any curve?"),
 ("ramp","One ReLU neuron gives a ramp. Flat, and then up. Add a second one that goes down, and a third to stop it. That makes a bump.",1.1),
 ("sum","With many bumps of different heights, you can follow the curve.",.9),
 ("better","Not exactly, but more neurons make the pieces shorter, and the error smaller. As small as you want.",1),
 ("thm","This is the universal approximation theorem. One hidden layer is enough for any continuous curve on a limited range.",1,"The theorem, and its limits"),
 ("limits","But it says only that good weights exist. It does not say that training will find them, or how many neurons you need. And that can be a lot.",1.2),
 ("fold","Here is where depth helps. Take one fold, and you get one tooth. Send it through the same fold again. Two teeth.",1,"Why depth helps"),
 ("again","Again, four. Again, eight. Every layer doubles them.",1),
 ("wide","A single layer has to pay for each piece with a new neuron. A deep network reuses its folds.",1.1),
 ("quiz","Your turn. Each layer doubles the teeth. The first layer makes one tooth. How many teeth after ten layers?",5,"Your turn"),
 ("answer","Five hundred and twelve. With just a few neurons in each layer.",.8),
 ("end","Wide can do anything. Deep can do it cheaply.",1)])

script("18.5-backpropagation-by-hand", "Backpropagation by hand", yt="Backpropagation by Hand, Step by Step | ML Math 18.5",
 about="Backpropagation sounds hard. It is the chain rule, done in a clever order. This lesson takes a tiny network, one weight and one bias, runs the numbers forward, passes the blame backward, and then checks the answer with a small nudge.",
 learn=["Running a network forward", "Sending the gradient backward, one step at a time", "The rules for plus and times", "Checking a gradient with a nudge", "Why going backward is so cheap"],
 refs=["Rumelhart, Hinton and Williams, Learning representations by back-propagating errors (1986): https://doi.org/10.1038/323533a0", NIE + " (chapter 2)", GBC + " (chapter 6)"], tags=["backpropagation", "chain rule", "gradient", "neural network training"], lines=[
 ("ask","A network gave a wrong answer. Which weight is to blame, and by how much? Let us find out by hand.",.7,"Who is to blame?"),
 ("fwd","Go forward first. The input is two, the weight is three. Two times three is six. Add the bias, minus one, and we get five.",.9,"Forward"),
 ("loss","The right answer was three. So we are off by two. Squared, the loss is four.",1),
 ("back","Now go backward, and at each step ask one thing. If this number grows a little, how fast does the loss grow?",1,"Backward"),
 ("square","For the square, it is twice the number. Two times two is four.",.9),
 ("minus","The target is only subtracted. So the four passes through unchanged.",.8),
 ("plus","A plus hands the same gradient to both sides. So the bias gets four.",.9),
 ("times","A times multiplies by the other side. The input is two, so the weight gets four times two. Eight.",1.1),
 ("check","Is that true? Make the weight a tiny bit smaller, by one hundredth. The loss drops from four to about three point nine two. That is eight times one hundredth.",1.2,"A check"),
 ("cheap","One pass back, and every weight knows its share. With millions of weights, it is still just one pass.",1,"Why it is cheap"),
 ("quiz","Your turn. A gradient of five arrives at a times. The other side is three. What does the weight get?",5,"Your turn"),
 ("answer","Fifteen. Five, times the other side.",.8),
 ("end","Forward for the answer. Backward for the blame.",1)])

script("18.6-backpropagation-in-matrix-form", "Backpropagation in matrix form", yt="Backpropagation With Matrices: The Three Rules | ML Math 18.6",
 about="Real networks have thousands of neurons in each layer, and nobody follows them one by one. With matrices, backpropagation is three short rules. This lesson derives them on a small layer, and shows how the shapes keep you honest.",
 learn=["The forward pass of a layer in matrix form", "Why errors go back through the transpose", "The gradient of a weight matrix as an outer product", "Checking formulas with shapes", "Working on a whole batch at once"],
 refs=["Parr and Howard, The Matrix Calculus You Need For Deep Learning: https://arxiv.org/abs/1802.01528", UDL + " (chapter 7)", GBC + " (chapter 6)"], tags=["backpropagation", "matrix calculus", "transpose", "outer product"], lines=[
 ("layer","One layer. Two numbers go in, and three come out. Each wire has a weight.",.7,"A layer as a matrix"),
 ("mat","Put the weights in a matrix. Each row belongs to one output, and each column to one input.",1),
 ("fwd","Going forward, an output collects along its row. Going backward, an input collects the blame from every output it touched.",1.1,"Back through the transpose"),
 ("col","That is its column. So we use the same matrix, turned on its side. The transpose.",1.1),
 ("outer","Now the weights. Each one sits between an input and an output. Its gradient is the blame at one end, times the input at the other.",1.1,"The gradient of the weights"),
 ("table","Do it for all of them, and you get a table. Blame three, times inputs one and two, gives three and six. And so on, row by row.",1.1),
 ("bend","The bend is the easy part. It works on each neuron alone. Multiply by its slope, and with a ReLU, that is one or zero.",1),
 ("rules","So there are three rules. Through the bend, times the slope. For the weights, blame times input. To the layer before, the transpose.",1.3,"Three rules"),
 ("shape","If you ever forget them, look at the shapes. A gradient always has the shape of the thing it belongs to.",1),
 ("batch","And for a whole batch, stack the examples side by side. The rules stay the same. This is what a graphics card does all day.",1),
 ("quiz","Your turn. A layer takes five numbers and gives three. How many numbers are in the gradient of its weights?",4,"Your turn"),
 ("answer","Fifteen. Three rows and five columns, just like the weights.",.8),
 ("end","Slope, input, transpose. That is all of backpropagation.",1)])

script("18.7-build-an-autograd-engine", "Build an autograd engine", yt="Build Your Own Autograd Engine in 30 Lines | ML Math 18.7",
 about="Libraries such as PyTorch find gradients on their own. How? Each number remembers where it came from. This lesson builds a tiny engine that does the same: a value, two operations, and one walk backward.",
 learn=["Why a number should remember its parents", "The local rule for plus and for times", "Why gradients are added, not replaced", "Finding the right order to go backward", "How this grows into a real library"],
 refs=["Andrej Karpathy, micrograd: https://github.com/karpathy/micrograd", "Baydin, Pearlmutter, Radul and Siskind, Automatic differentiation in machine learning: a survey: https://arxiv.org/abs/1502.05767", "PyTorch, Autograd mechanics: https://docs.pytorch.org/docs/stable/notes/autograd.html"], tags=["autograd", "automatic differentiation", "micrograd", "pytorch from scratch", "computational graph"], lines=[
 ("idea","You will never do backpropagation by hand again. Let us build a machine that does it.",.7,"The idea"),
 ("value","The trick is a number that remembers. It holds its value, its gradient, and the numbers it was made from.",1),
 ("make","So when you multiply two of them, the result knows its parents. Do some more math, and a graph grows by itself.",1.1),
 ("rule","Each operation also stores its own small rule. A plus passes the gradient on. A times multiplies it by the other side.",1.1,"Small rules"),
 ("add","Watch out for one thing. If a number is used twice, the blame comes from two sides. So add the gradients. Never overwrite them.",1.1,"Add, never overwrite"),
 ("order","And the order matters. A number may pass its gradient on only when all of it has arrived. So sort the graph, and walk it from the end to the start.",1.2,"The right order"),
 ("run","Start with a one at the end. Then each value calls its rule, one after the other. Now every number has its gradient.",1.2),
 ("train","Put it in a loop. Compute, go backward, take a small step. And the loss goes down.",1.1,"It learns"),
 ("ml","PyTorch does the same, with big arrays instead of single numbers, and many more operations.",.9),
 ("quiz","Your turn. Take a times a, and add a. With a equal to three, what is the gradient of a?",5,"Your turn"),
 ("answer","Seven. Three from one side, three from the other, and one from the plus.",.8),
 ("end","Remember your parents, and pass the blame back.",1)])

# ================================================================ pages
# A drawing of a network: circles in columns, wires between them.
NET = r'''const net = (sizes, xs, p, r0 = 44, gap = 190, cy = 540) => { const pos = sizes.map((n, k) => Array.from({ length: n }, (_, i) => [xs[k], cy + (i - (n - 1) / 2) * gap])), wires = pos.slice(1).map((q, k) => q.map((b) => pos[k].map((a) => ln(`M${a[0]} ${a[1]}L${b[0]} ${b[1]}`, "#8b887f", 5, p)))), dots = pos.map((q, k) => q.map(([x, y]) => add("circle", { cx: x, cy: y, r: r0, fill: k ? (k === sizes.length - 1 ? RED : GOLD) : BLUE }, p))); return { pos, wires, dots }; };
'''
# ---------------------------------------------------------------- 18.1
page("18.1-neuron-to-network", "From one neuron to a network", "sum-0.3",
 d(330,"eq",r("2") + " × 3 " + r("− 1") + " × 2 = 4","sum:two","border-0.3") + d(460,"eq","4 " + g("− 1") + " = 3","sum:bias","border-0.3") + d(660,"say","ReLU: below zero, zero","bend:relu","border-0.3")
 + d(330,"say","one neuron,<br>one border","border:one#2","two-0.3") + d(590,"say","no single line works here","xor:single","two-0.3") + d(330,"say","two borders, and a third neuron that combines them","two:third","layer-0.3")
 + d(330,"eq","ReLU(W<i>x</i> + <i>b</i>)","layer:matrix","collapse-0.3") + d(480,"say","one layer","layer:matrix","deep:next-0.2") + d(480,"say","one layer after another","deep:next+0.2","collapse-0.3") + d(330,"eq","W₂ (W₁ <i>x</i>) = W <i>x</i>","collapse:two","quiz-0.4") + d(480,"say","no bend: one matrix is enough","collapse:hundred","quiz-0.4"),
 [(385,"say","inputs 3, 2.<br>Weights 2, −4. ReLU?")], [(640,"eq","6 − 8 = −2 → " + r("0"),"answer")],
 "Add up, bend, repeat", "18.2 Activation functions", C + NET + r'''
const neuron = (ins, ws, sumv, outv) => { const e = grp(), y = [320, 760]; const w = y.map((v) => ln(`M200 ${v}L560 540`, "#8b887f", 9, e)); y.forEach((v, i) => { add("circle", { cx: 190, cy: v, r: 74, fill: BLUE }, e); T(190, v + 26, ins[i], "lg on", e); }); const wt = y.map((v, i) => T(400, i ? 745 : 395, "× " + ws[i], "red", e)); ln("M560 540H1010", "#8b887f", 9, e); add("circle", { cx: 540, cy: 540, r: 92, fill: "#fffdf7", stroke: INK, "stroke-width": 8 }, e); const s = T(540, 568, "+", "lg bare", e), bx = grp(e); box(720, 460, 160, 160, "#fffdf7", bx, { rx: 18, stroke: GOLD, "stroke-width": 9 }); ln("M740 590H800L860 495", INK, 11, bx); const o = T(970, 505, outv, "lg red", e); return { e, w, wt, s, bx, o, bias: T(540, 700, "− 1", "shade", e) }; };
const N1 = neuron(["3", "2"], ["2", "−1"], "4", "3"), N2 = neuron(["3", "2"], ["2", "−4"], "−2", "?"); N2.bias.remove();
const B = grp(), P = plane({ x: [-2, 2], y: [-2, 2], parent: B }), V = (x, y) => `${P.X(x).toFixed(1)} ${P.Y(y).toFixed(1)}`, half = add("path", { d: `M${V(-2, 1)}L${V(1, -2)}L${V(2, -2)}L${V(2, 2)}L${V(-2, 2)}Z`, fill: GOLD, "fill-opacity": 0.28 }, B), band = add("path", { d: `M${V(-2, 1)}L${V(1, -2)}L${V(2, -2)}L${V(2, -1)}L${V(-1, 2)}L${V(-2, 2)}Z`, fill: RED, "fill-opacity": 0.22 }, B), l1 = ln(`M${V(-2, 1)}L${V(1, -2)}`, INK, 11, B), l2 = ln(`M${V(-1, 2)}L${V(2, -1)}`, INK, 11, B), spin = ln("", INK, 11, B), un = gauss(rng(4)), pts = [[-1, 1, RED], [1, -1, RED], [1, 1, BLUE], [-1, -1, BLUE]].flatMap(([x, y, c]) => Array.from({ length: 7 }, () => add("circle", { cx: P.X(x + 0.17 * un()), cy: P.Y(y + 0.17 * un()), fill: c, stroke: "#f4efe4", "stroke-width": 4 }, B))), says = [T(P.X(-1.2), P.Y(-1.62), "silent", "", B), T(P.X(1.1), P.Y(1.6), "awake", "shade", B)];
const D = grp(), M = net([3, 4, 4, 4, 2], [150, 355, 560, 765, 970], D);
const K = grp(), cells = (x, y, n, m, s, f, p) => { const e = grp(p); for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) box(x + j * s, y + i * s, s - 8, s - 8, f, e, { rx: 8, "fill-opacity": 0.35 + 0.6 * Math.abs(Math.sin(3.1 * i + 5.3 * j + x)) }); return e; }, m2 = cells(130, 380, 4, 4, 90, RED, K), m1 = cells(620, 380, 4, 4, 90, BLUE, K), m0 = cells(380, 380, 4, 4, 90, GOLD, K), mt = [T(305, 830, "W₂", "lg red", K), T(795, 830, "W₁", "lg blue", K), T(555, 830, "W", "lg shade", K)];
lesson((t) => {
  set(N1.e, { o: show("neuron", "border-0.3") }); N1.wt.forEach((e) => set(e, { o: go("neuron:weight") })); set(N1.s, { text: t > at("sum:three#2") ? "3" : t > at("sum:four") ? "4" : "+" }); set(N1.bias, { o: go("sum:bias") }); set(N1.bx, { o: go("bend:bends") }); set(N1.o, { o: go("bend:above") });
  set(B, { o: show("border", "layer-0.3") }); set(half, { o: show("border:awake", "xor-0.2") }); says.forEach((e, i) => set(e, { o: show(i ? "border:awake" : "border:silent", "xor-0.2") })); set(l1, { o: Math.max(show("border:line", "xor-0.2"), show("two:own", "layer")) }); set(l2, { o: go("two:own+0.6") }); set(band, { o: go("two:red") }); pts.forEach((e, i) => set(e, { r: 19 * go(at("xor") + i * 0.02, 0.4) })); const th = 0.9 * t, cc = Math.cos(th), ss = Math.sin(th), rr = 2 / Math.max(Math.abs(cc), Math.abs(ss)); set(spin, { d: `M${V(-rr * cc, -rr * ss)}L${V(rr * cc, rr * ss)}`, o: show("xor:single", "two:two") });
  set(D, { o: show("layer", "collapse-0.3") }); M.dots.forEach((q, k) => q.forEach((e, i) => { const m = k < 2 ? at("layer") + 0.2 * i : at("deep:next") + 0.4 * (k - 2); set(e, { o: go(m, 0.5) }); if (k) M.wires[k - 1][i].forEach((w, j) => { const pulse = clamp(1 - Math.abs((t * 1.3) % 5.5 - k)); set(w, { o: go(m, 0.5), stroke: t > at("deep:network") && pulse > 0.4 ? RED : "#8b887f" }); }); }));
  set(K, { o: show("collapse", "quiz-0.4") }); const u = go("collapse:just", 1); set(m2, { transform: `translate(${250 * u} 0)`, o: 1 - u }); set(m1, { transform: `translate(${-240 * u} 0)`, o: 1 - u }); set(mt[0], { o: 1 - u }); set(mt[1], { o: 1 - u }); set(m0, { o: u }); set(mt[2], { o: u });
  set(N2.e, { o: go("quiz", 0.4) }); N2.wt.forEach((e) => set(e, { o: go("quiz:weights") })); set(N2.s, { text: t > at("answer") ? "−2" : "+" }); set(N2.o, { text: t > at("answer") ? "0" : "?", o: go("quiz:relu") });
});''')

# ---------------------------------------------------------------- 18.2
page("18.2-activation-functions", "Activation functions", "sig-0.3",
 d(330,"eq","sigmoid","sig:sigmoid","relu-0.3") + d(480,"say","best slope: " + r("¼"),"slope:quarter","relu-0.3") + d(640,"say","ten layers: (¼)<sup>10</sup> ≈ " + r("0.000001"),"fade:millionth","relu-0.3")
 + d(330,"eq","ReLU","relu","gelu-0.3") + d(480,"say","slope " + r("1") + " when awake","relu:one","gelu-0.3") + d(600,"say","slope 0 below: it can die","dead:zero#2","gelu-0.3") + d(330,"eq","GELU","gelu:gelu","ml-0.3") + d(480,"say","a ReLU with a soft corner","gelu:smoothed","ml-0.3") + d(690,"say","some slope left below zero","why:slope","ml-0.3")
 + d(330,"say","language models: often GELU<br>simple networks: start with ReLU","ml:language","quiz-0.4"),
 [(385,"say","three ReLUs, all awake. What is left?")], [(640,"eq","1 × 1 × 1 = " + r("1"),"answer")],
 "Do not look at the bend. Look at its slope", "18.3 How layers fold space", C + r'''
const erf = (x) => { const s = Math.sign(x), z = Math.abs(x), k = 1 / (1 + 0.3275911 * z); return s * (1 - ((((1.061405429 * k - 1.453152027) * k + 1.421413741) * k - 0.284496736) * k + 0.254829592) * k * Math.exp(-z * z)); }, sg = (x) => 1 / (1 + Math.exp(-x)), F = { sig: [sg, (x) => sg(x) * (1 - sg(x))], relu: [(x) => Math.max(0, x), (x) => (x > 0 ? 1 : 0)], gelu: [(x) => (x * (1 + erf(x / Math.SQRT2))) / 2, (x) => (1 + erf(x / Math.SQRT2)) / 2 + x * bell(x)] };
const I = grp(), small = [["sigmoid", F.sig[0], 0, 1, BLUE], ["tanh", Math.tanh, -1, 1, GOLD], ["ReLU", F.relu[0], 0, 3, RED], ["GELU", F.gelu[0], -0.2, 3, INK]].map(([s, f, lo, hi, c], i) => { const e = grp(I), l = 110 + (i % 2) * 480, q = 90 + (i >> 1) * 480, X = (x) => l + 210 + 65 * x, Y = (y) => q + 300 - (250 * (y - lo)) / (hi - lo); ln(`M${l} ${Y(0)}H${l + 420}M${l + 210} ${q + 20}V${q + 320}`, PALE, 5, e); let w = ""; for (let k = 0; k <= 60; k++) { const x = -3 + k / 10; w += `${k ? "L" : "M"}${X(x).toFixed(1)} ${Y(f(x)).toFixed(1)}`; } ln(w, c, 11, e); T(l + 210, q + 395, s, "", e); return e; });
const chart = (k, x, y, st) => { const e = grp(), P = plane({ x: [-x, x], y, step: st, box: [95, 110, 930, 400], parent: e }), Q = plane({ x: [-x, x], y: [-0.15, 1.15], step: [1, 0.25], box: [95, 610, 930, 380], parent: e }); T(110, 85, "output", "q", e, "start"); T(110, 588, "slope", "q", e, "start"); T(1012, Q.Y(1) + 52, "1", "sm q", e, "end"); return { e, P, Q, c: ln("", INK, 12, e), s: ln("", RED, 12, e), a: add("circle", { r: 22, fill: INK }, e), b: add("circle", { r: 22, fill: RED }, e) }; }, S = chart("sig", 6, [-0.15, 1.15], [1, 0.25]), U = chart("relu", 3, [-0.7, 3], [1, 1]), qt = T(S.Q.X(0), S.Q.Y(0.25) - 40, "¼", "lg red", S.e), old = ln(U.P.path(F.relu[0], -3, 3), PALE, 10, U.e);
const H = grp(), hb = Array.from({ length: 11 }, (_, i) => box(945 - i * 85, 0, 62, 0, i ? RED : INK, H)); base(80, 1025, 800, H); T(976, 875, "end", "q", H); T(126, 875, "start", "q", H); T(560, 960, "the signal goes back, layer by layer", "q", H); const hn = T(560, 160, "", "lg", H);
const Z = grp(), zs = [250, 560, 870].map((x) => { const e = grp(Z); add("circle", { cx: x, cy: 480, r: 100, fill: "#fffdf7", stroke: GOLD, "stroke-width": 10 }, e); ln(`M${x - 60} 520H${x}L${x + 55} 430`, INK, 11, e); T(x, 660, "× 1", "red", e); return e; }), za = [[1040, 980], [760, 670], [450, 360], [140, 60]].map(([a, c]) => add("path", { d: arrow(a, 480, c, 480, 16), fill: RED }, Z)), zq = T(130, 420, "?", "lg red", Z);
lesson((t) => {
  set(I, { o: show(0.1, "sig-0.3") }); small.forEach((e, i) => set(e, { o: go(0.3 + 0.35 * i) }));
  const dr = (c, f, s, hi, x) => { const k = go(f, 1), m = go(s, 1.1); return [k, m, x]; }; set(S.e, { o: show("sig", "fade-0.3") }); { const k = go("sig+0.2", 1.4), m = go("slope:slope-0.3", 1.2), x = track(-5, ["slope:best-0.4", 1.2, 0], ["slope:far", 1.2, 5]); set(S.c, { d: S.P.path(F.sig[0], -6, -6 + 12 * k) }); set(S.s, { d: S.Q.path(F.sig[1], -6, -6 + 12 * m) }); set(S.a, { cx: S.P.X(x), cy: S.P.Y(F.sig[0](x)), o: go("slope:look") }); set(S.b, { cx: S.Q.X(x), cy: S.Q.Y(F.sig[1](x)), o: m }); set(qt, { o: show("slope:quarter", "slope:far") }); }
  set(H, { o: show("fade", "relu-0.3") }); const n = clamp((t - at("fade:multiply")) / 3.2) * 10; hb.forEach((e, i) => { const v = 520 * 0.25 ** i * clamp(n - i + 1) * (i ? 1 : 1); set(e, { y: 800 - Math.max(v, n > i - 0.5 ? 4 : 0), height: Math.max(v, n > i - 0.5 ? 4 : 0) }); }); set(hn, { text: n < 1 ? "" : (0.25 ** Math.floor(n)).toFixed(Math.min(7, 2 * Math.floor(n))) });
  set(U.e, { o: show("relu", "quiz-0.4") }); const g1 = t > at("gelu-0.2"), k = go("gelu:smoothed-0.2", 1.2), x = track(-2.4, ["relu:above-0.2", 1, 2], ["dead-0.1", 1, -1.6], ["why", 1, -0.4], ["ml", 1, 1.6]); const f = (v) => mix(F.relu[0](v), F.gelu[0](v), k), s = (v) => mix(F.relu[1](v), F.gelu[1](v), k), a = go("relu+0.3", 1.4), m = go("relu:slope-0.3", 1); set(U.c, { d: U.P.path(f, -3, -3 + 6 * a, 300) }); set(U.s, { d: k > 0.01 ? U.Q.path(s, -3, 3, 300) : m ? `M${U.Q.X(-3)} ${U.Q.Y(0)}H${U.Q.X(Math.min(0, -3 + 6 * m))}` + (m > 0.5 ? `M${U.Q.X(0)} ${U.Q.Y(1)}H${U.Q.X(-3 + 6 * m)}` : "") : "" }); set(old, { o: k }); set(U.a, { cx: U.P.X(x), cy: U.P.Y(f(x)), o: go("relu:itself") }); set(U.b, { cx: U.Q.X(x), cy: U.Q.Y(s(x)), o: m });
  set(Z, { o: go("quiz", 0.4) }); za.forEach((e, i) => set(e, { o: go(`quiz:signal+${(i * 0.5).toFixed(1)}`) })); set(zq, { text: t > at("answer") ? "1" : "?", o: go("quiz:left") });
});''')

# ---------------------------------------------------------------- 18.3
page("18.3-how-layers-fold-space", "How layers fold space", "mat-0.3",
 d(330,"say","matrix: turn and stretch","mat:turns","fold-0.3") + d(480,"say","ReLU: press flat","press:relu","fold-0.3") + d(340,"say","ReLU(<i>x</i>) + ReLU(−<i>x</i>)","fold:two","sheet-0.3") + d(470,"say","folds the line at zero","fold:folded","sheet-0.3")
 + d(330,"say","one cut in the folded sheet","cut:cut","deep-0.3") + d(590,"say",r("two cuts") + " in the open one","cut:two","deep-0.3") + d(330,"say","two folds, one cut: a closed shape","deep:cut","ring-0.3")
 + d(330,"say","no line separates these","ring:separate","quiz-0.4") + d(480,"say","lift the ring, then cut","ring:lift","quiz-0.4"),
 [(385,"say","3 folds, 1 hole.<br>Holes when open?")], [(640,"eq","2 × 2 × 2 = " + r("8"),"answer")],
 "Turn, stretch, fold, then one simple cut", "18.4 Universal approximation", C + r'''
const A = grp(), P = plane({ x: [-3, 3], y: [-3, 3], parent: A }), gls = []; for (let i = -4; i <= 4; i++) for (const v of [0, 1]) gls.push([ln("", v ? BLUE : GOLD, 6, A, { "stroke-opacity": 0.75 }), i / 2, v]); const n = gauss(rng(9)), pp = Array.from({ length: 40 }, (_, i) => { const p = [n() * 0.85, n() * 0.85].map((v) => Math.max(-1.95, Math.min(1.95, v))); return [add("circle", { r: 14, fill: RED, stroke: "#f4efe4", "stroke-width": 3 }, A), p]; });
const F = grp(), lx = (v) => 560 + 105 * v; ln(`M95 700H1025`, PALE, 4, F); const lf = ln("", INK, 14, F), rt = ln(`M560 700H1000`, INK, 14, F), nums = [-4, -3, -2, -1, 0, 1, 2, 3, 4].map((v) => [add("circle", { r: 24, fill: v < 0 ? BLUE : v ? RED : INK }, F), T(0, 0, fix(v), "sm", F), v]);
// The sheet: its left half swings over the right one, then the lower half over the upper one.
const S = grp(), U = 440, sx = (u) => 560 + U * u, sy = (v) => 540 - U * v, pal = (a, c) => `M${a.map(([u, v]) => `${sx(u).toFixed(1)} ${sy(v).toFixed(1)}`).join("L")}Z`, back = add("path", { fill: "#fffdf7", stroke: INK, "stroke-width": 6 }, S), cuts = [ln("", RED, 13, S), ln("", RED, 13, S), ln("", RED, 13, S), ln("", RED, 13, S)], flap = add("path", { fill: "#dce6f1", "fill-opacity": 0.92, stroke: INK, "stroke-width": 6 }, S), top_ = ln("", RED, 13, S), inside = add("path", { fill: RED, "fill-opacity": 0.2 }, S), mark = [[-0.55, 0.45], [0.55, 0.45]].map(() => add("circle", { r: 24, fill: BLUE }, S));
const Rg = grp(), u2 = rng(3), rp = [...Array.from({ length: 34 }, (_, i) => [2.1 + 0.25 * u2(), (i / 34) * 2 * Math.PI, RED]), ...Array.from({ length: 18 }, () => [0.85 * Math.sqrt(u2()), 2 * Math.PI * u2(), BLUE])].map(([a, w, c]) => [a, w, c]).sort((p, q) => Math.sin(q[1]) * q[0] - Math.sin(p[1]) * p[0]), low = grp(Rg), slab = add("path", { fill: GOLD, "fill-opacity": 0.45, stroke: GOLD, "stroke-width": 5 }, Rg), high = grp(Rg), rd = rp.map(([a, w, c]) => [add("circle", { r: 18, fill: c, stroke: "#f4efe4", "stroke-width": 4 }, c === RED ? high : low), a, w]);
const H = grp(), stp = Array.from({ length: 8 }, (_, i) => { const e = grp(H); box(0, 0, 112, 230, i % 2 ? "#dce6f1" : "#fffdf7", e, { stroke: INK, "stroke-width": 5 }); add("circle", { cx: 56, cy: 115, r: 24, fill: RED }, e); return e; });
lesson((t) => {
  set(A, { o: show(0.1, "fold-0.3") }); const k = go("mat:turns-0.2", 1.6), z = go("press:zero#2-0.5", 1.6), mp = ([x, y]) => { const a = mix(x, 0.95 * x - 0.65 * y, k), c = mix(y, 0.6 * x + 0.9 * y, k); return [mix(a, Math.max(0, a), z), mix(c, Math.max(0, c), z)]; }; gls.forEach(([e, c, v]) => { let q = ""; for (let i = 0; i <= 40; i++) { const s = -2 + i / 10, [x, y] = mp(v ? [c, s] : [s, c]); q += `${i ? "L" : "M"}${P.X(x).toFixed(1)} ${P.Y(y).toFixed(1)}`; } set(e, { d: q, o: go(0.3 + Math.abs(c) * 0.3) }); }); pp.forEach(([e, p], i) => { const [x, y] = mp(p); set(e, { cx: P.X(x), cy: P.Y(y), o: go(`plane:point+${(i * 0.02).toFixed(2)}`) }); });
  set(F, { o: show("fold", "sheet-0.3") }); const th = Math.PI * go("fold:folded-0.9", 1.5), at2 = (v) => (v < 0 ? [560 + 105 * v * Math.cos(th), 700 - 105 * Math.abs(v) * Math.sin(th) - (28 * th) / Math.PI * (v < 0 ? 1.9 : 0)] : [lx(v), 700]); { const [x, y] = at2(-4.2); set(lf, { d: `M560 ${700 - (53 * th) / Math.PI}L${x} ${y}` }); } nums.forEach(([e, tx, v]) => { const [x, y] = at2(v); set(e, { cx: x, cy: y }); set(tx, { x, y: v < 0 ? y - 44 : y + 72 }); });
  set(S, { o: show("sheet", "ring-0.3") }); const deep = t > at("deep-0.1"), f1 = deep ? go("deep:folded-0.5", 1) * (1 - go("deep:folds", 1)) : go("sheet:fold-0.2", 1.4) * (1 - go("cut:open", 1.3)), cs = Math.cos(Math.PI * f1), made = go("cut:cut", 0.7), open = go("cut:open", 1.3), dz = deep ? go("deep:cut", 0.7) : 0;
  if (!deep) { set(back, { d: pal([[-1 * (f1 < 0.001 ? 1 : 0), -1], [1, -1], [1, 1], [-1 * (f1 < 0.001 ? 1 : 0), 1]]) }); set(flap, { d: f1 > 0.001 ? pal([[0, -1], [-cs, -1 - 0.12 * Math.sin(Math.PI * f1)], [-cs, 1 - 0.12 * Math.sin(Math.PI * f1)], [0, 1]]) : "" }); const cut = (s) => `M${sx(s * 0.2)} ${sy(-1)}L${sx(s * mix(0.2, 0.75, made))} ${sy(mix(-1, 1, made))}`; set(cuts[0], { d: made ? cut(1) : "" }); set(cuts[1], { d: "" }); set(cuts[2], { d: "" }); set(cuts[3], { d: "" }); set(top_, { d: made ? cut(f1 > 0.001 ? -cs : -1) : "" }); set(inside, { d: "" }); mark.forEach((e, i) => { const x = i ? 0.55 : -0.55 * cs; set(e, { cx: sx(x) + (i ? 0 : 0), cy: sy(0.55), r: i ? 24 : 32, fill: i ? BLUE : "none", stroke: i ? "none" : RED, "stroke-width": 9, o: show("sheet:points", "cut-0.2") }); }); }
  else { const o = go("deep:folds", 1), q = [[1, 1], [-1, 1], [-1, -1], [1, -1]]; set(back, { d: pal([[-1 + go("deep:folded-0.5", 0.9) * (1 - o), -1 + go("deep:folded+0.4", 0.9) * (1 - o)], [1, -1 + go("deep:folded+0.4", 0.9) * (1 - o)], [1, 1], [-1 + go("deep:folded-0.5", 0.9) * (1 - o), 1]]) }); set(flap, { d: "" }); set(top_, { d: "" }); q.forEach(([a, c], i) => { const x = mix(1, a, o), y = mix(1, c, o); set(cuts[i], { d: dz ? `M${sx(0.75 * x)} ${sy(0)}L${sx(0.75 * x * (1 - dz))} ${sy(0.75 * y * dz)}` : "" }); }); set(inside, { d: pal([[0.75, 0], [0, 0.75], [-0.75, 0], [0, -0.75]]), o: go("deep:once") }); mark.forEach((e) => set(e, { o: 0 })); }
  set(Rg, { o: show("ring", "quiz-0.4") }); const l = go("ring:lift", 1.6), ti = mix(1, 0.36, l), pj = (x, y, h) => [560 + 175 * x, mix(540, 640, l) - 175 * y * ti - 85 * h * l]; rd.forEach(([e, a, w], i) => { const [x, y] = pj(a * Math.cos(w), a * Math.sin(w), a * a); set(e, { cx: x, cy: y, o: go(at("ring") + i * 0.02, 0.4) }); }); set(slab, { d: "M" + [[-2.5, -1.5], [2.5, -1.5], [2.5, 1.5], [-2.5, 1.5]].map(([x, y]) => pj(x, y, 2.5).map((v) => v.toFixed(1)).join(" ")).join("L") + "Z", o: go("ring:flat") });
  set(H, { o: go("quiz", 0.4) }); const oq = go("answer", 1.8) * 3, pos = (i) => { let x = i; for (let s = 0; s < 3; s++) { const w = 2 ** (3 - s - 1), kf = clamp(oq - (2 - (2 - s)) * 0 - s); if (x >= w) { x = mix(2 * w - 1 - x, x, 0) ; } } return x; }; const width = 2 ** oq; stp.forEach((e, i) => { const vis = clamp(width - i); const total = Math.max(1, width), x0 = 560 - (112 * total) / 2; set(e, { transform: `translate(${(x0 + 112 * i).toFixed(1)} 420)`, o: i ? vis : 1 }); });
});''')

# ---------------------------------------------------------------- 18.4
page("18.4-universal-approximation", "Universal approximation and why depth helps", "ramp-0.3",
 d(330,"say","three ramps make one bump","ramp:bump","sum-0.3") + d(330,"say","many bumps follow the curve","sum:follow","thm-0.3") + d(590,"say","<span id='np'>6</span> pieces","better:more","thm-0.3")
 + d(330,"say","one hidden layer is enough","thm:one","fold-0.3") + d(540,"say",g("good weights exist"),"limits:exist","fold-0.3") + d(660,"say","finding them: no promise","limits:training","fold-0.3")
 + d(330,"say","fold after fold","fold:fold","wide-0.3") + d(450,"big","<span id='tt'>1</span>","fold:tooth","wide-0.3") + d(640,"say","<span id='tw'>tooth</span>","fold:tooth","wide-0.3") + d(330,"say","8 teeth:","wide","quiz-0.4") + d(450,"say","one layer: " + r("16 neurons") + "<br>four layers: " + b("8 neurons"),"wide:reuses","quiz-0.4"),
 [(385,"say","1, 2, 4, 8, …<br>After ten layers?")], [(640,"eq","2<sup>9</sup> = " + r("512"),"answer")],
 "Wide can do anything. Deep can do it cheaply", "18.5 Backpropagation by hand", C + NET + r'''
const A = grp(), P = plane({ x: [0, 10], y: [0, 6], step: [1, 1], parent: A }), f = (x) => 3 + 1.5 * Math.sin(0.95 * x) + 0.9 * Math.sin(2.1 * x + 1), tar = ln("", "#8b887f", 11, A), hats = Array.from({ length: 7 }, () => ln("", GOLD, 6, A)), app = ln("", RED, 12, A), rp = (x) => Math.max(0, x);
const B = grp(), Q = plane({ x: [0, 1], y: [0, 1], step: [0.125, 0.25], box: [95, 200, 930, 640], parent: B }), saw = ln("", RED, 12, B), tent = (x) => 1 - Math.abs(1 - 2 * x), ap = (x, n) => { for (let i = 0; i < n; i++) x = tent(x); return x; };
const W = grp(), w1 = grp(W), w2 = grp(W), one = net([1, 16, 1], [130, 260, 390], w1, 17, 54), four = net([1, 2, 2, 2, 2, 1], [590, 675, 760, 845, 930, 1015], w2, 24, 180); T(260, 1040, "wide", "", W); T(800, 1040, "deep", "", W);
const H = grp(), tb = [["1", "1"], ["2", "2"], ["3", "4"], ["4", "8"], ["…", "…"], ["10", "?"]].map(([a, c], i) => { const x = 270 + i * 142, e = grp(H); T(x, 420, a, "q", e); return [e, T(x, 600, c, i === 5 ? "lg red" : "lg", e)]; }); T(110, 330, "layers", "q", H, "start"); T(110, 510, "teeth", "", H, "start"); ln("M110 450H1010", INK, 5, H);
lesson((t) => {
  set(A, { o: show(0.1, "fold-0.3") }); set(tar, { d: P.path(f, 0, 10 * go("curve", 1.6), 240), o: 1 - 0.65 * show("ramp", "sum") }); const s1 = go("ramp:ramp", 0.9), s2 = go("ramp:down-0.3", 0.9), s3 = go("ramp:third", 0.9), early = t < at("sum") + 0.1, n = t > at("better:shorter") ? 24 : t > at("better:more") ? 12 : 6, pk = [2, 5, 8];
  const hat = (x, c, h) => Math.max(0, 1 - Math.abs(x - c) / h), h = 10 / 6; hats.forEach((e, i) => { const c = i * h, k = go(`sum:bumps+${(i * 0.15).toFixed(2)}`, 0.6); set(e, { d: k ? P.path((x) => k * f(c) * hat(x, c, h), Math.max(0, c - h), Math.min(10, c + h)) : "", o: 1 - go("better") }); });
  const pw = (x) => { let s = 0; for (let i = Math.floor((x * n) / 10); i <= Math.ceil((x * n) / 10); i++) s += f((i * 10) / n) * hat(x, (i * 10) / n, 10 / n); return Number.isInteger((x * n) / 10) ? f(x) : s; }; set(app, { d: early ? (s1 ? P.path((x) => Math.min(6, 1.3 * (rp(x - 2) * s1 - 2 * rp(x - 5) * s2 + rp(x - 8) * s3)), 0, 10, 300) : "") : P.path(pw, 0, 10, 480), o: early ? 1 - go("sum-0.3", 0.3) : go("sum:follow") }); $("np").textContent = n;
  set(B, { o: show("fold", "wide-0.3") }); const lv = t > at("again:eight-0.3") ? 4 : t > at("again:four-0.3") ? 3 : t > at("fold:two-0.3") ? 2 : 1, start = ["fold:tooth-0.6", "fold:two-0.3", "again:four-0.3", "again:eight-0.3"][lv - 1], k = go(start, 0.9); set(saw, { d: Q.path((x) => mix(lv > 1 ? ap(x, lv - 1) : x, ap(x, lv), k), 0, 1, 512), o: go("fold:fold") }); $("tt").textContent = 2 ** (lv - 1); $("tw").textContent = lv > 1 ? "teeth" : "tooth";
  set(W, { o: show("wide", "quiz-0.4") }); set(w1, { o: go("wide:single-0.2") }); set(w2, { o: go("wide:deep-0.2") }); set(H, { o: go("quiz", 0.4) }); tb.forEach(([e, v], i) => { set(e, { o: go(`quiz:layer+${(i * 0.4).toFixed(1)}`) }); if (i === 5) set(v, { text: t > at("answer") ? "512" : "?" }); });
});''')

# ---------------------------------------------------------------- 18.5
page("18.5-backpropagation-by-hand", "<span style='font-size:100px'>Backpropagation</span> by hand", "fwd-0.3",
 d(330,"eq","2 × 3 − 1 = 5","fwd:two#2","back-0.3") + d(470,"eq","(5 − 3)² = " + r("4"),"loss:squared","back-0.3") + d(330,"say","how fast does the loss grow?","back:fast","check-0.3")
 + d(560,"say","square: twice the number","square:twice","minus-0.2") + d(560,"say","minus: passes through","minus:passes","plus-0.2") + d(560,"say","plus: the same for both","plus:same","times-0.2") + d(560,"say","times: the other side","times:other","check-0.3")
 + d(330,"say","weight 3 → 2.99","check:smaller","cheap-0.3") + d(450,"say","loss 4 → 3.92","check:drops","cheap-0.3") + d(620,"eq",r("8") + " × 0.01 = 0.08","check:eight","cheap-0.3") + d(330,"say","one pass back, and every weight knows its share","cheap:share","quiz-0.4"),
 [(385,"say","gradient 5 arrives,<br>the other side is 3")], [(640,"eq","5 × 3 = " + r("15"),"answer")],
 "Forward for the answer, backward for the blame", "18.6 Backpropagation in matrix form", C + NET + r'''
const G = grp(), op = (x, y, s, p = G) => { add("circle", { cx: x, cy: y, r: 58, fill: "#fffdf7", stroke: INK, "stroke-width": 8 }, p); T(x, y + 27, s, "lg bare", p); }, wire = (q, p = G) => ln(q, "#8b887f", 8, p), src = (x, y, s, v, c) => { add("circle", { cx: x, cy: y, r: 62, fill: c }, G); const e = T(x, y + 24, v, "on lg", G); return [T(x, y + (y > 500 ? 128 : -86), s, "", G), e]; };
wire("M160 290L270 480M160 750L270 560M330 520H1010M480 760V580M690 760V580"); const ix = src(140, 250, "input", "2", BLUE), iw = src(140, 790, "weight", "3", RED), ib = src(480, 800, "bias", "−1", RED), it = src(690, 800, "target", "3", INK); op(290, 520, "×"); op(480, 520, "+"); op(690, 520, "−"); op(890, 520, "x²");
const val = [[385, "6"], [585, "5"], [790, "2"], [990, "4"]].map(([x, s]) => T(x, 480, s, "lg", G)), gr = [[790, 620, "4"], [585, 620, "4"], [385, 620, "4"], [560, 700, "4"], [250, 690, "8"]].map(([x, y, s]) => T(x, y, s, "lg red", G)), who = T(990, 620, "loss", "q", G), spot = add("circle", { r: 78, fill: "none", stroke: RED, "stroke-width": 9 }, G), l1 = T(560, 130, "back: gradients", "red", G);
const D = grp(), M = net([4, 5, 5, 2], [170, 430, 690, 950], D, 40, 165);
const H = grp(); wire("M230 330L520 500M230 750L520 580M580 540H1000", H); add("circle", { cx: 200, cy: 310, r: 80, fill: BLUE }, H); T(200, 338, "3", "on lg", H); add("circle", { cx: 200, cy: 770, r: 80, fill: RED }, H); T(200, 790, "weight", "on sm", H); op(550, 540, "×", H); const h5 = grp(H); T(850, 480, "5", "lg red", h5); add("path", { d: arrow(960, 610, 740, 610, 16), fill: RED }, h5); const hq = T(420, 800, "?", "lg red", H);
lesson((t) => {
  set(G, { o: show(0.1, "cheap-0.3") }); const small = go("check:smaller", 0.5) > 0.5; val.forEach((e, i) => set(e, { text: small ? ["5.98", "4.98", "1.98", "3.92"][i] : ["6", "5", "2", "4"][i], o: go(["fwd:six", "fwd:five", "loss:two", "loss:four"][i]) })); set(iw[1], { text: small ? "2.99" : "3", class: small ? "on" : "on lg" }); for (const e of val) e.style.fontSize = small ? "58px" : "";
  gr.forEach((e, i) => set(e, { o: go(["square:four", "minus:unchanged", "plus:same", "plus:four", "times:eight"][i]) * (1 - go("check", 0.4)) })); set(l1, { o: show("back:backward", "check") }); set(who, { o: go("loss:loss") }); const xs = [[890, 520], [690, 520], [480, 520], [290, 520]], j = t > at("times") ? 3 : t > at("plus") ? 2 : t > at("minus") ? 1 : 0, u = go(["square", "minus", "plus", "times"][j], 0.5), a = xs[Math.max(0, j - 1)], c = xs[j]; set(spot, { cx: mix(a[0], c[0], u), cy: 520, o: show("square", "check") });
  set(D, { o: show("cheap", "quiz-0.4") }); const w = track(4, ["cheap", 2.2, -0.6]); M.wires.forEach((q, k) => q.forEach((v) => v.forEach((e) => set(e, { stroke: k >= w ? RED : "#8b887f", "stroke-width": k >= w ? 7 : 5 }))));
  set(H, { o: go("quiz", 0.4) }); set(h5, { o: go("quiz:five") }); set(hq, { text: t > at("answer") ? "15" : "?", o: go("quiz:weight") });
});''')

# ---------------------------------------------------------------- 18.6
page("18.6-backpropagation-in-matrix-form", "<span style='font-size:100px'>Backpropagation</span> in matrix form", "mat-0.3",
 d(330,"eq","<i>z</i> = W <i>x</i>","mat:matrix","outer-0.3") + d(480,"say","forward: along a " + r("row"),"fwd:row","outer-0.3") + d(600,"say","backward: along a " + b("column"),"col:column","outer-0.3") + d(740,"eq","W<sup>T</sup> × blame","col:transpose","outer-0.3")
 + d(330,"say","one weight: " + r("blame") + " × " + b("input"),"outer:blame","bend-0.3") + d(330,"say","ReLU slope: 1 or 0","bend:slope","rules-0.3")
 + d(300,"say","1. the bend: " + g("× slope"),"rules:bend","shape-0.3") + d(420,"say","2. weights: " + r("blame") + " × " + b("input"),"rules:weights","shape-0.3") + d(620,"say","3. back: W<sup>T</sup> × " + r("blame"),"rules:layer","shape-0.3")
 + d(330,"say","same shape as the weights","shape:shape","batch-0.3") + d(330,"say","one column for each example","batch:stack","quiz-0.4"),
 [(385,"say","5 numbers in, 3 out.<br>How big is the gradient?")], [(640,"eq","3 × 5 = " + r("15"),"answer")],
 "Slope, input, transpose", "18.7 Build an autograd engine", C + NET + r'''
const A = grp(), M = net([2, 3], [250, 870], A, 58, 175, 290), Wv = [[2, 1], [0, 3], [1, -1]], xi = [T(250, 290 - 87 + 18, "1", "on", A), T(250, 290 + 87 + 18, "2", "on", A)], bl = [0, 1, 2].map((i) => T(985, 290 + (i - 1) * 175 + 22, ["3", "−1", "2"][i], "lg red", A));
const grid = (x, y, v, s, p, cls = "") => { const e = grp(p); return { e, c: v.map((q, i) => q.map((z, j) => [box(x + j * s, y + i * s, s - 10, s - 10, "#fffdf7", e, { rx: 12, stroke: INK, "stroke-width": 5 }), T(x + j * s + s / 2 - 5, y + i * s + s / 2 + 14, fix(z), "bare " + cls, e)])) }; }, W0 = grid(430, 610, Wv, 130, A); T(390, 820, "W", "lg", W0.e, "end");
const B = grp(), bx = [1, 2], bb = [3, -1, 2], tab = grid(420, 340, bb.map((a) => bx.map((c) => a * c)), 190, B, "lg"), hx = bx.map((v, j) => T(420 + j * 190 + 90, 290, v, "lg blue", B)), hb = bb.map((v, i) => T(350, 340 + i * 190 + 118, fix(v), "lg red", B)); T(505 + 95, 170, "input", "blue", B); T(260, 650, "blame", "red", B, "end");
const E = grp(), en = [0, 1, 2].map((i) => { const y = 230 + i * 300, e = grp(E); T(170, y + 26, fix(bb[i]), "lg red", e); T(330, y + 26, "×", "lg", e); add("circle", { cx: 520, cy: y, r: 88, fill: "#fffdf7", stroke: GOLD, "stroke-width": 9 }, e); T(520, y + 28, i === 1 ? "0" : "1", "lg bare shade", e); T(690, y + 26, "=", "lg", e); T(860, y + 26, i === 1 ? "0" : fix(bb[i]), "lg red", e); return e; }); T(520, 90, "slope", "shade", E);
const Sh = grp(), s1 = grid(130, 330, Wv, 140, Sh), s2 = grid(650, 330, bb.map((a) => bx.map((c) => a * c)), 140, Sh); T(265, 280, "W", "lg", Sh); T(785, 280, "gradient", "red", s2.e); T(265, 840, "3 × 2", "q", Sh); T(785, 840, "3 × 2", "red", s2.e);
const X = grp(), blank = (x, y, n, m, s, c) => { const e = grp(X); return Array.from({ length: m }, (_, j) => { const h = grp(e); for (let i = 0; i < n; i++) box(x + j * s, y + i * s, s - 8, s - 8, c, h, { rx: 8, "fill-opacity": 0.75 }); return h; }); }, bw = blank(110, 390, 3, 2, 84, GOLD), bxs = blank(312, 432, 2, 4, 84, BLUE), bz = blank(735, 408, 3, 4, 72, RED); T(190, 730, "W", "", X); T(478, 730, "examples", "blue", X); T(880, 730, "outputs", "red", X); T(692, 540, "=", "lg", X);
const H = grp(), hn = net([5, 3], [190, 520], H, 40, 165), hg = grid(640, 420, Array(3).fill(Array(5).fill(0)), 78, H); hg.c.flat().forEach(([, q]) => q.remove());
lesson((t) => {
  set(A, { o: Math.max(show(0.1, "table-0.3")) }); M.dots.forEach((q, k) => q.forEach((e, i) => set(e, { o: go(k ? `layer:three+${(i * 0.15).toFixed(2)}` : `layer:two+${(i * 0.2).toFixed(1)}`) }))); xi.forEach((e, i) => set(e, { o: go(`layer:two+${(i * 0.2).toFixed(1)}`) })); set(W0.e, { o: go("mat:matrix-0.3") }); bl.forEach((e) => set(e, { o: go("fwd:backward") }));
  const row = show("fwd:along-0.4", "fwd:backward-0.2"), cl = show("fwd:backward", "outer-0.2"), sg = go("outer:one-0.3"); M.wires[0].forEach((q, i) => q.forEach((e, j) => { const hot = sg ? (i === 0 && j === 1 ? sg : 0) : Math.max(i === 0 ? row : 0, j === 0 ? cl : 0), col = sg ? GOLD : i === 0 && row > 0.05 ? RED : BLUE; set(e, { o: go(`layer:wire+${((i + j) * 0.1).toFixed(1)}`), stroke: hot > 0.3 ? col : "#8b887f", "stroke-width": 5 + 8 * hot }); }));
  W0.c.forEach((q, i) => q.forEach(([e], j) => { const a = sg ? (i === 0 && j === 1 ? sg : 0) : Math.max(i === 0 ? row : 0, j === 0 ? cl : 0); set(e, { fill: a > 0.3 ? (sg ? "#f0d9a0" : row > 0.05 ? "#f3c9be" : "#c5d6ea") : "#fffdf7" }); }));
  set(B, { o: show("table", "bend-0.3") + show("rules", "shape-0.3") }); const all = t > at("rules-0.4"); tab.c.forEach((q, i) => q.forEach((v, j) => set(v[1], { o: all ? 1 : go(i ? `table:row+${((2 * i + j - 2) * 0.35).toFixed(2)}` : j ? "table:six" : "table:three#2") })));
  set(E, { o: show("bend", "rules-0.3") }); en.forEach((e, i) => set(e, { o: go(`bend:multiply+${(i * 0.4).toFixed(1)}`) })); set(Sh, { o: show("shape", "batch-0.3") }); set(s2.e, { o: go("shape:gradient") });
  set(X, { o: show("batch", "quiz-0.4") }); [bxs, bz].forEach((q, k) => q.forEach((e, i) => set(e, { o: go(`batch:stack+${(i * 0.35 + k * 0.15).toFixed(2)}`) })));
  set(H, { o: go("quiz", 0.4) }); hg.c.flat().forEach(([e], i) => set(e, { fill: RED, stroke: "none", o: go(`answer+${(i * 0.05).toFixed(2)}`, 0.3) }));
});''')

# ---------------------------------------------------------------- 18.7
CODE = [("make-0.2",150,"def mul(a, b):"),("make-0.2",220,"  out = Value(a.v * b.v, [a, b])"),("rule",290,"  def back():"),("rule:times-0.2",360,"    a.grad <tspan class='red'>+=</tspan> b.v * out.grad"),("rule:times-0.2",430,"    b.grad <tspan class='red'>+=</tspan> a.v * out.grad"),("rule",500,"  out.back = back"),("make-0.2",570,"  return out")]
LOOP = ["for step in range(100):","  loss = error(model, data)","  backward(loss)","  for p in weights:","    p.v -= 0.01 * p.grad","    p.grad = 0"]
page("18.7-build-an-autograd-engine", "Build an autograd engine", "value-0.3",
 d(330,"say","a number that remembers","value:remembers","rule-0.3") + d(590,"say","its parents build a " + g("graph"),"make:graph","rule-0.3") + d(330,"say","each operation knows its rule","rule:rule","add-0.3") + d(330,"say","used twice:<br>" + r("add") + " the gradients","add:add","order-0.3")
 + d(330,"say","from the end to the start","order:end","train-0.3") + d(560,"say","start with " + r("1") + ", then call each rule","run:one","train-0.3") + d(330,"say","compute, go back, step","train:compute","quiz-0.4") + d(560,"say","PyTorch: the same idea, bigger","ml:same","quiz-0.4"),
 [(385,"say","a × a + a, with a = 3.<br>Gradient of a?")], [(640,"eq","3 + 3 + 1 = " + r("7"),"answer")],
 "Remember your parents, and pass the blame back", "19.1 Vanishing and exploding gradients", C + r'''
const card = (x, y, n, v, c, p, w = 170) => { const e = grp(p); box(x - w / 2, y - 62, w, 124, "#fffdf7", e, { rx: 16, stroke: c, "stroke-width": 8 }); T(x, y + 26, v, "lg bare", e); if (n) T(x - w / 2 + 6, y - 78, n, "sm q", e, "start"); return e; };
const V0 = grp(), big = grp(V0); box(180, 260, 760, 560, "#fffdf7", big, { rx: 30, stroke: INK, "stroke-width": 9 }); const vr = [["value", "6", ""], ["gradient", "0", "red"], ["made from", "a, b", "shade"]].map(([a, c, k], i) => { const e = grp(V0); T(230, 400 + i * 170, a, "q bare", e, "start"); T(890, 410 + i * 170, c, "lg bare " + k, e, "end"); return e; });
// a = 2, b = 3, (a b + c) d with c = 1 and d = 2.
const G = grp(), nd = { a: [190, 230, "a", "2", BLUE], b: [190, 560, "b", "3", BLUE], m: [480, 395, "", "6", INK], c: [480, 720, "c", "1", BLUE], s: [730, 540, "", "7", INK], d: [730, 860, "d", "2", BLUE], o: [935, 700, "", "14", INK] }, ed = [["a", "m", "×"], ["b", "m", ""], ["m", "s", "+"], ["c", "s", ""], ["s", "o", "×"], ["d", "o", ""]].map(([p, q]) => [ln(`M${nd[p][0]} ${nd[p][1]}L${nd[q][0]} ${nd[q][1]}`, "#8b887f", 8, G), p, q]), nc = Object.entries(nd).map(([k, [x, y, n, v, c]]) => [k, card(x, y, n, v, c, G, 150)]), ops = [T(480, 310, "×", "", G), T(730, 455, "+", "", G), T(935, 615, "×", "", G)];
const ord = ["o", "s", "d", "m", "c", "a", "b"], gv = { o: "1", s: "2", d: "7", m: "2", c: "2", a: "6", b: "4" }, no = ord.map((k, i) => { const e = grp(G), [x, y] = nd[k]; add("circle", { cx: x + 74, cy: y - 62, r: 32, fill: GOLD }, e); T(x + 74, y - 46, i + 1, "sm bare", e); return e; }), ng = ord.map((k) => T(nd[k][0], nd[k][1] + 122, gv[k], "red", G));
const twice = (x1, x2, v, l, gl) => { const e = grp(); return e; }, U = grp(); ln("M220 540C330 380 420 300 560 300M220 540C330 700 420 780 560 780M560 300L880 540M560 780L880 540", "#8b887f", 8, U); card(200, 540, "a", "3", BLUE, U); card(560, 300, "", "× 2", INK, U); card(560, 780, "", "× 4", INK, U); card(890, 540, "", "+", INK, U); const ug = [T(330, 370, "2", "lg red", U), T(330, 780, "4", "lg red", U), T(200, 860, "2 + 4 = 6", "red", U)];
const L1 = grp(), Q = plane({ x: [0, 10], y: [0, 5], step: [2, 1], box: [130, 590, 860, 380], parent: L1 }), lc = ln("", RED, 12, L1); T(150, 570, "loss", "red", L1, "start");
const H = grp(); ln("M200 540C300 380 380 330 480 360M200 540C300 600 380 520 480 400M480 380L830 540M200 540C340 820 600 800 830 560", "#8b887f", 8, H); card(200, 540, "a", "3", BLUE, H); card(500, 380, "", "×", INK, H); card(850, 540, "", "+", INK, H); const hg = [T(300, 330, "3", "lg red", H), T(410, 590, "3", "lg red", H), T(560, 840, "1", "lg red", H)], hq = T(200, 720, "?", "lg red", H);
lesson((t) => {
  set(V0, { o: show(0.1, "make-0.3") }); set(big, { o: go(0.6) }); vr.forEach((e, i) => set(e, { o: go(["value:value", "value:gradient", "value:numbers"][i]) }));
  set(G, { o: show("make", "rule-0.3") + show("order", "train-0.3") }); const early = t < at("rule"), gm = (i) => (early ? go(i < 3 ? `make:multiply+${(i * 0.3).toFixed(1)}` : `make:graph+${((i - 3) * 0.2).toFixed(1)}`) : 1); nc.forEach(([, e], i) => set(e, { o: gm(i) })); ed.forEach(([e], i) => set(e, { o: gm(i + 1) })); ops.forEach((e, i) => set(e, { o: gm(2 * i + 2) })); no.forEach((e, i) => set(e, { o: go(`order:sort+${(i * 0.3).toFixed(1)}`) })); ng.forEach((e, i) => set(e, { o: go(i ? `run:calls+${((i - 1) * 0.45).toFixed(2)}` : "run:one") }));
  set(U, { o: show("add", "order-0.3") }); ug.forEach((e, i) => set(e, { o: go(["add:two", "add:two+0.5", "add:add"][i]) })); set(L1, { o: show("train", "quiz-0.4") }); set(lc, { d: Q.path((x) => 0.35 + 4.2 * Math.exp(-0.55 * x) + 0.12 * Math.sin(5 * x) * Math.exp(-0.2 * x), 0, 10 * go("train:compute", 4)) });
  set(H, { o: go("quiz", 0.4) }); hg.forEach((e, i) => set(e, { o: go(`answer+${(0.4 + i * 0.7).toFixed(1)}`) })); set(hq, { text: t > at("answer") ? "7" : "?", o: go("quiz:gradient") });
});''', svg="".join(code(y, s, "rule-0.2" if i != "rule:times-0.2" else i, "add-0.3") for i, y, s in CODE) + "".join(code(130 + 70 * k, s, "train:loop", "quiz-0.4") for k, s in enumerate(LOOP)))
