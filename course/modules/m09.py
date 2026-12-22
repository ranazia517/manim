"""Module 9, Information theory: words and pictures of its eight lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

MACKAY = "David MacKay, Information Theory, Inference, and Learning Algorithms (free): https://www.inference.org.uk/mackay/itila/"
OLAH = "Christopher Olah, Visual Information Theory: https://colah.github.io/posts/2015-09-Visual-Information/"
SHANNON = "Claude Shannon, A Mathematical Theory of Communication (1948): https://archive.org/details/bstj27-3-379"

_script = script


def script(slug, **k):
    """As in build.py, but the voice reads "K L" where the captions say "KL"."""
    _script(slug, **k)
    p = ROOT / slug / "script.json"
    o = json.loads(p.read_text())
    for x in o["lines"]:
        if "K L" in x["text"]:
            x["say"], x["text"] = x["text"], x["text"].replace("K L", "KL")
    p.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")


script("9.1-surprise-and-entropy", title="Surprise and entropy", yt="Entropy Is Just Average Surprise | ML Math 9.1",
 about="Some news tells you a lot, and some tells you nothing. This lesson measures that. Rare events carry more surprise, surprise is counted in bits, and entropy is the average surprise you should expect. You see it as an area, worked out for the weather in one small town.",
 learn=["Why rare events carry more information", "What a bit is", "Why surprise is a logarithm", "How to work out entropy, and see it as an area", "What entropy says about a language model's next word"],
 refs=[SHANNON, MACKAY + " (chapter 2)", OLAH, GBC + " (section 3.13)"], tags=["entropy", "information theory", "surprisal", "bits", "shannon entropy"],
 lines=[
 ("sun","It is sunny in the desert today. You shrug. You knew that already.",.7,"News and no news"),
 ("snow","It is snowing in the desert today. Now that is news.",.8),
 ("rare","The rarer the event, the bigger the surprise. Can we put a number on it?",.8),
 ("coin","Start with a fair coin. Heads, or tails. Call the surprise of one flip, one bit.",.8,"Counting in bits"),
 ("three","Three heads in a row has a chance of one in eight. That is three flips, so three bits.",.9),
 ("log","So surprise counts the halvings. How many times do you cut one in half, to reach the chance? That is a logarithm.",1),
 ("town","Now a small town. Half its days are sunny, a quarter are cloudy, an eighth have rain, and an eighth have snow.",.8,"Average surprise"),
 ("height","Sun is worth one bit. Cloud, two. Rain and snow, three each.",.9),
 ("area","Draw each one as a box. The width is the chance, and the height is the surprise.",.8),
 ("level","Now level the boxes out. The average is one and three quarter bits a day. That average is the entropy.",1.1,"Entropy"),
 ("curve","Back to one coin, and let it be loaded. At fifty fifty, the entropy is highest, a full bit.",.7,"Most and least uncertain"),
 ("loaded","If heads comes up nine times in ten, it drops to about half a bit. If it is certain, there is nothing left to learn.",1),
 ("ml","A language model guesses the next word. Low entropy means it is sure. High entropy means it could go many ways.",1,"Why ML cares"),
 ("quiz","Your turn. Four kinds of weather, all equally likely. What is the entropy?",4,"Your turn"),
 ("answer","Two bits. Each chance is one quarter, and that is two halvings.",.8),
 ("end","Entropy is the surprise you should expect, on average.",1)])
script("9.2-coding-and-compression", title="Coding and compression", yt="Why You Cannot Compress Below Entropy | ML Math 9.2",
 about="Why can a file shrink, but only so far? This lesson sends the weather down a wire, one bit at a time. Short codes for common days save space, a simple picture shows why short codes run out, and the limit turns out to be the entropy.",
 learn=["How giving common things short codes saves space", "Why a good code needs no commas", "Why short codes use up a fixed budget", "Why entropy is the limit for lossless compression", "Why predicting well and compressing well are the same skill"],
 refs=[SHANNON, OLAH, MACKAY + " (chapters 4 and 5)", "Delétang et al., Language Modeling Is Compression: https://arxiv.org/abs/2309.10668"], tags=["compression", "huffman coding", "source coding theorem", "entropy", "prefix code"],
 lines=[
 ("wire","Every day, you send the weather down a wire. You can only send zeros and ones.",.7,"Sending the weather"),
 ("plain","Four kinds of weather, so two bits each will do.",.9),
 ("waste","But half the days are sunny. Why spend two bits on the same old news?",.8),
 ("short","Give sun a short code, just zero. Cloud gets one zero. Rain and snow get three bits each.",.9,"Short codes for common days"),
 ("tree","Look at it as a tree. Each code is a path, and every path ends at one kind of weather.",.8),
 ("read","So the message needs no commas. Zero, that is sun. One one zero, rain. One zero, cloud.",1),
 ("mean","The average is one and three quarter bits a day. That is exactly the entropy.",1),
 ("budget","Can we do better? Give everyone a short code? Here is the catch. Think of all possible codes as one strip.",.8,"Why there is a limit"),
 ("take","Using zero takes half the strip, because nothing else may start with zero. One zero takes a quarter. The last two take an eighth each.",.9),
 ("full","And the strip is full. To make one code shorter, you must make another one longer.",1),
 ("limit","The best deal is to give each event a share equal to its chance. That is why, on average, no code can beat the entropy.",1.1,"Shannon’s limit"),
 ("ml","So whoever predicts better, compresses better. Language models are strong compressors, for exactly this reason.",1,"Why ML cares"),
 ("quiz","Your turn. Read this message. One one one, zero, one zero.",4.5,"Your turn"),
 ("answer","Snow, then sun, then cloud.",.9),
 ("end","Entropy is the shortest average message, with nothing lost.",1)])
script("9.3-cross-entropy", title="Cross-entropy", yt="Cross-Entropy: The Loss Behind Every Language Model | ML Math 9.3",
 about="Cross-entropy is the number most classifiers and language models are trained to shrink. This lesson shows what it measures: the price of believing the wrong thing. You use one town's weather code in another town, see the cost as an area, and then meet the same idea as a training loss.",
 learn=["What it costs to use a code built for the wrong odds", "How to work out cross-entropy", "Why the loss of a classifier is minus log of one probability", "Why confident mistakes cost so much", "What perplexity means"],
 refs=[OLAH, GBC + " (sections 3.13 and 6.2)", "Jurafsky and Martin, Speech and Language Processing (free draft): https://web.stanford.edu/~jurafsky/slp3/", "PyTorch, CrossEntropyLoss: https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html"], tags=["cross entropy", "cross entropy loss", "log loss", "perplexity", "classification"],
 lines=[
 ("move","Our sunny town has a perfect weather code. One and three quarter bits a day.",.7,"The wrong code"),
 ("other","Far away is a snowy town. There, snow gets the short code, and sun gets a long one.",.8),
 ("wrong","What if the sunny town uses the snowy town’s code?",.7),
 ("grow","The chances stay the same. But now sun costs three bits, cloud three, rain two, and snow one.",.9),
 ("total","The average goes up to about two point six bits. That is the cross entropy. What you pay when the world follows one set of odds, and you believe another.",1.1,"Cross-entropy"),
 ("cat","Now train a classifier. The photo is a cat. That is the truth, so all of its chance sits on cat.",.8,"The loss of a classifier"),
 ("guess","The model says seventy percent cat, twenty percent dog, ten percent fox.",.8),
 ("one","Only the true answer counts. The loss is minus the log of point seven, which is about point three six.",1),
 ("curve","Slide that guess along. If the model gives cat almost everything, the loss is near zero.",.8,"Confident and wrong"),
 ("steep","At ten percent, it is two point three. At one percent, four point six. Being sure and wrong is very expensive.",1.1),
 ("next","A language model does the same with words. The truth is the word that really came next.",.9,"Language models"),
 ("perp","If its average loss is two, it is about as unsure as someone picking between seven words. That number is called perplexity.",1.1),
 ("quiz","Your turn. The model gives the right answer a chance of one half. What is the loss, in bits?",4,"Your turn"),
 ("answer","One bit. One halving.",.9),
 ("end","Cross entropy: the average surprise of a believer in the wrong odds.",1)])
script("9.4-kl-divergence", title="KL divergence", yt="KL Divergence: Why the Direction Matters | ML Math 9.4",
 about="KL divergence measures how far one set of odds is from another, as the extra bits you pay for believing the wrong one. This lesson shows the extra as an area, shows that swapping the two changes the answer, and then lets one hill try to copy two, in both directions.",
 learn=["KL divergence as extra bits", "Why it is never below zero", "Why it is not a distance", "Forward KL covers everything, reverse KL picks one", "Where each direction appears in machine learning"],
 refs=[GBC + " (section 3.13)", MACKAY + " (chapters 2 and 33)", "Blei, Kucukelbir and McAuliffe, Variational Inference: https://arxiv.org/abs/1601.00670", OLAH], tags=["kl divergence", "relative entropy", "forward kl", "reverse kl", "variational inference"],
 lines=[
 ("bill","Last time, the sunny town used the wrong code. It paid two point six bits a day, instead of one and three quarters.",.8,"The extra bits"),
 ("extra","The extra is almost nine tenths of a bit. That extra has a name. The K L divergence.",1),
 ("zero","It is never below zero. And it is zero only when the two sets of odds are the same.",1),
 ("coins","It looks like a distance, but watch. One coin is fair. The other lands heads nine times in ten.",.8,"Not a distance"),
 ("ab","The coin is fair, and you believe it is loaded. The extra cost is point seven four bits.",.8),
 ("ba","The coin is loaded, and you believe it is fair. Point five three. Swap them, and the answer changes.",1.1),
 ("hills","That direction matters. Here is the truth, with two hills. Our model has only one hill to give.",.8,"Forward and reverse"),
 ("fwd","Forward K L asks, wherever the truth is, does the model reach? So it spreads out to cover both hills, and the empty valley too.",1.2),
 ("rev","Reverse K L asks, wherever the model is, is there truth? So it picks one hill, and ignores the other.",1.2),
 ("ml","Fitting a model to data uses the forward one. Variational inference usually uses the reverse one.",1,"Why ML cares"),
 ("quiz","Your turn. Rain happens, but the model says it is impossible. What is the forward K L?",4,"Your turn"),
 ("answer","Infinite. The surprise of something impossible has no limit.",.9),
 ("end","K L: the extra surprise you pay for believing the wrong odds.",1)])
script("9.5-mutual-information", title="Mutual information", yt="Mutual Information: What One Thing Tells You About Another | ML Math 9.5",
 about="How much does the sky tell you about the rain? Mutual information answers in bits. This lesson draws it as an overlap, shows that it catches links that correlation misses, and then passes a message down a noisy line to show why processing can never add information.",
 learn=["Mutual information as shared uncertainty", "How to work it out from entropies", "Why it catches links that correlation misses", "The data processing inequality", "What this means for features and representations"],
 refs=[MACKAY + " (chapter 8)", OLAH, "van den Oord, Li and Vinyals, Contrastive Predictive Coding: https://arxiv.org/abs/1807.03748", MML + " (chapter 6)"], tags=["mutual information", "data processing inequality", "information theory", "feature selection"],
 lines=[
 ("rain","Will it rain today? Say it is fifty fifty. That is one full bit you do not know.",.7,"What the sky tells you"),
 ("sky","Now look up. On cloudy days, it rains three times in four. On clear days, one in four.",.8),
 ("less","Once you have seen the sky, you are less unsure. Only about point eight of a bit is left.",.9),
 ("gain","So the sky told you about a fifth of a bit. That is the mutual information.",1,"Mutual information"),
 ("overlap","Picture two bars. One is what you do not know about the sky. The other, about the rain. Mutual information is the overlap.",.8),
 ("both","It works both ways. The rain tells you just as much about the sky.",.8),
 ("indep","If the two have nothing to do with each other, the overlap is zero.",1),
 ("bend","It also sees what correlation misses. Here the correlation is zero, yet X tells you Y exactly.",1.1,"Better than correlation"),
 ("chain","Now pass a message down a line. Each person gets it wrong one time in ten.",.8,"Information only leaks away"),
 ("drop","After one person, about half a bit gets through. After two, a third. After three, a fifth.",.9),
 ("dpi","And nobody down the line can win it back. Processing can lose information, but never add it. That is the data processing inequality.",1.1),
 ("ml","So features never know more about the answer than the raw data did. Good ones just make it easier to use.",1,"Why ML cares"),
 ("quiz","Your turn. Flip a fair coin, and write the result down perfectly. How much does the note tell you about the coin?",4,"Your turn"),
 ("answer","One bit. Everything there was to know.",.9),
 ("end","Mutual information is how much less unsure you become.",1)])
script("9.6-differential-entropy", title="Differential entropy and maximum entropy", yt="Why the Bell Curve? Maximum Entropy Explained | ML Math 9.6",
 about="What happens to entropy when the outcome is a number on a line? And if you know only a little, which distribution should you assume? This lesson measures spread in bits, meets an entropy below zero, and then finds the flat line, the falling curve and the bell curve as the most honest guesses.",
 learn=["What differential entropy measures", "Why it can be negative", "The maximum entropy principle", "Why the uniform, exponential and normal distributions keep turning up", "Where maximum entropy appears in machine learning"],
 refs=["E. T. Jaynes, Information Theory and Statistical Mechanics (1957): https://doi.org/10.1103/PhysRev.106.620", MACKAY + " (chapters 11 and 22)", GBC + " (sections 3.9 and 19.4)", MML + " (chapter 6)"], tags=["maximum entropy", "differential entropy", "normal distribution", "exponential distribution", "why gaussian"],
 lines=[
 ("bus","A bus comes some time in the next minute. Any moment is as likely as any other.",.7,"Entropy on a line"),
 ("inf","There are endless moments, so naming the exact one would take endless bits. We need a new measure.",.9),
 ("width","So measure the spread instead. A flat box one wide scores zero. Two wide, one bit. Four wide, two bits.",.9,"Differential entropy"),
 ("half","And half as wide? Minus one. Below zero is fine here. It only means narrower than one.",1.1),
 ("honest","Now a bigger question. You know very little about something. What shape should you assume?",.8,"The most honest guess"),
 ("rule","Pick the one with the most entropy. It fits what you know, and pretends to know nothing else.",1),
 ("range","You know only the range? Then flat is the honest guess.",1,"Three famous shapes"),
 ("average","You know it is above zero, and you know the average? Then it is this falling curve, the exponential.",1),
 ("spread","You know the average and the spread? Then it is the bell curve.",1),
 ("race","Check it. Give three shapes the same spread. The box scores one point seven nine. The pointed one, one point nine four. The bell wins, with two point zero five.",1.1),
 ("ml","So when we assume bell shaped noise, we are claiming as little as we can. Softmax comes out of the same rule.",1,"Why ML cares"),
 ("quiz","Your turn. A flat box is eight wide. How many bits?",4,"Your turn"),
 ("answer","Three. Two, times two, times two.",.8),
 ("end","Know a little? Assume the shape with the most entropy.",1)])
script("9.7-f-divergences", title="f-divergences, Jensen-Shannon and total variation", yt="Beyond KL: Total Variation, Jensen-Shannon and f-Divergences | ML Math 9.7",
 about="There is more than one way to say how different two sets of odds are. This lesson meets total variation, which is an area and also a betting game, then Jensen-Shannon, which never blows up, and then the one recipe behind them all.",
 learn=["Total variation as an area, and as a guessing game", "Why KL can be infinite and Jensen-Shannon cannot", "The f-divergence recipe that covers them all", "Why early GANs got stuck"],
 refs=["Nowozin, Cseke and Tomioka, f-GAN: https://arxiv.org/abs/1606.00709", "Goodfellow et al., Generative Adversarial Networks: https://arxiv.org/abs/1406.2661", "Arjovsky, Chintala and Bottou, Wasserstein GAN: https://arxiv.org/abs/1701.07875"], tags=["f-divergence", "jensen shannon divergence", "total variation", "gan", "kl divergence"],
 lines=[
 ("two","Two towns, with different weather. How different are they? K L was one answer. Here are some more.",.7,"Total variation"),
 ("tv","Lay one over the other. Take the part where red sticks out above blue. That is the total variation. Here, one half.",1),
 ("game","It has a lovely meaning. Someone shows you one day of weather, and you guess the town.",.8,"A guessing game"),
 ("bet","With no difference, you are right half the time. Here, the best you can do is three times in four.",1.1),
 ("apart","Now pull two sets of odds apart, until they never overlap. K L becomes infinite.",.9,"When KL blows up"),
 ("mid","So mix the two, half and half. Then measure how far each one is from the mix, and average.",.9,"Jensen-Shannon"),
 ("js","That is Jensen Shannon. It is the same in both directions, and it never goes above one bit.",1.1),
 ("recipe","All of these are one recipe. At each outcome, divide red by blue. Put that ratio through a bowl shaped curve, and average.",1,"One recipe"),
 ("same","If the ratio is one, there is no difference, and the curve gives zero.",.8),
 ("family","Change the curve, and you change the measure. This one gives K L. This one, total variation.",1.1),
 ("gan","The first image making GANs were built on Jensen Shannon. But when real and fake never overlap, it sits at one bit, flat.",.8,"Why ML cares"),
 ("flat","No slope, so nothing to learn from. That is one reason people tried other measures.",1),
 ("quiz","Your turn. Two sets of odds never overlap at all. What is the total variation?",4,"Your turn"),
 ("answer","One. You can always tell them apart.",.9),
 ("end","Many ways to compare odds. One recipe: a curve, applied to the ratio.",1)])
script("9.8-rate-distortion", title="Rate-distortion and the information bottleneck", yt="Rate-Distortion: How Much Can You Throw Away? | ML Math 9.8",
 about="Photos, songs and videos are squeezed far below their entropy, by letting small errors in. This lesson rounds a wave with fewer and fewer bits, draws the best trade between bits and error, and then asks a sharper question: which bits matter for the answer?",
 learn=["What lossy compression trades away", "Why each extra bit cuts the squared error to a quarter", "What the rate-distortion curve says is possible", "The information bottleneck", "How this shows up in autoencoders"],
 refs=[SHANNON, "Tishby, Pereira and Bialek, The Information Bottleneck Method: https://arxiv.org/abs/physics/0004057", "Alemi et al., Deep Variational Information Bottleneck: https://arxiv.org/abs/1612.00410", "Alemi et al., Fixing a Broken ELBO: https://arxiv.org/abs/1711.00464"], tags=["rate distortion", "information bottleneck", "lossy compression", "vae", "quantization"],
 lines=[
 ("wave","Here is a sound. To store it exactly, you would need endless digits.",.7,"Letting errors in"),
 ("one","So round it. With one bit for each point, there are only two levels. It is cheap, but rough.",.9),
 ("more","Two bits give four levels. Three bits, eight. Four bits, sixteen, and it is hard to tell the difference.",1),
 ("trade","So there is a trade. Bits on one side, error on the other.",.8,"The best trade"),
 ("quarter","Each extra bit halves the steps. That cuts the squared error to a quarter.",1),
 ("curve","For any source, there is a best curve. You can sit on it, or above it. Nobody can get below it.",1.1),
 ("photo","Photos and music use this. They keep what you notice, and drop what you do not.",.9),
 ("task","But what counts as an error? Say you only need to know which digit this is.",.8,"The information bottleneck"),
 ("drop","Then the slant, the thickness and the place on the page can all go. Keep only the bits that help with the answer.",1),
 ("bottle","That is the information bottleneck. Squeeze the input hard, but hold on to what it says about the label.",1.1),
 ("ml","Some autoencoders are trained with exactly this kind of trade, with one dial to choose between bits and detail.",1,"Why ML cares"),
 ("quiz","Your turn. You add two more bits for each point. What happens to the squared error?",4,"Your turn"),
 ("answer","It falls to one sixteenth. A quarter, of a quarter.",.9),
 ("end","Decide what matters, then spend your bits on that.",1)])

r = lambda s: f"<span class='red'>{s}</span>"
b = lambda s: f"<span class='blue'>{s}</span>"
g = lambda s: f"<span class='shade'>{s}</span>"
Q = "quiz-0.4"

PRE = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PAPER = "#f4efe4", RULE = "#d9d1c0", TR = "#eab4a6", TB = "#adc3dd", TG = "#f3d595", GREY = "#8b8a86";
const lg2 = (x) => Math.log(x) / Math.LN2, P1 = [0.5, 0.25, 0.125, 0.125], Q1 = [0.125, 0.125, 0.25, 0.5], sum = (a) => a.reduce((s, v) => s + v, 0);
const mid = (x, y, text, cls = "", parent = "art") => add("text", { x, y, text, class: cls, "text-anchor": "middle" }, parent);
// Weather drawings, about 100 px wide, centred on 0, 0. Place them with put().
const icon = (k, parent = "art") => {
  const g = add("g", {}, parent);
  const cloud = (y, s) => add("path", { d: "M-40 24a23 23 0 0 1 3-46a31 31 0 0 1 58-7a27 27 0 0 1 20 53Z", fill: k === "cloud" ? GREY : "#c4c0b6", transform: `translate(0 ${y}) scale(${s})` }, g);
  if (k === "sun") { for (let i = 0; i < 8; i++) add("line", { x1: 38, x2: 50, y1: 0, y2: 0, stroke: GOLD, "stroke-width": 9, "stroke-linecap": "round", transform: `rotate(${i * 45})` }, g); add("circle", { r: 28, fill: GOLD }, g); }
  if (k === "cloud") cloud(4, 1);
  if (k === "rain") { cloud(-14, 0.95); [-22, 2, 26].forEach((x) => add("line", { x1: x, y1: 22, x2: x - 9, y2: 46, stroke: BLUE, "stroke-width": 8, "stroke-linecap": "round" }, g)); }
  if (k === "snow") for (let i = 0; i < 3; i++) add("path", { d: "M-44 0H44M-30 -12L-18 0L-30 12M30 -12L18 0L30 12", fill: "none", stroke: BLUE, "stroke-width": 7, "stroke-linecap": "round", transform: `rotate(${i * 60 + 90})` }, g);
  return g;
};
const put = (e, x, y, s = 1, o = 1) => set(e, { transform: `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${s.toFixed(3)})`, o });
const KIND = ["sun", "cloud", "rain", "snow"];
// Boxes whose width is a chance and whose height is a number of bits.
const boxes = (parent, { x = 190, y = 850, w = 800, h = 215, fill = [RED, RED, RED, RED], axis = 3 } = {}) => {
  const g = add("g", {}, parent);
  for (let k = 0; k <= axis; k++) { add("line", { x1: x - 14, x2: x + w, y1: y - k * h, y2: y - k * h, stroke: k ? RULE : INK, "stroke-width": 4 }, g); add("text", { x: x - 28, y: y - k * h + 16, "text-anchor": "end", class: "sm q", text: k }, g); }
  add("text", { x: x - 70, y: y - axis * h - 40, class: "sm q", text: "bits" }, g);
  const rs = KIND.map((_, i) => add("rect", { fill: fill[i], stroke: PAPER, "stroke-width": 6 }, g)), ic = KIND.map((k) => icon(k, g));
  return { g, rs, draw: (ws, hs, o = [1, 1, 1, 1]) => { let a = x; ws.forEach((p, i) => { set(rs[i], { x: a, y: y - hs[i] * h, width: p * w, height: Math.max(0, hs[i] * h), o: hs[i] > 0.001 ? o[i] : 0 }); put(ic[i], a + (p * w) / 2, y + 64, Math.min(1, (p * w) / 118), o[i]); a += p * w; }); } };
};
const mixA = (a, b, s) => a.map((v, i) => v + (b[i] - v) * s);
const bump = (m, s) => (x) => Math.exp(-((x - m) ** 2) / 2 / s / s) / s / Math.sqrt(2 * Math.PI);
const area = (P, f, a, b, n = 160) => { let d = `M${P.X(a)} ${P.Y(0)}`; for (let i = 0; i <= n; i++) { const x = a + ((b - a) * i) / n; d += `L${P.X(x).toFixed(1)} ${P.Y(f(x)).toFixed(1)}`; } return d + `L${P.X(b)} ${P.Y(0)}Z`; };
// The code tree: 0 is sun, 10 cloud, 110 rain, 111 snow.
const tree = (parent) => {
  const g = add("g", {}, parent), N = { "": [430, 130], 0: [220, 370], 1: [600, 370], 10: [430, 610], 11: [760, 610], 110: [600, 850], 111: [920, 850] }, es = {};
  for (const k of ["0", "1", "10", "11", "110", "111"]) { const [a, c] = N[k.slice(0, -1)], [x, y] = N[k]; es[k] = add("line", { x1: a, y1: c, x2: x, y2: y, "stroke-linecap": "round" }, g); }
  for (const k of ["0", "1", "10", "11", "110", "111"]) { const [a, c] = N[k.slice(0, -1)], [x, y] = N[k]; mid((a + x) / 2 + (x > a ? 46 : -46), (c + y) / 2 + 8, k.slice(-1), "", g); }
  ["", "1", "11"].forEach((k) => add("circle", { cx: N[k][0], cy: N[k][1], r: 15, fill: INK }, g));
  const ends = ["0", "10", "110", "111"], ic = ends.map((k, i) => { add("circle", { cx: N[k][0], cy: N[k][1] + 38, r: 76, fill: PAPER }, g); const e = icon(KIND[i], g); return [e, N[k][0], N[k][1] + 40]; });
  // lit: how strongly each of the four paths is drawn, 0 to 1.
  return { g, draw: (lit) => { for (const k in es) { const on = Math.max(...ends.map((c, i) => (c.startsWith(k) ? lit[i] : 0))); set(es[k], { stroke: on > 0.5 ? RED : INK, "stroke-width": 6 + 12 * on }); } ic.forEach(([e, x, y], i) => put(e, x, y, 1.1 + 0.3 * lit[i])); } };
};
'''


def lesson(slug, title, first, side, quiz, answer, end, nxt, js):
    page(slug, title, first, side, quiz, answer, end, nxt, PRE + js)


# ---------------------------------------------------------------- 9.1
lesson("9.1-surprise-and-entropy", "Surprise and entropy", "rare-0.3",
 d(360,"say","rarer means<br>more surprising","rare","coin-0.3")
 + d(330,"say","one fair flip","coin:one","log-0.3") + d(420,"eq",r("1 bit"),"coin:one#2","log-0.3") + d(590,"say","chance of 1 in 8","three:one","log-0.3") + d(680,"eq",r("3 bits"),"three:three#2","log-0.3")
 + d(330,"say","surprise of a chance <i>p</i>","log","town-0.3") + d(530,"eq",r("log<sub>2</sub> (1/<i>p</i>)"),"log:logarithm-1","town-0.3")
 + d(330,"say","½, ¼, ⅛ and ⅛","town:half","height-0.3") + d(330,"say","surprise, in bits","height","area-0.3") + d(330,"say","chance × surprise","area:width","level-0.3")
 + d(330,"mid q","average surprise","level","curve-0.3") + d(410,"eq",r("1.75 bits"),"level:one","curve-0.3") + d(560,"say","This is the entropy.","level:entropy-0.4","curve-0.3")
 + d(330,"mid q","entropy of one flip","curve","ml-0.3") + d(410,"eq","<span id='hv' class='red'></span>","curve:fifty","ml-0.3")
 + d(250,"say",r("low entropy"),"ml:low",Q) + d(340,"mid q","the model is sure","ml:sure",Q) + d(690,"say",b("high entropy"),"ml:high",Q) + d(780,"mid q","many ways to go on","ml:many",Q),
 [(385,"say","Four kinds, all equally likely.")], [(640,"eq",r("2 bits"),"answer:two")],
 "Entropy: the surprise to expect", "9.2 Coding and compression", r'''
const A = add("g", {}), sunny = icon("sun", A); add("path", { d: "M95 800Q300 620 540 760T1025 700V1005H95Z", fill: TG }, A); add("path", { d: "M95 900Q420 760 700 880T1025 850V1005H95Z", fill: GOLD, "fill-opacity": 0.55 }, A);
const gloom = icon("cloud", A), flakes = Array.from({ length: 26 }, (_, i) => ({ e: icon("snow", A), x: 130 + ((i * 337) % 860), p: (i * i * 0.137 + i * 0.29) % 1, s: 0.3 + 0.2 * ((i * 0.37) % 1) }));
const B = add("g", {}), rows = [1, 2, 4, 8].map((n, k) => { const g = add("g", {}, B), w = 880 / n, y = 170 + k * 200; for (let i = 0; i < n; i++) add("rect", { x: 120 + i * w, y, width: w, height: 110, fill: i ? RULE : RED, stroke: PAPER, "stroke-width": 8 }, g); add("text", { x: 120 + w / 2, y: y + 72, "text-anchor": "middle", class: "on", text: ["1", "1/2", "1/4", "1/8"][k] }, g); return g; });
const cuts = [1, 2, 3].map((k) => add("text", { x: 1005, y: 170 + k * 200 - 24, "text-anchor": "end", class: "sm q", text: ["", "1 halving", "2 halvings", "3 halvings"][k] }, B));
const C = add("g", {}), box = boxes(C), ch = ["1/2", "1/4", "1/8", "1/8"].map((s, i) => mid(190 + 800 * [0.25, 0.625, 0.8125, 0.9375][i], 1012, s, "sm q", C)), nums = [1, 2, 3, 3].map((v, i) => add("text", { x: 190 + 800 * [0.25, 0.625, 0.8125, 0.9375][i], y: 850 - v * 215 / 2 + 24, "text-anchor": "middle", class: "lg on", text: v }, C));
const D = add("g", {}), P = plane({ x: [0, 1], y: [0, 1.15], step: [0.25, 0.25], box: [190, 90, 800, 780], parent: D }), h2 = (p) => (p <= 0 || p >= 1 ? 0 : -p * lg2(p) - (1 - p) * lg2(1 - p));
add("path", { d: P.path(h2, 0, 1, 300), fill: "none", stroke: RED, "stroke-width": 14, "stroke-linejoin": "round" }, D); mid(590, 985, "chance of heads", "q", D); [["0", 0], ["1/2", 0.5], ["1", 1]].forEach(([s, v]) => mid(P.X(v), 925, s, "sm q", D)); add("text", { x: 165, y: P.Y(1) + 16, "text-anchor": "end", class: "sm q", text: 1 }, D);
const drop = add("line", { stroke: GOLD, "stroke-width": 9 }, D), dot = add("circle", { r: 26, fill: INK }, D);
const E = add("g", {}), M = [["two plus two is …", [["four", 0.95, 0], ["five", 0.03, 1], ["fun", 0.02, 2]], 130, RED], ["I want to …", [["go", 0.3, 0], ["see", 0.28, 1], ["eat", 0.24, 2]], 590, BLUE]].map(([s, ws, y, c]) => { const g = add("g", {}, E); add("text", { x: 120, y, class: "lg", text: s }, g); return { g, bars: ws.map(([w, p, i]) => { add("text", { x: 290, y: y + 110 + i * 100, "text-anchor": "end", text: w }, g); return [add("rect", { x: 320, y: y + 62 + i * 100, height: 64, fill: c }, g), p]; }) }; });
const Z = add("g", {}), zb = boxes(Z);
lesson((t) => {
  set(A, { o: show(0.1, "coin-0.3") }); const sn = go("snow:snowing-0.2", 0.8); put(sunny, 560, 300, 3 * (1 - 0.3 * sn), 1 - sn); put(gloom, 560, 230, 4.2, sn);
  flakes.forEach(({ e, x, p, s }) => put(e, x + 14 * Math.sin(t + p * 9), 330 + ((p + t * 0.09) % 1) * 640, s, sn));
  set(B, { o: show("coin-0.2", "town-0.3") }); ["coin-0.2", "coin:heads", "three:three", "three:three+0.6"].forEach((m, i) => { set(rows[i], { o: go(m) }); if (i) set(cuts[i - 1], { o: go(`log:halvings+${(i - 1) * 0.4}`) }); });
  set(C, { o: show("town-0.2", "curve-0.3") }); const lv = go("level:level", 1.4), up = [go("height:one", 0.7), go("height:two", 0.7), go("height:three", 0.7), go("height:three+0.2", 0.7)], seen = ["town:half", "town:quarter", "town:eighth", "town:eighth#2"].map((m) => go(m));
  box.draw(P1, [1, 2, 3, 3].map((v, i) => 0.05 + (v - 0.05) * up[i] + (1.75 - v) * lv), seen); ch.forEach((e, i) => set(e, { o: seen[i] })); nums.forEach((e, i) => set(e, { o: up[i] * (1 - lv) }));
  set(D, { o: show("curve-0.2", "ml-0.3") }); const p = track(0.15, ["curve:fifty", 0.8, 0.5], ["loaded:heads", 1.3, 0.9], ["loaded:certain", 1.2, 1]); set(dot, { cx: P.X(p), cy: P.Y(h2(p)) }); set(drop, { x1: P.X(p), x2: P.X(p), y1: P.Y(0), y2: P.Y(h2(p)) }); $("hv").textContent = fix(h2(p), 2) + (h2(p) > 0.995 ? " bit" : " bits");
  set(E, { o: show("ml-0.2", "quiz-0.4") }); M.forEach((m, k) => { set(m.g, { o: go(k ? "ml:high-0.3" : "ml-0.2") }); m.bars.forEach(([e, v], i) => set(e, { width: 690 * v * go(k ? `ml:high+${0.2 + i * 0.15}` : `ml:guesses+${i * 0.15}`, 0.7) })); });
  set(Z, { o: go("quiz", 0.4) }); const a = go("answer:two", 0.9); zb.draw([0.25, 0.25, 0.25, 0.25], [0, 0, 0, 0].map(() => 0.06 + 1.94 * a));
});''')

# ---------------------------------------------------------------- 9.2
codes = lambda i, o: "".join(d(330 + k * 100, "eq", f"<span class='q' style='display:inline-block;width:270px'>{n}</span>{r(c)}", m, o) for k, (n, c, m) in enumerate([("sun", "0", "short:zero"), ("cloud", "10", "short:cloud"), ("rain", "110", "short:rain"), ("snow", "111", "short:snow")]))
lesson("9.2-coding-and-compression", "Coding and compression", "plain-0.2",
 d(330,"say","2 bits a day","plain:two","short-0.3") + d(440,"mid q","8 days: 16 bits","plain:do","short-0.3") + codes("short", "tree-0.3")
 + d(330,"say","every path ends at one kind of weather","tree:path","read-0.3")
 + d(330,"mid q","the message","read","mean-0.3") + d(410,"big","<span class='red' id='m0'>0</span><span class='shade' id='m1'>110</span><span class='blue' id='m2'>10</span>","read","mean-0.3") + d(640,"say","sun","read:sun","mean-0.3","color:var(--red)") + d(640,"say","rain","read:rain","mean-0.3","left:170px;color:var(--gold-ink)") + d(640,"say","cloud","read:cloud","mean-0.3","left:350px;color:var(--blue)")
 + d(330,"mid q","14 bits for 8 days","mean:average-0.3","budget-0.3") + d(410,"eq",r("1.75 bits"),"mean:one","budget-0.3") + d(530,"say","exactly the entropy","mean:exactly","budget-0.3")
 + d(330,"say","even shorter?","budget","budget:strip-1") + d(330,"say","all codes, as one strip","budget:strip-0.6","take-0.3") + d(330,"say",f"{r('0')} takes a half","take","full-0.3") + d(430,"say",f"{r('10')} takes a quarter","take:one-0.2","full-0.3") + d(530,"say","110 and 111:<br>an eighth each","take:last-0.2","full-0.3")
 + d(330,"say","The strip is full.","full","limit-0.3") + d(330,"say","share of the strip<br>= chance","limit:share","ml-0.3") + d(560,"eq",r("entropy")+" = limit","limit:beat","ml-0.3")
 + d(330,"say","likely word:<br>short code","ml-0.1",Q) + d(560,"say","unlikely word:<br>long code","ml:compresses",Q),
 [(385,"big","111010")], [(640,"say","snow, sun, cloud","answer:snow")],
 "Entropy: the shortest average message", "9.3 Cross-entropy", r'''
const days = [0, 1, 0, 2, 0, 0, 1, 3], CODE = ["0", "10", "110", "111"], A = add("g", {}), tile = (parent, s) => ({ r: add("rect", { width: 88, height: 88, rx: 10 }, parent), t: add("text", { "text-anchor": "middle", class: "on", text: s }, parent) });
const cols = days.map((k, i) => ({ k, ic: icon(KIND[k], A), a: ["00", "01", "10", "11"][k].split("").map((s) => tile(A, s)), b: CODE[k].split("").map((s) => tile(A, s)) })), place = (q, x, y, c, o) => { set(q.r, { x: x - 44, y, fill: c, o }); set(q.t, { x, y: y + 62, o }); };
const T = tree("art"), B = add("g", {}), cells = [1, 2, 3].map((n) => Array.from({ length: 2 ** n }, (_, i) => { const w = 880 / 2 ** n, x = 120 + i * w, y = 110 + (n - 1) * 175, s = i.toString(2).padStart(n, "0"); return { s, r: add("rect", { x, y, width: w, height: 160, stroke: PAPER, "stroke-width": 8 }, B), t: add("text", { x: x + w / 2, y: y + 98, "text-anchor": "middle", class: "bare", text: s }, B) }; })).flat();
const own = CODE.map((c, i) => { const n = c.length, w = 880 / 2 ** n, x = 120 + parseInt(c, 2) * w; return { r: add("rect", { x, y: 690, width: w, height: 110, fill: [GOLD, GREY, BLUE, RED][i], stroke: PAPER, "stroke-width": 8 }, B), t: add("text", { x: x + w / 2, y: 765, "text-anchor": "middle", class: i ? "on" : "bare", text: ["1/2", "1/4", "1/8", "1/8"][i] }, B), ic: icon(KIND[i], B), x: x + w / 2 }; });
const M = add("g", {}); add("text", { x: 120, y: 200, class: "lg", text: "the cat sat on the …" }, M);
const ws = [["mat", 1, 330], ["mud", 3, 540], ["moon", 6, 750]].map(([w, n, y], i) => { const g = add("g", {}, M); add("text", { x: 330, y: y + 76, "text-anchor": "end", class: "lg", text: w }, g); return { g, ts: Array.from({ length: n }, (_, j) => { const q = tile(g, "010110"[(i * 2 + j) % 6]); place(q, 420 + j * 98, y, i ? (i > 1 ? INK : BLUE) : RED, 1); return q; }) }; });
lesson((t) => {
  set(A, { o: show(0.1, "tree-0.3") + show("mean-0.2", "budget:strip-1") }); const sh = go("short:short", 0.9), wst = show("waste:sunny", "short:short");
  cols.forEach(({ k, ic, a, b }, i) => { const x = 160 + i * 114, on = go(0.4 + i * 0.35); put(ic, x, 250, 0.84, on); a.forEach((q, j) => place(q, x, 350 + j * 98, wst > 0.5 && k === 0 && j ? GOLD : INK, go(`plain:two+${(i * 0.08).toFixed(2)}`) * (1 - sh))); b.forEach((q, j) => place(q, x, 350 + j * 98, RED, go(`short:${["zero", "cloud", "rain", "snow"][k]}`) * go("short:short+0.4"))); });
  set(T.g, { o: show("tree-0.2", "mean-0.3") + go("quiz", 0.4) }); const z = t > at("quiz-0.4");
  T.draw(z ? [show("answer:sun", "answer:cloud", 0.3), go("answer:cloud", 0.3), 0, show("answer:snow", "answer:sun", 0.3)] : [show("read:zero", "read:one", 0.3), go("read:one#3", 0.3), show("read:one", "read:one#3", 0.3), 0]);
  [["m0", "read:zero"], ["m1", "read:one"], ["m2", "read:one#3"]].forEach(([e, m]) => ($(e).style.opacity = 0.25 + 0.75 * go(m)));
  set(B, { o: show("budget:strip-0.6", "ml-0.3") }); const got = ["take:zero", "take:one", "take:last", "take:last+0.3"].map((m) => go(m)), sq = go("limit:deal", 0.6);
  cells.forEach(({ s, r, t: x }) => { const i = CODE.findIndex((c) => s.startsWith(c)), on = i >= 0 && got[i] > 0.5, me = CODE.includes(s); set(r, { fill: on ? (me ? [GOLD, GREY, BLUE, RED][i] : [TG, "#d6d3cb", TB, TR][i]) : RULE }); set(x, { fill: on && me ? PAPER : INK, o: on && !me ? 0.25 : 1 }); x.style.fill = on && me && i ? PAPER : INK; });
  own.forEach(({ r, t: x, ic, x: c }, i) => { const v = 110 * show("full:make", "limit-0.3", 0.9); if (i < 2) set(r, { x: i ? 560 - v : 120, width: i ? 220 + v : 440 - v }); c -= i > 1 ? 0 : v / 2; set(r, { o: got[i] }); set(x, { o: sq }); put(ic, c, 880, i > 1 ? 0.9 : 1.1, got[i]); });
  set(M, { o: show("ml-0.2", "quiz-0.4") }); ws.forEach(({ g }, i) => set(g, { o: go(["ml-0.1", "ml:better#2", "ml:compresses"][i]) }));
});''')

# ---------------------------------------------------------------- 9.3
lesson("9.3-cross-entropy", "Cross-entropy", "other-0.3",
 d(330,"say",b("the snowy town"),"other","wrong-0.3") + d(430,"mid q","short code for snow,<br>long code for sun","other:snow","wrong-0.3")
 + d(330,"say",f"{r('sunny')} chances,<br>{b('snowy')} code","wrong","total-0.3")
 + d(330,"mid q","average cost","total","cat-0.3") + d(410,"eq",r("2.6 bits"),"total:two","cat-0.3") + d(530,"mid q","instead of 1.75","total:six+0.6","cat-0.3") + d(680,"say","This is the cross-entropy.","total:cross-0.2","cat-0.3")
 + d(330,"say",b("the truth"),"cat:truth","one-0.3") + d(430,"say",r("the model’s guess"),"guess","one-0.3")
 + d(330,"mid q","loss, with the natural log","one","curve-0.3") + d(410,"eq","−ln 0.7 = "+r("0.36"),"one:minus","curve-0.3")
 + d(330,"mid q","chance given to “cat”","curve","next-0.3") + d(400,"eq","<span id='qv'></span>","curve","next-0.3") + d(570,"mid q","loss","curve","next-0.3") + d(640,"eq","<span id='lv' class='red'></span>","curve","next-0.3")
 + d(330,"say","the truth: the word that came next","next:truth","perp-0.3") + d(330,"mid q","average loss 2","perp",Q) + d(410,"eq","<i>e</i><sup>2</sup> ≈ "+r("7.4"),"perp:seven",Q) + d(540,"say","perplexity","perp:perplexity-0.4",Q),
 [(385,"say","The right answer gets ½.")], [(640,"eq",r("1 bit"),"answer:one")],
 "Cross-entropy: the price of the wrong odds", "9.4 KL divergence", r'''
const A = add("g", {}), box = boxes(A), avg = add("line", { x1: 190, x2: 990, stroke: INK, "stroke-width": 8, "stroke-dasharray": "22 16" }, A), al = add("text", { x: 208, text: "right code: 1.75" }, A);
const C = add("g", {}), Y0 = 880, H0 = 430, face = add("g", { transform: "translate(560 215)" }, C); add("path", { d: "M-95 -20L-88 -120L-30 -78H30L88 -120L95 -20Q100 85 0 90Q-100 85 -95 -20Z", fill: INK }, face); [-38, 38].forEach((x) => add("ellipse", { cx: x, cy: -8, rx: 13, ry: 20, fill: PAPER }, face)); add("path", { d: "M-10 32H10L0 44ZM0 44V54M-120 24L-58 34M-120 54L-58 46M120 24L58 34M120 54L58 46", fill: PAPER, stroke: GREY, "stroke-width": 5, "stroke-linecap": "round" }, face);
add("line", { x1: 130, x2: 1000, y1: Y0, y2: Y0, stroke: INK, "stroke-width": 5 }, C); const an = ["cat", "dog", "fox"].map((s, i) => { const x = 270 + i * 290, g = add("g", {}, C); mid(x, Y0 + 72, s, "", g); return { g, a: add("rect", { x: x - 90, width: 82, fill: BLUE }, g), b: add("rect", { x: x + 8, width: 82, fill: RED }, g), n: mid(x + 49, 0, ["0.7", "0.2", "0.1"][i], "sm red", g) }; });
const D = add("g", {}), P = plane({ x: [0, 1], y: [0, 5], step: [0.25, 1], box: [190, 80, 800, 800], parent: D }); add("path", { d: P.path((x) => -Math.log(x), 0.0068, 1, 500), fill: "none", stroke: RED, "stroke-width": 14 }, D); mid(590, 995, "chance given to the right answer", "q", D); [["0", 0], ["1/2", 0.5], ["1", 1]].forEach(([s, v]) => mid(P.X(v), 935, s, "sm q", D)); [1, 2, 3, 4].forEach((v) => add("text", { x: 165, y: P.Y(v) + 16, "text-anchor": "end", class: "sm q", text: v }, D)); const dot = add("circle", { r: 26, fill: INK }, D);
const E = add("g", {}); add("text", { x: 120, y: 210, class: "lg", text: "the cat sat on the …" }, E); const nx = [["mat", 0.45], ["sofa", 0.2], ["roof", 0.12], ["dog", 0.04]].map(([w, p], i) => { const y = 330 + i * 150, g = add("g", {}, E); add("text", { x: 300, y: y + 68, "text-anchor": "end", class: "lg", text: w }, g); return { g, p, r: add("rect", { x: 340, y, height: 90 }, g) }; }), ring = add("rect", { x: 105, y: 305, width: 900, height: 140, rx: 20, fill: "none", stroke: BLUE, "stroke-width": 9 }, E);
const G = add("g", {}); const sv = Array.from({ length: 7 }, (_, i) => { const x = 170 + (i % 4) * 215 + (i > 3 ? 107 : 0), y = i > 3 ? 560 : 330, g = add("g", {}, G); add("rect", { x, y, width: 185, height: 185, rx: 16, fill: RED }, g); add("text", { x: x + 92, y: y + 128, "text-anchor": "middle", class: "xl on", text: "?" }, g); return g; });
const Z = add("g", {}), zs = [1, 0.5].map((v, i) => { const y = 340 + i * 220, g = add("g", {}, Z); add("rect", { x: 120, y, width: 880, height: 130, fill: RULE }, g); add("rect", { x: 120, y, width: 880 * v, height: 130, fill: RED }, g); mid(120 + 440 * v, y + 85, ["1", "1/2"][i], "on", g); return g; }), cut = mid(780, 530, "one halving", "q", Z);
lesson((t) => {
  set(A, { o: show(0.1, "cat-0.3") }); const oth = show("other-0.1", "wrong", 0.8), gr = ["three", "three#2", "two", "one"].map((w) => go("grow:" + w, 0.7)), lv = go("total:average", 1.2);
  const hq = [3, 3, 2, 1], hp = [1, 2, 3, 3]; box.draw(mixA(P1, Q1, oth), hp.map((v, i) => { const w = oth > 0 && t < at("wrong") + 0.8 ? v + (hq[i] - v) * oth : v + (hq[i] - v) * gr[i]; return w + (2.625 - w) * lv; })); box.rs.forEach((e) => e.setAttribute("fill", oth > 0.5 ? BLUE : RED));
  set(avg, { y1: 850 - 1.75 * 215, y2: 850 - 1.75 * 215, o: go("total:average+0.8") }); set(al, { y: 850 - 1.75 * 215 + 66, o: go("total:average+0.8") }); al.style.fill = PAPER; al.style.stroke = "none";
  set(C, { o: show("cat-0.2", "curve-0.3") }); const tr = go("cat:truth", 0.8); an.forEach(({ g, a, b, n }, i) => { const v = [0.7, 0.2, 0.1][i], s = go("guess:" + ["seventy", "twenty", "ten"][i], 0.7), h = v * H0 * s; set(a, { y: Y0 - (i ? 5 : H0 * tr), height: i ? 5 : H0 * tr, o: tr }); set(b, { y: Y0 - h, height: h }); set(n, { y: Y0 - h - 20, o: s }); set(g, { o: i ? 1 - 0.75 * go("one:only") : 1 }); });
  set(D, { o: show("curve-0.2", "next-0.3") }); const q = track(0.7, ["curve:everything-0.5", 1.2, 0.97], ["steep", 1.1, 0.1], ["steep:one-0.4", 1, 0.01]); set(dot, { cx: P.X(q), cy: P.Y(-Math.log(q)) }); $("qv").textContent = fix(q, 2); $("lv").textContent = fix(-Math.log(q), 2);
  set(E, { o: show("next-0.2", "perp-0.3") }); nx.forEach(({ r, p }, i) => set(r, { width: 640 * p * 2 * go(`next+${0.2 + i * 0.12}`, 0.7), fill: i ? GREY : RED })); set(ring, { o: go("next:really") });
  set(G, { o: show("perp-0.2", "quiz-0.4") }); sv.forEach((e, i) => set(e, { o: go(`perp:average+${(i * 0.3).toFixed(2)}`) }));
  set(Z, { o: go("quiz", 0.4) }); set(zs[1], { o: go("answer:one") }); set(cut, { o: go("answer:one#2") });
});''')

# ---------------------------------------------------------------- 9.4
lesson("9.4-kl-divergence", "KL divergence", "extra-0.3",
 d(330,"mid q","extra bits, every day","extra","coins-0.3") + d(410,"eq",f"2.63 − 1.75 = {g('0.88')}","extra:almost","zero-0.3","font-size:80px") + d(540,"say","the KL divergence","extra:k-0.3","zero-0.3") + d(410,"say","never below zero","zero:never","coins-0.3") + d(510,"say","zero only when<br>the odds match","zero:zero#2","coins-0.3")
 + d(330,"say","not a distance","coins:distance","hills-0.3") + d(560,"eq",g("0.74 bits"),"ab:point","hills-0.3") + d(790,"eq",g("0.53 bits"),"ba:point","hills-0.3")
 + d(330,"say",f"{b('the truth')}: two hills","hills:truth","fwd-0.3") + d(430,"say",f"{r('our model')}: one hill","hills:model","fwd-0.3")
 + d(330,"mid q","forward","fwd","rev-0.3") + d(400,"say",f"KL({b('truth')} ‖ {r('model')})","fwd","rev-0.3") + d(540,"say","cover everything","fwd:cover-0.3","rev-0.3")
 + d(330,"mid q","reverse","rev","ml-0.3") + d(400,"say",f"KL({r('model')} ‖ {b('truth')})","rev","ml-0.3") + d(540,"say","pick one","rev:picks","ml-0.3")
 + d(210,"say","fitting to data","ml:fitting",Q) + d(300,"mid q","forward","ml:forward",Q) + d(690,"say","variational inference","ml:variational",Q) + d(780,"mid q","reverse","ml:reverse",Q),
 [(385,"say","The model says rain is impossible. It rains.")], [(640,"big",r("∞"),"answer")],
 "KL: the extra price of the wrong odds", "9.5 Mutual information", r'''
const A = add("g", {}), S = 245, y0 = 880; for (let k = 0; k <= 3; k++) { add("line", { x1: 170, x2: 1000, y1: y0 - k * S, y2: y0 - k * S, stroke: k ? RULE : INK, "stroke-width": 4 }, A); add("text", { x: 145, y: y0 - k * S + 16, "text-anchor": "end", class: "sm q", text: k }, A); } add("text", { x: 110, y: 100, class: "sm q", text: "bits a day" }, A);
const b1 = add("rect", { x: 240, width: 300, fill: BLUE }, A), b2 = add("rect", { x: 640, width: 300, fill: RED }, A), b3 = add("rect", { x: 640, width: 300, fill: GOLD }, A); mid(390, 950, "right code", "", A); mid(790, 950, "wrong code", "", A); const base = add("line", { x1: 240, x2: 940, y1: y0 - 1.75 * S, y2: y0 - 1.75 * S, stroke: INK, "stroke-width": 5, "stroke-dasharray": "16 12" }, A), ex = mid(790, 0, "extra", "bare", A);
const B = add("g", {}), coin = (x, y, p, c, s) => { const g = add("g", {}, B); add("rect", { x, y, width: 390 * p, height: 100, fill: c }, g); add("rect", { x: x + 390 * p, y, width: 390 * (1 - p), height: 100, fill: c, "fill-opacity": 0.4 }, g); add("text", { x: x + 16, y: y + 68, class: "sm on", text: "heads" }, g); add("text", { x, y: y - 24, text: s }, g); return g; };
const c1 = coin(120, 200, 0.5, BLUE, "fair"), c2 = coin(600, 200, 0.9, RED, "loaded"); const kb = [[0.737, 460, "truth: fair", "belief: loaded"], [0.531, 730, "truth: loaded", "belief: fair"]].map(([v, y, s, u], i) => { const g = add("g", {}, B); add("text", { x: 120, y: y + 20, class: i ? "red" : "blue", text: s }, g); add("text", { x: 600, y: y + 20, class: i ? "blue" : "red", text: u }, g); return { g, v, r: add("rect", { x: 120, y: y + 60, height: 100, fill: GOLD }, g) }; });
const mix2 = (x) => 0.6 * bump(-2, 0.7)(x) + 0.4 * bump(2.4, 0.7)(x), hill = (parent, box, top) => { const P = plane({ x: [-6.5, 6.5], y: [0, top], step: [0, 0], box, parent }); const a = add("path", { d: area(P, mix2, -6.5, 6.5, 260), fill: BLUE, "fill-opacity": 0.4 }, parent), m = add("path", { fill: "none", stroke: RED, "stroke-width": 13, "stroke-linejoin": "round" }, parent); add("line", { x1: box[0], x2: box[0] + box[2], y1: P.Y(0), y2: P.Y(0), stroke: INK, "stroke-width": 5 }, parent); return { P, a, m }; };
const C = add("g", {}), H = hill(C, [95, 170, 930, 700], 0.62), val = mid(H.P.X(0.2), 955, "empty valley", "q", C);
const D = add("g", {}), h1 = hill(D, [95, 100, 930, 330], 0.62), h2 = hill(D, [95, 590, 930, 330], 0.62); set(h1.m, { d: h1.P.path(bump(-0.25, 2.25), -6.5, 6.5) }); set(h2.m, { d: h2.P.path(bump(-2, 0.7), -6.5, 6.5, 260) });
const Z = add("g", {}); add("line", { x1: 130, x2: 1000, y1: 850, y2: 850, stroke: INK, "stroke-width": 5 }, Z); add("rect", { x: 200, y: 640, width: 170, height: 210, fill: BLUE }, Z); add("rect", { x: 400, y: 845, width: 170, height: 5, fill: RED }, Z); const rn = icon("rain", Z); put(rn, 385, 935, 1.2); mid(285, 610, "truth", "blue", Z); mid(485, 810, "model: 0", "red", Z); const up = add("path", { fill: GOLD }, Z), ul = mid(800, 930, "surprise", "shade", Z);
lesson((t) => {
  set(A, { o: show(0.1, "coins-0.3") }); const g1 = go(0.5, 1), g2 = go("bill:paid", 1), same = show("zero:only", "zero:same+1.4", 0.8), e = 0.875 * go("extra:extra", 0.6) * 1, w = 1.75 + 0.875 * (1 - same); set(b1, { y: y0 - 1.75 * S * g1, height: 1.75 * S * g1 }); set(b2, { y: y0 - w * S * g2, height: w * S * g2 });
  set(b3, { y: y0 - w * S, height: Math.max(0, (w - 1.75) * S), o: go("extra:extra") }); set(base, { o: go("extra") }); set(ex, { y: y0 - (1.75 + 0.4375) * S + 18, o: go("extra:extra") * (1 - same) });
  set(B, { o: show("coins-0.2", "hills-0.3") }); set(c1, { o: go("coins:one") }); set(c2, { o: go("coins:other") }); kb.forEach(({ g, v, r }, i) => { set(g, { o: go(i ? "ba" : "ab") }); set(r, { width: 1000 * v * go(i ? "ba:point" : "ab:point", 0.9) }); });
  set(C, { o: show("hills-0.2", "ml-0.3") }); const a = go("fwd:spreads-0.4", 1.4), c = go("rev:picks-0.4", 1.4), m = 0.8 + (-0.25 - 0.8) * a + (-2 + 0.25) * c, s = 1.1 + (2.25 - 1.1) * a + (0.7 - 2.25) * c; set(H.m, { d: H.P.path(bump(m, s), -6.5, 6.5, 260), o: go("hills:model") }); set(val, { o: show("fwd:empty", "rev-0.3") });
  set(D, { o: show("ml-0.2", "quiz-0.4") });
  set(Z, { o: go("quiz", 0.4) }); const u = go("answer", 1.6); set(up, { d: arrow(800, 850, 800, 850 - 770 * u, 60) }); set(ul, { o: go("answer") });
});''')

# ---------------------------------------------------------------- 9.5
lesson("9.5-mutual-information", "Mutual information", "sky-0.3",
 d(330,"say","cloudy: 3 in 4","sky:three-0.2","less-0.3") + d(430,"say","clear: 1 in 4","sky:one-0.2","less-0.3")
 + d(330,"mid q","still unsure","less","overlap-0.3") + d(400,"eq",b("0.81 bits"),"less:point","overlap-0.3") + d(560,"mid q","the sky told you","gain","overlap-0.3") + d(630,"eq",g("0.19 bits"),"gain:fifth","overlap-0.3")
 + d(330,"say","mutual information<br>= the overlap","overlap:mutual","indep-0.3") + d(560,"say","the same both ways","both:both","indep-0.3") + d(330,"say","unrelated:<br>no overlap","indep:overlap-0.6","bend-0.3")
 + d(330,"say","correlation: 0","bend:zero-0.4","chain-0.3") + d(430,"say",g("yet <i>x</i> gives you <i>y</i>"),"bend:x","chain-0.3")
 + d(330,"say","wrong 1 time in 10,<br>at every step","chain:wrong","dpi-0.3") + d(330,"say","It can only go down.","dpi:lose","ml-0.3") + d(540,"mid q","the data processing inequality","dpi:data","ml-0.3")
 + d(330,"say","features: less,<br>but easier to use","ml:never",Q),
 [(385,"say","A fair coin, and a perfect note.")], [(640,"eq",g("1 bit"),"answer:one")],
 "Mutual information: how much less unsure", "9.6 Maximum entropy", r'''
const A = add("g", {}), full = add("rect", { x: 120, y: 160, width: 880, height: 120, fill: BLUE }, A), told = add("rect", { x: 120 + 880 * 0.811, y: 160, width: 880 * 0.189, height: 120, fill: GOLD }, A), fl = add("text", { x: 120, y: 125, text: "what you do not know about the rain" }, A);
const rowsW = [["cloud", [1, 1, 1, 0], 480], ["sun", [1, 0, 0, 0], 760]].map(([k, v, y], q) => { const g = add("g", {}, A), e = icon(k, g); put(e, 200, y + 40, 1.6); return { g, ds: v.map((w, i) => { const x = 440 + i * 165; return w ? add("path", { d: `M${x} ${y - 25}Q${x + 52} ${y + 45} ${x + 40} ${y + 72}A43 43 0 0 1 ${x - 40} ${y + 72}Q${x - 52} ${y + 45} ${x} ${y - 25}Z`, fill: BLUE }, g) : add("circle", { cx: x, cy: y + 45, r: 40, fill: "none", stroke: GREY, "stroke-width": 8, "stroke-dasharray": "14 12" }, g); }) }; });
const B = add("g", {}), sk = add("rect", { y: 390, height: 170, fill: INK, "fill-opacity": 0.75 }, B), rn = add("rect", { y: 390, height: 170, fill: BLUE, "fill-opacity": 0.8 }, B), ov = add("rect", { y: 390, height: 170, fill: GOLD }, B), s1 = mid(0, 350, "the sky", "", B), s2 = mid(0, 350, "the rain", "blue", B), s3 = mid(0, 640, "shared", "shade", B), ar = add("path", { fill: GOLD }, B), ar2 = add("path", { fill: GOLD }, B);
const C = add("g", {}), P = plane({ x: [-1.2, 1.2], y: [-0.3, 1.5], step: [0.5, 0.5], parent: C }), pts = Array.from({ length: 21 }, (_, i) => { const x = -1 + i * 0.1; return add("circle", { cx: P.X(x), cy: P.Y(x * x), r: 17, fill: BLUE }, C); }), fl0 = add("line", { x1: P.X(-1.2), x2: P.X(1.2), y1: P.Y(0.367), y2: P.Y(0.367), stroke: GREY, "stroke-width": 8, "stroke-dasharray": "20 16" }, C), probe = add("path", { fill: "none", stroke: GOLD, "stroke-width": 12 }, C), pd = add("circle", { r: 26, fill: RED }, C); add("text", { x: P.X(1.17), y: P.Y(0) + 62, "text-anchor": "end", class: "q", text: "x" }, C); add("text", { x: P.X(0) + 24, y: P.Y(1.38), class: "q", text: "y" }, C);
const D = add("g", {}), I = [1, 0.531, 0.32, 0.198], ppl = I.map((v, i) => { const x = 200 + i * 240, g = add("g", {}, D); add("circle", { cx: x, cy: 190, r: 44, fill: INK }, g); add("path", { d: `M${x - 72} 330Q${x - 66} 246 ${x} 246Q${x + 66} 246 ${x + 72} 330Z`, fill: INK }, g); if (i) add("path", { d: arrow(x - 172, 200, x - 72, 200, 12), fill: GREY }, g); return { g, v, x, r: add("rect", { x: x - 70, width: 140, fill: GOLD }, g), n: mid(x, 0, ["1 bit", "0.53", "0.32", "0.20"][i], "", g) }; }); add("line", { x1: 110, x2: 1010, y1: 920, y2: 920, stroke: INK, "stroke-width": 5 }, D); const trend = add("path", { d: "M200 470Q520 640 960 800", fill: "none", stroke: RED, "stroke-width": 12, "stroke-dasharray": "900" }, D);
const E = add("g", {}), px = Array.from({ length: 49 }, (_, i) => { const c = i % 7, q = Math.floor(i / 7), on = [[2, 1], [3, 1], [4, 1], [4, 2], [4, 3], [3, 4], [3, 5]].some(([a, b]) => a === c && b === q); return add("rect", { x: 110 + c * 42, y: 250 + q * 42, width: 40, height: 40, fill: on ? INK : RULE }, E); }); const fe = [0.9, 0.35, 0.7, 0.2].map((v, i) => add("rect", { x: 530, y: 265 + i * 72, width: 150 * v, height: 50, fill: RED }, E)), ans = mid(920, 460, "7", "xl", E); [[430, 510], [715, 840]].forEach(([a, b]) => add("path", { d: arrow(a, 400, b, 400, 14), fill: GREY }, E)); mid(257, 640, "raw data", "", E); mid(610, 640, "features", "red", E); mid(920, 640, "answer", "", E); const eb = [[257, 1], [610, 0.8]].map(([x, v]) => [add("rect", { x: x - 90, width: 180, fill: GOLD }, E), v]); const el = mid(560, 980, "what each knows about the answer", "shade", E);
const Z = add("g", {}); add("circle", { cx: 300, cy: 380, r: 150, fill: GOLD }, Z); add("circle", { cx: 300, cy: 380, r: 122, fill: "none", stroke: PAPER, "stroke-width": 7 }, Z); mid(300, 422, "H", "xl bare", Z); add("path", { d: arrow(490, 380, 640, 380, 16), fill: GREY }, Z); add("rect", { x: 680, y: 220, width: 270, height: 320, fill: "#fffdf7", stroke: INK, "stroke-width": 6 }, Z); mid(815, 410, "heads", "lg bare", Z); const zb = add("rect", { x: 120, y: 700, height: 130, fill: GOLD }, Z), zl = mid(560, 785, "all of it shared", "bare", Z);
lesson((t) => {
  set(A, { o: show(0.1, "overlap-0.3") }); set(full, { width: 880 * go(0.4, 1) }); set(told, { o: go("less:less", 0.8) }); rowsW.forEach(({ g, ds }, q) => { set(g, { o: go(q ? "sky:clear" : "sky:cloudy") }); ds.forEach((e, i) => set(e, { o: go(`${q ? "sky:clear" : "sky:cloudy"}+${0.2 + i * 0.15}`) })); });
  set(B, { o: show("overlap-0.2", "bend-0.3") }); const K = 460, ap = go("indep:other", 1.1), x1 = 143 - 20 * ap, x2 = 143 + 0.811 * K + (0.189 * K - 20) * ap + 10 * ap; set(sk, { x: x1, width: K * go("overlap:one", 0.6) }); set(rn, { x: x2, width: K * go("overlap:other", 0.6) }); set(s1, { x: x1 + 180, o: go("overlap:one") }); set(s2, { x: x2 + 280, o: go("overlap:other") }); const w = Math.max(0, x1 + K - x2); set(ov, { x: x2, width: w, o: go("overlap:mutual") }); set(s3, { x: x2 + w / 2, o: go("overlap:overlap") * (1 - ap) });
  const bo = show("both", "indep"); set(ar, { d: arrow(300, 730, 300 + 480 * go("both:both", 0.9), 730, 16), o: bo }); set(ar2, { d: arrow(820, 810, 820 - 480 * go("both:tells", 0.9), 810, 16), o: bo });
  set(C, { o: show("bend-0.2", "chain-0.3") }); pts.forEach((e, i) => set(e, { o: go(0) * go(`bend+${(i * 0.04).toFixed(2)}`, 0.3) })); set(fl0, { o: go("bend:correlation#2") }); const xx = -0.8 + 1.5 * go("bend:tells", 1.6); set(probe, { d: `M${P.X(xx)} ${P.Y(0)}V${P.Y(xx * xx)}H${P.X(0)}`, o: go("bend:x") }); set(pd, { cx: P.X(xx), cy: P.Y(xx * xx), o: go("bend:x") });
  set(D, { o: show("chain-0.2", "ml-0.3") }); ppl.forEach(({ g, v, r, n }, i) => { set(g, { o: go(`chain+${i * 0.3}`) }); const h = 450 * v * go(["chain:person", "drop:half", "drop:third", "drop:fifth"][i], 0.7); set(r, { y: 920 - h, height: h }); set(n, { y: 920 - h - 22, o: h > 40 ? 1 : 0 }); }); set(trend, { "stroke-dashoffset": 900 * (1 - go("dpi:lose", 1)), o: 0 });
  set(E, { o: show("ml-0.2", "quiz-0.4") }); eb.forEach(([e, v], i) => { const h = 210 * v * go(i ? "ml:features+0.5" : "ml:never", 0.8); set(e, { y: 910 - h, height: h }); }); set(el, { o: go("ml:never") });
  set(Z, { o: go("quiz", 0.4) }); set(zb, { width: 880 * go("answer:one", 0.9) }); set(zl, { o: go("answer:everything") });
});''')

# ---------------------------------------------------------------- 9.6
lesson("9.6-differential-entropy", "Maximum entropy", "inf-0.3",
 d(330,"mid q","the exact moment","inf","width-0.3") + d(410,"eq","<span id='tm' style='font-size:76px'></span>","inf","width-0.3")
 + d(330,"mid q","flat, <span id='wd'></span> wide","width:flat","honest-0.3") + d(410,"eq","<span id='wb' class='red'></span>","width:scores","honest-0.3") + d(560,"say","log<sub>2</sub> of the width","width:four","honest-0.3")
 + d(330,"say","What shape would you assume?","honest:shape-0.5","rule-0.3") + d(330,"say",f"{r('the most entropy')}<br>that fits what you know","rule:most-0.3","range-0.3")
 + d(330,"mid q","you know the range","range","average-0.3") + d(410,"eq",r("flat"),"range:flat","average-0.3") + d(330,"mid q","above zero, with a known average","average","spread-0.3") + d(490,"eq",r("exponential"),"average:exponential-0.3","spread-0.3") + d(330,"mid q","known average and spread","spread","race-0.3") + d(490,"eq",r("bell curve"),"spread:bell","race-0.3")
 + d(200,"eq","1.79 bits","race:box","ml-0.3") + d(510,"eq","1.94 bits","race:pointed","ml-0.3") + d(820,"eq",r("2.05 bits"),"race:bell","ml-0.3")
 + d(330,"say","bell-shaped noise: the least we can claim","ml:bell",Q) + d(680,"say","softmax: the same rule","ml:softmax",Q),
 [(385,"say","A flat box, 8 wide.")], [(640,"eq",r("3 bits"),"answer:three")],
 "Know a little? Assume the most entropy", "9.7 f-divergences", r'''
const A = add("g", {}); add("line", { x1: 130, x2: 990, y1: 700, y2: 700, stroke: INK, "stroke-width": 6 }, A); const fb = add("rect", { x: 150, y: 480, height: 220, fill: RED, "fill-opacity": 0.55 }, A), mk = add("line", { y1: 440, y2: 740, stroke: INK, "stroke-width": 9 }, A); [["now", 150], ["in 1 minute", 890]].forEach(([s, x]) => mid(x, 780, s, "q", A));
const bus = add("g", {}, A); add("rect", { x: -90, y: -115, width: 180, height: 95, rx: 16, fill: INK }, bus); [-66, -20, 26].forEach((x) => add("rect", { x, y: -98, width: 38, height: 34, rx: 5, fill: PAPER }, bus)); [-48, 48].forEach((x) => add("circle", { cx: x, cy: -20, r: 20, fill: INK, stroke: PAPER, "stroke-width": 6 }, bus));
const B = add("g", {}), P = plane({ x: [0, 4.4], y: [0, 2.2], step: [1, 1], box: [130, 120, 880, 740], parent: B }), bx = add("rect", { fill: RED, "fill-opacity": 0.6, stroke: RED, "stroke-width": 6 }, B); [1, 2, 3, 4].forEach((v) => mid(P.X(v), 925, v, "sm q", B)); mid(570, 995, "width", "q", B);
const C = add("g", {}), S = plane({ x: [-3.2, 3.2], y: [0, 0.95], step: [0, 0], box: [95, 170, 930, 640], parent: C }); add("line", { x1: 95, x2: 1025, y1: 810, y2: 810, stroke: INK, "stroke-width": 5 }, C);
const shapes = [(x) => 0.55 * bump(-1.5, 0.35)(x) + 0.45 * bump(1.2, 0.6)(x), (x) => (Math.abs(x) < 1.6 ? 0.36 + 0.24 * Math.sin(4.2 * x) : 0), (x) => (x > -2 && x < 1 ? 0.22 * (x + 2) : 0)].map((f, i) => add("path", { d: area(S, f, -3.2, 3.2, 320), fill: [GREY, BLUE, GOLD][i], "fill-opacity": 0.45 }, C)), qm = mid(560, 480, "?", "xl", C);
const main = add("path", { fill: RED, "fill-opacity": 0.6 }, C), k1 = add("g", {}, C), k2 = add("g", {}, C), k3 = add("g", {}, C), tick = (g, x, s) => { add("line", { x1: S.X(x), x2: S.X(x), y1: 795, y2: 850, stroke: INK, "stroke-width": 9 }, g); mid(S.X(x), 910, s, "q", g); };
tick(k1, -2, "lowest"); tick(k1, 2, "highest"); tick(k2, -2.6, "0"); tick(k2, -1.1, "average"); tick(k3, 0, "average"); add("path", { d: arrow(S.X(0), 960, S.X(1), 960, 10) + arrow(S.X(0), 960, S.X(-1), 960, 10), fill: GOLD }, k3); add("text", { x: S.X(1) + 20, y: 976, class: "shade", text: "spread" }, k3);
const D = add("g", {}), rs = [[(x) => (Math.abs(x) < Math.sqrt(3) ? 1 / Math.sqrt(12) : 0), 1.792], [(x) => Math.exp(-Math.abs(x) * Math.SQRT2) / Math.SQRT2, 1.943], [bump(0, 1), 2.047]].map(([f, v], i) => { const g = add("g", {}, D), y = 90 + i * 310, q = plane({ x: [-3.4, 3.4], y: [0, 0.75], step: [0, 0], box: [110, y, 400, 220], parent: g }); add("path", { d: area(q, f, -3.4, 3.4, 240), fill: i === 2 ? RED : GREY }, g); add("line", { x1: 110, x2: 510, y1: y + 220, y2: y + 220, stroke: INK, "stroke-width": 4 }, g); return { g, r: add("rect", { x: 570, y: y + 110, height: 90, fill: i === 2 ? RED : GREY }, g), v }; });
const E = add("g", {}), Pn = plane({ x: [0, 10], y: [0, 8], step: [2, 2], parent: E }); add("line", { x1: Pn.X(0), y1: Pn.Y(1), x2: Pn.X(10), y2: Pn.Y(7), stroke: RED, "stroke-width": 12 }, E); const rnd = (i) => { const u = Math.abs(Math.sin(i * 127.1 + 3.7) * 43758.5453) % 1, v = Math.abs(Math.sin(i * 311.7 + 1.3) * 24634.6345) % 1; return Math.sqrt(-2 * Math.log(u + 1e-9)) * Math.cos(6.2832 * v); }, dots = Array.from({ length: 46 }, (_, i) => { const x = 0.3 + i * 0.205, n = Math.max(-2, Math.min(2, rnd(i))) * 0.55; return { x, n, e: add("circle", { r: 14, fill: BLUE }, E) }; }); const nb = add("path", { fill: "none", stroke: GOLD, "stroke-width": 11 }, E); { let d = ""; for (let i = 0; i <= 80; i++) { const n = -2 + i * 0.05; d += `${i ? "L" : "M"}${(Pn.X(5) + 230 * Math.exp(-(n * n) / 2 / 0.3)).toFixed(1)} ${Pn.Y(4 + n).toFixed(1)}`; } nb.setAttribute("d", d); }
const Z = add("g", {}), un = Array.from({ length: 8 }, (_, i) => add("rect", { x: 120 + i * 110, y: 420, width: 110, height: 150, fill: RED, stroke: PAPER, "stroke-width": 6 }, Z)), br = [8, 4, 2].map((n, i) => { const g = add("g", {}, Z); add("path", { d: `M124 ${640 + i * 105}v26h${n * 110 - 8}v-26`, fill: "none", stroke: GOLD, "stroke-width": 9 }, g); mid(120 + n * 55, 720 + i * 105, n, "sm", g); return g; });
lesson((t) => {
  set(A, { o: show(0.1, "width-0.3") }); set(fb, { width: 740 * go(0.3, 1.2) }); const u = track(0.12, ["bus:next", 1.2, 0.83], ["bus:any", 1.2, 0.3], ["bus:other", 1.2, 0.62], ["inf", 1, 0.3912]); set(mk, { x1: 150 + 740 * u, x2: 150 + 740 * u }); put(bus, 150 + 740 * u, 425, 1); $("tm").textContent = "23.4718290563".slice(0, 3 + Math.floor(10 * line("inf", 4))) + "… s";
  set(B, { o: show("width-0.2", "honest-0.3") }); const w = track(1, ["width:two", 0.8, 2], ["width:four", 0.8, 4], ["half:half", 1, 0.5]); set(bx, { x: P.X(0), y: P.Y(1 / w), width: P.X(w) - P.X(0), height: P.Y(0) - P.Y(1 / w), o: go("width") }); $("wd").textContent = fix(w, w % 1 ? 1 : 0); const bt = lg2(w); $("wb").textContent = fix(bt, Math.abs(bt - Math.round(bt)) < 0.01 ? 0 : 1) + (Math.abs(Math.abs(bt) - 1) < 0.01 ? " bit" : " bits");
  set(C, { o: show("honest-0.2", "race-0.3") }); shapes.forEach((e, i) => set(e, { o: show(`honest+${i * 0.5}`, "range-0.2") * (1 - 0.6 * go("rule:most")) })); set(qm, { o: show("honest:shape", "range-0.2") });
  const a = go("average:falling-0.5", 1), b = go("spread:bell-0.5", 1), f1 = (x) => (Math.abs(x) <= 2 ? 0.25 : 0), f2 = (x) => (x >= -2.6 ? Math.exp(-(x + 2.6) / 1.5) / 1.5 : 0), f3 = bump(0, 1); set(main, { d: area(S, (x) => f1(x) * (1 - a) + f2(x) * a * (1 - b) + f3(x) * b, -3.2, 3.2, 320), o: go("range:flat") * (1 - show("average-0.2", "average:falling-0.5")) * (1 - show("spread-0.2", "spread:bell-0.5")) }); set(k1, { o: show("range:range", "average-0.2") }); set(k2, { o: show("average:above", "spread-0.2") }); set(k3, { o: go("spread:average") });
  set(D, { o: show("race-0.2", "ml-0.3") }); rs.forEach(({ g, r, v }, i) => { set(g, { o: go(`race:shapes+${i * 0.25}`) }); set(r, { width: 420 * (v / 2.05) * go(["race:box", "race:pointed", "race:bell"][i], 0.8) }); });
  set(E, { o: show("ml-0.2", "quiz-0.4") }); dots.forEach(({ x, n, e }, i) => set(e, { cx: Pn.X(x), cy: Pn.Y(1 + 0.6 * x + n * go(`ml:bell+${(i * 0.012).toFixed(3)}`, 0.7)) })); set(nb, { o: go("ml:shaped") });
  set(Z, { o: go("quiz", 0.4) }); br.forEach((g, i) => set(g, { o: go("answer:" + ["two", "two#2", "two#3"][2 - i]) }));
});''')

# ---------------------------------------------------------------- 9.7
lesson("9.7-f-divergences", "f-diver&shy;gences", "tv-0.3",
 d(330,"mid q","total variation","tv:total-0.3","game-0.3") + d(410,"eq",g("3/8 + 1/8 = ½"),"tv:here","game-0.3")
 + d(330,"say","Which town is this day from?","game:guess-0.4","bet-0.3") + d(330,"say","no difference: ½","bet:half-0.3","apart-0.3") + d(430,"say","here: ¾ at best","bet:three-0.4","apart-0.3")
 + d(330,"eq","KL = <span id='kl'></span>","apart","recipe-0.3") + d(480,"mid q","the mix of the two","mid:mix","js-0.3") + d(480,"eq","JS = <span id='js' class='shade'></span>","js","recipe-0.3") + d(600,"mid q","never above 1 bit","js:never","recipe-0.3")
 + d(300,"say","1. "+r("red")+" ÷ "+b("blue"),"recipe:divide","family-0.3") + d(400,"say","2. through a curve","recipe:put","family-0.3") + d(500,"say","3. average","recipe:average","family-0.3") + d(690,"mid q","ratio 1 gives 0","same:gives-0.3","family-0.3")
 + d(330,"say",r("KL"),"family:k-0.2","gan-0.3") + d(410,"eq",r("<i>t</i> log <i>t</i>"),"family:k-0.2","family:total-0.4") + d(450,"say",b("total variation"),"family:total-0.2","gan-0.3") + d(550,"eq",b("½ |<i>t</i> − 1|"),"family:total-0.2","gan-0.3")
 + d(330,"say","real and fake,<br>far apart","gan:never",Q) + d(560,"say",r("flat: no way to learn"),"flat:slope-0.2",Q),
 [(385,"say","The two never overlap.")], [(640,"big",g("1"),"answer:one")],
 "One recipe: a curve, applied to the ratio", "9.8 Rate-distortion", r'''
const A = add("g", {}), X = (i) => 170 + i * 215, U = 1240, y0 = 850; add("line", { x1: 120, x2: 1010, y1: y0, y2: y0, stroke: INK, "stroke-width": 5 }, A);
const bars = KIND.map((k, i) => { const e = icon(k, A); put(e, X(i) + 82, 930, 1.05); return { q: add("rect", { fill: BLUE, "fill-opacity": 0.55 }, A), p: add("rect", { fill: RED, "fill-opacity": 0.55 }, A), g: add("rect", { x: X(i), width: 165, y: y0 - P1[i] * U, height: Math.max(0, P1[i] - Q1[i]) * U, fill: GOLD, stroke: INK, "stroke-width": 5 }, A), n: P1[i] > Q1[i] ? mid(X(i) + 82, y0 - ((P1[i] + Q1[i]) / 2) * U + 18, ["3/8", "1/8"][i], "bare", A) : null, w: add("rect", { x: X(i), width: 165, y: y0 - Math.max(P1[i], Q1[i]) * U, height: Math.max(P1[i], Q1[i]) * U, fill: "none", stroke: INK, "stroke-width": 9 }, A) }; }), la = add("text", { x: 170, y: 130, class: "red", text: "sunny town" }, A), lb = add("text", { x: 1000, y: 130, "text-anchor": "end", class: "blue", text: "snowy town" }, A);
const G = add("g", {}), house = (x, c, s) => { add("path", { d: `M${x - 140} 700V500H${x + 140}V700Z`, fill: c }, G); add("path", { d: `M${x - 180} 510L${x} 360L${x + 180} 510Z`, fill: c }, G); add("rect", { x: x - 35, y: 600, width: 70, height: 100, fill: PAPER }, G); mid(x, 780, s, c === RED ? "red" : "blue", G); }; house(320, RED, "sunny town"); house(800, BLUE, "snowy town"); const card = add("g", {}, G); add("rect", { x: -85, y: -85, width: 170, height: 170, rx: 18, fill: "#fffdf7", stroke: INK, "stroke-width": 6 }, card); const day = icon("sun", card), q0 = mid(560, 330, "?", "xl", G);
// Two rounded humps that are exactly zero outside a width of 2.
const hump = (m) => (x) => (Math.abs(x - m) < 1 ? 0.5 * (1 + Math.cos(Math.PI * (x - m))) : 0), jsd = (s) => { let v = 0; const n = 600, w = 4 + s; for (let i = 0; i < n; i++) { const x = -w / 2 + (w * (i + 0.5)) / n, a = hump(-s / 2)(x), b = hump(s / 2)(x), m = (a + b) / 2; if (a > 0) v += (0.5 * a * lg2(a / m) * w) / n; if (b > 0) v += (0.5 * b * lg2(b / m) * w) / n; } return v; };
const C = add("g", {}), H = plane({ x: [-2.6, 2.6], y: [0, 1.2], step: [0, 0], box: [95, 230, 930, 600], parent: C }), ha = add("path", { fill: RED, "fill-opacity": 0.55 }, C), hb = add("path", { fill: BLUE, "fill-opacity": 0.55 }, C), hm = add("path", { fill: "none", stroke: GOLD, "stroke-width": 13, "stroke-linejoin": "round" }, C); add("line", { x1: 95, x2: 1025, y1: 830, y2: 830, stroke: INK, "stroke-width": 5 }, C);
const F = add("g", {}), T = plane({ x: [0, 3], y: [-0.8, 3], step: [1, 1], box: [130, 90, 880, 830], parent: F }), f1 = (x) => (x < 1e-6 ? 0 : x * lg2(x)), f2 = (x) => Math.abs(x - 1) / 2, c1 = add("path", { d: T.path(f1, 0, 3, 400), fill: "none", stroke: RED, "stroke-width": 14 }, F), c2 = add("path", { d: T.path(f2, 0, 3, 300), fill: "none", stroke: BLUE, "stroke-width": 14, "stroke-linejoin": "round" }, F), c0 = add("path", { d: T.path((x) => 0.7 * (x - 1) ** 2, 0, 3, 300), fill: "none", stroke: INK, "stroke-width": 14 }, F), od = add("circle", { cx: T.X(1), cy: T.Y(0), r: 26, fill: GOLD }, F), oy = T.Y(0) + 88; mid(T.X(1), oy, "1", "sm q", F); mid(T.X(2), oy, "2", "sm q", F); mid(570, 990, "ratio, red ÷ blue", "q", F);
const N = add("g", {}), J = plane({ x: [0, 4], y: [0, 1.2], step: [0, 0], box: [150, 560, 850, 330], parent: N }); { let d = ""; for (let i = 0; i <= 80; i++) d += `${i ? "L" : "M"}${J.X(i / 20).toFixed(1)} ${J.Y(jsd(i / 20)).toFixed(1)}`; add("path", { d, fill: "none", stroke: GOLD, "stroke-width": 13 }, N); } add("line", { x1: 150, x2: 1000, y1: 890, y2: 890, stroke: INK, "stroke-width": 5 }, N); add("line", { x1: 150, x2: 150, y1: 540, y2: 890, stroke: INK, "stroke-width": 5 }, N); mid(575, 965, "distance apart", "q", N); add("text", { x: 120, y: J.Y(1) + 16, "text-anchor": "end", class: "sm q", text: "1" }, N); add("text", { x: 180, y: 535, class: "shade", text: "JS" }, N); const jd = add("circle", { r: 24, fill: INK }, N), K = plane({ x: [-3.2, 3.2], y: [0, 1.2], step: [0, 0], box: [95, 110, 930, 280], parent: N }), ka = add("path", { fill: RED, "fill-opacity": 0.55 }, N), kb = add("path", { fill: BLUE, "fill-opacity": 0.55 }, N); add("line", { x1: 95, x2: 1025, y1: 390, y2: 390, stroke: INK, "stroke-width": 5 }, N); const la2 = mid(0, 450, "fake", "red", N), lb2 = mid(0, 450, "real", "blue", N);
const Z = add("g", {}), W = plane({ x: [-2.6, 2.6], y: [0, 1.2], step: [0, 0], box: [95, 230, 930, 600], parent: Z }), za = add("path", { d: area(W, hump(-1.3), -2.6, 0, 200), fill: RED, "fill-opacity": 0.55 }, Z), zg = add("path", { d: area(W, hump(-1.3), -2.6, 0, 200), fill: GOLD }, Z); add("path", { d: area(W, hump(1.3), 0, 2.6, 200), fill: BLUE, "fill-opacity": 0.55 }, Z); add("line", { x1: 95, x2: 1025, y1: 830, y2: 830, stroke: INK, "stroke-width": 5 }, Z);
lesson((t) => {
  set(A, { o: show(0.1, "game-0.3") + show("bet-0.2", "apart-0.3") }); const lay = go("tv:lay", 0.9), gd = show("tv:part", "bet-0.2"), eq = show("bet:no", "bet:here", 0.7);
  bars.forEach(({ q, p, g, n, w }, i) => { const pv = P1[i] + ((P1[i] + Q1[i]) / 2 - P1[i]) * eq, qv = Q1[i] + ((P1[i] + Q1[i]) / 2 - Q1[i]) * eq, a = go(0.5 + i * 0.2, 0.7), c = go(1.2 + i * 0.2, 0.7); set(p, { x: X(i), width: 80 + 85 * lay, y: y0 - pv * U * a, height: pv * U * a }); set(q, { x: X(i) + 85 * (1 - lay), width: 80 + 85 * lay, y: y0 - qv * U * c, height: qv * U * c }); set(g, { o: P1[i] > Q1[i] ? gd : 0 }); if (n) set(n, { o: gd }); set(w, { o: go(`bet:best+${i * 0.15}`) }); });
  set(G, { o: show("game-0.2", "bet-0.3") }); const cg = go("game:town", 0.8); put(card, 560 - 240 * cg, 190 + 40 * cg, 1, go("game:one")); put(day, 0, 0, 1.2); set(q0, { x: 560, y: 340, o: 0 });
  set(C, { o: show("apart-0.2", "recipe-0.3") }); const s = track(0.5, ["apart:pull", 2, 2.6], ["mid", 1, 1.2], ["js:never-0.4", 1.2, 2.6]); set(ha, { d: area(H, hump(-s / 2), -2.6, 2.6, 300) }); set(hb, { d: area(H, hump(s / 2), -2.6, 2.6, 300) }); set(hm, { d: H.path((x) => (hump(-s / 2)(x) + hump(s / 2)(x)) / 2, -2.6, 2.6, 300), o: go("mid:mix") }); $("kl").textContent = t > at("apart:pull") ? "∞" : "…"; $("js").textContent = fix(jsd(s), 2);
  set(F, { o: show("recipe-0.2", "gan-0.3") }); set(c0, { o: show("recipe:recipe", "family:gives", 0.5) }); set(od, { r: 26 + 12 * show("same:one", "same:gives"), o: go("same:one") }); set(c1, { o: go("family:gives") * (1 - 0.75 * go("family:total-0.2")) }); set(c2, { o: go("family:total-0.2") });
  set(N, { o: show("gan-0.2", "quiz-0.4") }); const z = track(0.6, ["gan:when", 1.4, 2.7], ["flat:nothing-0.3", 1.2, 3.6], ["flat:other-0.6", 1.2, 2.4]); set(jd, { cx: J.X(z), cy: J.Y(jsd(z)) }); set(ka, { d: area(K, hump(-z / 2), -3.2, 3.2, 300) }); set(kb, { d: area(K, hump(z / 2), -3.2, 3.2, 300) }); set(la2, { x: K.X(-z / 2) - 30 }); set(lb2, { x: K.X(z / 2) + 30 });
  set(Z, { o: go("quiz", 0.4) }); set(zg, { o: go("answer:one", 0.8) });
});''')

# ---------------------------------------------------------------- 9.8
lesson("9.8-rate-distortion", "Rate-distortion", "one-0.3",
 d(330,"eq","<span id='bn' class='red'></span>","one:one","trade-0.3") + d(440,"mid q","<span id='ln'></span> levels","one:two","trade-0.3")
 + d(330,"say","one more bit:","quarter:each","curve-0.3") + d(430,"eq",r("error ÷ 4"),"quarter:quarter-0.5","curve-0.3") + d(330,"say","on it, or above it, never below","curve:sit","photo-0.3")
 + d(330,"say","keep what you notice","photo:keep","task-0.3") + d(530,"say q","drop the rest","photo:drop","task-0.3")
 + d(330,"say","Which digit is it?","task:digit-0.6","drop-0.3") + d(330,"say","drop what does not help","drop:slant","bottle-0.3") + d(330,"say","squeeze the input","bottle:squeeze","ml-0.3") + d(430,"say",r("keep the label"),"bottle:hold","ml-0.3")
 + d(330,"say","one dial:<br>bits or detail","ml:dial-0.4",Q),
 [(385,"say","Two more bits.<br>The error?")], [(640,"eq",r("1/16"),"answer:one")],
 "Spend your bits on what matters", "10.1 What it means to optimise", r'''
const wave = (x) => 0.62 * Math.sin(x) + 0.3 * Math.sin(2.3 * x + 1), quant = (v, n) => { const s = 2 / n; return Math.max(-1 + s / 2, Math.min(1 - s / 2, (Math.floor((v + 1) / s) + 0.5) * s - 1)); };
const A = add("g", {}), P = plane({ x: [0, 9], y: [-1.05, 1.05], step: [0, 0], box: [95, 190, 930, 700], parent: A }), lv = add("path", { stroke: RULE, "stroke-width": 4, fill: "none" }, A), wv = add("path", { d: P.path(wave, 0, 9, 400), fill: "none", stroke: BLUE, "stroke-width": 11 }, A), st = add("path", { fill: "none", stroke: RED, "stroke-width": 11, "stroke-linejoin": "round" }, A), stepPath = (Q, n) => { let d = ""; for (let i = 0; i < 90; i++) { const y = Q.Y(quant(wave(i * 0.1 + 0.05), n)).toFixed(1); d += `${i ? "L" : "M"}${Q.X(i * 0.1).toFixed(1)} ${y}L${Q.X(i * 0.1 + 0.1).toFixed(1)} ${y}`; } return d; };
const B = add("g", {}), T = plane({ x: [0, 5], y: [0, 1.08], step: [1, 0.25], box: [190, 90, 810, 790], parent: B }), D = (x) => 4 ** -x, no = add("path", { d: area(T, D, 0, 5, 200), fill: TR, "fill-opacity": 0.7 }, B), cv = add("path", { d: T.path(D, 0, 5, 200), fill: "none", stroke: RED, "stroke-width": 14 }, B), ds = [0, 1, 2, 3].map((x) => add("circle", { cx: T.X(x), cy: T.Y(D(x)), r: 24, fill: INK }, B)), dl = ["1", "1/4", "1/16", "1/64"].map((s, i) => add("text", { x: T.X(i) + 34, y: T.Y(D(i)) - 34, text: s }, B)), ab = [[2.2, 0.45], [3.4, 0.62], [1.5, 0.75], [4.2, 0.3]].map(([x, y]) => add("circle", { cx: T.X(x), cy: T.Y(y), r: 20, fill: BLUE }, B)); [0, 1, 2, 3, 4, 5].forEach((v) => mid(T.X(v), 935, v, "sm q", B)); const xl = mid(595, 1000, "bits for each point", "q", B), yl = add("text", { x: 300, y: 72, class: "q", text: "squared error" }, B), out = add("text", { x: T.X(0) + 24, y: T.Y(0) - 24, class: "sm red bare", text: "impossible" }, B);
const C = add("g", {}), n = 24, pic = (x, y) => { const h = 0.62 - 0.16 * Math.sin(x * 5 + 0.6), sun = Math.hypot(x - 0.68, y - 0.3) < 0.13, g = Math.abs(Math.sin((x * 91.7 + y * 47.3) * 43.7)) * 0.16 - 0.08; return sun ? [226, 164, 19] : y > h ? [60 + 110 * g + 40 * (1 - y), 105 + 160 * g + 40 * (1 - y), 75 + 90 * g] : [244 - 70 * (0.62 - y) + 120 * g, 205 - 40 * (0.62 - y) + 130 * g, 170 + 60 * (0.62 - y) + 120 * g]; }, flat = (x, y) => { const h = 0.62 - 0.16 * Math.sin(x * 5 + 0.6); return Math.hypot(x - 0.68, y - 0.3) < 0.13 ? [226, 164, 19] : y > h ? [70, 118, 78] : [232, 196, 180]; }, rgb = (c) => `rgb(${c.map((v) => Math.max(0, Math.min(255, Math.round(v)))).join(",")})`;
[[110, pic], [590, flat]].forEach(([x0, f]) => { for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) add("rect", { x: x0 + i * 17, y: 290 + j * 17, width: 17, height: 17, "shape-rendering": "crispEdges", fill: rgb(f((i + 0.5) / n, (j + 0.5) / n)) }, C); }); const cl = [mid(314, 770, "every detail", "", C), mid(794, 770, "what you notice", "", C)], cb = [add("rect", { x: 110, y: 810, height: 60, fill: GREY }, C), add("rect", { x: 590, y: 810, height: 60, fill: RED }, C)], cn = [mid(314, 930, "many bits", "sm q", C), mid(794, 930, "few bits", "sm q", C)];
const E = add("g", {}), sev = [[-14, 0.85, 34, -24, 12], [10, 1.15, 14, 14, 4], [-4, 0.7, 24, 30, 26], [16, 1, 44, -20, 10], [-18, 1.15, 18, 8, 12], [5, 0.8, 30, -30, -26]].map(([a, s, w, dx, dy], i) => { const x = 250 + (i % 3) * 310, y = 330 + Math.floor(i / 3) * 370; add("rect", { x: x - 130, y: y - 150, width: 260, height: 300, rx: 14, fill: "#fffdf7", stroke: RULE, "stroke-width": 5 }, E); return { a, s, w, dx, dy, x, y, e: add("path", { d: "M-62 -90H62L-16 95", fill: "none", stroke: INK, "stroke-linejoin": "round", "stroke-linecap": "round" }, E) }; });
const G = add("g", {}); add("path", { d: "M110 230L480 480V600L110 850Z", fill: TB }, G); add("path", { d: "M480 480H640V600H480Z", fill: GOLD }, G); add("path", { d: "M640 480L800 430V650L640 600Z", fill: TR }, G); const lb7 = mid(910, 585, "7", "xl", G), bits = Array.from({ length: 30 }, (_, i) => ({ e: add("circle", { r: 13 }, G), y: ((i * 0.618) % 1) * 2 - 1, p: i / 30, keep: i % 5 === 0 })); mid(200, 930, "input", "blue", G); mid(560, 930, "a few bits", "shade", G); mid(900, 930, "label", "red", G);
const M = add("g", {}); add("line", { x1: 180, x2: 940, y1: 850, y2: 850, stroke: INK, "stroke-width": 12, "stroke-linecap": "round" }, M); const kn = add("circle", { cy: 850, r: 42, fill: RED }, M); mid(200, 955, "fewer bits", "", M); mid(900, 955, "more detail", "", M); const Pm = plane({ x: [0, 9], y: [-1.05, 1.05], step: [0, 0], box: [130, 150, 860, 520], parent: M }); add("path", { d: Pm.path(wave, 0, 9, 400), fill: "none", stroke: TB, "stroke-width": 11 }, M); const ms = add("path", { fill: "none", stroke: RED, "stroke-width": 10, "stroke-linejoin": "round" }, M);
const Z = add("g", {}); add("rect", { x: 200, y: 180, width: 720, height: 720, fill: RULE }, Z); const zq = add("rect", { x: 200, fill: RED }, Z), z1 = mid(560, 150, "the squared error, as an area", "q", Z);
lesson((t) => {
  set(A, { o: show(0.1, "trade-0.3") }); const k = t < at("more:two") ? 1 : t < at("more:three") ? 2 : t < at("more:four#2") ? 3 : 4, L2 = 2 ** k; set(st, { d: stepPath(P, L2), o: go("one:one") }); let d = ""; for (let i = 0; i < L2; i++) d += `M95 ${P.Y(-1 + (2 * i + 1) / L2)}H1025`; set(lv, { d, o: go("one:one") }); set(wv, { o: line(0.2, 0.8) * (1 - 0.55 * go("one:one")) }); $("bn").textContent = k + (k > 1 ? " bits" : " bit"); $("ln").textContent = L2;
  set(B, { o: show("trade-0.2", "photo-0.3") }); set(xl, { o: go("trade:bits") }); set(yl, { o: go("trade:error") }); ds.forEach((e, i) => { const m = i ? go(`quarter:halves+${i * 0.5}`) : go("trade:error"); set(e, { o: m }); set(dl[i], { o: m * (1 - go("curve")) }); }); set(cv, { o: go("curve:curve") }); ab.forEach((e, i) => set(e, { o: go(`curve:above+${i * 0.12}`) })); set(no, { o: go("curve:nobody") }); set(out, { o: go("curve:nobody") });
  set(C, { o: show("photo-0.2", "task-0.3") }); set(cb[0], { width: 408 * go("photo:keep") }); set(cb[1], { width: 45 * go("photo:drop") }); set(cn[0], { o: go("photo:keep") }); set(cn[1], { o: go("photo:drop") });
  set(E, { o: show("task-0.2", "bottle-0.3") }); const z1 = go("drop:slant", 0.8), z2 = go("drop:thickness", 0.8), z3 = go("drop:place", 0.8); sev.forEach(({ a, s, w, dx, dy, x, y, e }) => { const q = s + (1 - s) * z2; set(e, { transform: `translate(${x + dx * (1 - z3)} ${y + dy * (1 - z3)}) rotate(${a * (1 - z1)}) scale(${q})`, "stroke-width": (w + (26 - w) * z2) / q }); });
  set(G, { o: show("bottle-0.2", "ml-0.3") }); bits.forEach(({ e, y, p, keep }) => { const u = (p + t * 0.13) % 1, x = 120 + 700 * u, w = x < 480 ? 300 - (250 * (x - 120)) / 360 : x < 640 ? 48 : 48 + ((x - 640) / 160) * 50; const o = keep ? 1 : 1 - clamp((x - 300) / 160); set(e, { cx: x, cy: 540 + y * (w - 16), fill: keep ? RED : BLUE, o: o * clamp(u * 12) * clamp((1 - u) * 12) }); }); set(lb7, { o: 0.25 + 0.75 * go("bottle:hold") });
  set(M, { o: show("ml-0.2", "quiz-0.4") }); const kx = track(0.15, ["ml:dial", 1.4, 0.9], ["ml:detail-0.2", 1, 0.45]); set(kn, { cx: 180 + 760 * kx }); set(ms, { d: stepPath(Pm, Math.round(2 ** (1 + 3.4 * kx))) });
  set(Z, { o: go("quiz", 0.4) }); const e = 1 - 0.5 * go("answer:falls", 0.7), e2 = e * (1 - 0.5 * go("answer:sixteenth", 0.7)); set(zq, { y: 900 - 720 * e2, width: 720 * e2, height: 720 * e2 });
});''')
