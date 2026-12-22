"""Module 19, Training deep networks: words and pictures of its nine lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

UDL = "Simon Prince, Understanding Deep Learning (free): https://udlbook.github.io/udlbook/"
_script = script
SAY = {"RMS": "R M S", "K-FAC": "K fack", "μP": "mew P"}


def script(slug, **k):
    """As in build.py, but the captions show the short form of what the voice reads out."""
    _script(slug, **k)
    p = ROOT / slug / "script.json"
    o = json.loads(p.read_text())
    for x in o["lines"]:
        t = x["text"]
        for short, spoken in SAY.items():
            t = t.replace(spoken, short)
        if t != x["text"]:
            x["say"], x["text"] = x["text"], t
    p.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")


script("19.1-vanishing-exploding-gradients", title="Vanishing and exploding gradients", yt="Vanishing and Exploding Gradients, Visually | ML Math 19.1",
 about="To train a deep network, a signal has to travel back through every layer. Each layer multiplies it. This lesson shows why that makes the signal fade to nothing or blow up, why the old sigmoid made it worse, and what people do about it.",
 learn=["Why the backward signal is a long product", "How 0.8 and 1.2 end up worlds apart after twenty layers", "Why the sigmoid makes gradients vanish", "What the ReLU changes", "Gradient clipping"],
 refs=[GBC + " (sections 8.2.5 and 10.7)", UDL + " (chapter 7)", "Pascanu, Mikolov and Bengio, On the difficulty of training recurrent neural networks: https://arxiv.org/abs/1211.5063"], tags=["vanishing gradients", "exploding gradients", "gradient clipping", "relu", "deep learning"],
 lines=[
 ("chain","A deep network is a long chain of layers. To learn, a signal has to travel back, from the last layer to the first.",.8,"A long way back"),
 ("times","And every layer multiplies it by something. That is the chain rule.",.9),
 ("fade","Say each layer multiplies by nought point eight. After twenty layers, about one percent is left. The first layers barely learn.",1.1,"It vanishes"),
 ("blow","Now say one point two. After twenty layers, it is thirty eight times bigger. The step is so large that training falls apart.",1.1,"It explodes"),
 ("edge","A small change in one number, repeated twenty times. That is the whole problem.",.9),
 ("sig","Old networks used this curve, the sigmoid. Its steepest slope is one quarter. So each one shrinks the signal at least four times.",1.1,"The sigmoid makes it worse"),
 ("ten","Ten of them, and less than one millionth can get through.",1),
 ("relu","This bend is the ReLU. Where it is on, its slope is exactly one. The signal passes through untouched.",1.1,"What helps"),
 ("clip","And for signals that explode, there is a simple trick. If the arrow is too long, shorten it, and keep its direction. That is gradient clipping.",1.1),
 ("ml","The real cures are in the next lessons. Better starting weights, normalisation, and shortcuts between layers.",.9,"What comes next"),
 ("quiz","Your turn. Each layer halves the signal. About how much is left after ten layers?",4.5,"Your turn"),
 ("answer","About one thousandth.",.9),
 ("end","A deep network multiplies again and again. Keep every factor close to one.",1)])
script("19.2-initialisation", title="Initialisation", yt="How to Start a Neural Network: Xavier and He Initialization | ML Math 19.2",
 about="Before a network learns anything, its weights are random numbers. How big should they be? This lesson sends a signal through a deep network, sees it die or blow up, and works out the right size from one small rule about variance.",
 learn=["Why all-zero weights cannot work", "How the size of the weights decides if a signal survives", "The rule: spreads of independent terms add up", "Xavier initialisation, one over n", "He initialisation, two over n, for ReLU"],
 refs=["Glorot and Bengio, Understanding the difficulty of training deep feedforward neural networks: https://proceedings.mlr.press/v9/glorot10a.html", "He et al., Delving Deep into Rectifiers: https://arxiv.org/abs/1502.01852", UDL + " (chapter 7)"], tags=["weight initialization", "xavier initialization", "he initialization", "kaiming", "variance"],
 lines=[
 ("start","Before a network learns, its weights need a first value. What should it be?",.7,"The first weights"),
 ("zero","Not all zero. Then every unit in a layer does the same thing, and learns the same thing, forever.",1),
 ("rand","So make them random. But how big? Watch the spread of a signal, as it passes through ten layers.",.9,"How big?"),
 ("small","Too small, and it shrinks to nothing.",1),
 ("large","Too big, and it blows up.",1),
 ("right","Just right, and it keeps its spread all the way down.",1.1),
 ("unit","Here is how to find that size. One unit adds up n inputs, each times a random weight.",.9,"Work it out"),
 ("add","When you add independent things, their variances add. So the output variance is n, times the variance of a weight, times the input variance.",1.2),
 ("solve","We want it to stay the same. So the variance of a weight must be one over n. More inputs, smaller weights.",1.2),
 ("xavier","Xavier initialisation does this, but looks at the way back as well. It uses the average of the inputs and the outputs.",1.1,"Xavier and He"),
 ("relu","The ReLU sets half of the values to zero. Half the signal is lost. So double the variance. Two over n. That is He initialisation.",1.2),
 ("quiz","Your turn. A ReLU layer has two hundred inputs. What should the variance of its weights be?",4.5,"Your turn"),
 ("answer","Two over two hundred. One hundredth.",.9),
 ("end","Pick the size of the first weights so that the signal keeps its spread.",1)])
script("19.3-normalisation", title="Batch, layer and RMS normalisation", yt="Batch Norm, Layer Norm, RMS Norm: What Is the Difference? | ML Math 19.3",
 about="Numbers inside a network drift as it learns. Normalisation pulls them back to a standard size at every layer. This lesson does it by hand on four numbers, then shows on one table how batch, layer and RMS normalisation differ.",
 learn=["Centre, then scale: normalisation by hand", "Batch normalisation goes across the examples", "Layer normalisation goes across the features", "RMS normalisation skips the centring", "Which one is used where, and why"],
 refs=["Ioffe and Szegedy, Batch Normalization: https://arxiv.org/abs/1502.03167", "Ba, Kiros and Hinton, Layer Normalization: https://arxiv.org/abs/1607.06450", "Zhang and Sennrich, Root Mean Square Layer Normalization: https://arxiv.org/abs/1910.07467", UDL + " (chapter 11)"], tags=["batch normalization", "layer normalization", "rmsnorm", "transformers", "deep learning"],
 lines=[
 ("drift","As a network learns, the numbers inside it drift. They slide off to one side, or spread out.",.8,"Numbers that drift"),
 ("fix","So after each layer, pull them back to a standard shape. That is normalisation.",.9),
 ("four","Do it by hand. Two, two, six, six. Their mean is four. Subtract it.",.9,"By hand"),
 ("div","Now the spread is two. Divide by it. Minus one, minus one, one, one. Mean zero, spread one.",1.1),
 ("learn","Then the network may stretch and shift the result, with two numbers that it learns. So nothing is lost.",1),
 ("grid","But which numbers go together? Picture a table. One row for each example, and one column for each feature.",.9,"Which numbers together?"),
 ("batch","Batch normalisation takes a column. One feature, across all the examples in the batch. It works well for images.",1.1),
 ("trouble","But now each example depends on the others. With a small batch, the average gets shaky.",1),
 ("layer","Layer normalisation takes a row. One example, across its own features. The batch does not matter at all.",1.1),
 ("rms","R M S normalisation is simpler still. It skips the mean, and only divides by the typical size.",1,"RMS normalisation"),
 ("num","For one and seven, the mean of the squares is twenty five. The root is five. So you get nought point two, and one point four.",1.2),
 ("ml","Most large language models today use layer or R M S normalisation.",.9,"Why ML cares"),
 ("quiz","Your turn. Normalise one and three. Mean two, spread one. What do you get?",4,"Your turn"),
 ("answer","Minus one, and one.",.9),
 ("end","Columns for batch, rows for layer, and R M S just fixes the size.",1)])
script("19.4-residual-connections", title="Residual connections", yt="Residual Connections: The Shortcut That Made Networks Deep | ML Math 19.4",
 about="Stack more layers and a plain network can get worse, even on its own training data. One small change fixed that: add the input back at the end of every block. This lesson shows what the shortcut does to the output, to the gradient, and to the number of paths through the network.",
 learn=["Why very deep plain networks did worse", "Output equals input plus a small change", "Why the gradient always keeps a one", "A residual network as many paths of different lengths", "Where shortcuts are used today"],
 refs=["He et al., Deep Residual Learning for Image Recognition: https://arxiv.org/abs/1512.03385", "Veit, Wilber and Belongie, Residual Networks Behave Like Ensembles of Relatively Shallow Networks: https://arxiv.org/abs/1605.06431", UDL + " (chapter 11)"], tags=["residual connections", "resnet", "skip connections", "deep learning", "gradients"],
 lines=[
 ("deep","More layers should help. But in twenty fifteen, researchers saw something strange.",.7,"Deeper was worse"),
 ("worse","A plain network with fifty six layers did worse than one with twenty. Even on the data it was trained on.",1.1),
 ("odd","That is odd. The extra layers could just copy their input, and do no harm. But copying turned out to be hard to learn.",1.1),
 ("add","So give them a shortcut. Carry the input around the block, and add it back at the end.",1,"The shortcut"),
 ("change","Now a block only has to learn the change. If there is nothing to change, it can output zero.",1.1),
 ("back","Look at the way back. The slope of x, plus f of x, is one, plus the slope of f.",.9,"The gradient keeps a one"),
 ("one","Say the slope of f is nought point one. Without the shortcut, ten blocks leave almost nothing. With it, the signal is still there.",1.2),
 ("paths","There is another way to see it. At each block, a signal can go through, or go around.",.9,"Many paths"),
 ("eight","Three blocks, two choices each. That is eight paths. Some are long, some are short, and one goes straight through.",1.2),
 ("ml","With shortcuts, networks went past a hundred layers. Every modern language model uses them too.",1,"Why ML cares"),
 ("quiz","Your turn. A network has four blocks, each with a shortcut. How many paths are there?",4,"Your turn"),
 ("answer","Two, times two, times two, times two. Sixteen.",.9),
 ("end","Do not learn the whole output. Learn what to add to the input.",1)])
script("19.5-dropout-weight-decay-augmentation", title="Dropout, weight decay and data augmentation", yt="Stop Overfitting: Dropout, Weight Decay, Augmentation | ML Math 19.5",
 about="A big network can memorise its training data. This lesson shows three simple habits that push it to learn something more useful: switch units off at random, shrink the weights a little at every step, and show the same picture in many ways.",
 learn=["What overfitting looks like while you train", "How dropout works, and why it rescales", "What weight decay does to a weight that is not needed", "Data augmentation, and when it goes wrong", "Why the three are used together"],
 refs=["Srivastava et al., Dropout: https://jmlr.org/papers/v15/srivastava14a.html", "Loshchilov and Hutter, Decoupled Weight Decay Regularization: https://arxiv.org/abs/1711.05101", GBC + " (chapter 7)", UDL + " (chapter 9)"], tags=["dropout", "weight decay", "data augmentation", "regularization", "overfitting"],
 lines=[
 ("gap","Training error keeps falling. But on new data, the error turns, and climbs. The network has started to memorise.",.9,"Memorising"),
 ("three","Here are three habits that fight this.",.7),
 ("drop","One. Dropout. At every training step, switch off some units at random. Next step, a different set.",1,"Dropout"),
 ("rely","No unit can lean on one particular friend. So each has to be useful on its own.",1),
 ("scale","If half are off, double the ones that stay, so that the total is the same on average. When training is over, all units are on.",1.1),
 ("decay","Two. Weight decay. At each step, shrink every weight a little. Say, by one percent.",.9,"Weight decay"),
 ("keep","If the data keeps pushing a weight, it survives. If nothing does, then after a hundred steps, only a little over a third of it is left.",1.2),
 ("aug","Three. Augmentation. Take a picture, and flip it, shift it, zoom in. It is still a cat. More data, for free.",1.1,"Data augmentation"),
 ("care","But take care. Turn a six upside down, and it becomes a nine. Only use changes that keep the answer the same.",1.1),
 ("ml","These add up, so people use them together. How much of each is found by trying.",.9,"Why ML cares"),
 ("quiz","Your turn. A layer has one thousand units, and dropout switches off a fifth of them. How many are on, on average?",4.5,"Your turn"),
 ("answer","Eight hundred.",.9),
 ("end","Make memorising hard, and the network has to learn the pattern.",1)])
script("19.6-learning-rate-schedules", title="Learning-rate schedules and warmup", yt="Learning Rate Schedules and Warmup, Visually | ML Math 19.6",
 about="Big steps get you close fast, but they never settle. Small steps settle, but take forever. This lesson shows why the step size should change while you train, draws the common schedules, and explains why training often starts with a gentle warmup.",
 learn=["What goes wrong with one fixed step size", "Step decay and cosine decay", "Why noise stops big steps from settling", "Why warmup helps at the start", "How to read a schedule"],
 refs=["Loshchilov and Hutter, SGDR (cosine schedule): https://arxiv.org/abs/1608.03983", "Goyal et al., Accurate, Large Minibatch SGD (warmup): https://arxiv.org/abs/1706.02677", "PyTorch, How to adjust the learning rate: https://pytorch.org/docs/stable/optim.html"], tags=["learning rate schedule", "warmup", "cosine decay", "sgd", "training neural networks"],
 lines=[
 ("bowl","We want the bottom of this bowl. Each step is guided by a small batch of data, so it is a little noisy.",.8,"One step size is not enough"),
 ("big","Big steps get close quickly. But then they keep jumping around, and never settle.",1.1),
 ("tiny","Small steps are calm. But after the same number of steps, they are still far away.",1.1),
 ("both","So use both. Start big, and get smaller. That plan is called a schedule.",1.1,"Change it as you go"),
 ("step","The simplest one goes down in stairs. Every so often, divide the step size by ten.",1,"Two schedules"),
 ("cos","Another follows half a cosine wave. High for a while, then down, then flat near zero.",1.1),
 ("early","But the very start is a special moment. The weights are random, and the first gradients can be huge and misleading.",1,"Warmup"),
 ("warm","So begin with tiny steps, and grow them to full size. That is warmup.",1),
 ("full","Put the two together. Warm up, then follow the cosine down. Many large language models have been trained this way.",1.1,"The usual shape"),
 ("ml","If you can tune only one setting, tune the step size. Few others matter as much.",1,"Why ML cares"),
 ("quiz","Your turn. A cosine schedule falls from nought point one to zero. How big is the step halfway through?",4.5,"Your turn"),
 ("answer","Half of the top. Nought point nought five.",.9),
 ("end","Warm up, go fast, then slow down to land.",1)])
script("19.7-loss-landscape", title="The loss landscape", yt="The Loss Landscape: Saddles, Flat Minima, Edge of Stability | ML Math 19.7",
 about="Training is a walk downhill in a space with millions of directions. What does that land look like? This lesson looks at saddles, at sharp and flat valleys, and at the strange place where training likes to stay: the edge of stability.",
 learn=["Why saddles are far more common than traps", "What sharp and flat minima are", "Why flat may be better, and why to be careful with that idea", "Why curvature limits the step size", "What the edge of stability is"],
 refs=["Dauphin et al., Identifying and attacking the saddle point problem: https://arxiv.org/abs/1406.2572", "Keskar et al., On Large-Batch Training (sharp minima): https://arxiv.org/abs/1609.04836", "Dinh et al., Sharp Minima Can Generalize for Deep Nets: https://arxiv.org/abs/1703.04933", "Cohen et al., Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability: https://arxiv.org/abs/2103.00065"], tags=["loss landscape", "saddle point", "flat minima", "edge of stability", "sharpness"],
 lines=[
 ("walk","Training is a walk downhill. People used to fear getting stuck in a bad valley.",.8,"Where can you get stuck?"),
 ("trap","But for a real trap, the ground must rise in every direction. And a network has millions of directions.",1),
 ("saddle","Far more often, it rises one way, and falls another. That is a saddle.",1.1,"Saddles"),
 ("escape","On a saddle, the ground is nearly flat, so you slow down. But there is a way out.",1.1),
 ("flat","Now compare two valleys. One is sharp, one is flat. On the training data, they are equally low.",.9,"Sharp and flat"),
 ("shift","New data moves the land a little. In the sharp valley the loss jumps. In the flat one, it hardly changes.",1.2),
 ("care","It is a useful picture, but not a law. Rescaling the weights can make the same network look sharp or flat.",1),
 ("bounce","Sharpness also limits your step. In a valley that is too sharp, each step lands higher up the other side.",1.1,"How sharp is too sharp?"),
 ("limit","The limit is two, divided by the step size. Curve more than that, and you bounce out.",1.1),
 ("edge","With full batches, something odd happens. The valley gets sharper and sharper, until it reaches that limit. And there it stays.",1.1,"The edge of stability"),
 ("quiz","Your turn. Your step size is nought point one. How much curvature can it take?",4.5,"Your turn"),
 ("answer","Two, divided by nought point one. Twenty.",.9),
 ("end","Saddles slow you down, and your step size decides how sharp a valley you can enter.",1)])
script("19.8-second-order-optimisers", title="Second-order and matrix-aware optimisers", yt="Beyond Adam: Natural Gradient, K-FAC, Shampoo, Muon | ML Math 19.8",
 about="Plain gradient descent zigzags through a narrow valley. If you know how the ground curves, you can walk straight to the bottom. This lesson shows why that is too expensive for big networks, and how K-FAC, Shampoo and Muon get part of the benefit for much less.",
 learn=["Why gradient descent zigzags", "Newton's idea: divide by the curvature", "Why the full table of curvature is far too big", "The natural gradient: measure steps by what the model predicts", "How K-FAC, Shampoo and Muon use the shape of the weight matrix"],
 refs=["James Martens, New insights and perspectives on the natural gradient method: https://arxiv.org/abs/1412.1193", "Martens and Grosse, K-FAC: https://arxiv.org/abs/1503.05671", "Gupta, Koren and Singer, Shampoo: https://arxiv.org/abs/1802.09568", "Keller Jordan et al., Muon: https://kellerjordan.github.io/posts/muon/"], tags=["second order optimization", "natural gradient", "k-fac", "shampoo optimizer", "muon optimizer"],
 lines=[
 ("zig","This valley is steep one way, and gentle the other. Gradient descent zigzags. Fast across, slow along.",.9,"The zigzag"),
 ("newton","Now use the curvature. In each direction, divide the slope by how much the ground bends. One step, and you are there.",1.2,"Divide by the curvature"),
 ("table","The catch is the size. Curvature is a table with a row and a column for every weight.",.9,"The catch"),
 ("million","One layer with a million weights needs a table of a million million numbers.",1.1),
 ("natural","A close cousin is the natural gradient. It measures a step by how much the predictions change, not the weights.",1.1,"The natural gradient"),
 ("shape","To make this cheap, remember that the weights of a layer are a matrix. It has an input side, and an output side.",1,"Use the shape"),
 ("kfac","K fack keeps one small table for each side, in place of the giant one. For our layer, two million numbers, not a million million.",1.2),
 ("shampoo","Shampoo also keeps two small tables. It builds them by adding up past gradients.",1),
 ("muon","Muon keeps no table at all. A gradient often has a few strong directions, and many weak ones.",1,"Muon"),
 ("equal","Muon makes them all the same strength. So the weak directions get to learn as well.",1.2),
 ("ml","Muon is new, and it has already trained some very large language models.",.9,"Why ML cares"),
 ("quiz","Your turn. In one direction, the slope is six, and the curvature is three. How long is Newton’s step?",4.5,"Your turn"),
 ("answer","Six over three. Two.",.9),
 ("end","Know the shape of the ground, and you can take a better step.",1)])
script("19.9-scaling-rules", title="Scaling rules", yt="Scaling Rules: Batch Size, Width and μP | ML Math 19.9",
 about="You found good settings for a small run. Now you want a bigger batch, or a wider network. Do the settings still work? This lesson covers the two rules people use most: raise the step size with the batch, and scale each layer the right way so that settings tuned on a small network carry over.",
 learn=["Why a bigger batch gives a steadier arrow", "The linear scaling rule for the step size", "Where a bigger batch stops helping", "Why the best step size moves when a network gets wider", "What μP does about it"],
 refs=["Goyal et al., Accurate, Large Minibatch SGD: https://arxiv.org/abs/1706.02677", "McCandlish et al., An Empirical Model of Large-Batch Training: https://arxiv.org/abs/1812.06162", "Yang et al., Tensor Programs V (μP): https://arxiv.org/abs/2203.03466"], tags=["batch size", "learning rate scaling", "mup", "hyperparameter transfer", "large scale training"],
 lines=[
 ("grow","Your settings work on a small run. Now you go bigger. Which settings have to change?",.7,"Going bigger"),
 ("noise","Start with the batch. Each example points a slightly different way. The batch takes the average.",1,"Batch size"),
 ("four","Use four times as many examples, and the noise in that average halves.",1.1),
 ("trust","A steadier arrow can carry a bigger step. So here is a common rule. Double the batch, double the step size.",1.1,"The linear rule"),
 ("why","Why? One step on a double batch covers the same ground as two small steps.",1.1),
 ("limit","But it does not last forever. Once the arrow is steady enough, more examples are just wasted work.",1.1),
 ("width","Next, make the network wider. In the usual setup, the best step size moves. Wider networks need smaller steps.",1.1,"Width"),
 ("cost","So you would have to search again on the big network. And that is where every try is expensive.",1),
 ("mup","The fix is called mew P. It scales the first weights and the step size of each layer with its width.",1.1,"μP"),
 ("same","Now the best step size stays in nearly the same place, at every width.",1.1),
 ("ml","So tune on a small network, where it is cheap, and copy the settings to the giant one.",1,"Why ML cares"),
 ("quiz","Your turn. Batch two hundred and fifty six, step size nought point one. You go to a batch of one thousand and twenty four. What step size does the rule give?",5,"Your turn"),
 ("answer","Four times the batch, four times the step. Nought point four.",.9),
 ("end","Scale the step with the batch, and scale each layer with its width.",1)])

r = lambda s: f"<span class='red'>{s}</span>"
b = lambda s: f"<span class='blue'>{s}</span>"
g = lambda s: f"<span class='shade'>{s}</span>"
Q = "quiz-0.4"

PRE = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PAPER = "#f4efe4", RULE = "#d9d1c0", TR = "#eab4a6", TB = "#adc3dd", TG = "#f3d595", GREY = "#8b8a86", WHITE = "#fffdf7", SAND = "#e9e2d2";
const mid = (x, y, text, cls = "", parent = "art") => add("text", { x, y, text, class: cls, "text-anchor": "middle" }, parent), sum = (a) => a.reduce((s, v) => s + v, 0), seq = (n, f) => Array.from({ length: n }, (_, i) => f(i));
// Random numbers that are the same every time.
const uni = (i, s = 0) => { let h = (i * 374761393 + s * 668265263 + 1274126177) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); h = Math.imul(h ^ (h >>> 15), 2246822519); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const nrm = (i, s = 0) => Math.sqrt(-2 * Math.log(uni(i, s) + 1e-12)) * Math.cos(6.283185307 * uni(i, s + 7919)), bell = (x, m = 0, s = 1) => Math.exp(-((x - m) ** 2) / 2 / s / s);
const area = (P, f, a, b, n = 160) => { let d = `M${P.X(a)} ${P.Y(0)}`; for (let i = 0; i <= n; i++) { const x = a + ((b - a) * i) / n; d += `L${P.X(x).toFixed(1)} ${P.Y(f(x)).toFixed(1)}`; } return d + `L${P.X(b)} ${P.Y(0)}Z`; };
const col = (a, b, s) => { const h = (c, i) => parseInt(c.slice(1 + 2 * i, 3 + 2 * i), 16); return `rgb(${[0, 1, 2].map((i) => Math.round(h(a, i) + (h(b, i) - h(a, i)) * clamp(s))).join(",")})`; };
let count = 0;
const clip = (parent, [x, y, w, h]) => { const id = "clip" + count++; add("rect", { x, y, width: w, height: h }, add("clipPath", { id }, parent)); return add("g", { "clip-path": `url(#${id})` }, parent); };
const curve = (parent, stroke, w = 12, more = {}) => add("path", { fill: "none", stroke, "stroke-width": w, "stroke-linejoin": "round", "stroke-linecap": "round", ...more }, parent), dash = { "stroke-dasharray": "16 13" };
const dot = (parent, x, y, r, fill, more = {}) => add("circle", { cx: x, cy: y, r, fill, ...more }, parent), box = (parent, x, y, w, h, fill, rx = 10, more = {}) => add("rect", { x, y, width: w, height: h, fill, rx, ...more }, parent);
const pathOf = (pts) => pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join("");
// Bars for a signal that starts at 1 on the right and is multiplied by f at every layer on its way to the left.
const chain = (parent, n, fill = RED, base = 930, top = 780) => { const w = 930 / n, bs = seq(n, (i) => { box(parent, 95 + i * w + 4, base, w - 8, 34, SAND, 6); return box(parent, 95 + i * w + 4, base, w - 8, 0, fill, 4); }); return (f, upto = n) => { const mx = Math.max(1.6, f ** n); bs.forEach((e, i) => { const k = n - i, h = Math.max(2, (top * f ** k) / mx); set(e, { y: base - 8 - h, height: h, o: clamp(upto - k + 1) }); }); }; };
// Layers of units with lines between them.
const net = (parent, sizes, [x, y, w, h], rad = 30, fill = BLUE) => { const at2 = sizes.map((n, l) => seq(n, (i) => [x + (w * l) / (sizes.length - 1), y + (h * (i + 0.5)) / n])), lines = sizes.slice(1).map((n, l) => seq(sizes[l], (i) => seq(n, (j) => add("line", { x1: at2[l][i][0], y1: at2[l][i][1], x2: at2[l + 1][j][0], y2: at2[l + 1][j][1], stroke: GREY, "stroke-width": 4 }, parent)))), units = at2.map((a) => a.map(([p, q]) => dot(parent, p, q, rad, fill))); return { at2, lines, units }; };
'''


def lesson(slug, title, first, side, quiz, answer, end, nxt, js):
    page(slug, title, first, side, quiz, answer, end, nxt, PRE + js)


# ---------------------------------------------------------------- 19.1
lesson("19.1-vanishing-exploding-gradients", "Vanishing and exploding gradients", "times-0.3",
 d(330,"say","each layer multiplies the signal","times","fade-0.3") + d(330,"mid q","× <span id='ff'></span> at every layer","fade","sig-0.3") + d(400,"eq","after 20: <span id='fl' class='red'></span>","fade:twenty-0.3","sig-0.3")
 + d(330,"mid q","slope","sig:sigmoid-0.3","ten-0.3") + d(400,"eq","<span id='sl' class='shade'></span>","sig:sigmoid-0.3","ten-0.3") + d(560,"say","at most ¼","sig:quarter-0.3","ten-0.3")
 + d(330,"say","¼, ten times over","ten","relu-0.3") + d(480,"eq",r("0.000001"),"ten:millionth-0.4","relu-0.3") + d(330,"say","ReLU: slope 1<br>where it is on","relu","clip-0.3") + d(330,"say","too long? Shorten it,<br>keep the direction","clip","ml-0.3")
 + d(330,"say","better first weights","ml",Q) + d(430,"say","normalisation","ml:normalisation",Q) + d(530,"say","shortcuts","ml:shortcuts",Q),
 [(385,"say","Each layer: × ½")], [(640,"eq","½<sup>10</sup> ≈ "+r("1/1000"),"answer")],
 "Keep every factor close to one", "19.2 Initialisation", r'''
const A = add("g", {}), bars = chain(A, 20), fl = mid(150, 1010, "first layer", "sm q", A), ll = mid(950, 1010, "last layer", "sm q", A), run = add("path", { fill: GOLD }, A);
const S = add("g", {}), P = plane({ x: [-6, 6], y: [-0.1, 1.1], step: [2, 0.5], parent: S }), sg = (x) => 1 / (1 + Math.exp(-x)); curve(S, RED, 14).setAttribute("d", P.path(sg, -6, 6)); const tan = curve(S, GOLD, 9), td = dot(S, 0, 0, 24, INK);
const T = add("g", {}), tb = chain(T, 10);
const U = add("g", {}), K = plane({ x: [-3, 3], y: [-1, 5], parent: U }); curve(U, RED, 14).setAttribute("d", `M${K.X(-3)} ${K.Y(0)}H${K.X(0)}L${K.X(3)} ${K.Y(3)}`); const ud = dot(U, 0, 0, 24, INK), us = mid(0, 0, "", "lg shade", U);
const C = add("g", {}), G = plane({ x: [-1, 7], y: [-1, 7], parent: C }), ring = add("circle", { cx: G.X(0), cy: G.Y(0), r: 3 * 116.25, fill: "none", stroke: GOLD, "stroke-width": 8, ...dash }, clip(C, [95, 75, 930, 930])), ga =  add("path", { fill: GREY, "fill-opacity": 0.5, d: arrow(G.X(0), G.Y(0), G.X(6), G.Y(4.5), 12) }, C), gb = add("path", { fill: RED }, C);
const Z = add("g", {}), zb = chain(Z, 10);
lesson((t) => {
  set(A, { o: show(0.1, "sig-0.3") + show("ml-0.2", "quiz-0.4") }); const late = t > at("ml-0.25"), f = late ? 1 : track(1, ["fade:nought", 1, 0.8], ["blow:one", 1.2, 1.2], ["edge", 1.2, 1.1], ["edge:repeated", 1.4, 0.9]), up = late ? 20 * go("ml", 1.4) : t < at("times") ? 20 * clamp((t - 0.6) / 4) : 20; bars(f, up); const k = 20 - (t > at("times") ? 0 : up); set(run, { d: arrow(1010, 60, 1010 - 890 * go("chain:travel", 2.6), 60, 14), o: go("chain:travel") * (1 - go("fade-0.3")) }); if ($("ff")) { $("ff").textContent = fix(f, 2); $("fl").textContent = f ** 20 < 1 ? fix(f ** 20, 2) : fix(f ** 20, f ** 20 > 9.5 ? 0 : 1); }
  set(S, { o: show("sig-0.2", "ten-0.3") }); const x = track(-4.5, ["sig:sigmoid", 1.6, 0], ["sig:shrinks", 1.8, 4]), m = sg(x) * (1 - sg(x)); set(td, { cx: P.X(x), cy: P.Y(sg(x)) }); set(tan, { d: `M${P.X(x - 1.8)} ${P.Y(sg(x) - 1.8 * m)}L${P.X(x + 1.8)} ${P.Y(sg(x) + 1.8 * m)}` }); $("sl").textContent = fix(m, 2);
  set(T, { o: show("ten-0.2", "relu-0.3") }); tb(0.25, 10 * go("ten", 1.8));
  set(U, { o: show("relu-0.2", "clip-0.3") }); const u = track(-2.2, ["relu:on", 1.4, 1], ["relu:untouched-0.6", 1.2, 2.6]); set(ud, { cx: K.X(u), cy: K.Y(Math.max(0, u)) }); set(us, { x: Math.max(250, K.X(u) - 90), y: K.Y(Math.max(0, u)) - 40, text: u > 0.05 ? "slope 1" : "slope 0" });
  set(C, { o: show("clip-0.2", "ml-0.3") }); const c = 7.5 - 4.5 * go("clip:shorten", 1); set(gb, { d: arrow(G.X(0), G.Y(0), G.X(c * 0.8), G.Y(c * 0.6), 18) }); set(ga, { o: go("clip:shorten") }); set(ring, { o: go("clip:long-0.3") });
  set(Z, { o: go("quiz", 0.4) }); zb(0.5, t > at("answer-0.2") ? 10 : 10 * go("quiz:halves", 2.4));
});''')

# ---------------------------------------------------------------- 19.2
lesson("19.2-initialisation", "Initialisation", "zero-0.3",
 d(330,"say","all zero? Then every unit is the same","zero","rand-0.3") + d(330,"say","make them random","rand","rand:watch-0.6") + d(330,"say","watch the spread","rand:watch-0.4","small-0.3") + d(330,"say","too small","small","large-0.3") + d(330,"say","too big","large","right-0.3") + d(330,"say","just right","right","unit-0.3")
 + d(330,"mid q","spread of the output","unit","xavier-0.3") + d(400,"eq",g("<i>n</i>")+" · "+r("var(<i>w</i>)")+" · 1","add:output-0.3","xavier-0.3") + d(600,"eq",r("var(<i>w</i>)")+" = 1/<i>n</i>","solve:variance-0.3","xavier-0.3")
 + d(330,"mid q","Xavier","xavier","relu-0.3") + d(400,"eq","2 / (<i>n</i><sub>in</sub> + <i>n</i><sub>out</sub>)","xavier:average-0.5","relu-0.3") + d(330,"mid q","He, for ReLU","relu",Q) + d(400,"eq",r("var(<i>w</i>)")+" = 2/<i>n</i>","relu:two-0.3",Q),
 [(385,"say","ReLU, 200 inputs")], [(640,"eq","2 / 200 = "+r("0.01"),"answer")],
 "Keep the spread of the signal the same", "19.3 Normalisation", r'''
const A = add("g", {}), NN = net(A, [4, 4, 4], [180, 130, 760, 820], 58, SAND), WT = seq(32, (i) => 0.6 * nrm(i, 7)), V0 = [0.6, -1.2, 0.9, 0.3], V1 = seq(4, (j) => sum(V0.map((v, i) => v * WT[4 * i + j]))), V2 = seq(4, (j) => sum(V1.map((v, i) => v * WT[16 + 4 * i + j]))), nums = NN.units.map((a, l) => a.map((_, i) => mid(NN.at2[l][i][0], NN.at2[l][i][1] + 17, "", "bare", A)));
const N = 100, D = 10, B = add("g", {}), inn = clip(B, [95, 75, 930, 900]), xs = [seq(N, (i) => nrm(i, 1))]; for (let l = 1; l <= D; l++) { const p = xs[l - 1]; let q = seq(N, (j) => { let s = 0; for (let i = 0; i < N; i++) s += p[i] * nrm(i * N + j, 50 + l); return s / 10; }); xs.push(q); }
add("line", { x1: 95, x2: 1025, y1: 520, y2: 520, stroke: RULE, "stroke-width": 5 }, inn); const pd = xs.map((v, l) => v.map((_, i) => dot(inn, 140 + l * 84 + 26 * (uni(i, 90 + l) - 0.5), 520, 9, l ? RED : BLUE, { "fill-opacity": 0.55 }))); mid(560, 1020, "layer by layer, left to right", "q", B);
const C = add("g", {}), n = 8, W = seq(n, (i) => { const y = 170 + i * 92; dot(C, 160, y, 26, BLUE); return add("line", { x1: 188, y1: y, x2: 430, y2: 492, stroke: RED, "stroke-width": 3 + 5 * uni(i, 4) }, C); }); dot(C, 460, 492, 50, INK); mid(160, 940, "n inputs", "q", C); const st = seq(n, () => box(C, 800, 0, 150, 10, TR, 4, { stroke: RED, "stroke-width": 3 })), inb = box(C, 600, 580, 150, 220, TB, 4, { stroke: BLUE, "stroke-width": 3 }); mid(675, 870, "in", "blue", C); mid(875, 870, "out", "red", C); add("line", { x1: 570, x2: 980, y1: 802, y2: 802, stroke: INK, "stroke-width": 5 }, C);
const E = add("g", {}), F = net(E, [7, 3], [260, 170, 600, 660], 34); mid(260, 930, "n in", "blue", E); mid(860, 930, "n out", "blue", E); const fa = add("path", { fill: RED }, E), fb = add("path", { fill: GOLD }, E);
const H = add("g", {}), P = plane({ x: [-3.5, 3.5], y: [-0.12, 1.25], step: [1, 0.5], parent: H }), hl = add("path", { d: area(P, (x) => bell(x), -3.5, 0), fill: BLUE, "fill-opacity": 0.5 }, H), hr = add("path", { fill: RED, "fill-opacity": 0.55 }, H), hz = box(H, P.X(0) - 9, 0, 18, 10, BLUE, 3);
const Z = add("g", {}); seq(200, (i) => dot(Z, 130 + (i % 20) * 45, 270 + Math.floor(i / 20) * 50, 14, BLUE));
lesson((t) => {
  set(A, { o: show(0.1, "rand:big-0.3") }); const rn = t > at("rand"), zz = t > at("zero"); NN.lines.flat(2).forEach((e, i) => { const w = rn ? WT[i] / 0.6 : 0; set(e, { stroke: rn ? (w > 0 ? RED : BLUE) : GREY, "stroke-width": rn ? 3 + 5 * Math.abs(w) : 3, o: rn || zz ? 0.9 : 0.35 }); }); NN.units.forEach((a, l) => a.forEach((e, i) => { const v = l === 0 ? V0[i] : rn ? [V1, V2][l - 1][i] : 0; set(e, { fill: l === 0 ? TB : rn ? TR : SAND }); set(nums[l][i], { text: l === 0 || zz ? fix(v, l === 0 || rn ? 1 : 0) : "?" }); }));
  set(B, { o: show("rand:big-0.2", "unit-0.3") }); const s = track(1, ["small", 1.2, 0.6], ["large", 1.4, 1.45], ["right", 1.4, 1]), on = 11 * go("rand:watch", 2.6); pd.forEach((a, l) => { const k = s ** l * 105; a.forEach((e, i) => set(e, { cy: (520 - xs[l][i] * k).toFixed(1), o: clamp(on - l) })); });
  set(C, { o: show("unit-0.2", "xavier-0.3") }); const v = 220 * track(0.3, ["solve:same-0.3", 1.4, 1 / n]), g2 = n * go("add", 2.2); st.forEach((e, i) => set(e, { y: 800 - (i + 1) * v, height: v - 1, o: clamp(g2 - i) })); W.forEach((e, i) => set(e, { o: 1, stroke: RED })); set(inb, { o: go("add:input-0.6") });
  set(E, { o: show("xavier-0.2", "relu-0.3") }); const a = go("xavier", 1.2), c = go("xavier:back-0.3", 1); set(fa, { d: a > 0.03 ? arrow(330, 90, 330 + 460 * a, 90, 13) : "" }); set(fb, { d: c > 0.03 ? arrow(790, 975, 790 - 460 * c, 975, 13) : "" });
  set(H, { o: show("relu-0.2", "quiz-0.4") }); const z = go("relu:zero-0.3", 1), w2 = 1 + 0.414 * go("relu:double", 1); set(hl, { o: 1 - z, transform: `translate(${P.X(0) * z} 0) scale(${1 - z} 1)` }); set(hz, { y: P.Y(z), height: P.Y(0) - P.Y(z) }); set(hr, { d: area(P, (x) => bell(x, 0, w2) / w2, 0, 3.5) });
  set(Z, { o: go("quiz", 0.4) });
});''')

# ---------------------------------------------------------------- 19.3
lesson("19.3-normalisation", "Normalisation", "fix-0.3",
 d(330,"say","back to a standard shape","fix","four-0.3") + d(330,"say","mean 4: subtract it","four","grid-0.3") + d(450,"say","spread 2: divide by it","div","grid-0.3") + d(600,"mid q","then a learned stretch and shift","learn","grid-0.3")
 + d(330,"say","which numbers go together?","grid","batch-0.3") + d(330,"say",r("batch")+": down a column","batch","layer-0.3") + d(470,"mid q","examples depend on each other","trouble","layer-0.3") + d(330,"say",b("layer")+": along a row","layer","rms-0.3")
 + d(330,"say","RMS: skip the mean, only divide","rms","ml-0.3") + d(560,"eq","√((1 + 49)/2)","num:mean","ml-0.3") + d(680,"eq","= "+g("5"),"num:five#2-0.2","ml-0.3") + d(330,"say","language models: layer or RMS","ml",Q),
 [(385,"eq","1, 3")], [(640,"eq",r("−1, 1"),"answer")],
 "Columns for batch, rows for layer", "19.4 Residual connections", r'''
const A = add("g", {}), P = plane({ x: [-6, 6], y: [-0.1, 1.15], step: [1, 0.5], parent: A }), g0 = curve(A, GREY, 6, dash), bl = add("path", { fill: RED, "fill-opacity": 0.4, stroke: RED, "stroke-width": 9 }, A); g0.setAttribute("d", P.path((x) => bell(x), -6, 6));
const nline = (parent, y, a, b) => { const X = (v) => 130 + ((v - a) / (b - a)) * 860; add("line", { x1: 95, x2: 1025, y1: y, y2: y, stroke: INK, "stroke-width": 5 }, parent); for (let v = a; v <= b; v++) { add("line", { x1: X(v), x2: X(v), y1: y - 14, y2: y + 14, stroke: INK, "stroke-width": 4 }, parent); if (v % 2 === 0 || b - a < 9) mid(X(v), y + 66, v < 0 ? "−" + -v : v, "sm", parent); } return X; };
const B = add("g", {}), X = nline(B, 560, -3, 7), vals = [2, 2, 6, 6], fd = vals.map((v) => dot(B, 0, 0, 34, RED)), mn = add("path", { fill: GOLD }, B), ml = mid(0, 0, "mean", "shade", B), sp = add("path", { fill: BLUE }, B);
const C = add("g", {}), cells = seq(6, (i) => seq(5, (j) => box(C, 250 + j * 150, 180 + i * 130, 138, 118, col(SAND, INK, 0.05 + 0.45 * uni(i * 5 + j, 3)), 8))); mid(620, 145, "features", "q", C); const ex = add("text", { transform: "translate(200 570) rotate(-90)", "text-anchor": "middle", class: "q", text: "examples" }, C); const cr = add("rect", { fill: "none", stroke: RED, "stroke-width": 14, rx: 14, y: 168, width: 162, height: 794 }, C), rr = add("rect", { fill: "none", stroke: BLUE, "stroke-width": 14, rx: 14, x: 238, width: 762, height: 142 }, C);
const D = add("g", {}), Y = nline(D, 560, 0, 8), rd = [1, 7].map(() => dot(D, 0, 0, 34, RED)), rn = [1, 7].map(() => mid(0, 0, "", "red", D));
const Z = add("g", {}), Zx = nline(Z, 560, -2, 4), zd = [1, 3].map(() => dot(Z, 0, 560, 38, RED));
lesson((t) => {
  set(A, { o: show(0.1, "four-0.3") }); const k = go("fix:pull", 1.4), m = track(0, ["drift:drift", 1.6, 2.6], ["drift:spread", 1.4, -2]) * (1 - k), s = track(1, ["drift:spread", 1.4, 2.3]) * (1 - k) + k; set(bl, { d: area(P, (x) => bell(x, m, s) / Math.max(1, s * 0.8), -6, 6) });
  set(B, { o: show("four-0.2", "grid-0.3") }); const c = 4 * (1 - go("four:subtract", 1)), dv = 1 / (1 + go("div:divide", 1.1)), ls = track(1, ["learn:stretch-0.2", 0.9, 1.6]), lh = track(0, ["learn:shift-0.2", 0.9, 1.8]); vals.forEach((v, i) => set(fd[i], { cx: X(((v - 4) * dv) * ls + c + lh), cy: 560 - 40 - (i % 2) * 78, o: go(["four:two", "four:two#2", "four:six", "four:six#2"][i]) })); const mo = show("four:mean", "learn-0.1"); set(mn, { d: arrow(X(c), 760, X(c), 660, 13), o: mo }); set(ml, { x: X(c), y: 820, o: mo }); const so = show("div:spread", "learn-0.1"); set(sp, { d: arrow(X(0), 350, X(2 * dv), 350, 11), o: so });
  set(C, { o: show("grid-0.2", "rms-0.3") + show("ml-0.2", "quiz-0.4") }); const late = t > at("ml-0.25"), j = track(0, ["batch:feature-0.5", 0.9, 2]), i = late ? 2 : track(0, ["layer:example-0.5", 0.9, 2]), few = go("trouble:small-0.2") * (1 - go("layer-0.3")); set(cr, { x: 238 + j * 150, o: late ? 0 : show("batch:column-0.2", "layer-0.2"), height: 794 - 520 * few }); set(rr, { y: 168 + i * 130, o: late ? 1 : go("layer:row-0.2") }); cells.forEach((q, a) => q.forEach((e, b) => { let o = 1; if (!late && t < at("layer-0.2")) o = 1 - 0.7 * go("batch:column-0.2") * (Math.abs(b - j) > 0.5 ? 1 : 0); else o = 1 - 0.7 * (late ? 1 : go("layer:row-0.2")) * (Math.abs(a - i) > 0.5 ? 1 : 0); if (a > 1) o *= 1 - few; set(e, { o }); }));
  set(D, { o: show("rms-0.2", "ml-0.3") }); const q = 1 + 4 * go("num:nought-0.4", 1.1); [1, 7].forEach((v, a) => { set(rd[a], { cx: Y(v / q), cy: 520 }); set(rn[a], { x: Y(v / q), y: 450, text: q > 1.02 ? fix(v / q, 1) : v }); });
  set(Z, { o: go("quiz", 0.4) }); const a = go("answer", 1); [1, 3].forEach((v, i) => set(zd[i], { cx: Zx(v - 2 * a), cy: 516 }));
});''')

# ---------------------------------------------------------------- 19.4
lesson("19.4-residual-connections", "Residual connections", "worse-0.3",
 d(330,"mid q","training error (sketch)","worse","odd-0.3") + d(400,"say","more layers,<br>more error","worse:worse","odd-0.3") + d(330,"say","copying is hard to learn","odd","add-0.3") + d(330,"eq","<i>x</i> + "+r("<i>f</i>(<i>x</i>)"),"add:shortcut","back-0.3") + d(480,"say","learn only the change","change","back-0.3")
 + d(330,"mid q","slope on the way back","back","paths-0.3") + d(400,"eq",g("1")+" + "+r("<i>f</i> ′"),"back:one-0.3","paths-0.3") + d(560,"mid q","ten blocks, <i>f</i> ′ = 0.1","one","paths-0.3") + d(630,"say","without: "+r("0.0000000001"),"one:nothing-0.6","paths-0.3","font-size:70px") + d(730,"say","with: "+g("2.6"),"one:there-0.6","paths-0.3","font-size:70px")
 + d(330,"say","through, or around","paths","eight-0.3") + d(330,"eq","2 × 2 × 2 = "+r("8"),"eight","ml-0.3") + d(330,"say","152 layers in 2015","ml",Q),
 [(385,"say","4 blocks,<br>4 shortcuts")], [(640,"eq","2<sup>4</sup> = "+r("16"),"answer:sixteen-0.3")],
 "Learn what to add to the input", "19.5 Dropout, weight decay, augmentation", r'''
const A = add("g", {}), P = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: A }), e20 = (x) => 1.6 + 7.2 * Math.exp(-x / 1.7), e56 = (x) => 2.9 + 6.4 * Math.exp(-x / 2.2), c1 = curve(A, BLUE, 13), c2 = curve(A, RED, 13), t1 = mid(840, P.Y(1.6) + 66, "20 layers", "blue", A), t2 = mid(840, P.Y(2.9) - 56, "56 layers", "red", A); mid(560, 1052, "training steps", "sm q", A);
const O = add("g", {}); const ob = seq(5, (i) => box(O, 130 + i * 180, 420, 130, 220, i < 2 ? TB : SAND, 14)); const op = add("path", { fill: GREY, d: seq(6, (i) => arrow(80 + i * 180 + (i ? 0 : 0), 530, 126 + i * 180, 530, 9)).join("") }, O), oq = seq(3, (i) => mid(555 + i * 180, 555, "copy", "sm bare", O)), ol = [mid(285, 740, "useful layers", "blue", O), mid(735, 740, "extra layers", "", O)];
const B = add("g", {}), bx = box(B, 380, 560, 360, 190, TR, 18, { stroke: RED, "stroke-width": 6 }); mid(560, 680, "f", "xl bare", B).style.fontStyle = "italic"; const sc = curve(B, GOLD, 16), w1 = add("path", { fill: INK, d: arrow(110, 655, 372, 655, 13) }, B), w2 = add("path", { fill: INK, d: arrow(740, 655, 822, 655, 13) }, B), pl = add("g", {}, B); dot(pl, 868, 655, 44, PAPER, { stroke: INK, "stroke-width": 8 }); mid(868, 678, "+", "lg bare", pl); add("path", { fill: INK, d: arrow(914, 655, 1022, 655, 13) }, B); mid(140, 610, "x", "lg", B).style.fontStyle = "italic"; const zero = mid(560, 830, "output: 0", "red", B), bk = add("path", { fill: GOLD }, B), bk2 = add("path", { fill: RED }, B);
const R1 = add("g", {}), r1 = chain(R1, 10, RED, 440, 250), r2 = chain(R1, 10, GOLD, 900, 330); mid(560, 145, "without the shortcut", "red", R1); mid(560, 565, "with the shortcut", "shade", R1);
// One path through n blocks; bit i says whether block i is used.
const way = (parent, n, x, y, w, h, thick) => { const g = add("g", {}, parent), s = w / n, up = add("path", { fill: "none", stroke: RULE, "stroke-width": thick * 0.7 }, g), bs = seq(n, (i) => box(g, x + i * s + s * 0.25, y - h * 0.3, s * 0.5, h * 0.6, SAND, 8)), p = add("path", { fill: "none", stroke: RED, "stroke-width": thick, "stroke-linejoin": "round", "stroke-linecap": "round" }, g); const seg = (i, on) => (on ? `L${x + (i + 1) * s} ${y}` : `L${x + (i + 0.12) * s} ${y}Q${x + (i + 0.16) * s} ${y - h * 0.62} ${x + (i + 0.5) * s} ${y - h * 0.62}Q${x + (i + 0.84) * s} ${y - h * 0.62} ${x + (i + 0.88) * s} ${y}L${x + (i + 1) * s} ${y}`); up.setAttribute("d", `M${x} ${y}` + seq(n, (i) => seg(i, true)).join("") + `M${x} ${y}` + seq(n, (i) => seg(i, false)).join("")); return (bits, o = 1) => { set(p, { d: `M${x} ${y}` + seq(n, (i) => seg(i, (bits >> i) & 1)).join("") }); bs.forEach((e, i) => set(e, { fill: (bits >> i) & 1 ? TR : SAND })); set(g, { o }); }; };
const W = add("g", {}), big = way(W, 3, 95, 560, 930, 330, 14), V = add("g", {}), eight = seq(8, (i) => way(V, 3, i % 2 ? 580 : 95, 220 + Math.floor(i / 2) * 215, 440, 140, 9));
const M = add("g", {}), mb = seq(152, (i) => box(M, 95 + (i % 38) * 24.4, 190 + Math.floor(i / 38) * 200, 17, 110, BLUE, 4)); 
const Z = add("g", {}), zw = way(Z, 4, 95, 520, 930, 260, 13), Y = add("g", {}), z16 = seq(16, (i) => way(Y, 4, 95 + (i % 2) * 485, 150 + Math.floor(i / 2) * 113, 440, 84, 7));
lesson((t) => {
  set(A, { o: show(0.1, "odd-0.3") }); const p = clamp((t - 1.2) / 5), q = go("worse", 3.2); set(c1, { d: P.path(e20, 0, Math.max(0.05, 10 * p)) }); set(c2, { d: P.path(e56, 0, Math.max(0.05, 10 * q)), o: q > 0 ? 1 : 0 }); set(t1, { o: go("worse:twenty") }); set(t2, { o: go("worse:fifty") });
  set(O, { o: show("odd-0.2", "add-0.3") }); ob.forEach((e, i) => set(e, { o: i < 2 ? 1 : go("odd:extra") })); oq.forEach((e) => set(e, { o: go("odd:copy") })); set(ol[1], { o: go("odd:extra") });
  set(B, { o: show("add-0.2", "one-0.3") }); const s = go("add:carry", 1.6); set(sc, { d: `M250 655Q250 380 560 380Q868 380 868 600`, "stroke-dasharray": `${1100 * s} 2000`, o: s > 0 ? 1 : 0 }); set(pl, { o: 1 }); set(zero, { o: show("change:nothing", "back-0.1") }); set(bx, { fill: t > at("change:zero-0.2") && t < at("back") ? SAND : TR }); const k = go("back", 1.2), k2 = go("back:plus", 1.2); set(bk, { d: k > 0.03 ? arrow(860, 300, 860 - 600 * k, 300, 14) : "" }); set(bk2, { d: k2 > 0.03 ? arrow(860, 850, 860 - 600 * k2, 850, 5) : "" });
  set(R1, { o: show("one-0.2", "paths-0.3") }); r1(0.1, 10 * go("one", 1.4)); r2(1.1, 10 * go("one:with-0.2", 1.4));
  set(W, { o: show("paths-0.2", "eight-0.3") }); big(t < at("paths:through-0.2") ? 7 : t < at("paths:around-0.2") ? 7 : 5 ^ (Math.floor((t - at("paths:around-0.2")) / 0.9) * 3 % 8)); set(V, { o: show("eight-0.2", "ml-0.3") }); eight.forEach((f, i) => f([7, 3, 5, 6, 1, 2, 4, 0][i], go(`eight+${(i * 0.4).toFixed(1)}`)));
  set(M, { o: show("ml-0.2", "quiz-0.4") }); const mm = 152 * go("ml", 2.6); mb.forEach((e, i) => set(e, { o: clamp(mm - i) }));
  const a = go("answer-0.1"); set(Z, { o: go("quiz", 0.4) * (1 - a) }); zw(15); set(Y, { o: a }); z16.forEach((f, i) => f(15 - i, go(`answer+${(i * 0.13).toFixed(2)}`)));
});''')

# ---------------------------------------------------------------- 19.5
lesson("19.5-dropout-weight-decay-augmentation", "Dropout, weight decay and data augmentation", "three-0.3",
 d(330,"say","1. dropout","three","drop-0.3") + d(430,"say","2. weight decay","three:habits","drop-0.3") + d(530,"say","3. augmentation","three:fight","drop-0.3")
 + d(330,"say","switch units off at random","drop","scale-0.3") + d(330,"say","half are off?<br>Double the rest.","scale","decay-0.3") + d(560,"mid q","after training: all on","scale:over-0.4","decay-0.3")
 + d(330,"eq",r("<i>w</i>")+" × 0.99","decay","aug-0.3") + d(480,"mid q","after <span id='ns'></span> steps","keep","aug-0.3") + d(550,"eq","<span id='wv' class='red'></span> left","keep","aug-0.3")
 + d(330,"say","the same cat, many ways","aug","care-0.3") + d(330,"say","keep the answer the same","care","ml-0.3") + d(330,"say","use all three together","ml",Q),
 [(385,"say","1000 units,<br>one fifth off")], [(640,"eq",b("800")+" on","answer")],
 "Make memorising hard", "19.6 Learning-rate schedules", r'''
const A = add("g", {}), P = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: A }), tr = (x) => 0.7 + 8 * Math.exp(-x / 2), te = (x, k) => 1.9 + 7 * Math.exp(-x / 1.8) + k * 0.075 * Math.max(0, x - 3.2) ** 2, c1 = curve(A, BLUE, 13), c2 = curve(A, RED, 13), l1 = mid(850, P.Y(1.35), "training data", "blue", A), l2 = mid(690, 0, "new data", "red", A); mid(560, 1052, "training steps", "sm q", A);
const B = add("g", {}), S = [4, 7, 7, 3], NN = net(B, S, [150, 110, 820, 850], 44, BLUE), off = (l, i, k) => l > 0 && l < 3 && uni(i * 9 + l * 131, 60 + k) < 0.5;
const C = add("g", {}), G = plane({ x: [0, 100], y: [0, 1.2], step: [20, 0.5], parent: C }), w1 = curve(C, BLUE, 13), w2 = curve(C, RED, 13), n1 = mid(560, 0, "the data keeps pushing it", "blue", C), n2 = mid(600, 0, "nothing pushes it", "red", C); mid(560, 1052, "steps", "sm q", C);
const D = add("g", {}), cat = (x, y, more = "") => { const o = add("g", {}, D); box(o, x, y, 445, 445, WHITE, 16, { stroke: RULE, "stroke-width": 5 }); const inn = clip(o, [x + 6, y + 6, 433, 433]), m = add("g", {}, inn), c = add("g", { transform: `translate(${x + 222} ${y + 235})` }, m), k = add("g", {}, c); add("path", { d: "M-120 -40L-105 -165L-25 -110Z", fill: "#c98d4a" }, k); add("path", { d: "M120 -40L105 -165L25 -110Z", fill: "#5f4630" }, k); add("ellipse", { cx: 0, cy: 0, rx: 135, ry: 118, fill: "#c98d4a" }, k); [-52, 52].forEach((q) => { dot(k, q, -18, 22, PAPER); dot(k, q, -18, 11, INK); }); add("path", { d: "M-14 26H14L0 42Z", fill: "#7a2c1a" }, k); add("path", { d: "M0 42Q-6 68 -34 64M0 42Q6 68 34 64M-60 34L-150 20M-60 48L-148 58M60 34L150 20M60 48L148 58", fill: "none", stroke: INK, "stroke-width": 5, "stroke-linecap": "round" }, k); return { o, k }; }, cats = [cat(95, 75), cat(580, 75), cat(95, 560), cat(580, 560)];
const E = add("g", {}), six = add("g", {}, E), s6 = mid(0, 0, "6", "xl bare", six); s6.style.fontSize = "620px"; const q6 = mid(300, 1000, "", "lg", E);
const Z = add("g", {}), zd = seq(1000, (i) => ({ e: dot(Z, 116 + (i % 40) * 23, 230 + Math.floor(i / 40) * 25, 8.5, BLUE), u: uni(i, 21) })), cut = zd.map((o) => o.u).sort((a, b) => a - b)[200];
lesson((t) => {
  const again = t > at("ml-0.25"); set(A, { o: show(0.1, "drop-0.3") + show("ml-0.2", "quiz-0.4") }); const q = again ? 1 : clamp((t - 0.5) / (at("gap:climbs") + 0.6 - 0.5)), k = again ? 1 - 0.95 * go("ml:together-0.8", 1.8) : 1; set(c1, { d: P.path(tr, 0, Math.max(0.05, 10 * q)) }); set(c2, { d: P.path((x) => te(x, k), 0, Math.max(0.05, 10 * q)) }); set(l1, { o: go("gap:training") }); set(l2, { o: go("gap:new"), y: P.Y(te(6.4, k)) - 72 });
  set(B, { o: show("drop-0.2", "decay-0.3") }); const live = t > at("drop:switch") && t < at("scale:over-0.3"), kk = live ? Math.floor((t - at("drop:switch")) / 1.6) : 0, sc = go("scale:double", 0.8) * (1 - go("scale:over-0.3")); NN.units.forEach((a, l) => a.forEach((e, i) => { const x = live && off(l, i, kk); set(e, { fill: x ? SAND : BLUE, r: 44 * (l > 0 && l < 3 && !x ? 1 + 0.25 * sc : 1) }); })); NN.lines.forEach((a, l) => a.forEach((c, i) => c.forEach((e, j) => set(e, { o: live && (off(l, i, kk) || off(l + 1, j, kk)) ? 0.08 : 0.7 }))));
  set(C, { o: show("decay-0.2", "aug-0.3") }); const n = track(0, ["decay:step", 4, 30], ["keep:nothing-0.6", 3.4, 100]), hold = (x) => 0.86 + 0.14 * Math.exp(-x / 14) + 0.02 * clamp(x / 14) * Math.sin(x * 0.9); set(w1, { d: G.path(hold, 0, Math.max(0.5, n), 200) }); set(w2, { d: G.path((x) => 0.99 ** x, 0, Math.max(0.5, n)) }); set(n1, { y: G.Y(1.04), o: go("keep:pushing") }); set(n2, { y: G.Y(0.33), o: go("keep:nothing") }); $("ns").textContent = Math.round(n); $("wv").textContent = fix(0.99 ** n, 2);
  set(D, { o: show("aug-0.2", "care-0.3") }); const f = go("aug:flip", 0.7), s = go("aug:shift", 0.7), z = go("aug:zoom", 0.7); cats.forEach(({ o }, i) => set(o, { o: go(["aug", "aug:flip-0.3", "aug:shift-0.3", "aug:zoom-0.3"][i]) })); set(cats[1].k, { transform: `scale(${1 - 2 * f || 0.01} 1)` }); set(cats[2].k, { transform: `translate(${90 * s} ${60 * s})` }); set(cats[3].k, { transform: `scale(${1 + 0.6 * z})` });
  set(E, { o: show("care-0.2", "ml-0.3") }); set(six, { transform: `translate(560 540) rotate(${180 * go("care:turn", 1.3)}) translate(0 205)` });
  set(Z, { o: go("quiz", 0.4) }); const a = go("answer", 0.8); zd.forEach(({ e, u }) => set(e, { o: u < cut ? 1 - 0.82 * a : 1, fill: u < cut && a > 0.4 ? GREY : BLUE }));
});''')

# ---------------------------------------------------------------- 19.6
lesson("19.6-learning-rate-schedules", "Learning-rate schedules and warmup", "big-0.3",
 d(330,"say","big steps","big","tiny-0.3") + d(430,"mid q","fast, but never settle","big:never-0.4","tiny-0.3") + d(330,"say","small steps","tiny","both-0.3") + d(430,"mid q","calm, but far too slow","tiny:still-0.4","both-0.3") + d(330,"say","big first, then small","both","step-0.3") + d(430,"mid q","a schedule","both:schedule-0.4","step-0.3")
 + d(330,"say","in stairs: ÷ 10","step","cos-0.3") + d(330,"say","half a cosine wave","cos","early-0.3") + d(330,"say","the first arrows mislead","early","warm-0.3") + d(330,"say","warmup: start tiny, then grow","warm","full-0.3") + d(330,"say","warm up, then follow the cosine","full","ml-0.3")
 + d(330,"say","if you tune one thing, tune this","ml",Q),
 [(385,"say","From 0.1 down to 0")], [(640,"eq","0.1 / 2 = "+g("0.05"),"answer")],
 "Warm up, go fast, slow down to land", "19.7 The loss landscape", r'''
const A = add("g", {}), P = plane({ x: [-4, 4], y: [-4, 4], parent: A }), inn = clip(A, [95, 75, 930, 930]), U = 116.25; [0.6, 1.4, 2.3, 3.3, 4.4, 5.6].forEach((q) => add("ellipse", { cx: P.X(0), cy: P.Y(0), rx: q * U * 1.15, ry: q * U * 0.75, fill: "none", stroke: TB, "stroke-width": 5 }, inn)); const goal = dot(A, P.X(0), P.Y(0), 15, BLUE);
const N = 60, walk = (lr, k = 0) => { let x = -3.3, y = 2.9; const o = [[x, y]]; for (let i = 0; i < N; i++) { const h = lr(i / (N - 1)); x -= h * (x + 1.5 * nrm(i, 31)); y -= h * (2.2 * y + 1.5 * nrm(i, 32)); o.push([x, y]); } return o; }, cosd = (u) => 0.5 * (1 + Math.cos(Math.PI * u));
const runs = [walk(() => 0.62), walk(() => 0.012), walk((u) => 0.62 * cosd(u) ** 1.2 + 0.004)].map((w, i) => ({ w, p: curve(inn, [RED, GOLD, INK][i], 6, { "stroke-opacity": 0.8 }), e: dot(inn, 0, 0, 20, [RED, GOLD, INK][i], { stroke: PAPER, "stroke-width": 4 }) }));
const S = add("g", {}), G = plane({ x: [0, 1], y: [0, 1.15], step: [0.25, 0.5], parent: S }), sc = curve(S, RED, 14), sd = dot(S, 0, 0, 26, INK), stair = (u) => (u < 0.34 ? 1 : u < 0.67 ? 0.1 : 0.01), wu = (u) => (u < 0.12 ? u / 0.12 : cosd((u - 0.12) / 0.88)), ramp = (u) => Math.min(1, u / 0.35); const ax = [mid(560, 1052, "training steps", "sm q", S), add("text", { x: 120, y: 60, class: "q", text: "step size" }, S)], half = add("path", { fill: "none", stroke: GOLD, "stroke-width": 8, ...dash, d: `M${G.X(0)} ${G.Y(0.5)}H${G.X(0.5)}V${G.Y(0)}` }, S), hl = [mid(G.X(0) + 70, G.Y(1) - 22, "0.1", "lg", S), mid(G.X(0) + 80, G.Y(0.5) - 22, "0.05", "lg shade", S)];
const E = add("g", {}), ei = clip(E, [95, 75, 930, 930]); [0.6, 1.4, 2.3, 3.3, 4.4, 5.6].forEach((q) => add("ellipse", { cx: P.X(0.6), cy: P.Y(-0.4), rx: q * U * 1.15, ry: q * U * 0.75, fill: "none", stroke: TB, "stroke-width": 5 }, ei)); const bad = add("path", { fill: RED }, E), good = add("path", { fill: GREY }, E); dot(E, P.X(-1.6), P.Y(1.6), 24, INK);
const M = add("g", {}), H = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: M }), uf = (x) => 1.6 + 0.16 * (x - 6) ** 2 + (x > 6.4 ? 1.1 * (x - 6.4) ** 2 : 0); curve(clip(M, [95, 75, 930, 930]), RED, 14).setAttribute("d", H.path(uf, 0, 9.6)); const md = dot(M, 0, 0, 26, INK); [["too small", 1.6], ["too big", 8.9]].forEach(([s, x]) => mid(H.X(x) + (x > 5 ? -20 : 40), H.Y(0.4), s, "q", M)); add("text", { x: 120, y: 60, class: "q", text: "error after training" }, M); mid(560, 1052, "step size", "sm q", M);
lesson((t) => {
  set(A, { o: show(0.1, "step-0.3") }); const pr = [clamp((t - at("big")) / 5.6), clamp((t - at("tiny")) / 5.6), clamp((t - at("both")) / 4.6)], cur = [show("big-0.2", "tiny-0.3"), show("tiny-0.2", "both-0.3"), go("both-0.2")]; runs.forEach(({ w, p, e }, i) => { const q = pr[i] * N, n = Math.floor(q), a = w[n], b = w[Math.min(N, n + 1)], z = [a[0] + (b[0] - a[0]) * (q - n), a[1] + (b[1] - a[1]) * (q - n)]; set(p, { d: pathOf([...w.slice(0, n + 1), z].map(([x, y]) => [P.X(x), P.Y(y)])), o: cur[i] }); set(e, { cx: P.X(z[0]), cy: P.Y(z[1]), o: i ? cur[i] : t < at("big") ? 1 : cur[0] }); });
  const z = t > at("quiz-0.4"), on = show("step-0.2", "early-0.3") + show("warm-0.2", "ml-0.3") + go("quiz", 0.4); set(S, { o: on }); const f = z ? cosd : t < at("cos-0.25") ? stair : t < at("early") ? cosd : t < at("full-0.25") ? ramp : wu, st = z ? "quiz" : t < at("cos-0.25") ? "step" : t < at("early") ? "cos" : t < at("full-0.25") ? "warm" : "full", q = z ? 1 : line(st, 1.2), fade = Math.min(1, ...["cos", "full"].map((m) => 1 - 0.999 * show(m + "-0.45", m + "-0.2", 0.18))); set(sc, { d: f === stair ? `M${G.X(0)} ${G.Y(1)}H${G.X(Math.min(q, 0.34))}` + (q > 0.34 ? `V${G.Y(0.1)}H${G.X(Math.min(q, 0.67))}` : "") + (q > 0.67 ? `V${G.Y(0.01)}H${G.X(q)}` : "") : G.path(f, 0, Math.max(0.005, q), 200), o: fade }); const h = z ? track(0, ["answer", 1.2, 0.5]) : q; set(sd, { cx: G.X(h), cy: G.Y(f(h)), o: fade }); set(half, { o: go("answer") }); set(hl[0], { o: z ? 1 : 0 }); set(hl[1], { o: go("answer:nought") });
  set(E, { o: show("early-0.2", "warm-0.3") }); const a = go("early:huge-0.3", 1.1); set(good, { d: arrow(P.X(-1.6), P.Y(1.6), P.X(-0.4), P.Y(0.5), 16) }); set(bad, { d: a > 0.03 ? arrow(P.X(-1.6), P.Y(1.6), P.X(-1.6 + 4.9 * a), P.Y(1.6 + 1.9 * a), 20) : "" });
  set(M, { o: show("ml-0.2", "quiz-0.4") }); const x = track(1, ["ml:tune", 1.6, 6], ["ml:few", 1.4, 9], ["ml:matter", 1, 6]); set(md, { cx: H.X(x), cy: H.Y(uf(x)) });
});''')

# ---------------------------------------------------------------- 19.7
lesson("19.7-loss-landscape", "The loss landscape", "trap-0.3",
 d(330,"say","a trap rises in every direction","trap:every-0.4","saddle-0.3") + d(330,"say","a saddle: up one way,<br>down another","saddle","escape-0.3") + d(330,"say","slow, but not stuck","escape","flat-0.3")
 + d(330,"say","sharp or flat?","flat","shift-0.3") + d(330,"say","new data moves the land","shift","care-0.3") + d(330,"say","a picture,<br>not a law","care","bounce-0.3") + d(330,"say","too sharp: you bounce","bounce","edge-0.3") + d(480,"mid q","the most it can curve","limit","edge-0.3") + d(550,"eq","2 / step size","limit:two","edge-0.3")
 + d(330,"say","it climbs to the limit, and stays","edge:gets",Q),
 [(385,"say","Step size 0.1")], [(640,"eq","2 / 0.1 = "+r("20"),"answer")],
 "Step size sets how sharp you can go", "19.8 Second-order optimisers", r'''
const A = add("g", {}), P = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: A }), hill = (x) => 5.6 - 0.42 * x + 1.5 * Math.cos(1.45 * x + 0.3) + 0.045 * (x - 5) ** 2; curve(A, BLUE, 14).setAttribute("d", P.path(hill, 0, 10)); const ball = dot(A, 0, 0, 30, RED);
// A surface z = f(x, y) drawn as a mesh of lines.
const iso = (x, y, z) => [560 + (x - y) * 215, 560 + (x + y) * 105 - z * 150], mesh = (parent, f, c) => { let d = ""; for (let i = 0; i <= 12; i++) { const u = -1 + i / 6; for (const w of [0, 1]) for (let j = 0; j <= 24; j++) { const v = -1 + j / 12, [a, b] = iso(w ? v : u, w ? u : v, f(w ? v : u, w ? u : v)); d += `${j ? "L" : "M"}${a.toFixed(1)} ${b.toFixed(1)}`; } } return add("path", { d, fill: "none", stroke: c, "stroke-width": 5, "stroke-linejoin": "round" }, parent); };
const B = add("g", {}); mesh(B, (x, y) => 1.4 * (x * x + y * y) - 1, TB); const [bx, by] = iso(0, 0, -1), bb = dot(B, bx, by - 24, 28, RED), up = add("path", { fill: RED, "fill-opacity": 0.6 }, B);
const C = add("g", {}), sad = (x, y) => 1.7 * (x * x - y * y); mesh(C, sad, TB); const line2 = (f, c) => curve(C, c, 11).setAttribute("d", pathOf(seq(41, (i) => iso(...f(-1 + i / 20))))); line2((v) => [v, 0, sad(v, 0)], RED); line2((v) => [0, v, sad(0, v)], GOLD); const sb = dot(C, 0, 0, 28, INK, { stroke: PAPER, "stroke-width": 5 });
const D = add("g", {}), G = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: D }), val = (x) => 8.2 - 7 * Math.exp(-(((x - 2.4) / 0.62) ** 2)) - 7 * Math.exp(-(((x - 6.8) / 2.1) ** 4)), v1 = curve(D, BLUE, 14), v2 = curve(D, RED, 11, dash), db = [2.4, 6.8].map((x) => dot(D, G.X(x), G.Y(val(x)) - 28, 28, INK)), gp = [2.4, 6.8].map((x) => add("line", { x1: G.X(x), x2: G.X(x), y1: G.Y(val(x)), stroke: GOLD, "stroke-width": 16 }, D)), nm = [mid(G.X(2.4), G.Y(9), "sharp", "", D), mid(G.X(6.8), G.Y(9), "flat", "", D)], lg = mid(560, 1052, "blue: training data, red: new data", "sm q", D);
const E = add("g", {}), K = plane({ x: [-4, 4], y: [0, 8], parent: E }), ki = clip(E, [95, 75, 930, 930]), kp = curve(ki, BLUE, 14), kw = curve(ki, RED, 8), kd = dot(ki, 0, 0, 26, INK);
const F = add("g", {}), S = plane({ x: [0, 100], y: [0, 32], step: [20, 10], parent: F }), shp = (x) => (x < 45 ? 3 + 17 * (x / 45) ** 1.3 : 20 + (1.5 * Math.sin((x - 45) * 0.9) + 0.6 * Math.sin((x - 45) * 2.3)) * clamp((x - 45) / 8)), fl = add("line", { x1: 95, y1: S.Y(20), y2: S.Y(20), stroke: GOLD, "stroke-width": 11, ...dash }, F), fc = curve(F, RED, 11), fd = dot(F, 0, 0, 24, INK), ft = mid(300, S.Y(20) - 30, "2 / step size", "shade", F), fq = mid(300, S.Y(20) - 30, "?", "lg shade", F); add("text", { x: 120, y: 60, class: "q", text: "sharpness (sketch)" }, F); mid(560, 1052, "training steps", "sm q", F);
lesson((t) => {
  set(A, { o: show(0.1, "trap-0.3") }); let x = 0.4, v = 0; for (let s = 0; s < Math.max(0, t - 0.8); s += 0.02) { const h = (hill(x + 0.01) - hill(x - 0.01)) / 0.02; v += (-h * 5 - 1.9 * v) * 0.02; x += v * 0.02; } set(ball, { cx: P.X(x), cy: P.Y(hill(x)) - 34 });
  set(B, { o: show("trap-0.2", "saddle-0.3") }); const u = go("trap:rise", 1.2); set(up, { d: u > 0.05 ? seq(8, (i) => { const q = (i * Math.PI) / 4, [a, b] = iso(0.75 * u * Math.cos(q), 0.75 * u * Math.sin(q), 1.4 * 0.5625 * u * u - 1); return arrow(bx, by, a, b, 6); }).join("") : "" });
  set(C, { o: show("saddle-0.2", "flat-0.3") }); const w = -0.95 + 0.93 * go("saddle", 2.4) + 0.02, e = go("escape:slow-0.6", 3.4), yy = 0.02 + 0.93 * e ** 3, [cx, cy] = iso(t < at("escape") ? w : w, yy, sad(w, yy)); set(sb, { cx, cy: cy - 24 });
  set(D, { o: show("flat-0.2", "bounce-0.3") }); const sh = 0.62 * go("shift:moves", 1.2), sq = 1 + (go("care:rescaling", 1.1) - 0) * 2.1, vq = (x) => 8.2 - 7 * Math.exp(-(((x - 2.4) / (0.62 * sq)) ** 2)) - 7 * Math.exp(-(((x - 6.8) / (2.1 / (1 + 0.9 * (sq - 1) / 2.1))) ** 4)), cr = go("care-0.2"); set(v1, { d: G.path(cr > 0 ? vq : val, 0, 10, 300) }); set(v2, { d: G.path((x) => val(x - sh), 0, 10, 300), o: go("shift:new") * (1 - cr) }); set(lg, { o: go("shift:new") * (1 - cr) }); gp.forEach((l, i) => { const p = [2.4, 6.8][i]; set(l, { y2: G.Y(val(p - sh)), o: go(i ? "shift:flat" : "shift:sharp") * (1 - cr) }); }); nm.forEach((l, i) => set(l, { text: sq > 2 ? ["flat?", "sharp?"][i] : ["sharp", "flat"][i], o: go(i ? "flat:flat" : "flat:sharp") }));
  set(E, { o: show("bounce-0.2", "edge-0.3") }); const a = track(0.5, ["bounce:sharp", 1, 1.7]), eta = 1.32 / (2 * 0.5) / 1.05, q = Math.max(0, (t - at("bounce:each-0.3")) / 0.75), pts = [0.42]; for (let i = 0; i < 12; i++) pts.push(pts[i] * -1.32); const n = Math.min(11, Math.floor(q)), fr = clamp(q - n), xb = pts[n] + (pts[n + 1] - pts[n]) * fr; set(kp, { d: K.path((x) => a * x * x, -4, 4, 200) }); const loop = pts.slice(0, n + 1); set(kw, { d: pathOf([...loop, xb].map((x) => [K.X(x), K.Y(a * x * x)])) }); set(kd, { cx: K.X(Math.max(-4.4, Math.min(4.4, xb))), cy: K.Y(a * xb * xb) - 0 });
  const z = t > at("quiz-0.4"); set(F, { o: show("edge-0.2", "quiz-0.4") + go("quiz", 0.4) }); const p = z ? 100 : 100 * clamp((t - at("edge:happens")) / (at("edge.end") - at("edge:happens") + 0.2)); set(fc, { d: S.path(shp, 0, Math.max(0.5, p), 400) }); set(fd, { cx: S.X(p), cy: S.Y(shp(p)) }); set(fl, { x2: 95 + 930 * go("edge", 1) }); set(ft, { o: z ? 0 : go("edge") }); set(fq, { o: z ? 1 : 0, text: t > at("answer:twenty-0.2") ? "20" : "?" });
});''')

# ---------------------------------------------------------------- 19.8
lesson("19.8-second-order-optimisers", "Beyond gradient descent", "newton-0.3",
 d(330,"eq","slope / curvature","newton","table-0.3") + d(480,"mid q","in each direction","newton:divide-0.4","table-0.3") + d(330,"say","one row and column for every weight","table","natural-0.3") + d(560,"eq",r("10<sup>12</sup>")+" numbers","million:table","natural-0.3")
 + d(330,"say","same step,<br>very different change","natural","shape-0.3") + d(330,"say","weights are a matrix","shape","kfac-0.3") + d(330,"mid q","K-FAC","kfac","shampoo-0.3") + d(400,"say","one small table<br>for each side","kfac:small-0.3","shampoo-0.3") + d(640,"eq","2 million","kfac:two","shampoo-0.3") + d(330,"mid q","Shampoo","shampoo","muon-0.3") + d(400,"say","built from past gradients","shampoo:adding-0.4","muon-0.3")
 + d(330,"mid q","Muon","muon",Q) + d(400,"say","strengths of the directions","muon:strong-0.4","equal-0.3") + d(400,"say","all the same strength","equal",Q),
 [(385,"say","slope 6,<br>curvature 3")], [(640,"eq","6 / 3 = "+g("2"),"answer")],
 "Know the ground, take a better step", "19.9 Scaling rules", r'''
const A = add("g", {}), P = plane({ x: [-4, 4], y: [-4, 4], parent: A }), inn = clip(A, [95, 75, 930, 930]), U = 116.25, ca = Math.cos(0.5), sa = Math.sin(0.5), rot = (u, v) => [u * ca - v * sa, u * sa + v * ca]; [0.5, 1.2, 2, 2.9, 3.9, 5, 6.2].forEach((q) => add("ellipse", { cx: P.X(0), cy: P.Y(0), rx: q * U * 1.5, ry: (q * U * 1.5) / 3.6, fill: "none", stroke: TB, "stroke-width": 5, transform: `rotate(${(-0.5 * 180) / Math.PI} ${P.X(0)} ${P.Y(0)})` }, inn)); dot(A, P.X(0), P.Y(0), 15, BLUE); const zz = [[-3.7, 0.95]]; for (let i = 0; i < 40; i++) { const [u, v] = zz[i]; zz.push([u - 0.142 * u, v - 0.142 * 12.96 * v]); } const zp = zz.map(([u, v]) => rot(u, v)).map(([x, y]) => [P.X(x), P.Y(y)]), zc = curve(inn, RED, 8), zd = dot(inn, 0, 0, 24, RED, { stroke: PAPER, "stroke-width": 4 }), nw = add("path", { fill: GOLD }, inn), nd = dot(inn, zp[0][0], zp[0][1], 24, INK);
const B = add("g", {}), tabs = [6, 15, 46].map((n) => { const o = add("g", {}, B), s = 840 / n; let d = ""; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) d += `M${(140 + j * s).toFixed(1)} ${(120 + i * s).toFixed(1)}h${(s * 0.88).toFixed(1)}v${(s * 0.88).toFixed(1)}h${(-s * 0.88).toFixed(1)}Z`; add("path", { d, fill: TR }, o); return o; }), bt = [mid(560, 85, "every weight", "q", B), add("text", { transform: "translate(100 540) rotate(-90)", "text-anchor": "middle", class: "q", text: "every weight" }, B)];
const N = add("g", {}), Na = plane({ x: [-4, 6], y: [0, 1.25], step: [2, 1], box: [95, 100, 930, 360], parent: N }), Nb = plane({ x: [-4, 6], y: [0, 1.25], step: [2, 1], box: [95, 590, 930, 360], parent: N }), nb = [[Na, 0.35], [Nb, 2.2]].map(([Q2, s]) => { add("path", { d: area(Q2, (x) => bell(x, 0, s), -4, 6, 300), fill: BLUE, "fill-opacity": 0.4 }, N); return { Q2, s, e: add("path", { fill: RED, "fill-opacity": 0.45 }, N) }; }); mid(850, 160, "a big change", "", N); mid(850, 660, "hardly any", "", N);
const M = add("g", {}), W = box(M, 320, 330, 520, 420, TB, 14, { stroke: BLUE, "stroke-width": 6 }), grid = seq(7, (i) => add("line", { x1: 320 + (i + 1) * 65, x2: 320 + (i + 1) * 65, y1: 330, y2: 750, stroke: PAPER, "stroke-width": 5 }, M)).concat(seq(5, (i) => add("line", { x1: 320, x2: 840, y1: 330 + (i + 1) * 70, y2: 330 + (i + 1) * 70, stroke: PAPER, "stroke-width": 5 }, M))), wl = mid(580, 570, "weights", "lg", M), sl = [mid(580, 300, "input side", "red", M), add("text", { transform: "translate(290 540) rotate(-90)", "text-anchor": "middle", class: "shade", text: "output side" }, M)];
const kt = [[580, 165, TR, RED], [185, 540, TG, GOLD]].map(([x, y, c, s]) => { const o = add("g", {}, M); seq(16, (i) => box(o, x - 88 + (i % 4) * 44, y - 88 + Math.floor(i / 4) * 44, 40, 40, i % 5 === 0 ? s : c, 4)); return o; }), pg = seq(4, (i) => box(M, 0, 0, 520, 420, "none", 14, { stroke: GREY, "stroke-width": 5 })), pt = mid(580, 960, "past gradients", "q", M);
const H = add("g", {}), sv = [1, 0.62, 0.3, 0.16, 0.1, 0.07, 0.05, 0.03], hb = sv.map((v, i) => box(H, 115 + i * 114, 0, 92, 0, RED, 6)); add("line", { x1: 95, x2: 1025, y1: 900, y2: 900, stroke: INK, "stroke-width": 6 }, H); mid(560, 975, "directions in the gradient", "q", H);
const Z = add("g", {}), K = plane({ x: [-1, 4], y: [-1, 8], parent: Z }); curve(clip(Z, [95, 75, 930, 930]), BLUE, 14).setAttribute("d", K.path((x) => 1.5 * (x - 0.5) ** 2, -1, 4)); const kt2 = curve(Z, RED, 9); kt2.setAttribute("d", `M${K.X(1.75)} ${K.Y(1.5)}L${K.X(3.1)} ${K.Y(9.6 - 0)}`); const kd = dot(Z, 0, 0, 27, INK), ks = add("path", { fill: GOLD }, Z), kn = mid(K.X(1.5), K.Y(-0.75), "2", "xl shade", Z);
kt2.setAttribute("d", `M${K.X(1.55)} ${K.Y(0.3)}L${K.X(2.8)} ${K.Y(7.8)}`);
lesson((t) => {
  set(A, { o: show(0.1, "table-0.3") }); const q = 22 * clamp((t - 1) / 6.5), n = Math.floor(q), a = zp[n], c = zp[n + 1], p = [a[0] + (c[0] - a[0]) * (q - n), a[1] + (c[1] - a[1]) * (q - n)], dim = 1 - 0.7 * go("newton"); set(zc, { d: pathOf([...zp.slice(0, n + 1), p]), o: dim }); set(zd, { cx: p[0], cy: p[1], o: dim }); const s = go("newton:step", 1.1); set(nw, { d: s > 0.02 ? arrow(zp[0][0], zp[0][1], zp[0][0] + (P.X(0) - zp[0][0]) * s, zp[0][1] + (P.Y(0) - zp[0][1]) * s, 20) : "" }); set(nd, { o: go("newton") });
  set(B, { o: show("table-0.2", "natural-0.3") }); const l1 = go("table:every", 0.6), l2 = go("million:million", 0.6); set(tabs[0], { o: 1 - l1 }); set(tabs[1], { o: l1 * (1 - l2) }); set(tabs[2], { o: l2 });
  set(N, { o: show("natural-0.2", "shape-0.3") }); const mv = 1.3 * go("natural:step", 1.4); nb.forEach(({ Q2, s: w, e }) => set(e, { d: area(Q2, (x) => bell(x, mv, w), -4, 6, 300) }));
  set(M, { o: show("shape-0.2", "muon-0.3") }); const kf = go("kfac"), sh = go("shampoo"); set(sl[0], { o: go("shape:input") * (1 - kf) }); set(sl[1], { o: go("shape:output") * (1 - kf) }); kt.forEach((o, i) => set(o, { o: go(i ? "kfac:side" : "kfac:small") })); pg.forEach((e, i) => { const u = go(`shampoo:adding+${(i * 0.45).toFixed(2)}`, 1.1); set(e, { x: 320 + 40 * (1 - u) * (i + 1), y: 330 + 45 * (1 - u) * (i + 1), o: sh * (1 - u) }); }); set(pt, { o: sh });
  set(H, { o: show("muon-0.2", "quiz-0.4") }); const eq = go("equal:same-0.3", 1.3), gr = go("muon:strong-0.4", 1); hb.forEach((e, i) => { const h = 700 * (sv[i] + (0.8 - sv[i]) * eq) * gr; set(e, { y: 897 - h, height: h, fill: i > 2 ? (eq > 0.5 ? BLUE : TB) : RED }); });
  set(Z, { o: go("quiz", 0.4) }); const j = go("answer", 1), x = 2.5 - 2 * j; set(kd, { cx: K.X(x), cy: K.Y(1.5 * (x - 0.5) ** 2) }); set(ks, { d: j > 0.03 ? arrow(K.X(2.5), K.Y(-0.25), K.X(2.5 - 2 * j), K.Y(-0.25), 15) : "" }); set(kn, { o: j, y: K.Y(-0.25) + 82 }); kn.style.fontSize = "90px"; set(kt2, { o: 1 - j });
});''')

# ---------------------------------------------------------------- 19.9
lesson("19.9-scaling-rules", "Scaling rules", "noise-0.3",
 d(330,"say","the average of a batch","noise","four-0.3") + d(330,"eq",b("batch × 4"),"four","trust-0.3") + d(450,"eq",r("noise ÷ 2"),"four:halves-0.3","trust-0.3") + d(330,"say","less noise, so trust it more","trust","trust:double-0.3") + d(330,"eq",b("batch × 2"),"trust:double","limit-0.3") + d(450,"eq",g("step × 2"),"trust:double#2","limit-0.3") + d(620,"mid q","one big step ≈ two small ones","why:one","limit-0.3")
 + d(330,"say","past here, extra examples are wasted","limit","width-0.3") + d(330,"say","wider networks need smaller steps","width","mup-0.3") + d(330,"eq","μP","mup:called-0.3","ml-0.3") + d(480,"say","one best step size for every width","same","ml-0.3") + d(330,"say","tune small, copy to big","ml",Q),
 [(385,"say","batch 256: step 0.1<br>batch 1024: step ?")], [(660,"eq","4 × 0.1 = "+g("0.4"),"answer:nought-0.4")],
 "Scale the step with the batch", "20.1 Convolution", r'''
const A = add("g", {}), n1 = net(A, [2, 3, 2], [150, 330, 230, 380], 22), n2 = add("g", {}, A), nn = net(n2, [5, 9, 9, 5], [520, 110, 490, 850], 24, RED);
const B = add("g", {}), P = plane({ x: [-1, 7], y: [-1, 7], parent: B }), T = [4.6, 3.4], ex = seq(16, (i) => [T[0] + 1.35 * nrm(i, 71), T[1] + 1.35 * nrm(i, 72)]), av = (n) => [0, 1].map((k) => sum(ex.slice(0, n).map((e) => e[k])) / n), ea = ex.map((e, i) => add("path", { d: arrow(P.X(0), P.Y(0), P.X(e[0]), P.Y(e[1]), 7), fill: TB }, B)), aa = add("path", { fill: RED }, B);
const C = add("g", {}), cl = [[4, 300], [16, 770]].map(([n, x], c) => { const S = 215 / Math.sqrt(n) , o = add("g", {}, C); [1, 2].forEach((k) => add("circle", { cx: x, cy: 520, r: S * k, fill: "none", stroke: RULE, "stroke-width": 5 }, o)); const ds = seq(60, (i) => dot(o, x + S * nrm(i, [293, 436][c]), 520 + S * nrm(i, [226, 233][c]), 11, RED, { "fill-opacity": 0.65 })); dot(o, x, 520, 13, INK); mid(x, 900, `batch of ${n}`, "blue", o); return { o, ds }; }); mid(560, 85, "60 batches, 60 averages", "q", C);
const D = add("g", {}), G = plane({ x: [0, 8], y: [0, 8], parent: D }), pts = [[0.8, 7], [2.7, 4.2], [5.2, 2.2]], sm = [0, 1].map((i) => add("path", { fill: BLUE }, D)), bg = add("path", { fill: GOLD }, D), ds = pts.map((p) => dot(D, G.X(p[0]), G.Y(p[1]), 20, INK)); [0.7, 1.7, 2.9, 4.3, 5.9, 7.7].forEach((q) => D.insertBefore(add("circle", { cx: G.X(7), cy: G.Y(1.1), r: q * 116, fill: "none", stroke: TB, "stroke-width": 5, "clip-path": "url(#cD)" }, D), sm[0])); add("rect", { x: 95, y: 75, width: 930, height: 930 }, add("clipPath", { id: "cD" }, D)); const be = dot(D, 0, 0, 24, GOLD, { stroke: INK, "stroke-width": 6 });
const E = add("g", {}), LL = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: E }), need = (x) => 1.3 + 7.6 * Math.exp(-x / 2.1), zone = box(E, LL.X(6), 75, 1025 - LL.X(6), 930, TG, 0, { "fill-opacity": 0.5 }); curve(E, RED, 14).setAttribute("d", LL.path(need, 0, 10)); const ed = dot(E, 0, 0, 26, INK); add("text", { x: 130, y: 60, class: "q", text: "steps needed (sketch)" }, E); mid(560, 1052, "batch size", "sm q", E);
const W = add("g", {}), H = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: W }), wi = clip(W, [95, 75, 930, 930]), ws = [[7.4, 3.4, GREY, "narrow"], [5.4, 2.4, BLUE, "wide"], [3.4, 1.4, RED, "wider"]].map(([m, b0, c, s]) => ({ m, b0, p: curve(wi, c, 13), d: dot(W, 0, 0, 24, c), l: mid(0, 0, s, c === RED ? "red" : c === BLUE ? "blue" : "", W) })); add("text", { x: 120, y: 60, class: "q", text: "error (sketch)" }, W); mid(560, 1052, "step size", "sm q", W); const vl = add("line", { x1: H.X(5.4), x2: H.X(5.4), y1: 75, y2: 1005, stroke: GOLD, "stroke-width": 9, ...dash }, W);
const M = add("g", {}); net(M, [2, 3, 2], [150, 330, 230, 380], 22); net(M, [5, 9, 9, 5], [600, 110, 410, 850], 24, RED); const ma = add("path", { fill: GOLD }, M), mt = mid(265, 830, "tune here", "blue", M), mu = mid(800, 1035, "use here", "red", M);
const Z = add("g", {}), zb = seq(4, (i) => box(Z, 330 + i * 175, 240, 160, 160, BLUE, 12)), z1 = box(Z, 330 + 0, 240, 160, 160, BLUE, 12), zs = seq(4, (i) => box(Z, 330 + i * 175, 640, 160, 90, GOLD, 12)); mid(200, 335, "batch", "blue", Z); mid(200, 700, "step", "shade", Z);
lesson((t) => {
  set(A, { o: show(0.1, "noise-0.3") }); set(n2, { o: go("grow:bigger-0.3", 0.8) });
  set(B, { o: show("noise-0.2", "four-0.3") }); ea.forEach((e, i) => set(e, { o: go(`noise:each+${(i * 0.1).toFixed(1)}`) })); const a = av(16), s = go("noise:average-0.3", 0.9); set(aa, { d: s > 0.03 ? arrow(P.X(0), P.Y(0), P.X(a[0] * s), P.Y(a[1] * s), 18) : "" });
  set(C, { o: show("four-0.2", "trust-0.3") }); cl.forEach(({ o, ds: q }, c) => { set(o, { o: go(c ? "four:four" : "four") }); q.forEach((e, i) => set(e, { o: go(`${c ? "four:times" : "four"}+${(i * 0.02).toFixed(2)}`) })); });
  set(D, { o: show("trust-0.2", "limit-0.3") }); const X = (p) => [G.X(p[0]), G.Y(p[1])]; const t1 = go("trust:steadier-0.4", 0.9), t2 = go("trust:carry", 0.9), t3 = go("trust:double#2", 1.2); [t1, t2].forEach((u, i) => { const [x0, y0] = X(pts[i]), [x1, y1] = X(pts[i + 1]); set(sm[i], { d: u > 0.04 ? arrow(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, 13) : "" }); set(ds[i + 1], { o: u }); }); const [gx, gy] = X(pts[0]), tip = [pts[0][0] + 2 * (pts[1][0] - pts[0][0]), pts[0][1] + 2 * (pts[1][1] - pts[0][1])], [hx, hy] = X(tip); set(bg, { d: t3 > 0.03 ? arrow(gx, gy, gx + (hx - gx) * t3, gy + (hy - gy) * t3, 22) : "" }); set(be, { cx: hx, cy: hy, o: go("trust:double#2+1") });
  set(E, { o: show("limit-0.2", "width-0.3") }); const x = track(0.3, ["limit", 2, 4], ["limit:more-0.4", 2, 9.4]); set(ed, { cx: LL.X(x), cy: LL.Y(need(x)) }); set(zone, { o: go("limit:enough") });
  set(W, { o: show("width-0.2", "ml-0.3") }); const al = go("same-0.2", 1.6); ws.forEach(({ m, b0, p, d, l }, i) => { const c = m + (5.4 - m) * al, on = go(["width", "width:moves-0.3", "width:wider-0.2"][i]); set(p, { d: H.path((q) => b0 + 0.55 * (q - c) ** 2 + (q > c ? 0.5 * (q - c) ** 3 : 0), 0, 10, 200), o: on }); set(d, { cx: H.X(c), cy: H.Y(b0), o: on }); set(l, { x: H.X(c) - 0, y: H.Y(b0) + 72, o: on * (1 - al) }); }); set(vl, { o: go("same:best") });
  set(M, { o: show("ml-0.2", "quiz-0.4") }); const y = go("ml:copy", 1.1); set(ma, { d: y > 0.04 ? arrow(410, 520, 410 + 165 * y, 520, 20) : "" }); set(mt, { o: go("ml:small-0.3") }); set(mu, { o: go("ml:giant-0.4") });
  set(Z, { o: go("quiz", 0.4) }); zb.forEach((e, i) => set(e, { o: i ? go(`quiz:thousand+${i * 0.2}`) : 1 })); zs.forEach((e, i) => set(e, { o: i ? go(`answer:step+${i * 0.2}`) : 1 }));
});''')
