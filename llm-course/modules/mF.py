"""Module F, The learning machine: words and pictures of its five lessons."""
from kit import *
from inside import *

script("F1-one-artificial-neuron", title="One artificial neuron", yt="What Is a Neuron in AI? The Umbrella Test | ABC of LLMs F1",
 about="Should you take an umbrella? You weigh a few clues and decide. An artificial neuron does the same with a little arithmetic: multiply, add, and bend. Follow one neuron with real numbers. This is the smallest part of every language model.",
 learn=["What goes into an artificial neuron", "What weights and a bias are", "Why negative numbers switch it off", "Why there is a bend at the end", "How far this is from a real brain cell"],
 refs=[BLUE("But what is a neural network?", "neural-networks"), "McCulloch and Pitts, A Logical Calculus of the Ideas Immanent in Nervous Activity (1943): https://doi.org/10.1007/BF02478259", GBC],
 tags=["artificial neuron", "neural network basics", "weights and bias", "ReLU"],
 lines=[
 ("open", "Should you take an umbrella? You look at a few clues, and you decide. An artificial neuron works in the same way.", .9, "The umbrella question"),
 ("clues", "Three clues come in, each one a number. How dark are the clouds? Zero point nine. How likely is rain in the forecast? Zero point seven. Are you staying home? Zero, for no.", 1.1),
 ("weights", "Not every clue counts the same. So each one has a weight. Clouds, two. Forecast, three. Staying home, minus four. That one speaks against the umbrella.", 1.1, "Weights, a sum and a bend"),
 ("sum", "Multiply each clue by its weight, and add them up. One point eight, plus two point one, plus zero. That makes three point nine.", 1),
 ("bias", "Then subtract two. This is the bias. It means that weak clues alone are not enough. One point nine is left.", 1),
 ("bend", "Last comes the bend. If the result is below zero, the neuron says zero. If it is above, it passes the number on.", 1),
 ("home", "Now stay home. Minus four pulls the total down to minus two point one. The neuron stays silent.", 1.2, "Change one clue"),
 ("why", "Why bend at all? Without it, a million neurons together could only draw straight lines. The bends let them build any shape.", 1),
 ("brain", "The name comes from brain cells. But this is only a bit of arithmetic, much simpler than a living cell.", 1),
 ("quiz", "Your turn. The clouds are zero point one, the forecast is zero point one, and you are going out. Is the neuron on or off?", 5, "Your turn"),
 ("answer", "Off. Zero point two plus zero point three, minus two, is below zero. No umbrella today.", 1),
 ("end", "Multiply, add, bend. That is one neuron.", 1)])

script("F2-layers-of-neurons", title="Layers of neurons", yt="How 26 Tiny Neurons Can Read Your Handwriting | ABC of LLMs F2",
 about="One neuron can hardly do anything. Put a few in layers and they can read handwriting. This tiny network has only 26 neurons. It was trained for this lesson, and every number you see comes from it.",
 learn=["How a picture becomes numbers", "What a layer of neurons is", "How each layer builds on the one before", "Why the middle is hard to read", "How this compares with a language model"],
 refs=[DIGITS, BLUE("But what is a neural network?", "neural-networks"), GBC],
 tags=["neural network layers", "hidden layer", "digit recognition", "deep learning basics"],
 lines=[
 ("open", "One neuron can hardly do anything. So let us connect twenty six of them, and let them read handwriting.", .9, "26 neurons read a digit"),
 ("pic", "This is a small picture of a handwritten three. It has sixty four squares. Each one is a number, for how much ink it has.", 1.1),
 ("first", "All sixty four numbers go to a first layer of sixteen neurons. Each neuron weighs every square in its own way.", 1, "Layer after layer"),
 ("lit", "For this picture, some stay silent. Others light up.", 1),
 ("second", "Their answers go on to a second layer. It has ten neurons, one for each digit, from zero to nine.", 1),
 ("three", "And the neuron for three wins. The network is almost completely sure.", 1.1),
 ("seven", "Give it a seven. Now other neurons light up in the middle, and a different one wins at the end.", 1.1),
 ("score", "On pictures that it had never seen, it was right about ninety seven times in a hundred.", 1, "How good is it?"),
 ("deep", "Each layer works with what the layer before it found. Ink, then patterns, then a digit. That is why more layers can handle harder things.", 1),
 ("murky", "But do not expect a neat label on every neuron. What the middle ones look for is often hard to put into words.", 1),
 ("quiz", "Your turn. In a language model, the last layer has no digits. What does it have one neuron for?", 4.5, "Your turn"),
 ("answer", "Every token it knows. Its answer is a score for each possible next piece of text.", 1),
 ("end", "Simple parts, in layers, can do what no single part can.", 1)])

script("F3-measuring-a-mistake", title="Measuring a mistake", yt="How AI Measures Its Own Mistakes: Loss | ABC of LLMs F3",
 about="To learn, a model must know how wrong it was. The measure is called loss, and it is really a measure of surprise. See the real surprise of GPT-2 when a sentence ends with edge, with mat, and with Tuesday.",
 learn=["What loss means", "Why loss is a measure of surprise", "Real surprise scores from GPT-2", "Why being sure and wrong costs the most", "What one number says about a whole model"],
 refs=[BIG, "Shannon, A Mathematical Theory of Communication (1948): https://doi.org/10.1002/j.1538-7305.1948.tb01338.x", "The surprise score is minus the natural logarithm of the chance the model gave to the right token. It is called cross-entropy loss."],
 tags=["loss function", "cross entropy", "surprise", "how AI learns"],
 lines=[
 ("open", "To get better at anything, you must know how wrong you were. So how do you measure a wrong guess about a word?", 1, "How wrong was it?"),
 ("hide", "Take a real sentence, and hide the last word. The cat sat on the. The model gives a chance to every possible word.", 1),
 ("show", "Then we show the real word. How surprised is the model?", .9, "Surprise as a number"),
 ("edge", "If the word is edge, the model gave it eight percent. A small surprise. Two point five.", 1),
 ("mat", "If it is mat, the model gave it only half a percent. A bigger surprise. Five point three.", 1),
 ("tue", "And if it is Tuesday? The model gave that almost no chance. A huge surprise. Twelve point nine.", 1.2),
 ("curve", "Here is the whole rule. If the model was sure and right, the surprise is zero. The smaller the chance it gave, the faster the surprise climbs.", 1.1, "The curve of surprise"),
 ("loss", "This number is called the loss. During training, it is averaged over billions of words.", 1),
 ("low", "A model that knew nothing, and gave every token the same chance, would score ten point eight. Learning means pushing that number down.", 1.1),
 ("honest", "One thing to remember. Low loss means good at guessing text. It does not mean that everything it says is true.", 1),
 ("quiz", "Your turn. Two models are wrong. One gave the right word a chance of ten percent. The other gave it one percent. Which one has the bigger loss?", 5, "Your turn"),
 ("answer", "The one with one percent. It was more surprised by the truth.", 1),
 ("end", "Loss measures surprise. Learning makes it smaller.", 1)])

script("F4-learning-by-small-steps", title="Learning by small steps", yt="How AI Actually Learns: Downhill in the Fog | ABC of LLMs F4",
 about="A network starts out knowing nothing. Then it takes thousands of tiny steps downhill. This lesson explains gradient descent and backpropagation without formulas, and follows a real network from guessing to reading digits.",
 learn=["Why learning is like walking downhill in fog", "What the slope tells every weight", "How backpropagation finds all slopes in one sweep", "Why the size of the step matters", "A real network, step by step"],
 refs=[DIGITS, BLUE("Gradient descent, how neural networks learn", "gradient-descent"), "Rumelhart, Hinton and Williams, Learning representations by back-propagating errors (1986): https://doi.org/10.1038/323533a0", GBC],
 tags=["gradient descent", "backpropagation", "how neural networks learn", "learning rate"],
 lines=[
 ("open", "You stand on a hill, in thick fog. You want to reach the valley, but you cannot see it. What do you do?", 1.1, "Down a hill in the fog"),
 ("feel", "You feel the ground with your feet. Then you take a small step down. And again.", 1),
 ("hill", "A network learns in the same way. The height of the hill is the loss, how wrong it is. Your place on the hill is the setting of its weights.", 1.1),
 ("slope", "For every weight, we ask one question. If I turn it up a little, does the loss go up or down? That is the slope.", 1, "Which way is down?"),
 ("back", "A big model has billions of weights. Testing them one by one would take forever. A clever method finds all the slopes in one sweep.", 1),
 ("prop", "It starts at the mistake, and passes the blame backwards, layer by layer. This is called backpropagation.", 1.1),
 ("step", "Then every weight moves a tiny bit downhill. Too tiny, and it takes forever. Too big, and it jumps right over the valley.", 1.1, "The size of a step"),
 ("real", "Watch our digit reader learn. At the start, it is right twelve times in a hundred. It is only guessing.", 1, "Watch a real network learn"),
 ("grow", "After fifty steps, sixty four. After one hundred, eighty eight. After fifteen hundred, more than ninety seven.", 1.2),
 ("same", "Nobody told it what a three looks like. It only got examples, and small steps.", 1),
 ("quiz", "Your turn. Turning a weight up makes the loss go up. Which way should the weight go?", 4, "Your turn"),
 ("answer", "Down. Always the way that makes the loss smaller.", 1),
 ("end", "Measure the mistake. Step downhill. Repeat.", 1)])

script("F5-what-large-means", title="What large means", yt="How Big Is a Large Language Model? From 1,210 to 2.8 Trillion | ABC of LLMs F5",
 about="Parameters are the numbers that a model learns. Our digit reader has 1,210. Some language models have trillions. If you counted one number every second, how long would it take? This lesson makes the word large something you can feel.",
 learn=["What a parameter is", "Real sizes from 2019 to 2026", "What a trillion feels like", "Why some models use only part of themselves at a time", "Why bigger is not always better"],
 refs=["GPT-2 Small, 124 million parameters: https://huggingface.co/openai-community/gpt2", "Brown et al., Language Models are Few-Shot Learners, GPT-3 (2020): https://arxiv.org/abs/2005.14165", "Moonshot AI, Kimi K3 model card, 2.8 trillion parameters, 104 billion active, read on 22 December 2026: https://huggingface.co/moonshotai/Kimi-K3", "Hoffmann et al., Training Compute-Optimal Large Language Models, a 70 billion model that beat larger ones (2022): https://arxiv.org/abs/2203.15556"],
 tags=["parameters", "how big is GPT", "trillion parameters", "model size"],
 lines=[
 ("open", "They are called large language models. But how large is large?", 1, "What we count"),
 ("knob", "Think of every weight as a small knob that training has turned to the right place. Weights and biases together are called parameters.", 1),
 ("digit", "Our little digit reader has one thousand two hundred and ten.", 1, "From thousands to trillions"),
 ("gpt2", "The smallest GPT-2, from 2019, has one hundred and twenty four million. GPT-3, from 2020, has one hundred and seventy five billion.", 1.1),
 ("kimi", "And Kimi K3, an open model from 2026, has two point eight trillion.", 1.1),
 ("count", "Can you feel that? Count one knob every second. The digit reader takes twenty minutes.", 1, "Counting the knobs"),
 ("years", "GPT-2 takes about four years. GPT-3, five and a half thousand years. And Kimi K3, almost ninety thousand years.", 1.3),
 ("part", "Not all of them work at once. Kimi K3 uses about one hundred and four billion for each token, and the rest wait.", 1.1, "Is bigger better?"),
 ("secret", "For many well known models, the size is a secret. So be careful with the numbers that people quote.", 1),
 ("better", "And bigger is not always better. A smaller model with better training can beat a larger one. It is also cheaper, and may even run on your phone.", 1),
 ("quiz", "Your turn. Which is closer to the truth? Parameters are facts in a list. Or, parameters are the settings of a machine.", 4.5, "Your turn"),
 ("answer", "Settings of a machine. What it knows is spread over many of them at once.", 1),
 ("end", "Large means billions of learned numbers, sometimes trillions.", 1)])

NET = "const NET = " + (Path(__file__).parent / "digits.json").read_text() + r""";
// A small picture of 8 by 8 squares; v from 0 to 16 is the ink.
const pic = (px, x, y, s, p) => { const g = G(p); box(x - 6, y - 6, 8 * s + 12, 8 * s + 12, CREAM, g, { rx: 8, stroke: INK, "stroke-width": 5 }); g.c = px.map((v, i) => box(x + (i % 8) * s, y + Math.floor(i / 8) * s, s - 1, s - 1, INK, g, { "fill-opacity": (v / 16).toFixed(2) })); g.to = (q) => q.forEach((v, i) => set(g.c[i], { "fill-opacity": (v / 16).toFixed(2) })); return g; };
// The digit reader: picture, 16 neurons, 10 neurons. g.light(name, a, b, c) shows how far the signal has come.
const reader = (p) => { const g = G(p), HX = 590, OX = 890, hy = (i) => 110 + i * 57, oy = (i) => 135 + i * 88, l1 = G(g), l2 = G(g);
  g.w1 = Array.from({ length: 16 }, (_, i) => ln(`M385 ${430 + (i - 7.5) * 16}L${HX - 24} ${hy(i)}`, INK, 3, l1)); g.w2 = []; for (let i = 0; i < 16; i++) for (let j = 0; j < 10; j++) { const w = NET.V[j][i]; g.w2.push([ln(`M${HX + 24} ${hy(i)}L${OX - 34} ${oy(j)}`, w > 0 ? RED : BLUE, Math.min(7, Math.abs(w) * 2.4).toFixed(1), l2), i, j]); }
  g.pic = pic(NET.pic[3].px, 100, 300, 34, g); g.h = Array.from({ length: 16 }, (_, i) => dot(HX, hy(i), 23, CREAM, g, { stroke: INK, "stroke-width": 4 })); g.hf = Array.from({ length: 16 }, (_, i) => dot(HX, hy(i), 23, GOLD, g)); g.o = Array.from({ length: 10 }, (_, j) => { dot(OX, oy(j), 34, CREAM, g, { stroke: INK, "stroke-width": 4 }); const f = dot(OX, oy(j), 34, GOLD, g); T(OX, oy(j) + 17, String(j), "bare", g); return f; }); g.l1 = l1; g.l2 = l2;
  g.light = (k, a, b, c) => { const d = NET.pic[k]; g.pic.to(d.px); op(l1, 0.12 + 0.3 * a); const m = Math.max(...d.h); g.hf.forEach((e, i) => op(e, (b * Math.sqrt(d.h[i] / m)).toFixed(3))); g.w2.forEach(([e, i]) => op(e, (0.05 + 0.5 * Math.max(0, c) * (d.h[i] / m)).toFixed(3))); g.o.forEach((e, j) => op(e, (c * d.p[j]) / 100)); }; return g; };
"""

# ---------------------------------------------------------------- F1
page("F1-one-artificial-neuron", "One artificial neuron", "clues-0.3",
 d(330,"say","Three clues, three numbers","clues","weights-0.3") + d(330,"say","Each clue has a weight","weights","sum-0.3") + d(530,"mid blue","minus: it speaks against","weights:minus-0.2","sum-0.3") + d(330,"say","1. multiply and add","sum","why-0.3") + d(430,"say","2. take away the bias","bias","why-0.3") + d(530,"say red","3. bend","bend","why-0.3")
 + d(660,"mid","below zero becomes zero","bend:below-0.2","home-0.3") + d(660,"mid blue","stay home: no umbrella","home","why-0.3") + d(330,"say","Without bends: only straight lines","why:without-0.2","brain-0.3") + d(530,"say red","With bends: any shape","why:bends-0.2","brain-0.3") + d(330,"say","Named after brain cells","brain","quiz-0.4") + d(530,"mid","but only a bit of arithmetic","brain:arithmetic-0.8","quiz-0.4"),
 [(400,"say","On or off?"), (490,"mid q","clouds 0.1, forecast 0.1")], [(660,"eq red","off: −1.5","answer")],
 "Multiply, add, bend. That is one neuron.", "F2 Layers of neurons", KIT + IN + r"""
const umb = (p, c = RED) => { const g = G(p); add("path", { d: "M-130 0A130 120 0 0 1 130 0Q98 -34 65 0Q33 -34 0 0Q-33 -34 -65 0Q-98 -34 -130 0Z", fill: c }, g); ln("M0 -8V96Q0 130 -30 130Q-56 130 -56 104M0 -120V-140", INK, 13, g); return g; };
const cloud = (p, c = GREY) => { const g = G(p); add("path", { d: "M-70 40A44 44 0 0 1 -66 -44A60 60 0 0 1 44 -50A46 46 0 0 1 70 40Z", fill: c }, g); return g; };
const house = (p) => { const g = G(p); box(-46, -20, 92, 70, GOLD, g); add("path", { d: "M-64 -16L0 -70L64 -16Z", fill: INK }, g); box(-14, 8, 28, 42, INK, g); return g; };
const A = G(), bu = put(umb(A), 640, 560, 2), bc = put(cloud(A), 330, 260, 1.7), pm = put(man(BLUE, A), 300, 720, 1.6), qq = T(300, 515, "?", "xl", A);
const N = G(), Y = [200, 450, 700], W = [2, 3, -4], lk = W.map((w, i) => ln(`M330 ${Y[i]}L545 450`, w < 0 ? BLUE : RED, 6 + Math.abs(w) * 4, N)), wl = W.map((w, i) => T([438, 438, 480][i], [250, 430, 660][i], "× " + fix(w), w < 0 ? "blue" : "red", N));
const ic = [cloud(N), G(N), house(N)]; for (let i = 0; i < 3; i++) ln(`M${-26 + i * 26} -30L${-38 + i * 26} 26`, BLUE, 11, ic[1]); ["clouds", "forecast", "at home"].forEach((s, i) => T(150, Y[i] + 100, s, "sm q", N)); const cl = Y.map((y) => { const g = put(G(N), 285, y); dot(0, 0, 56, CREAM, g, { stroke: INK, "stroke-width": 6 }); g.t = T(0, 18, "0", "bare", g); return g; });
const oln = ln("M715 450H800", INK, 10, N), ce = dot(630, 450, 92, CREAM, N, { stroke: INK, "stroke-width": 8 }), ct = T(630, 474, "", "lg bare", N), bl = T(630, 610, "bias −2", "shade", N), out = put(umb(N), 915, 450, 0.75), ot = T(915, 680, "", "", N), eq = T(560, 940, "", "", N);
const B = G(), P = plane({ x: [0, 6], y: [-1.5, 1.5], box: [110, 170, 880, 700], step: [0, 0], parent: B }), tgt = add("path", { d: P.path((x) => Math.sin(x * 1.1), 0, 6), fill: "none", stroke: GOLD, "stroke-width": 16, "stroke-opacity": 0.6 }, B), str = add("path", { d: P.path((x) => 0.85 - 0.28 * x, 0, 6), fill: "none", stroke: BLUE, "stroke-width": 9 }, B), bent = ln("", RED, 9, B); T(560, 960, "ochre: the shape we want", "sm q", B);
const C1 = G(), cell = G(C1); for (let i = 0; i < 7; i++) { const a = i * 0.9 + 0.3, x = 330 + 170 * Math.cos(a), y = 330 + 170 * Math.sin(a); ln(`M330 330Q${330 + 120 * Math.cos(a + 0.4)} ${330 + 120 * Math.sin(a + 0.4)} ${x} ${y}L${330 + 215 * Math.cos(a + 0.18)} ${330 + 215 * Math.sin(a + 0.18)}M${x} ${y}L${330 + 215 * Math.cos(a - 0.2)} ${330 + 215 * Math.sin(a - 0.2)}`, "#a4573a", 15, cell); } dot(330, 330, 88, "#a4573a", cell); dot(330, 330, 34, INK, cell); ln("M400 350Q600 420 700 330T960 340", "#a4573a", 20, cell); T(330, 640, "a living cell", "", cell); const ar1 = G(C1); [700, 790, 880].forEach((y) => { ln(`M480 ${y}L680 790`, INK, 7, ar1); dot(470, y, 26, CREAM, ar1, { stroke: INK, "stroke-width": 6 }); }); ln("M730 790H860", INK, 7, ar1); dot(700, 790, 52, RED, ar1); T(660, 960, "2 × 0.9 + 3 × 0.7 − 2", "", ar1);
lesson((t) => {
  const last = t > at("end-0.3"), qz = t > at("quiz-0.2") && !last; op(A, show(0.1, "clues-0.3")); op(qq, go("open:take-0.3")); 
  op(N, last ? go("end-0.2") : Math.max(show("clues-0.1", "why-0.3"), show("quiz-0.1", "end-0.4")));
  const hm = !qz && !last ? go("home:minus-1.2", 0.5) : 0, val = qz ? [0.1, 0.1, 0] : [0.9, 0.7, hm > 0.5 ? 1 : 0], full = qz ? go("answer") : 1, sum = val.reduce((a, v, i) => a + v * W[i], 0), s2 = sum - 2, early = !qz && !last;
  const seen = (r) => (early ? go(r) : 1); cl.forEach((g, i) => { set(g.t, { text: fix(val[i], val[i] % 1 ? 1 : 0) }); op(g, seen(["clues:zero-0.2", "clues:zero#2-0.2", "clues:zero#3-0.3"][i])); }); put(ic[0], 140, 200, 0.75); put(ic[1], 150, 450, 1.4); put(ic[2], 150, 700, 1); lk.forEach((e, i) => { const k = seen(["weights:two-0.2", "weights:three-0.2", "weights:minus-0.2"][i]); op(e, k); op(wl[i], k); });
  op(ce, seen("weights-0.1")); const b = early ? go("bias:subtract-0.2") : full, bd = early ? go("bend:below-0.2") : full, sg = early ? go("sum:three-0.3") : full; set(ct, { text: fix(b > 0.5 ? s2 : sum, 1) }); op(ct, sg); ct.setAttribute("class", "lg bare " + ((b > 0.5 ? s2 : sum) < 0 ? "blue" : "red")); op(bl, b); op(out, (0.15 + 0.85 * (s2 > 0 ? 1 : 0)) * bd); set(ot, { text: s2 > 0 ? fix(s2, 1) : "0" }); op(ot, bd); op(oln, bd);
  const show1 = early ? show("sum:one-0.2", "bias-0.2") : 0; set(eq, { text: t < at("home-0.2") ? (t < at("bias-0.2") ? "1.8 + 2.1 + 0 = 3.9" : "3.9 − 2 = 1.9") : qz ? "0.2 + 0.3 − 2 = −1.5" : last ? "3.9 − 2 = 1.9" : "3.9 − 4 − 2 = −2.1" }); op(eq, early ? (t < at("bias-0.2") ? show1 : t < at("home-0.2") ? show("bias:one-0.3", "home-0.3") : go("home:minus-0.2")) : full);
  op(B, show("why-0.1", "brain-0.3")); op(str, show("why:without-0.3", "why:bends+0.3")); const n = Math.max(1, Math.round(1 + 11 * line("why:bends-0.2", 3))); let q = ""; for (let i = 0; i <= n; i++) { const x = (6 * i) / n; q += `${i ? "L" : "M"}${P.X(x).toFixed(1)} ${P.Y(Math.sin(x * 1.1)).toFixed(1)}`; } set(bent, { d: q }); op(bent, go("why:bends-0.2"));
  op(C1, show("brain-0.1", "quiz-0.4")); op(ar1, go("brain:arithmetic-0.8"));
});""")

# ---------------------------------------------------------------- F2
page("F2-layers-of-neurons", "Layers of neurons", "pic-0.3",
 d(330,"say","64 squares,<br>64 numbers","pic","first-0.3") + d(330,"say","Layer 1: 16 neurons","first","second-0.3") + d(450,"mid","ochre: how strongly each one lights up","lit","second-0.3") + d(330,"say","Layer 2: 10 neurons","second","seven-0.3") + d(450,"mid","one for each digit","second:one-0.2","three-0.3") + d(480,"title red","3","three:three-0.2","seven-0.3") + d(330,"say","Now a seven","seven","score-0.3") + d(480,"title red","7","seven:wins-0.6","score-0.3")
 + d(330,"title red","97%","score:ninety-0.3","deep-0.3") + d(480,"say","right on new pictures","score:ninety-0.3","deep-0.3") + d(330,"say","ink","deep:ink-0.2","murky-0.3") + d(430,"say","patterns","deep:patterns-0.2","murky-0.3") + d(530,"say red","a digit","deep:digit-0.2","murky-0.3") + d(330,"say","What do the middle ones look for?","murky","quiz-0.4") + d(530,"mid q","the 64 weights of six of them","murky","quiz-0.4"),
 [(400,"say","One neuron for each…?"), (500,"mid q","last layer of a language model")], [(660,"eq red","every token","answer")],
 "Simple parts, in layers, do what no single part can", "F3 Measuring a mistake", KIT + IN + NET + r"""
const A = G(), rd = reader(A), Z = G(), bigp = pic(NET.pic[3].px, 220, 200, 84, Z), nums = NET.pic[3].px.map((v, i) => T(220 + (i % 8) * 84 + 42, 200 + Math.floor(i / 8) * 84 + 58, String(v), "sm bare", Z)); nums.forEach((e, i) => { e.setAttribute("style", `font-size:40px;fill:${NET.pic[3].px[i] > 8 ? CREAM : INK}`); });
const S = G(), hun = Array.from({ length: 100 }, (_, i) => dot(155 + (i % 10) * 90, 130 + Math.floor(i / 10) * 90, 34, i < 97 ? GREEN : RED, S));
const M = G(), maps = [2, 5, 9, 10, 11, 15].map((n, k) => { const g = G(M), x = 110 + (k % 3) * 310, y = 170 + Math.floor(k / 3) * 400; box(x - 6, y - 6, 268, 268, CREAM, g, { rx: 8, stroke: INK, "stroke-width": 5 }); const w = NET.W[n], m = Math.max(...w.map(Math.abs)); w.forEach((v, i) => box(x + (i % 8) * 32, y + Math.floor(i / 8) * 32, 31, 31, v > 0 ? RED : BLUE, g, { "fill-opacity": (Math.abs(v) / m).toFixed(2) })); T(x + 128, y + 330, "?", "lg", g); return g; });
const Q = G(), toks = ["the", "cat", "un", "ing", "Tokyo", ".", "7", "star"], qs = toks.map((s, i) => { const y = 130 + i * 105, g = G(Q); dot(330, y, 38, i === 7 ? RED : CREAM, g, { stroke: INK, "stroke-width": 5 }); T(410, y + 17, s, "", g, "start"); return g; }), dots = T(330, 990, "… and thousands more", "sm q", Q, "start"), hq = Array.from({ length: 8 }, (_, i) => dot(330, 130 + i * 105, 38, CREAM, Q, { stroke: INK, "stroke-width": 5 }));
lesson((t) => {
  const last = t > at("end-0.3"); op(A, last ? go("end-0.2") : Math.max(show(0.1, "pic-0.3"), show("first-0.1", "score-0.3"), show("deep-0.1", "murky-0.3")));
  if (t < at("pic")) { const p = clamp((t - 1) / 4); rd.light(3, clamp(p * 3), clamp(p * 3 - 1), clamp(p * 3 - 2)); } else if (last) rd.light(3, 1, 1, 1); else if (t < at("seven-0.1")) rd.light(3, go("first:go-0.2", 1), go("lit:others-0.3", 0.8), go("three-0.1", 0.8) + 0.0); else if (t < at("deep-0.2")) rd.light(7, 1, go("seven:other-0.2"), go("seven:wins-0.5")); else rd.light(8, go("deep:ink-0.2"), go("deep:patterns-0.2"), go("deep:digit-0.2"));
  op(Z, show("pic-0.1", "first-0.3")); nums.forEach((e, i) => op(e, clamp((t - at("pic:number-0.8") - i * 0.02) / 0.3)));
  op(S, show("score-0.1", "deep-0.3")); hun.forEach((e, i) => op(e, clamp((t - at("score") - i * 0.03) / 0.2)));
  op(M, show("murky-0.1", "quiz-0.4")); maps.forEach((g, i) => op(g, go(at("murky") + i * 0.25, 0.4)));
  op(Q, show("quiz-0.1", "end-0.4")); const k = go("answer:every-0.1"); qs.forEach((g, i) => op(g, go(at("answer") + i * 0.12, 0.3))); hq.forEach((e) => op(e, 1 - k)); op(dots, k);
});""")

# ---------------------------------------------------------------- F3
page("F3-measuring-a-mistake", "Measuring a mistake", "hide-0.3",
 d(330,"say","Hide the last word","hide","show-0.3") + d(330,"say","How surprised is the model?","show","curve-0.3") + d(530,"mid q","real numbers from GPT-2 Large","edge","curve-0.3") + d(330,"say","Sure and right: no surprise","curve:sure-0.2","loss-0.3") + d(530,"say red","Small chance: big surprise","curve:smaller-0.2","loss-0.3")
 + d(330,"title red","loss","loss:called-0.2","honest-0.3") + d(480,"say","the average surprise","loss:averaged-0.2","honest-0.3") + d(620,"mid","knowing nothing: 10.8","low:ten-0.3","honest-0.3") + d(330,"say","Low loss: good at guessing text","honest","quiz-0.4") + d(530,"say red","Not the same as true","honest:mean-0.2","quiz-0.4"),
 [(400,"say","10% or 1%?"), (500,"mid q","Which has the bigger loss?")], [(660,"eq red","1%: loss 4.6","answer")],
 "Loss measures surprise. Learning makes it smaller.", "F4 Learning by small steps", KIT + IN + r"""
const A = G(), rw = row(["The", "cat", "sat", "on", "the", "edge"], 560, 210, A, { h: 110 }), hole = rw.all[5], cover = tile(rw.all[5].w + 8, 118, "?", GOLD, A, "bare", { stroke: INK, "stroke-width": 5 }); put(cover, hole.X, hole.Y); const b1 = bot(A), ch = hbars([["edge", 8.3], ["floor", 6.8], ["bed", 5.0], ["mat", 0.5], ["Tuesday", 0.0003]], A, { y: 390, dy: 125, h: 76, s: 62, fill: BLUE, say: (v) => (v < 0.01 ? "almost 0" : v.toFixed(1)) + (v < 0.01 ? "" : "%") });
const B = G(), names = ["edge", "mat", "Tuesday"], sb = hbars([["edge", 2.5], ["mat", 5.3], ["Tuesday", 12.9]], B, { y: 330, dy: 200, h: 110, s: 41, fill: RED, say: (v) => v.toFixed(1) }), pc = ["8.3%", "0.5%", "0.0003%"].map((s, i) => T(330, 436 + i * 200, "chance " + s, "sm q", B, "start")), b2 = bot(B), oh = add("ellipse", { cx: 0, cy: 16, rx: 14, ry: 18, fill: INK }, b2), mask = box(-40, -2, 80, 34, CREAM, b2); b2.insertBefore(mask, oh); T(560, 150, "surprise", "lg", B);
const C1 = G(), P = plane({ x: [0, 1], y: [0, 14], box: [190, 110, 800, 780], step: [0, 0], parent: C1 }), cur = ln("", RED, 11, C1), ax = ln("M190 110V890H990", INK, 5, C1); T(590, 985, "chance given to the right word", "sm q", C1); T(200, 965, "0%", "sm q", C1); T(985, 965, "100%", "sm q", C1, "end"); add("text", { x: 0, y: 0, "text-anchor": "middle", class: "sm q", text: "surprise", transform: "translate(150 500) rotate(-90)" }, C1); const pt = [[0.0833, 2.5, "edge 2.5"], [0.00488, 5.3, "mat 5.3"], [0.0000025, 12.9, "Tuesday 12.9"], [1, 0, "sure: 0"]].map(([x, y, s], i) => { const g = G(C1); dot(P.X(x), P.Y(y), 17, i === 3 ? GREEN : INK, g); T(P.X(x) + (i === 3 ? -30 : 34), P.Y(y) + (i === 3 ? -40 : 0), s, "sm", g, i === 3 ? "end" : "start"); return g; });
const D = G(), top0 = 170, bot0 = 930; ln(`M560 ${top0}V${bot0}`, INK, 6, D); const Yl = (v) => bot0 - (v / 12) * (bot0 - top0); [0, 2, 4, 6, 8, 10, 12].forEach((v) => { ln(`M540 ${Yl(v)}H580`, INK, 5, D); T(520, Yl(v) + 16, String(v), "sm q", D, "end"); }); const nk = G(D); T(610, Yl(10.8) + 16, "knows nothing: 10.8", "red sm", nk, "start"); dot(560, Yl(10.8), 20, RED, nk); const dn = arr(GOLD, D, 26), dl = T(730, 700, "learning", "shade", D, "start"), lt = T(300, 560, "loss", "lg", D, "end");
const H = G(), hb = bubble(150, 230, 820, 220, H, "l"); para(560, 330, ["The Moon is made", "of green cheese."], "bare", H, "middle", 76); const hr = put(bot(H), 230, 660, 1.1), lk = T(700, 640, "a well-known phrase: easy to guess", "sm", H), nt = T(690, 740, "but not true", "red lg", H);
const Q = G(), qb = hbars([["10%", 2.3], ["1%", 4.6]], Q, { y: 380, dy: 260, h: 130, s: 125, first: BLUE, fill: RED, say: (v) => v.toFixed(1) }); T(300, 200, "chance given to the right word", "sm q", Q, "start"); qb.b.forEach((q) => op(q, 1));
lesson((t) => {
  op(A, show(0.1, "edge-0.3")); b1.setAttribute("opacity", 0); rw.all.forEach((e, i) => op(e, go(1 + i * 0.25, 0.3))); const f = go("show:show-0.1", 0.5); put(cover, hole.X, hole.Y - 130 * f, 1, 8 * f); op(cover, go("hide:hide-0.1", 0.3)); op(hole.say, 1 - show("hide:hide-0.1", "show:show-0.1", 0.3)); op(cover.say, 1 - 0.0 * f); ch.b.forEach((q, i) => { const k = go(aft("hide:gives", i * 0.15), 0.6); ch.to(i, q.v * k, k); });
  op(B, show("edge-0.1", "curve-0.3")); let boo = 0; sb.b.forEach((q, i) => { const k = go(["edge:small-0.2", "mat:bigger-0.2", "tue:huge-0.2"][i], 0.8); sb.to(i, q.v * k, k); op(pc[i], go(names[i] === "edge" ? "edge" : i === 1 ? "mat" : "tue:tuesday-0.2")); boo = Math.max(boo, k * [0.2, 0.45, 1][i]); }); put(b2, 900, 250, 0.9 + 0.2 * boo * (1 + 0.1 * Math.sin(t * 20) * boo)); op(oh, boo); op(mask, Math.min(1, boo * 8)); set(oh, { ry: 4 + 16 * boo }); b2.look(-0.6, 0.6, t);
  op(C1, show("curve-0.1", "loss-0.3")); const u = line("curve", 4), xs = []; for (let i = 0; i <= 160; i++) { const y = (13.4 * i) / 160 * u; xs.push(`${P.X(Math.exp(-y)).toFixed(1)} ${P.Y(y).toFixed(1)}`); } set(cur, { d: "M" + xs.join("L") }); pt.forEach((g, i) => op(g, i === 3 ? go("curve:sure-0.2") : go(aft("curve:smaller", i * 0.4))));
  const last = t > at("end-0.3"); op(D, last ? go("end-0.2") : show("loss-0.1", "honest-0.3")); op(nk, last ? 1 : go("low:ten-0.3")); const g1 = last ? 1 : go("low:pushing-0.6", 1.4); dn.to(560 + 90, Yl(10.2), 650, mix(Yl(10.1), Yl(3), g1)); op(dn, g1); op(dl, g1);
  op(H, show("honest-0.1", "quiz-0.4")); hr.look && hr.look(0.6, -0.8, t); op(lk, go("honest:guessing-0.2")); op(nt, go("honest:true-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); qb.b.forEach((q, i) => { const k = go("answer", 0.8); set(q.r, { width: 125 * q.v * k }); set(q.n, { x: 350 + 125 * q.v * k, text: q.v.toFixed(1), o: k }); });
});""")

# ---------------------------------------------------------------- F4
page("F4-learning-by-small-steps", "Learning by small steps", "feel-0.3",
 d(330,"say","Feel the slope.<br>Small step down.","feel","hill-0.3") + d(330,"say","height = the loss","hill:height-0.2","slope-0.3") + d(430,"say","place = the weights","hill:place-0.2","slope-0.3") + d(330,"say","Turn it up a little: better or worse?","slope","back-0.3") + d(530,"say red","That is the slope","slope:slope-0.4","back-0.3")
 + d(330,"say","All slopes in one sweep","back:clever-0.2","step-0.3") + d(530,"mid red","backpropagation","prop:called-0.2","step-0.3") + d(330,"say","How big a step?","step","real-0.3") + d(330,"say","Our digit reader, learning","real","same-0.3") + d(530,"mid q","tested on pictures it never saw","real","same-0.3") + d(330,"say","Only examples, and small steps","same","quiz-0.4"),
 [(400,"say","Up is worse. Which way?")], [(660,"eq red","down","answer")],
 "Measure the mistake. Step downhill. Repeat.", "F5 What large means", KIT + IN + NET + r"""
const F = (x) => 0.55 * (x - 6.4) ** 2 * 0.16 + 0.1 * Math.sin(x * 1.5 + 0.7) + 0.7, HX = (x) => 110 + x * 90, HY = (v) => 900 - v * 150, slope = (x) => (F(x + 0.01) - F(x - 0.01)) / 0.02;
const way = [0.9]; for (let i = 0; i < 60; i++) way.push(way[i] - 0.22 * slope(way[i])); const place = (n) => { const i = Math.min(59, Math.floor(n)); return mix(way[i], way[i + 1], clamp(n - i)); };
const A = G(); let hd = "M110 1000"; for (let i = 0; i <= 103; i++) hd += `L${(HX(i / 10) - 0).toFixed(1)} ${HY(F(i / 10)).toFixed(1)}`; add("path", { d: hd + "L1037 1000Z", fill: GREEN, "fill-opacity": 0.85 }, A); const pr = man(RED, A), ball = dot(0, 0, 26, RED, A, { stroke: INK, "stroke-width": 5 }), fc = add("clipPath", { id: "fogc" }, A), fcr = box(95, 60, 942, 940, INK, fc), fg = add("g", { "clip-path": "url(#fogc)" }, A), fog = [...Array(9)].map((_, i) => add("ellipse", { cx: 0, cy: 330 + (i % 3) * 190, rx: 330, ry: 120, fill: "#e6ddca", "fill-opacity": 0.8 }, fg)), hv = ln("", INK, 6, A, { "stroke-dasharray": "14 12" }), hl = T(0, 0, "loss", "sm", A, "start"), pl = T(0, 0, "setting of the weights", "sm", A);
const K = G(), kn = G(K); dot(0, 0, 170, INK, kn); ln("M0 -60V-140", GOLD, 24, kn); T(560, 170, "one weight", "", K); const cr = ln("M590 270A190 190 0 0 1 740 420", GOLD, 14, K), hd2 = add("path", { d: "M-26 -6L26 -6L0 40Z", fill: GOLD }, K); put(hd2, 744, 420, 1, -10); const kl = T(560, 800, "", "lg", K), kb = G(K); ln("M330 900H790", INK, 6, kb); const kr = box(330, 870, 0, 60, RED, kb);
const D = G(), cols = [4, 6, 6, 3], nx = (c) => 170 + c * 255, ny = (c, i) => 480 + (i - (cols[c] - 1) / 2) * 130, ed = [], nd = []; cols.forEach((n, c) => { for (let i = 0; i < n; i++) if (c < 3) for (let j = 0; j < cols[c + 1]; j++) ed.push([ln(`M${nx(c)} ${ny(c, i)}L${nx(c + 1)} ${ny(c + 1, j)}`, PALE, 5, D), ln(`M${nx(c)} ${ny(c, i)}L${nx(c + 1)} ${ny(c + 1, j)}`, GOLD, 7, D), c]); }); cols.forEach((n, c) => { for (let i = 0; i < n; i++) nd.push([dot(nx(c), ny(c, i), 34, CREAM, D, { stroke: INK, "stroke-width": 5 }), dot(nx(c), ny(c, i), 34, RED, D), c]); }); const mis = T(935, 200, "mistake", "red", D), ba = arr(RED, D, 20);
const S = G(), bowl = (x) => x * x, trio = [["too tiny", 0.03], ["about right", 0.3], ["too big", 1.03]].map(([w, lr], k) => { const g = G(S), y0 = 290 + k * 330, X = (x) => 400 + x * 250, Y = (v) => y0 - v * 170; let p = ""; for (let i = 0; i <= 60; i++) { const x = -1.15 + (2.3 * i) / 60; p += `${i ? "L" : "M"}${X(x).toFixed(1)} ${Y(bowl(x)).toFixed(1)}`; } ln(p, INK, 8, g); const pts = [-0.95]; for (let i = 0; i < 8; i++) pts.push(pts[i] - lr * 2 * pts[i]); g.p = pts; g.X = X; g.Y = Y; g.tr = ln("", [BLUE, GREEN, RED][k], 6, g); g.b = dot(0, 0, 22, [BLUE, GREEN, RED][k], g, { stroke: INK, "stroke-width": 4 }); T(780, y0 - 70, w, ["blue", "", "red"][k], g, "start").setAttribute("style", k === 1 ? "fill:" + GREEN : ""); return g; });
const L1 = G(), P = plane({ x: [0, 1500], y: [0, 100], box: [190, 120, 800, 760], step: [0, 0], parent: L1 }), log = NET.log.filter((r) => r[0] <= 1500), curve = ln("", RED, 11, L1), ax = ln("M190 120V880H990", INK, 5, L1); [0, 25, 50, 75, 100].forEach((v) => T(170, P.Y(v) + 16, v + "%", "sm q", L1, "end")); [0, 500, 1000, 1500].forEach((v) => T(P.X(v), 945, String(v), "sm q", L1)); T(590, 1005, "training steps", "sm q", L1); const mk = [[0, 11.7, "12%", 60, 10], [50, 63.9, "64%", 40, 30], [100, 88.1, "88%", 50, 40], [1500, 97.5, "97%", -20, 100]].map(([x, y, s, a, b]) => { const g = G(L1); dot(P.X(x), P.Y(y), 18, INK, g); T(P.X(x) + a, P.Y(y) + b, s, "", g, x === 1500 ? "end" : "start"); return g; });
const X4 = G(), ex = [3, 7, 8, 0].map((k, i) => { const x = 150 + (i % 2) * 450, y = 130 + Math.floor(i / 2) * 450, g = G(X4); pic(NET.pic[k].px, x, y, 38, g); T(x + 152, y + 375, "this is a " + k, "sm", g); return g; });
const Q = G(), qk = put(G(Q), 560, 480); dot(0, 0, 200, INK, qk); const qh = G(qk); ln("M0 -70V-165", GOLD, 28, qh); const up = T(860, 330, "up: worse", "red", Q), dw = T(260, 330, "down", "", Q);
const accAt = (s) => { for (let i = 1; i < log.length; i++) if (s <= log[i][0]) return mix(log[i - 1][2], log[i][2], (s - log[i - 1][0]) / (log[i][0] - log[i - 1][0])); return log[log.length - 1][2]; };
lesson((t) => {
  const last = t > at("end-0.3"), clear = last ? 1 : go("hill-0.1", 1); op(A, last ? go("end-0.2") : show(0.1, "slope-0.3")); const n = last ? 6 + (t - at("end")) * 4 : t < at("feel:step") ? 0 : t < at("hill") ? Math.floor((t - at("feel:step")) / 0.5) + clamp(((t - at("feel:step")) % 0.5) / 0.3) : 6 + clamp((t - at("hill")) / 6) * 14, x = place(n), px = HX(x), py = HY(F(x)); put(pr, px, py - 84, 0.8); op(pr, 1 - clear); put(ball, 0, 0); set(ball, { cx: px, cy: py - 24 }); op(ball, clear); fog.forEach((e, i) => { set(e, { cx: ((i * 260 + t * 18) % 1100) }); op(e, 1 - clear); });
  const h1 = last ? 0 : go("hill:height-0.2"), h2 = last ? 0 : go("hill:place-0.2"); set(hv, { d: `M${px} ${py}V1000` }); op(hv, h1); set(hl, { x: px + 24, y: py + 110 }); op(hl, h1); set(pl, { x: Math.max(330, px), y: 1050 }); op(pl, h2);
  op(K, show("slope-0.1", "back-0.3")); const tw = go("slope:turn-0.2", 0.7); put(kn, 560, 460, 1, 40 * tw); op(cr, tw); op(hd2, tw); const w = go("slope:loss-0.2", 0.8); set(kr, { width: 230 + 160 * w, fill: RED }); set(kl, { text: "loss" }); 
  op(D, show("back-0.1", "step-0.3")); const f = t < at("prop") ? -1 : ((t - at("prop:mistake")) / 1.1); ed.forEach(([, e, c]) => op(e, clamp(f - (2 - c)) * 0.9)); nd.forEach(([, e, c]) => op(e, clamp((f - (2.6 - c)) * 2) * 0.85)); op(mis, go("prop:mistake-0.2")); const bk = go("prop:backwards-0.3", 1.4); ba.to(935, 930, mix(934, 180, bk), 930); op(ba, bk);
  op(S, show("step-0.1", "real-0.3")); trio.forEach((g, k) => { const st = at(["step:tiny#2-0.3", "step-0.1", "step:big-0.3"][k]); op(g, k === 1 ? 1 : go(["step:tiny#2-0.4", 0, "step:big-0.4"][k])); const m = Math.max(0, (t - st) / 0.55), i = Math.min(7, Math.floor(m)), u = i >= 7 ? 1 : clamp((m - i) * 1.6), x = mix(g.p[i], g.p[i + 1], u), hop = k === 2 ? 0.35 * Math.sin(Math.PI * u) : 0; set(g.b, { cx: g.X(x), cy: g.Y(bowl(x) + hop * 0.2) - 18 }); });
  op(L1, show("real-0.1", "same-0.3")); const sN = track(0, ["grow:fifty-0.2", 0.8, 50], ["grow:hundred-0.5", 0.8, 100], ["grow:fifteen-0.3", 1.6, 1500]); let cd = `M${P.X(0)} ${P.Y(11.7)}`; log.forEach((r) => { if (r[0] <= sN && r[0]) cd += `L${P.X(r[0]).toFixed(1)} ${P.Y(r[2]).toFixed(1)}`; }); cd += `L${P.X(sN).toFixed(1)} ${P.Y(accAt(sN)).toFixed(1)}`; set(curve, { d: cd }); mk.forEach((g, i) => op(g, [go("real:twelve-0.2"), go("grow:fifty+0.3"), go("grow:hundred+0.1"), go("grow:fifteen+1")][i]));
  op(X4, show("same-0.1", "quiz-0.4")); ex.forEach((g, i) => op(g, go(aft("same", 0.2 + i * 0.4), 0.3)));
  op(Q, show("quiz-0.1", "end-0.4")); const q1 = go("quiz:up-0.2", 0.7), q2 = go("answer:down", 0.7); put(qh, 0, 0, 1, 45 * q1 - 95 * q2); op(up, q1); op(dw, q2);
});""")

# ---------------------------------------------------------------- F5
page("F5-what-large-means", "What “large” means", "knob-0.3",
 d(330,"say","Weights are like knobs","knob","digit-0.3") + d(530,"say red","parameters","knob:called-0.2","digit-0.3") + d(330,"say","How many parameters?","digit","count-0.3") + d(530,"mid q","each step on the scale is ten times more","gpt2","count-0.3") + d(330,"say","Count one every second","count","part-0.3")
 + d(330,"say","104 billion at work, the rest wait","part","secret-0.3") + d(530,"mid q","Kimi K3, model card,<br>December 2026","part","secret-0.3") + d(330,"say","Many sizes are secret","secret","better-0.3") + d(330,"say","Bigger is not always better","better","quiz-0.4"),
 [(400,"say","Facts in a list, or settings of a machine?")], [(660,"say red","settings of a machine","answer")],
 "Large: billions of learned numbers, or more", "G1 Words that look at each other", KIT + IN + r"""
const rnd = rng(11), A = G(), knob = (x, y, r, p) => { const g = put(G(p), x, y); dot(0, 0, r, INK, g); g.h = ln(`M0 ${-r * 0.3}V${-r * 0.82}`, GOLD, r * 0.17, g); g.a = rnd() * 280 - 140; return g; }, ks = Array.from({ length: 36 }, (_, i) => knob(170 + (i % 6) * 156, 150 + Math.floor(i / 6) * 156, 62, A));
const B = G(), DATA = [["digit reader", 1210, "1,210"], ["GPT-2 Small", 124e6, "124 million"], ["GPT-3", 175e9, "175 billion"], ["Kimi K3", 2.8e12, "2.8 trillion"]], bs = DATA.map(([n, v, s], i) => { const y = 190 + i * 220, g = G(B); T(110, y - 24, n, "", g, "start"); g.s = T(1010, y - 24, s, i === 3 ? "red" : "", g, "end"); g.r = box(110, y, 0, 72, i === 3 ? RED : BLUE, g, { rx: 8 }); g.w = Math.log10(v) * 72; for (let k = 1; k <= 12; k++) ln(`M${110 + k * 72} ${y + 80}V${y + 94}`, GREY, 4, g); return g; });
const C1 = G(), cs = DATA.map(([n], i) => { const y = 190 + i * 220, g = G(C1); T(110, y + 16, n, "q", g, "start"); g.v = T(1010, y + 16, ["20 minutes", "4 years", "5,500 years", "90,000 years"][i], ["", "", "lg", "lg red"][i], g, "end"); ln(`M110 ${y + 66}H1010`, PALE, 5, g); return g; }), clk = G(C1);
const D = G(), cell = Array.from({ length: 108 }, (_, i) => box(130 + (i % 12) * 73, 150 + Math.floor(i / 12) * 73, 60, 60, [5, 38, 66, 97].includes(i) ? GOLD : PALE, D, { rx: 10 })); T(560, 890, "104 of 2,800 billion", "", D); T(560, 960, "about 4 squares in 108", "sm q", D);
const S = G(), safe = put(G(S), 560, 520); box(-270, -270, 540, 540, INK, safe, { rx: 40 }); box(-220, -220, 440, 440, GREY, safe, { rx: 20 }); T(0, 60, "?", "xl on", safe).setAttribute("style", "font-size:260px"); T(560, 900, "“about a trillion”, says somebody", "sm q", S);
const M = G(), br = put(bot(M), 330, 560, 2), sm = bot(M), ph = G(M); box(700, 330, 270, 500, INK, ph, { rx: 40 }); box(722, 372, 226, 410, CREAM, ph, { rx: 12 }); M.appendChild(sm); const st = T(835, 260, "", "", M);
const Q = G(), ql = G(Q); sheet(120, 230, 400, 560, ql); ["Tokyo: Japan", "Paris: France", "2 + 2: 4", "sky: blue"].forEach((s, i) => T(160, 330 + i * 120, s, "sm bare", ql, "start")); T(320, 880, "a list", "", ql); const qk = Array.from({ length: 12 }, (_, i) => knob(660 + (i % 3) * 140, 290 + Math.floor(i / 4 * 1) * 0 + Math.floor(i / 3) * 145, 56, Q)); T(800, 880, "settings", "", Q); const ring = add("rect", { x: 570, y: 190, width: 460, height: 740, rx: 40, fill: "none", stroke: GOLD, "stroke-width": 12 }, Q);
lesson((t) => {
  const last = t > at("end-0.3"); op(A, last ? go("end-0.2") : show(0.1, "digit-0.3")); ks.forEach((g, i) => { const k = last ? 1 : go(1 + (i % 7) * 0.4, 1.6) * 0.5 + 0.5 * go(aft("knob:turned", (i % 5) * 0.12 - 0.3), 1); set(g.h, { transform: `rotate(${(g.a * k).toFixed(1)})` }); });
  op(B, show("digit-0.1", "count-0.3")); bs.forEach((g, i) => { const k = go(["digit:one-0.3", "gpt2:one-0.2", "gpt2:gpt-3-0.2", "kimi:two-0.3"][i], 0.9); op(g, i ? go(["", "gpt2-0.1", "gpt2:gpt-3-0.4", "kimi-0.1"][i]) : 1); set(g.r, { width: Math.max(1, g.w * k) }); op(g.s, k); });
  op(C1, show("count-0.1", "part-0.3")); cs.forEach((g, i) => op(g.v, go(["count:twenty-0.2", "years:four-0.2", "years:five-0.2", "years:almost-0.2"][i], 0.4)));
  op(D, show("part-0.1", "secret-0.3")); cell.forEach((e, i) => { if ([5, 38, 66, 97].includes(i)) set(e, { fill: go("part:one-0.2") > 0.5 ? GOLD : PALE }); });
  op(S, show("secret-0.1", "better-0.3"));
  op(M, show("better-0.1", "quiz-0.4")); br.look(0.9, 0.2, t); const p = go("better:phone-0.6", 0.8); op(ph, p); put(sm, 835, mix(620, 590, p) + 5 * Math.sin(t * 3), mix(1, 0.85, p)); sm.look(-0.6, 0, t); op(st, 0);
  op(Q, show("quiz-0.1", "end-0.4")); op(ql, 1 - 0.65 * go("answer")); op(ring, go("answer")); qk.forEach((g) => set(g.h, { transform: `rotate(${(g.a + 10 * Math.sin(t)).toFixed(1)})` }));
});""")
