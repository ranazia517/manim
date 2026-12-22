"""Module H, The whole transformer: words and pictures of its five lessons."""
from kit import *
from inside import *
LENS = "nostalgebraist, Interpreting GPT, the logit lens (2020), the method used here to read a guess after each block: https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens"
TUNED = "Belrose et al., Eliciting Latent Predictions from Transformers with the Tuned Lens (2023): https://arxiv.org/abs/2303.08112"

script("H1-one-block", title="One block", yt="The Building Block Behind Every LLM | ABC of LLMs H1",
 about="A transformer is one building block, stacked again and again. Inside each block, two things happen: the words talk to each other, and then each word thinks alone. Once you know one block, you know almost the whole machine.",
 learn=["What happens inside one transformer block", "How attention and the feed-forward layer share the work", "Why the blocks are stacked", "How many blocks real models have"],
 refs=[AIAYN, JAY, "Brown et al., Language Models are Few-Shot Learners, GPT-3 with 96 blocks (2020): https://arxiv.org/abs/2005.14165", "Moonshot AI, Kimi K3 model card, 93 layers, read on 22 December 2026: https://huggingface.co/moonshotai/Kimi-K3"],
 tags=["transformer block", "transformer architecture", "feed forward", "how LLMs work"],
 lines=[
 ("open", "Think of a good class project. First, everybody meets and shares what they know. Then each one goes home, and thinks about it alone.", .9, "Meet, then think"),
 ("block", "A transformer is built from one part that does exactly this. It is called a block.", 1),
 ("in", "Words come in as lists of numbers. One list for each word.", .8, "Inside one block"),
 ("meet", "First comes attention. The words look at each other, and collect what they need. This is the meeting.", 1.1),
 ("think", "Then comes the feed forward layer. Now every word works alone, on what it has just collected. This is the homework.", 1.1),
 ("out", "Out come lists of the same size. One for each word, but a little richer than before.", 1),
 ("stack", "And because they have the same size, you can put another block on top. And another.", 1, "Stack them up"),
 ("num", "The smallest GPT-2 has twelve blocks. GPT-3 has ninety six. Kimi K3, from 2026, has ninety three.", 1.1),
 ("rich", "Early blocks often deal with simple things, such as which words belong together. Later ones deal more with meaning. The border is not sharp.", 1),
 ("diff", "All blocks have the same plan. But each has its own learned numbers, so each does its own job.", 1),
 ("quiz", "Your turn. In which part of the block can the word it learn something from the word animal?", 4.5, "Your turn"),
 ("answer", "In attention. In the other part, every word works alone.", 1),
 ("end", "Meet, think, and pass it on. That is one block.", 1)])

script("H2-the-feed-forward-layer", title="The feed-forward layer", yt="We Switched Off 5 Neurons and AI Forgot Tokyo | ABC of LLMs H2",
 about="Where does a language model keep its facts? Nobody has the full answer, but one place matters a lot: the feed-forward layers. In a real experiment made for this lesson, five neurons out of 184,320 are switched off, and GPT-2 nearly loses the capital of Japan.",
 learn=["What the feed-forward layer does", "How it widens, bends and narrows again", "A real experiment with five neurons", "Why knowledge is not stored like a list", "What researchers still do not know"],
 refs=[BIG, "Geva et al., Transformer Feed-Forward Layers Are Key-Value Memories (2020): https://arxiv.org/abs/2012.14913", "Dai et al., Knowledge Neurons in Pretrained Transformers (2021): https://arxiv.org/abs/2104.08696", "Meng et al., Locating and Editing Factual Associations in GPT (2022): https://arxiv.org/abs/2202.05262", "The five neurons were chosen because the model's own slopes said they mattered most for this answer. They were then set to zero.", BLUE("How might LLMs store facts", "mlp")],
 tags=["feed forward layer", "knowledge neurons", "where LLMs store facts", "MLP"],
 lines=[
 ("open", "The capital of Japan is Tokyo. A model can tell you that. But where inside it does the fact live?", 1, "Where do facts live?"),
 ("part", "A good place to look is the second half of each block. The feed forward layer.", .8),
 ("wide", "Each word enters alone. Its numbers are spread out to a much wider row of neurons. Four times as wide, in GPT-2.", 1.1, "Wide, bend, narrow"),
 ("fire", "Each neuron reacts to certain patterns, and stays quiet for others. Then everything is pressed back to the old size.", 1.1),
 ("test", "Now a real experiment. We ask GPT-2 Large, and it gives Tokyo forty one percent.", 1, "Switch five neurons off"),
 ("off", "It has about one hundred and eighty four thousand of these neurons. We switch off just five.", 1),
 ("drop", "Tokyo falls from forty one percent to seven.", 1.2),
 ("else", "Is the model simply broken? No. Twinkle, twinkle, little, still gives star, with ninety two percent. And hot still gives cold.", 1.1),
 ("other", "But the capital of France suffers too. So these neurons do not hold one fact. They seem to help with capitals in general.", 1.1),
 ("know", "That fits what researchers find. Much of the knowledge seems to sit in these layers, spread over many neurons. How exactly is still an open question.", 1, "What we know, and do not know"),
 ("quiz", "Your turn. Could you delete one fact by switching off one neuron?", 4, "Your turn"),
 ("answer", "Hardly. Facts share neurons, and each fact is spread over many of them.", 1),
 ("end", "Attention collects. The feed-forward layer adds what the model has learned.", 1)])

script("H3-shortcuts-and-balance", title="Shortcuts and balance", yt="The Simple Trick That Made Deep AI Possible | ABC of LLMs H3",
 about="Stack thirty layers and a network learns nothing. Add one simple shortcut and it works. This lesson shows the experiment, made for this video, and explains the two quiet helpers inside every transformer: residual connections and normalisation.",
 learn=["Why very deep networks used to fail", "What a residual connection is", "What normalisation does", "A real experiment with 30 layers"],
 refs=["He et al., Deep Residual Learning for Image Recognition (2015): https://arxiv.org/abs/1512.03385", "Ba, Kiros and Hinton, Layer Normalization (2016): https://arxiv.org/abs/1607.06450", DIGITS, "The experiment: 30 layers of 32 neurons, 400 training steps, three runs each. Without shortcuts 8 to 11 percent right, with shortcuts 93 to 96 percent, with shortcuts and normalisation 96 to 97 percent."],
 tags=["residual connection", "skip connection", "layer normalization", "deep networks"],
 lines=[
 ("open", "Whisper a message to a friend, who whispers it to the next one. After thirty people, what is left of it?", 1, "The whisper game"),
 ("deep", "Deep networks had this problem. We tried it. Thirty layers, learning to read digits. It got ten in a hundred right. That is pure guessing.", 1.1),
 ("fix", "The fix is a shortcut. Each layer gets the message, but the message also runs past it, unchanged.", 1, "The shortcut"),
 ("add", "The layer only adds a note to it. The old message, plus something new.", 1),
 ("result", "The same thirty layers, now with shortcuts. Ninety four in a hundred.", 1.2),
 ("trans", "Every block in a transformer has two of these. One around attention, and one around the feed forward layer.", 1, "In every block"),
 ("lane", "So picture a main road that runs straight through the model. Every part reads from it, and adds something to it.", 1),
 ("grow", "But if everyone keeps adding, the numbers can grow too large, or drift apart.", .9, "Keeping the balance"),
 ("norm", "So there is a second helper. Normalisation. Like a volume knob, it brings the numbers back to a steady level, before each part reads them.", 1.1),
 ("both", "With both helpers, our test reached ninety six in a hundred.", 1),
 ("quiz", "Your turn. A layer has learned nothing useful, and adds zero. With a shortcut, what happens to the message?", 5, "Your turn"),
 ("answer", "It passes through unharmed. A useless layer does no damage.", 1),
 ("end", "Keep the message, add a note, and keep the volume steady.", 1)])

script("H4-from-numbers-back-to-a-word", title="From numbers back to a word", yt="How AI Turns Numbers Back Into Words | ABC of LLMs H4",
 about="After all the blocks, the model holds only a list of numbers. How does a word come out? It compares that list with every token it knows, gives each one a score, and turns the scores into chances. With real scores from GPT-2.",
 learn=["Which list of numbers is used for the guess", "How every token gets a score", "What logits are", "How softmax turns scores into chances", "Why nothing is chosen yet"],
 refs=[BIG, AIAYN, BLUE("Transformers, the tech behind LLMs", "gpt")],
 tags=["logits", "softmax", "unembedding", "next token prediction"],
 lines=[
 ("open", "Inside a model, everything is numbers. But what you read is words. How does it get back?", 1, "Back to words"),
 ("last", "We ask, the capital of Japan is. After the last block, each word holds a list of numbers. For the next word, we need only the last list.", 1.1),
 ("hold", "This list has soaked up the whole sentence. In a way, it says what should come next. But it is not a word yet.", 1),
 ("compare", "So we hold it next to every token the model knows. Fifty thousand of them, in GPT-2. Each token has a list of its own.", 1, "A score for every token"),
 ("score", "We multiply and add, as in attention. The better the two lists fit, the higher the score.", 1),
 ("real", "Here are the real scores. Tokyo, ten point five. The, eight point four. Kyoto, seven point eight.", 1.2),
 ("logit", "These raw scores are called logits. They are not chances yet. They can even be negative.", 1, "From scores to chances"),
 ("soft", "So softmax does its job again. It makes them all positive, and lets them add up to one hundred percent.", 1),
 ("chance", "Tokyo gets forty one percent. The, five. Kyoto, three. A small lead in the score becomes a big lead in the chances.", 1.2),
 ("notyet", "And now? The model itself is finished. It gives a list of chances, not a word. Picking one is a separate step, and that is the next module.", 1),
 ("quiz", "Your turn. How many scores does GPT-2 work out, just to write one single token?", 4, "Your turn"),
 ("answer", "Fifty thousand two hundred and fifty seven. One for every token it knows.", 1),
 ("end", "One list of numbers in, one chance for every token out.", 1)])

script("H5-one-sentence-start-to-finish", title="One sentence, start to finish", yt="Inside an LLM: One Sentence, Start to Finish | ABC of LLMs H5",
 about="Follow five words all the way through a real language model, from text to tokens to numbers, through 36 blocks, and back to a word. On the way we look inside and read the model's guess as it forms.",
 learn=["The full path from text to the next word", "How all the parts of modules E to H fit together", "How the guess forms from block to block", "Why the whole trip is repeated for every token"],
 refs=[BIG, LENS, TUNED, AIAYN],
 tags=["how LLMs work", "transformer step by step", "logit lens", "GPT-2"],
 lines=[
 ("open", "Now we put it all together. One sentence, all the way through a real model. The capital of Japan is.", 1, "The full trip"),
 ("tok", "Step one. Cut it into tokens. Here, five pieces, and each gets its number.", 1),
 ("emb", "Step two. Swap each number for its embedding, and mix in the seat number. Now every token is a list of one thousand two hundred and eighty numbers.", 1),
 ("blocks", "Step three. Up through the blocks. This model, GPT-2 Large, has thirty six of them. Attention, feed forward, attention, feed forward.", 1.1, "Through 36 blocks"),
 ("peek", "Let us stop on the way, and read what the model would say if it had to answer now.", .9, "Watching the guess form"),
 ("early", "After six blocks, only filler words. Currently, now, also.", 1),
 ("mid", "After eighteen, located. It knows that a place is coming.", 1),
 ("tokyo", "After twenty one, Tokyo appears for the first time, with thirteen percent. After twenty seven, it is at ninety five.", 1.2),
 ("late", "The last blocks leave room for other good answers. The final chance for Tokyo is forty one percent.", 1.1),
 ("pick", "Step four. One token is picked, and added to the sentence. Then the whole trip starts again, for the next one.", 1.1, "And again"),
 ("quiz", "Your turn. An answer has two hundred tokens. How many times does the model make this trip?", 4, "Your turn"),
 ("answer", "Two hundred times. Real programs save earlier work, so they need not repeat everything.", 1),
 ("end", "Text, tokens, numbers, blocks, chances, word. And again.", 1)])

BLK = r"""
// One block drawn upright: attention below, feed forward above; words rise through it. t.f from 0 (below) to 1 (above).
const VALS = [[.7, -.3, .5, -.8], [-.4, .9, .2, -.5], [.3, .6, -.9, .4], [-.7, .2, .8, .5]];
const bigblock = (p, words = ["animal", "it", "was", "tired"]) => {
  const g = G(p), X = [260, 460, 660, 860]; g.frame = box(120, 270, 880, 540, CREAM, g, { rx: 40, stroke: INK, "stroke-width": 8 });
  g.at = G(g); box(150, 555, 820, 225, "#f3dfae", g.at, { rx: 26 }); g.ff = G(g); box(150, 300, 820, 225, "#cfdcec", g.ff, { rx: 26 });
  g.pipes = X.map((x) => ln(`M${x} 905V170`, SOFT, 14, g)); g.arcs = []; X.forEach((a, i) => X.forEach((b, j) => { if (i < j) g.arcs.push(ln(`M${a} 735C${a} ${735 - 30 - 28 * (j - i)} ${b} ${735 - 30 - 28 * (j - i)} ${b} 735`, GOLD, 9, g)); }));
  g.nets = X.map((x) => { const q = G(g); for (const a of [-54, -18, 18, 54]) ln(`M${x} 505L${x + a} 440L${x} 375`, BLUE, 5, q); for (const a of [-54, -18, 18, 54]) dot(x + a, 440, 13, BLUE, q); return q; });
  g.at.t = T(560, 610, "attention", "sm bare", g); g.ff.t = T(560, 348, "feed forward", "sm bare", g);
  g.words = words.map((w, i) => put(tile(170, 84, w, INK, g), X[i], 965));
  g.lists = X.map((x, i) => { const q = G(g); box(-34, -70, 68, 140, CREAM, q, { rx: 8, stroke: INK, "stroke-width": 5 }); q.c = VALS[i].map((v, k) => box(-29, -65 + k * 33, 58, 31, v < 0 ? BLUE : RED, q, { "fill-opacity": Math.abs(v) })); q.new1 = box(-29, -65 + 33, 58, 31, GOLD, q, { "fill-opacity": 0 }); q.new2 = box(-29, -65 + 99, 58, 31, GREEN, q, { "fill-opacity": 0 }); return q; });
  // stage: 0 below, 1 at attention, 2 at feed forward, 3 above
  const Y = [850, 690, 440, 120]; g.to = (s, k1 = 0, k2 = 0) => { const i = Math.min(2, Math.floor(s)), y = mix(Y[i], Y[i + 1], s - i); g.lists.forEach((q, j) => { put(q, X[j], y, 0.95); set(q.new1, { "fill-opacity": k1 }); set(q.new2, { "fill-opacity": k2 }); }); }; return g; };
"""
# ---------------------------------------------------------------- H1
page("H1-one-block", "One block", "block-0.3",
 d(330,"title red","a block","block:called-0.3","in-0.3") + d(480,"say","one part that does both","block:called-0.3","in-0.3") + d(330,"say","One list for each word","in","meet-0.3") + d(330,"say","1. Attention","meet","out-0.3") + d(430,"mid shade","the meeting","meet:meeting-0.4","out-0.3")
 + d(530,"say","2. Feed forward","think:feed-0.2","out-0.3") + d(630,"mid blue","the homework","think:homework-0.4","out-0.3") + d(330,"say","Same size, a little richer","out","stack-0.3") + d(330,"say","Same size: stack them","stack","num-0.3") + d(330,"say","How many blocks?","num","rich-0.3") + d(430,"mid q","Kimi K3: model card, December 2026","num:kimi-0.2","rich-0.3")
 + d(330,"say","Early: simple things","rich:simple-0.4","diff-0.3") + d(430,"say","Later: meaning","rich:meaning-0.4","diff-0.3") + d(530,"mid q","no sharp border","rich:border-0.2","diff-0.3") + d(330,"say","Same plan, own numbers","diff","quiz-0.4"),
 [(400,"say","Where can “it” learn from “animal”?")], [(660,"eq red","in attention","answer")],
 "Meet, think, and pass it on", "H2 The feed-forward layer", KIT + IN + BLK + r"""
const A = G(), hs = [0, 1, 2, 3].map((i) => { const x = i % 2 ? 860 : 260, y = i > 1 ? 800 : 330, g = G(A); add("path", { d: `M${x - 160} ${y - 40}L${x} ${y - 180}L${x + 160} ${y - 40}Z`, fill: SOFT }, g); box(x - 130, y - 42, 260, 210, SOFT, g); g.b = G(A); [0, 1, 2].forEach((k) => dot(x + 80 + k * 26, y - 110 - k * 40, 9 + k * 7, CREAM, g.b, { stroke: INK, "stroke-width": 4 })); return g; }), tb = add("ellipse", { cx: 560, cy: 560, rx: 190, ry: 110, fill: "#b58a58" }, A), ms = [RED, BLUE, GOLD, GREEN].map((c) => man(c, A)), tl = [0, 1, 2, 3].map(() => ln("", INK, 6, A, { "stroke-dasharray": "14 12" }));
const B = G(), bb = bigblock(B), fr = G(B); box(108, 543, 904, 249, "none", fr, { rx: 30, stroke: RED, "stroke-width": 12 });
const S = G(), st = [0, 1, 2, 3, 4].map((i) => { const g = G(S), y = 850 - i * 170; box(300, y - 70, 520, 140, CREAM, g, { rx: 20, stroke: INK, "stroke-width": 6 }); box(318, y - 2, 484, 58, "#f3dfae", g, { rx: 12 }); box(318, y - 58, 484, 52, "#cfdcec", g, { rx: 12 }); g.n = strip([[.8, -.4, .3, -.9, .6, .2], [-.3, .7, -.8, .5, .1, -.6], [.5, .9, -.2, -.5, .7, -.3], [-.9, .3, .6, .4, -.7, .8], [.2, -.6, .9, -.3, .5, -.8]][i], 400, y - 26, 48, 48, g, { gap: 7 }); return g; }), es = T(260, 868, "simple", "sm", S, "end"), lm = T(260, 188, "meaning", "sm", S, "end"), sa = arr(GOLD, S, 14);
const N = G(), tw = [["GPT-2 Small", 12, BLUE, "num:twelve-0.2"], ["GPT-3", 96, INK, "num:ninety-0.2"], ["Kimi K3", 93, RED, "num:ninety#2-0.2"]].map(([w, n, c, m], i) => { const g = G(N), x = 250 + i * 310; g.r = Array.from({ length: n }, (_, k) => box(x - 100, 890 - k * 8, 200, 6, c, g)); T(x, 965, w, "sm", g); g.v = T(x, 890 - n * 8 - 24, String(n), "lg", g); g.m = m; g.n = n; return g; });
lesson((t) => {
  op(A, show(0.1, "block-0.3")); const h = go("open:goes-0.3", 1.2), P = [[260, 330], [860, 330], [260, 800], [860, 800]], M = [[400, 420], [720, 420], [400, 720], [720, 720]]; ms.forEach((m, i) => { const x = mix(M[i][0], P[i][0], h), y = mix(M[i][1], P[i][1], h); put(m, x, y + 40 * h, 0.95); set(tl[i], { d: `M${x} ${y}L560 560` }); op(tl[i], (1 - h) * go("open:meets-0.2")); op(hs[i], h); op(hs[i].b, go(aft("open:thinks", i * 0.15), 0.3)); }); op(tb, 1 - h);
  const last = t > at("end-0.3"), qz = t > at("quiz-0.2") && !last; op(B, Math.max(show("block-0.1", "stack-0.3"), show("quiz-0.1", "end-0.4"), last ? go("end-0.2") : 0));
  const s = last ? track(0, ["end:meet-0.1", 0.8, 1], ["end:think-0.1", 0.8, 2], ["end:pass-0.1", 0.8, 3]) : qz ? 0 : track(0, ["meet:attention-0.4", 1, 1], ["think:feed-0.4", 1, 2], ["out-0.2", 1.2, 3]);
  bb.to(s, clamp((s - 1) * 3), clamp((s - 2) * 3)); const early = !last && !qz; bb.words.forEach((e, i) => op(e, early ? go(aft("in", i * 0.15), 0.3) : 1)); bb.lists.forEach((e, i) => op(e, early ? go(aft("in:lists", i * 0.12 - 0.2), 0.3) : 1)); op(bb.at, early ? 0.35 + 0.65 * go("meet:attention-0.2") : 1); op(bb.at.t, early ? go("meet:attention-0.2") : 1); op(bb.ff, early ? 0.35 + 0.65 * go("think:feed-0.2") : 1); op(bb.ff.t, early ? go("think:feed-0.2") : 1);
  bb.arcs.forEach((e, i) => op(e, qz ? (i === 0 ? go("answer:attention-0.2") : 0) : clamp(1 - Math.abs(s - 1) * 1.6) * 0.95)); bb.nets.forEach((e) => op(e, clamp(1 - Math.abs(s - 2) * 1.6) * 0.95)); op(fr, qz ? go("answer:attention-0.2") : 0);
  op(S, Math.max(show("stack-0.1", "num-0.3"), show("rich-0.1", "quiz-0.4"))); st.forEach((g, i) => { const k = t > at("num") ? 1 : i === 0 ? 1 : go(aft(i < 3 ? "stack:another" : "stack:another#2", ((i - 1) % 2) * 0.3 - 0.2), 0.5); op(g, k); put(g, 0, -60 * (1 - k)); g.n.c.concat(g.n.f).forEach((e) => op(e, go(aft("diff:own", i * 0.12 - 0.2), 0.4))); }); op(es, go("rich:simple-0.4")); op(lm, go("rich:meaning-0.4")); const u = go("rich:later-0.3"); sa.to(180, 800, 180, mix(790, 240, u)); op(sa, u);
  op(N, show("num-0.1", "rich-0.3")); tw.forEach((g) => { const k = line(g.m, 1) * g.n; g.r.forEach((e, i) => op(e, clamp(k - i))); op(g.v, go(aft(g.m.slice(0, g.m.lastIndexOf("-")), 0.4))); });
});""")

# ---------------------------------------------------------------- H2
page("H2-the-feed-forward-layer", "The feed-forward layer", "part-0.3",
 d(330,"say","the feed-forward layer","part:feed-0.2","wide-0.3") + d(330,"say","1. Spread out","wide","test-0.3") + d(430,"mid","4 times as wide, in GPT-2","wide:four-0.2","test-0.3") + d(530,"say","2. Some neurons react","fire","test-0.3") + d(630,"say","3. Press back","fire:pressed-0.2","test-0.3")
 + d(330,"say","A real experiment with GPT-2 Large","test","off-0.3") + d(330,"title red","5 of 184,320","off","else-0.3") + d(480,"say","neurons switched off","off:switch-0.2","else-0.3") + d(330,"say","Not simply broken","else","other-0.3") + d(330,"say","France suffers too","other","know-0.3") + d(430,"say red","They seem to help with capitals","other:capitals-0.8","know-0.3")
 + d(330,"say","Facts are spread out","know","quiz-0.4") + d(530,"mid q","how exactly: still an open question","know:open-0.4","quiz-0.4"),
 [(400,"say","1 neuron off = 1 fact gone?")], [(660,"eq red","hardly","answer")],
 "Attention collects. The feed-forward layer adds what was learned.", "H3 Shortcuts and balance", KIT + IN + BLK + r"""
const A = G(), rw = row(["The", "capital", "of", "Japan", "is", "Tokyo"], 560, 210, A, { h: 104, fill: [INK, INK, INK, INK, INK, RED], pad: 36, gap: 10 }), rb = put(bot(A), 560, 680, 2.2), qs = [[430, 640], [560, 600], [690, 640]].map(([x, y]) => T(x, y, "?", "lg red bare", A));
const B = G(), bb = bigblock(B, ["capital", "of", "Japan", "is"]), gl = box(138, 288, 844, 249, "none", B, { rx: 32, stroke: RED, "stroke-width": 12 });
const C2 = G(), nx = (i) => 120 + i * 28.4, sx = (i) => 344 + i * 61.7, pats = [[2, 7, 8, 15, 21, 26, 30], [0, 5, 11, 15, 18, 24, 29], [3, 7, 12, 13, 20, 27, 31]], wl = [0, 1, 2, 3, 4, 5, 6, 7].flatMap((i) => Array.from({ length: 32 }, (_, j) => ln(`M${sx(i)} 800L${nx(j)} 540`, PALE, 2, C2))), wu = [0, 1, 2, 3, 4, 5, 6, 7].flatMap((i) => Array.from({ length: 32 }, (_, j) => ln(`M${nx(j)} 540L${sx(i)} 280`, PALE, 2, C2))), nu = Array.from({ length: 32 }, (_, j) => dot(nx(j), 540, 12, CREAM, C2, { stroke: INK, "stroke-width": 4 })), si = strip([.6, -.8, .3, .9, -.5, .2, -.7, .4], 318, 800, 52, 60, C2, { gap: 9.7 }), so = strip([.2, .7, -.6, .4, .8, -.9, .3, -.2], 318, 220, 52, 60, C2, { gap: 9.7 }), wt = ["Japan", "Paris", "cat"].map((w) => put(tile(200, 92, w, INK, C2), 560, 950));
const D = G(), qr = T(110, 150, "The capital of Japan is …", "", D, "start"), tb = hbars([["Tokyo", 41.3]], D, { x: 290, y: 260, s: 13, h: 90 }), ly = (i) => 440 + i * 14.6, ls = Array.from({ length: 36 }, (_, i) => ln(`M150 ${ly(i)}H970`, PALE, 9, D)), five = [[12, 4592], [19, 4624], [13, 1454], [13, 524], [14, 3056]].map(([l, n]) => { const x = 150 + (n / 5120) * 820, y = ly(l - 1), g = G(D); dot(x, y, 26, CREAM, g, { stroke: RED, "stroke-width": 7 }); cross(x, y, g, RED, 0.5); return g; }), dl = T(560, 1020, "36 layers, 5,120 neurons in each", "sm q", D);
const E = G(), pr = [["Twinkle, twinkle, little …", "star", 91.5, 91.5, "else:twinkle-0.2"], ["The opposite of hot is …", "cold", 79.1, 79.1, "else:hot-0.2"], ["The capital of Japan is …", "Tokyo", 41.3, 7.2, "else"], ["The capital of France is …", "Paris", 7.2, 1.0, "other:france-0.3"]].map(([q, w, a, b, m], i) => { const y = 110 + i * 240, g = G(E); T(110, y, q, "sm q", g, "start"); T(290, y + 88, w, "", g, "end"); box(320, y + 30, a * 6, 40, GREY, g, { rx: 6 }); T(335 + a * 6, y + 66, a.toFixed(1) + "%", "sm q", g, "start").setAttribute("style", "font-size:38px"); box(320, y + 78, b * 6, 40, RED, g, { rx: 6 }); T(335 + b * 6, y + 114, b.toFixed(1) + "%", "sm red", g, "start").setAttribute("style", "font-size:38px"); g.m = m; return g; }), eg = G(E); box(110, 1002, 40, 30, GREY, eg); T(165, 1030, "before", "sm q", eg, "start"); box(420, 1002, 40, 30, RED, eg); T(475, 1030, "five neurons off", "sm q", eg, "start");
const F2 = G(), NN = Array.from({ length: 80 }, (_, i) => dot(155 + (i % 10) * 90, 280 + Math.floor(i / 10) * 86, 30, SOFT, F2)), fa = [["Tokyo", RED, [3, 14, 27, 32, 45, 58, 66, 71]], ["Paris", BLUE, [14, 22, 27, 39, 45, 53, 60, 78]], ["star", GOLD, [8, 11, 36, 41, 50, 62, 69, 75]]], fl = fa.map(([w, c], i) => put(tile(220, 92, w, c, F2, i === 2 ? "bare" : "on"), 270 + i * 290, 140)), xx = cross(155 + 4 * 90 + 90, 280 + 4 * 86, F2, INK, 1.6);
lesson((t) => {
  op(A, show(0.1, "part-0.3")); rw.all.forEach((e, i) => op(e, go(aft("open", i * 0.25), 0.3))); rb.look(Math.sin(t), 0.2, t); set(rb.childNodes[0], {}); qs.forEach((e, i) => op(e, 0)); put(rb, 560, 700, 2.2);
  const last = t > at("end-0.3"); op(B, last ? go("end-0.2") : show("part-0.1", "wide-0.3")); const s = last ? track(0, ["end:attention-0.2", 0.9, 1], ["end:feed-forward-0.3", 0.9, 2]) : 2; bb.to(s, clamp((s - 1) * 3 + (last ? 0 : 1)), 0); bb.arcs.forEach((e) => op(e, clamp(1 - Math.abs(s - 1) * 1.6))); bb.nets.forEach((e) => op(e, clamp(1 - Math.abs(s - 2) * 1.6))); op(gl, last ? 0 : go("part:feed-0.2"));
  op(C2, show("wide-0.1", "test-0.3")); const up = go("wide:spread-0.2", 1), f = go("fire:reacts-0.2"), bk = go("fire:pressed-0.2", 0.8), cyc = t < at("fire:stays-0.2") ? 0 : t < at("fire:others-0.1") ? 1 : 2; wl.forEach((e) => op(e, up * 0.9)); nu.forEach((e, j) => { op(e, up); const h = pats[cyc].includes(j); set(e, { fill: h && f > 0.5 ? GOLD : CREAM, r: h ? 12 + 5 * f : 12 }); }); wu.forEach((e) => op(e, bk * 0.9)); op(so, bk); wt.forEach((e, i) => op(e, i === cyc ? 1 : 0)); si.to([[.6, -.8, .3, .9, -.5, .2, -.7, .4], [-.4, .5, .8, -.3, .6, -.9, .2, .7], [.9, .2, -.6, .5, -.8, .4, .7, -.3]][cyc]);
  op(D, show("test-0.1", "else-0.3")); tb.to(0, mix(41.3 * go("test:gives-0.2", 0.8), 7.2, go("drop:falls-0.1", 1)), go("test:gives-0.2")); ls.forEach((e, i) => op(e, go(aft("off", i * 0.03), 0.3))); op(dl, go("off:thousand-0.3")); five.forEach((g, i) => op(g, go(aft("off:switch", i * 0.18 - 0.1), 0.3)));
  op(E, show("else-0.1", "know-0.3")); pr.forEach((g) => op(g, go(g.m))); 
  op(F2, Math.max(show("know-0.1", "quiz-0.3"), show("quiz-0.1", "end-0.4"))); const qz = t > at("quiz-0.2"), on = fa.map((_, i) => (qz ? 1 : go(aft("know:knowledge", i * 1.3)))); fl.forEach((e, i) => op(e, 0.25 + 0.75 * on[i])); NN.forEach((e, i) => { const h = fa.map((x, k) => (x[2].includes(i) ? k : -1)).filter((k) => k >= 0 && on[k] > 0.3); set(e, { fill: h.length > 1 ? "#7a4a8c" : h.length ? fa[h[0]][1] : SOFT }); }); op(xx, qz ? go("quiz:switching-0.2") : 0);
});""")

# ---------------------------------------------------------------- H3
page("H3-shortcuts-and-balance", "Shortcuts and balance", "deep-0.3",
 d(330,"say","30 layers in a row","deep:thirty-0.2","fix-0.3") + d(530,"say red","10 in 100: just guessing","deep:ten-0.2","fix-0.3") + d(330,"say","The message also runs past","fix","result-0.3") + d(530,"say","old message + a note","add:message-0.6","result-0.3") + d(330,"say","Same layers, with shortcuts","result","trans-0.3") + d(530,"title red","94 in 100","result:ninety-0.2","trans-0.3")
 + d(330,"say","Two shortcuts in every block","trans","lane-0.3") + d(330,"say","One main road","lane","grow-0.3") + d(430,"mid","each part reads, and adds","lane:every-0.2","grow-0.3") + d(330,"say","Always adding: too loud","grow","norm-0.3") + d(330,"say red","normalisation","norm:normalisation-0.2","both-0.3") + d(430,"mid","back to a steady level","norm:brings-0.2","both-0.3") + d(330,"say","Both helpers","both","quiz-0.4") + d(430,"title red","96 in 100","both:ninety-0.2","quiz-0.4"),
 [(400,"say","A useless layer adds zero. And now?")], [(660,"say red","The message passes unharmed","answer")],
 "Keep the message, add a note, keep the volume steady", "H4 From numbers back to a word", KIT + IN + BLK + r"""
const A = G(), b1 = bubble(120, 120, 560, 150, A, "l"), t1 = T(400, 212, "Meet me at the red gate", "bare", A), b2 = bubble(440, 790, 560, 150, A, "none"), t2 = T(720, 882, "Feed a big red goat", "bare", A), ppl = Array.from({ length: 30 }, (_, i) => { const r = Math.floor(i / 10), c = r % 2 ? 9 - (i % 10) : i % 10; const g = put(man([RED, BLUE, GOLD, GREEN][i % 4], A), 150 + c * 91, 440 + r * 120, 0.42); return g; });
const D = G(), lx = (i) => 130 + i * 29.5, lay = Array.from({ length: 30 }, (_, i) => box(lx(i), 190, 18, 200, INK, D, { rx: 5 })), msg = ln("M100 290H1010", RED, 12, D), fade = Array.from({ length: 30 }, (_, i) => ln(`M${lx(i) + 18} 290H${lx(i) + 29.5}`, RED, 12, D)), sc = Array.from({ length: 30 }, (_, i) => ln(`M${lx(i) - 6} 290C${lx(i) - 6} 130 ${lx(i) + 24} 130 ${lx(i) + 24} 290`, GOLD, 6, D)), rs = hbars([["no shortcut", 10], ["shortcut", 94], ["both", 96]], D, { x: 400, y: 560, dy: 150, h: 92, s: 4.6, first: GREY, fill: RED, say: (v) => v.toFixed(0) }), rl = T(400, 1000, "right answers in 100", "sm q", D, "start");
const F1 = G(); box(400, 420, 320, 200, INK, F1, { rx: 24 }); T(560, 537, "layer", "on lg", F1); const main = ln("M560 960V700", RED, 26, F1), main2 = ln("M560 340V120", RED, 26, F1), inn = ln("M560 700V620M560 420V340", GREY, 14, F1), by = ln("M560 800H880V280H590", RED, 26, F1), pl = G(F1); dot(560, 280, 46, CREAM, pl, { stroke: INK, "stroke-width": 7 }); ln("M560 255V305M535 280H585", INK, 9, pl); const m0 = strip([.8, -.5, .6, -.9], 130, 850, 52, 60, F1), m1 = strip([.8, -.5, .6, -.9], 770, 130, 52, 60, F1), nt = strip([.1, .7, -.1, .2], 160, 340, 52, 60, F1), nl = T(270, 460, "a note", "sm shade", F1), ml = T(245, 980, "the message", "sm red", F1), m1l = T(885, 240, "message + note", "sm red", F1), pulse = dot(0, 0, 24, GOLD, F1, { stroke: INK, "stroke-width": 5 });
const H = G(), road = ln("M560 1010V80", RED, 44, H), dash = ln("M560 1010V80", CREAM, 5, H, { "stroke-dasharray": "30 24" }), parts = [["attention", 810, -1, "#f3dfae"], ["feed forward", 590, 1, "#cfdcec"], ["attention", 370, -1, "#f3dfae"], ["feed forward", 170, 1, "#cfdcec"]].map(([w, y, s, c]) => { const g = G(H), x = 560 + s * 290; box(x - 165, y - 65, 330, 130, c, g, { rx: 22, stroke: INK, "stroke-width": 6 }); T(x, y + 17, w, "bare", g); g.o = ln(`M560 ${y + 100}H${x}V${y + 70}`, GREY, 10, g); g.i = arr(GOLD, g, 16); g.i.to(x - s * 170, y, 560 + s * 28, y); return g; });
const V = G(), bh = [.5, .8, 1.3, 2.1, 3.2, 4.6].map((v, i) => ({ v, r: box(160 + i * 145, 500, 90, 0, RED, V, { rx: 8 }) })), bl = ln("M130 760H1000", INK, 6, V), st = ln("M130 640H1000", GREEN, 6, V, { "stroke-dasharray": "20 16" }), sl = T(560, 830, "size of the numbers, layer after layer", "sm q", V), kn = G(V); dot(0, 0, 80, INK, kn); const kp = ln("M0 -28V-64", GOLD, 15, kn); put(kn, 560, 940, 0.9);
const Q = G(), q0 = strip([.8, -.5, .6, -.9], 170, 200, 90, 90, Q, { gap: 10 }), qz = [0, 1, 2, 3].map((i) => tile(90, 90, "0", CREAM, put(G(Q), 215 + i * 100, 480), "bare", { stroke: INK, "stroke-width": 4 })), qr = strip([.8, -.5, .6, -.9], 170, 780, 90, 90, Q, { gap: 10 }); T(620, 262, "the message", "", Q, "start"); T(620, 497, "+ nothing", "", Q, "start"); ln("M150 660H1000", INK, 6, Q); const qt = T(620, 842, "the message", "red", Q, "start");
lesson((t) => {
  op(A, show(0.1, "deep-0.3")); ppl.forEach((e, i) => op(e, go(1 + i * 0.13, 0.25))); op(b1, 1); [b2, t2].forEach((e) => op(e, go("open:thirty-0.1")));
  const last = t > at("end-0.3"); op(D, Math.max(show("deep-0.1", "fix-0.3"), show("result-0.1", "trans-0.3"), show("both-0.1", "quiz-0.4"))); const w = t > at("result-0.2"), pr = w ? 1 : line("deep:thirty-0.2", 2.5); lay.forEach((e, i) => op(e, go(aft("deep", i * 0.04), 0.2))); op(msg, 0); fade.forEach((e, i) => op(e, (w ? 1 : 0.86 ** i * (pr * 30 > i ? 1 : 0)))); sc.forEach((e, i) => op(e, w ? (t > at("both-0.2") ? 1 : go(aft("result", i * 0.05), 0.3)) : 0)); const r = [go("deep:ten-0.2", 0.8), go("result:ninety-0.2", 1), go("both:ninety-0.2", 1)]; rs.b.forEach((q, i) => rs.to(i, q.v * r[i], r[i])); op(rl, r[0]);
  op(F1, last ? go("end-0.2") : show("fix-0.1", "result-0.3")); const u = go("fix:runs-0.3"), a = go("add:adds-0.2"), f = last ? 1 : 0; op(by, Math.max(u, f)); op(pl, Math.max(u, f)); op(nt, Math.max(a, f)); op(nl, Math.max(a, f)); const p = Math.max(go("add:plus-0.3"), f); op(m1, p); op(m1l, p); if (true) m1.to([mix(.8, .9, p), mix(-.5, .2, p), mix(.6, .5, p), mix(-.9, -.7, p)]); const c = ((t * 0.35) % 1), L2 = [[560, 960], [560, 800], [880, 800], [880, 280], [560, 280], [560, 130]], seg = c * 5, k = Math.min(4, Math.floor(seg)); set(pulse, { cx: mix(L2[k][0], L2[k + 1][0], seg - k), cy: mix(L2[k][1], L2[k + 1][1], seg - k) }); op(pulse, Math.max(u, f));
  op(H, show("trans-0.1", "grow-0.3")); parts.forEach((g, i) => op(g, go(["trans:attention-0.2", "trans:feed-0.2", "lane:every-0.2", "lane:adds-0.2"][i]))); set(dash, { "stroke-dashoffset": (t * 60).toFixed(1) });
  op(V, show("grow-0.1", "both-0.3")); const n = go("norm:brings-0.2", 1); bh.forEach((b, i) => { const g = go(aft("grow:adding", i * 0.25), 0.4), h = 120 * mix(b.v, 1, n) * g; set(b.r, { y: 760 - h, height: h }); }); op(st, n); op(kn, go("norm:volume-0.2")); set(kp, { transform: `rotate(${mix(110, -20, n)})` });
  op(Q, show("quiz-0.1", "end-0.4")); const o = go("answer-0.1"); op(qr, o); op(qt, o);
});""")

DATA = r"""const LASTV = [[-0.41, -0.1, 0.14, 0.23, -0.12, -0.46, -0.32, -0.47], [-0.04, -0.21, 0.34, 0.01, 0.35, -0.57, 0.22, -0.42], [-0.28, -0.07, 0.08, -0.09, 0.51, -0.06, 0.19, -0.3], [-0.16, -0.13, 0.11, 0.26, 0.59, -0.01, -0.15, -1.01], [-0.4, -0.22, 0.51, -0.05, 0.39, -0.24, 0.12, -0.53]];
const EMB = [[-0.0, 0.35, 0.22, 0.58, -0.51, 0.01, 0.13, 0.5, 0.37, 0.14, 0.08, 0.38], [-0.14, -0.55, 0.51, -0.35, 0.11, 0.52, -0.93, -0.29, 0.01, -0.52, -0.53, -0.04], [0.15, -0.19, -0.2, -0.26, -0.06, -0.13, -0.19, -0.19, 0.55, -0.29, -0.31, -0.09], [-0.11, -0.11, -0.06, 0.33, 0.18, 0.43, 0.17, -0.23, 0.09, -0.18, -0.1, -0.01], [-0.24, -0.04, -0.23, -0.21, 0.04, 0.25, 0.3, -0.19, 0.56, -0.22, 0.24, -0.01]];
const UN = [["Tokyo", 10.47, 41.3, [0.18, 0.12, -0.34, 0.6, 0.56, 0.04, 0.02, -0.23]], ["the", 8.43, 5.4, [0.12, -0.15, -0.19, -0.22, 0.18, -0.18, 0.19, -0.06]], ["also", 7.91, 3.2, [0.26, -0.17, -0.04, -0.17, -0.08, -0.1, 0.04, -0.3]], ["a", 7.8, 2.9, [0.07, 0.26, -0.15, -0.18, 0.21, -0.25, 0.13, 0.29]], ["Kyoto", 7.8, 2.9, [-0.12, 0, -0.03, 0.13, -0.47, 0.15, 0.07, 0.16]], ["located", 7.58, 2.3, [-0.19, -0.56, 0.43, 0.26, -0.07, 0.07, 0.41, -0.22]]];
const MORE = [["cat", -0.33, [-0.23, -0.1, 0.59, -0.49, -0.01, -0.17, 0.15, 0.22]], ["7", -2.71, [-0.37, -0.37, 0.31, -0.24, 0.11, -0.06, 0.18, 0.06]], ["blue", -0.61, [-0.41, 0.8, 1.01, -0.31, -0.03, 0.2, -0.34, -0.3]], ["ing", -2.0, [-0.07, 0.04, -0.36, -0.27, -0.3, -0.37, -0.63, -0.36]], ["!", 0.22, [-0.12, -0.17, 0.02, -0.01, -0.07, -0.34, -0.39, 0.26]], ["seven", 0.41, [0.11, -0.45, -0.32, -0.03, 0.13, -0.19, 0.01, -0.1]]];
const ASK = ["The", "capital", "of", "Japan", "is"];
"""
# ---------------------------------------------------------------- H4
page("H4-from-numbers-back-to-a-word", "From numbers back to a word", "last-0.3",
 d(330,"say","After the last block","last","compare-0.3") + d(530,"say red","only the last list counts","last:only-0.2","compare-0.3") + d(330,"say","Compare it with every token","compare","real-0.3") + d(530,"mid","multiply and add: a score","score:multiply-0.2","real-0.3") + d(330,"say","The real scores","real","logit-0.3") + d(430,"mid q","GPT-2 Large","real","logit-0.3")
 + d(330,"title red","logits","logit:logits-0.2","soft-0.3") + d(480,"say","raw scores, even below zero","logit:not-0.2","soft-0.3") + d(330,"title red","softmax","soft:softmax-0.2","notyet-0.3") + d(480,"say","all positive, 100% in total","soft:positive-0.2","notyet-0.3") + d(330,"say","Chances, not a word","notyet","quiz-0.4") + d(430,"mid","Picking: next, in module I","notyet:picking-0.2","quiz-0.4"),
 [(400,"say","How many scores for one token?")], [(660,"eq red","50,257","answer")],
 "One list in, one chance for every token out", "H5 One sentence, start to finish", KIT + IN + DATA + r"""
const A = G(), b0 = put(bot(A), 560, 800, 1.2), rw = row(ASK, 500, 640, A, { h: 100 }), sv = rw.all.map((e, i) => strip(LASTV[i], e.X - 28, 180, 56, 40, A, { down: true, gap: 5, max: 0.7 })), sf = box(rw.all[4].X - 44, 166, 88, 384, "none", A, { rx: 14, stroke: RED, "stroke-width": 9 }), qn = put(tile(110, 100, "?", GOLD, A, "bare"), rw.x1 + 80, 640), sk = rw.all.slice(0, 4).map((e) => ln(`M${e.X} 580Q${(e.X + rw.all[4].X) / 2} ${600} ${rw.all[4].X} 556`, GOLD, 7, A));
const B = G(), bv = strip(LASTV[4], 150, 280, 70, 56, B, { down: true, gap: 6, max: 0.7 }), bl = T(185, 840, "“is”", "", B), it = Array.from({ length: 12 }, (_, i) => { const u = UN[i % 6], g = G(B); g.s = strip(i < 6 ? u[3] : MORE[i - 6][2], 350, -26, 46, 52, g, { gap: 5, max: 0.6 }); T(790, 17, i < 6 ? u[0] : MORE[i - 6][0], "sm", g, "start"); g.n = T(1010, 17, fix(i < 6 ? u[1] : MORE[i - 6][1], 1), "sm red", g, "end"); return g; }), mm = T(560, 1010, "50,257 tokens in all", "sm q", B);
const Cc = G(), rr = UN.map(([w, s, p], i) => { const y = 190 + i * 140, g = G(Cc); T(280, y + 17, w, "", g, "end"); g.b = box(310, y - 48, 0, 42, BLUE, g, { rx: 6 }); g.s = T(0, y - 14, s.toFixed(1), "sm blue", g, "start"); g.c = box(310, y + 6, 0, 42, RED, g, { rx: 6 }); g.p = T(0, y + 42, p.toFixed(1) + "%", "sm red", g, "start"); [g.s, g.p].forEach((e) => e.setAttribute("style", "font-size:40px")); return g; }), hs = T(310, 105, "score", "sm blue", Cc, "start"), hc = T(520, 105, "chance", "sm red", Cc, "start"), more = T(310, 1010, "… and 50,251 more", "sm q", Cc, "start");
const Q = G(), qn2 = T(560, 480, "0", "xl red", Q), ql = T(560, 600, "scores", "", Q), qd = Array.from({ length: 200 }, (_, i) => dot(140 + (i % 25) * 35, 700 + Math.floor(i / 25) * 35, 10, SOFT, Q));
lesson((t) => {
  op(A, show(0.1, "compare-0.3")); const l = go("last-0.1"); op(b0, 1 - l); sv.forEach((g, i) => op(g, Math.max(i === 4 ? 1 : 1 - 0.78 * go("last:only-0.2"), 0) * go(0.9 + i * 0.2))); rw.all.forEach((e, i) => op(e, go(aft("last", 0.2 + i * 0.25), 0.3))); op(sf, go("last:only-0.2")); op(qn, go("last:next-0.2")); sk.forEach((e, i) => op(e, 0.9 * go(aft("hold:soaked", i * 0.15), 0.4)));
  op(B, show("compare-0.1", "real-0.3")); const sc = Math.max(0, t - at("compare:every-0.2")) * 55; it.forEach((g, i) => { const y = 160 + ((i * 95 - sc) % 1140 + 1140) % 1140; put(g, 0, y); op(g, clamp((y - 130) / 60) * clamp((960 - y) / 60) * go("compare:every-0.4")); op(g.n, go("score:multiply-0.2")); }); op(mm, go("compare:fifty-0.2"));
  const last = t > at("end-0.3"); op(Cc, last ? go("end-0.2") : show("real-0.1", "quiz-0.4")); const w = ["real:tokyo-0.2", "real:the#2-0.2", "real:the#2+0.3", "real:the#2+0.5", "real:kyoto-0.2", "real:kyoto+0.3"]; rr.forEach((g, i) => { const k = last ? 1 : go(w[i], 0.7), a = UN[i][1] * 56 * k, m = last ? 1 : go(i < 1 ? "chance:tokyo-0.2" : i === 1 ? "chance:the-0.2" : i === 4 ? "chance:kyoto-0.2" : aft("chance:the", 0.2 + i * 0.1), 0.8), c = UN[i][2] * 13 * m; op(g, k); set(g.b, { width: a.toFixed(1) }); set(g.s, { x: 325 + a }); set(g.c, { width: Math.max(c, 1).toFixed(1) }); set(g.p, { x: 325 + c }); op(g.c, m); op(g.p, m); }); op(hs, last ? 1 : go("real")); op(hc, last ? 1 : go("soft:softmax-0.2")); op(more, last ? 1 : go("soft:hundred-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); const n = Math.round(50257 * go("answer-0.1", 1.6)); set(qn2, { text: n ? n.toLocaleString("en-US") : "?" }); qd.forEach((e, i) => set(e, { fill: i < 200 * go("answer-0.1", 1.6) ? RED : SOFT }));
});""")

# ---------------------------------------------------------------- H5
page("H5-one-sentence-start-to-finish", "One sentence, start to finish", "tok-0.3",
 d(330,"say","1. Tokens","tok","emb-0.3") + d(330,"say","2. Embeddings","emb","blocks-0.3") + d(430,"mid","meaning + seat number","emb:seat-0.4","blocks-0.3") + d(530,"mid red","1,280 numbers for each","emb:thousand-0.3","blocks-0.3") + d(330,"say","3. Up through 36 blocks","blocks","peek-0.3") + d(330,"say","What would it say now?","peek","pick-0.3") + d(530,"mid","only filler words","early:filler-0.2","mid-0.3") + d(530,"mid","a place is coming","mid:place-0.4","tokyo-0.3")
 + d(530,"mid red","Tokyo appears","tokyo:appears-0.3","late-0.3") + d(530,"mid","room for other good answers","late:room-0.2","pick-0.3") + d(330,"say","4. Pick, add, repeat","pick","quiz-0.4"),
 [(400,"say","200 tokens. How many trips?")], [(660,"eq red","200","answer")],
 "Text, tokens, numbers, blocks, chances, word. And again.", "I1 A list of chances", KIT + IN + DATA + r"""
const IDS = [464, 3139, 286, 2869, 318], GU = { 0: [["is", 99.5]], 6: [["currently", 3.3], ["now", 2.3], ["also", 2.3]], 12: [["now", 5.8], ["currently", 2.9], ["not", 2.5]], 18: [["located", 8.5], ["now", 5.3], ["usually", 3.1]], 21: [["Tokyo", 12.8], ["located", 12.3], ["now", 5.4]], 24: [["Tokyo", 29.1], ["located", 4.6], ["Japan", 2.8]], 27: [["Tokyo", 94.6], ["Japan", 2.8], ["Osaka", 1.3]], 33: [["Tokyo", 88.2], ["Osaka", 6.6], ["Kyoto", 2.8]], 36: [["Tokyo", 41.3], ["the", 5.4], ["also", 3.2]] };
const A = G(), rw = row(ASK, 500, 220, A, { h: 108 }), id = rw.all.map((e, i) => { const g = put(G(A), e.X, 360); box(-62, -40, 124, 80, CREAM, g, { rx: 12, stroke: INK, "stroke-width": 5 }); T(0, 15, String(IDS[i]), "sm bare", g); return g; }), ev = rw.all.map((e, i) => strip(EMB[i], e.X - 34, 460, 68, 34, A, { down: true, gap: 4, max: 0.7 })), dd = rw.all.map((e) => T(e.X, 960, "⋮", "", A)), se = rw.all.map((e, i) => { const g = put(G(A), e.X, 110); dot(0, 0, 32, GOLD, g); T(0, 16, String(i + 1), "sm bare", g); return g; }), tk = put(tile(170, 108, "Tokyo", RED, A), 0, 220);
const W0 = G(), steps = ["text", "tokens", "numbers", "36 blocks", "chances", "word"].map((s, i) => put(tile(300, 96, s, [INK, BLUE, BLUE, INK, GOLD, RED][i], W0, i === 4 ? "bare" : "on"), 560, 130 + i * 158)), sar = [0, 1, 2, 3, 4].map((i) => { const a = arr(GREY, W0, 14); a.to(560, 184 + i * 158, 560, 236 + i * 158); return a; });
const B = G(), by = (i) => 950 - i * 23.4, bl = Array.from({ length: 36 }, (_, i) => box(150, by(i) - 9, 230, 18, i % 2 ? "#cfdcec" : "#f3dfae", B, { rx: 5, stroke: INK, "stroke-width": 2 })), pu = G(B); box(135, -16, 260, 32, RED, pu, { rx: 10 }); const pl = T(265, 1015, "words in", "sm q", B), pn = T(0, 0, "", "sm red", B, "start"), gs = Object.entries(GU).map(([n, l]) => { const g = G(B); g.n = +n; T(720, 330, n === "0" ? "before the blocks" : "after block " + n, "sm q", g); g.r = l.map(([w, v], i) => { const y = 420 + i * 120; T(690, y + 16, w, "", g, "end"); box(712, y - 36, Math.max(v * 2.1, 4), 72, w === "Tokyo" ? RED : BLUE, g, { rx: 8 }); T(726 + v * 2.1, y + 15, v.toFixed(v < 90 || true ? 1 : 0) + "%", "sm", g, "start"); }); return g; });
const Cc = G(), rr = row([...ASK], 440, 260, Cc, { h: 108, pad: 36, gap: 10 }), t5 = put(tile(170, 108, "Tokyo", RED, Cc), rr.x1 + 100, 260), mc = G(Cc); box(360, 560, 400, 220, INK, mc, { rx: 30 }); T(560, 655, "36 blocks", "on", mc); T(560, 725, "chances, pick", "on sm", mc); const l1 = ln("M250 330V670H350", GOLD, 16, Cc), l2 = ln(`M770 670H${rr.x1 + 100}V335`, RED, 16, Cc), sp = dot(0, 0, 22, GOLD, Cc, { stroke: INK, "stroke-width": 5 }), nx = put(tile(120, 108, "?", GOLD, Cc, "bare"), rr.x1 + 100, 420);
const Q = G(), qd = Array.from({ length: 200 }, (_, i) => dot(150 + (i % 20) * 44, 260 + Math.floor(i / 20) * 50, 16, SOFT, Q)), qn = T(570, 880, "", "xl red", Q);
lesson((t) => {
  op(W0, show(0.1, "open:capital-0.5")); steps.forEach((e, i) => op(e, go(0.9 + i * 0.45, 0.4))); sar.forEach((e, i) => op(e, go(1.2 + i * 0.45, 0.4)));
  op(A, show("open:capital-0.4", "blocks-0.3")); rw.all.forEach((e, i) => op(e, go(aft("open:capital", (i - 1) * 0.3 - 0.1), 0.3))); id.forEach((g, i) => op(g, go(aft("tok:each", i * 0.12 - 0.2), 0.3))); ev.forEach((g, i) => op(g, go(aft("emb:embedding", i * 0.12 - 0.2), 0.4))); dd.forEach((e) => op(e, go("emb:thousand-0.2"))); se.forEach((g, i) => op(g, go(aft("emb:seat", i * 0.12 - 0.2), 0.3))); op(tk, 0);
  op(B, show("blocks-0.1", "pick-0.3")); bl.forEach((e, i) => op(e, go(aft("blocks:thirty", i * 0.02 - 0.5), 0.2)));
  const b = t < at("peek-0.1") ? 36 * ((Math.max(0, t - at("blocks:attention")) / 3.2) % 1) : track(0, ["early-0.2", 1, 6], ["mid-0.2", 1.2, 18], ["tokyo-0.2", 1, 21], ["tokyo:twenty#2-0.4", 1.2, 27], ["late-0.1", 1, 33], ["late:final-0.2", 0.8, 36]), rb = Math.round(b); put(pu, 0, by(Math.max(0, b - 0.5))); op(pu, t < at("peek-0.1") ? go("blocks:attention-0.1") : 1); set(pn, { x: 415, y: by(Math.max(0, b - 0.5)) + 15, text: String(rb) }); op(pn, go("peek"));
  const keys = [0, 6, 12, 18, 21, 24, 27, 33, 36], cur = keys.filter((k) => k <= b + 0.05).pop(); gs.forEach((g) => op(g, g.n === cur ? go("peek:read-0.2") : 0));
  const last = t > at("end-0.3"); op(Cc, last ? go("end-0.2") : show("pick-0.1", "quiz-0.4")); op(t5, last ? 1 : go("pick:added-0.2")); op(nx, last ? 1 : go("pick:next-0.3")); const c = (t * 0.45) % 1, P = [[250, 330], [250, 670], [560, 670], [rr.x1 + 100, 670], [rr.x1 + 100, 480]], s = c * 4, k = Math.min(3, Math.floor(s)); set(sp, { cx: mix(P[k][0], P[k + 1][0], s - k), cy: mix(P[k][1], P[k + 1][1], s - k) }); op(sp, (k === 1 && s - k > 0.32) || (k === 2 && s - k < 0.5) ? 0 : last ? 1 : go("pick:starts-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); const u = go("answer-0.1", 1.6); qd.forEach((e, i) => set(e, { fill: i < 200 * u ? RED : SOFT })); set(qn, { text: u ? String(Math.round(200 * u)) : "?" });
});""")
