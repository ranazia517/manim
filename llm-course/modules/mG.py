"""Module G, Attention: words and pictures of its five lessons."""
from kit import *
from inside import *
CLARK = "Clark et al., What Does BERT Look At? An Analysis of BERT's Attention (2019): https://arxiv.org/abs/1906.04341"

script("G1-words-that-look-at-each-other", title="Words that look at each other", yt="What Does IT Mean? How AI Uses Attention | ABC of LLMs G1",
 about="The animal did not cross the street because it was too tired. What was tired? You know at once. Change one word and the answer changes. See how a real model links the little word it to the right thing. This is attention, the idea behind today's language models.",
 learn=["Why words need other words", "What attention does", "A real model linking it to the right word", "What an attention score can and cannot tell you"],
 refs=[BERT, "Shown is layer 7, head 11, picked because it follows this link clearly. Other heads look at other things.", AIAYN, CLARK, "Uszkoreit, Transformer, A Novel Neural Network Architecture (2017), where this example became famous: https://research.google/blog/transformer-a-novel-neural-network-architecture-for-language-understanding/"],
 tags=["attention mechanism", "attention explained", "transformer", "BERT"],
 lines=[
 ("open", "The animal did not cross the street, because it was too tired. What was too tired?", 1.5, "What does it mean?"),
 ("animal", "The animal, of course. You did not even have to think.", .8),
 ("wide", "Now change one word. It was too wide. What was too wide? The street.", 1.2),
 ("same", "The word it did not change. What changed is the company it keeps. So a word needs to look at the other words.", 1, "Words look around"),
 ("att", "That is what attention does. Each word looks around, decides which others matter to it, and takes something from them.", 1.1),
 ("bert", "Here is a real model at work, called BERT. We look at one small part of it, and ask, what is the word it looking at?", 1, "Inside a real model"),
 ("tired", "With tired, animal gets thirty three percent of the attention, and street gets six.", 1.2),
 ("flip", "With wide, animal drops to one percent, and street jumps to fifty eight.", 1.2),
 ("learn", "Nobody wrote a rule for the word it. The model learned this by filling gaps in millions of sentences.", 1),
 ("care", "This part was picked because it shows the link so well. Most parts do other jobs, and some are hard to explain.", 1),
 ("quiz", "Your turn. The cup did not fit in the bag, because it was too small. Which word should it look at?", 4.5, "Your turn"),
 ("answer", "The bag. With too big, it would be the cup.", 1),
 ("end", "Attention lets each word look at the words that matter to it.", 1)])

script("G2-query-key-value", title="Query, key and value", yt="Query, Key, Value Explained With a Market | ABC of LLMs G2",
 about="Three words confuse everyone who reads about transformers: query, key and value. A walk through a market makes them simple. You carry a shopping note, every stall has a sign, and behind the sign are the goods.",
 learn=["What a query, a key and a value are", "How a match is found", "Why a word takes a mix, not just one answer", "Where the three lists come from"],
 refs=[AIAYN, JAY, BLUE("Attention in transformers, step by step", "attention")],
 tags=["query key value", "QKV", "self attention", "transformer explained"],
 lines=[
 ("open", "You walk into a market with a note in your hand. Something sweet. How do you find it?", 1, "A walk in the market"),
 ("signs", "You compare your note with the sign on every stall. Fruit. Shoes. Honey. Tools.", 1),
 ("take", "Where the sign fits your note, you stop, and you take what is behind it.", 1),
 ("names", "Attention works like that, and the three parts have names. Your note is the query. The sign is the key. The goods are the value.", 1.2, "Three names"),
 ("word", "Now the words do it. In our sentence, the word it asks, in a way, which thing am I?", 1, "Now with words"),
 ("keys", "Every word holds up a key. Animal says, roughly, I am a thing that can be tired. Street says, I am a place.", 1.1),
 ("match", "The better a key fits the query, the more that word is heard. Then its value flows to the word it.", 1.1),
 ("mix", "And it is not all or nothing. The word it takes a lot from animal, and a little from others. It gets a mix.", 1),
 ("numbers", "In the model, there are no real notes or signs. Query, key and value are lists of numbers, made from each word with learned weights.", 1, "What is really there"),
 ("all", "And every word does this at the same time. Each one asks, and each one answers.", 1),
 ("quiz", "Your turn. In a library, you search for space, and you find a book by the title on its back. What is the query, the key, and the value?", 5, "Your turn"),
 ("answer", "Your search is the query. The title is the key. What is inside the book is the value.", 1),
 ("end", "Ask with the query. Match the key. Take the value.", 1)])

script("G3-attention-with-real-numbers", title="Attention with real numbers", yt="Attention Step by Step With Tiny Numbers | ABC of LLMs G3",
 about="Attention is only a few steps of arithmetic. Here are all of them, with numbers small enough to check on paper: multiply and add, scale, softmax, and mix. If you can multiply, you can follow the heart of a transformer.",
 learn=["How a score comes from two lists of numbers", "Why the scores are made smaller first", "How softmax turns scores into shares", "How the shares mix the values"],
 refs=[AIAYN, JAY, BLUE("Attention in transformers, step by step", "attention"), "The lists here are made up and have four numbers, so that you can check them. GPT-2 Small uses 64 numbers in each head."],
 tags=["attention math", "softmax", "scaled dot product attention", "attention example"],
 lines=[
 ("open", "Let us do attention by hand, with numbers small enough for a sheet of paper.", .8, "Four small steps"),
 ("q", "The word it has a query. Two, zero, one, one. Three other words have keys.", 1),
 ("score", "Step one, the score. Multiply the lists number by number, and add. For animal, two times two, plus zero, plus one, plus one. That is six.", 1.2, "Step 1: scores"),
 ("others", "Street gets two. Tired gets four. A bigger score means a better fit.", 1),
 ("scale", "Step two. Divide by the square root of the length of the list. Four numbers, so we divide by two. Three, one, two. This keeps the scores calm.", 1.1, "Step 2: scale"),
 ("soft", "Step three. Turn the scores into shares that add up to one. This is called softmax. It makes every number positive, and it favours the biggest.", 1, "Step 3: shares"),
 ("shares", "Animal gets sixty seven percent. Tired, twenty four. Street, nine.", 1.2),
 ("mix", "Step four, the mix. Take sixty seven percent of the value of animal, twenty four of tired, nine of street, and add them.", 1.1, "Step 4: the mix"),
 ("new", "That is the news for the word it. Now it carries mostly animal, with a touch of tired.", 1.1),
 ("quiz", "Your turn. The query is one, two. The key is three, one. What is the score?", 5, "Your turn"),
 ("answer", "Five. One times three, plus two times one.", 1),
 ("end", "Score, scale, share, mix. That is attention.", 1)])

script("G4-many-heads", title="Many heads", yt="Why AI Needs Many Attention Heads | ABC of LLMs G4",
 about="One word can matter in many ways at once: who did it, what came before, where it was seen last. So a transformer looks many times in parallel. Meet two real heads from GPT-2, each with its own habit.",
 learn=["Why one look is not enough", "What an attention head is", "Two real heads in GPT-2 and what they do", "How many heads real models have", "Why some heads can be removed"],
 refs=[SMALL, "Shown are layer 5, head 12 and layer 6, head 6, counted from one.", "Olsson et al., In-context Learning and Induction Heads (2022): https://arxiv.org/abs/2209.11895", "Michel, Levy and Neubig, Are Sixteen Heads Really Better than One? (2019): https://arxiv.org/abs/1905.10650", AIAYN],
 tags=["multi head attention", "attention heads", "induction heads", "GPT-2"],
 lines=[
 ("open", "Three friends watch the same football match. One follows the ball. One follows the goalkeeper. One follows the clock.", 1, "Several ways of looking"),
 ("heads", "Together they see more than any of them alone. A transformer does the same. It looks at the text many times at once. Each look is called a head.", 1.1),
 ("sent", "Here are two real heads from GPT-2. The text is, Mina fed the cat. Then Mina fed the.", 1, "Two real heads"),
 ("prev", "The first head has a simple habit. Every word looks at the word just before it. Almost nothing else.", 1.2),
 ("ind", "The second one is more clever. It looks back for the same words, and checks what came next. The last the looks at cat.", 1.2),
 ("cat", "So the model can guess that the story repeats. Its next word is cat, with fifty one percent.", 1),
 ("num", "The smallest GPT-2 has twelve heads in each layer, and twelve layers. One hundred and forty four heads in total.", 1, "How many heads?"),
 ("join", "After each layer, the findings of all its heads are joined together, and passed on.", 1),
 ("learned", "Nobody gave the heads their jobs. They formed during training. For many, we do not know the job. And some can be removed with little harm.", 1),
 ("quiz", "Your turn. A text says, Harry Potter, and later, Harry. Which kind of head helps to guess the next word?", 4.5, "Your turn"),
 ("answer", "The second kind. It finds the earlier Harry, and sees that Potter came next.", 1),
 ("end", "Many heads, many ways of looking, all at once.", 1)])

script("G5-no-peeking-ahead", title="No peeking ahead", yt="Why ChatGPT Can't Peek at the Next Word | ABC of LLMs G5",
 about="A model that learns to guess the next word must not see it first. So a mask hides everything that comes later. One small rule, and it explains how these models can train so fast, and why they cannot go back to fix a word.",
 learn=["Why peeking would ruin the training", "What the causal mask does", "How one sentence gives many lessons at once", "Why the model cannot take a word back", "Why some models are allowed to look both ways"],
 refs=[AIAYN, GPT2, "Devlin et al., BERT, a model that looks both ways (2018): https://arxiv.org/abs/1810.04805"],
 tags=["causal mask", "masked attention", "GPT vs BERT", "autoregressive"],
 lines=[
 ("open", "Imagine a test where the answers are printed right next to the questions. You would score full marks, and learn nothing.", 1, "A test with the answers"),
 ("model", "A language model learns by guessing the next word. If it could see that word, it would simply copy it.", 1),
 ("cover", "So we cover everything that comes later. Each word may look at itself, and at the words before it. Never ahead.", 1.1, "The mask"),
 ("grid", "Here it is as a table. Every row is a word that looks. Every column is a word it could look at. The covered half stays empty.", 1.2),
 ("how", "How do you cover it? Before the scores become shares, the forbidden ones are set to minus infinity. Their share becomes exactly zero.", 1.1),
 ("many", "This has a lovely side effect. One sentence gives many exercises at the same time. After the, guess cat. After the cat, guess sat. And so on.", 1.1, "One sentence, many lessons"),
 ("write", "When it writes, there is nothing ahead to see. The next word does not exist yet.", .9, "When it writes"),
 ("back", "And it cannot go back and change a word that is already written. It can only go on, and correct itself later in the text.", 1.1),
 ("both", "Some models may look both ways. BERT does. That is good for understanding a finished text, but not for writing a new one word by word.", 1),
 ("quiz", "Your turn. In the sentence, the cat sat on the mat, which words may sat look at?", 4.5, "Your turn"),
 ("answer", "The, cat, and sat itself. On the mat is still covered.", 1),
 ("end", "Look back, never ahead.", 1)])

# ---------------------------------------------------------------- G1
SENT = r"""
// A sentence on three rows of tiles, with room for links from the word "it".
const three = (rows, p, Y = [320, 530, 800]) => rows.map((r, i) => row(r, 560, Y[i], p, { h: 104 }));
// A link from tile a up to tile b, as thick as its share (0 to 1).
const link = (a, b, p, c = GOLD) => { const e = ln("", c, 8, p, { "stroke-linecap": "round" }); e.to = (s, k = 1) => { const x1 = a.X, y1 = a.Y - 50, x2 = b.X, y2 = b.Y + (b.Y < a.Y ? 50 : -50), same = a.Y === b.Y; set(e, { d: same ? `M${x1} ${y1}C${x1} ${y1 - 90} ${x2} ${y1 - 90} ${x2} ${y1}` : `M${x1} ${y1}C${x1} ${y1 - 110} ${x2} ${y2 + 110} ${x2} ${y2}`, "stroke-width": (3 + 56 * s).toFixed(1) }); op(e, k); }; return e; };
"""
page("G1-words-that-look-at-each-other", "Words that look at each other", "animal-0.3",
 d(330,"say","it = the animal","animal","wide-0.3") + d(330,"say","One word changed","wide","same-0.3") + d(530,"say red","it = the street","wide:street-0.2","same-0.3") + d(330,"say","Same word, new meaning","same","att-0.3") + d(530,"mid","the company it keeps","same:company-0.2","att-0.3")
 + d(330,"title red","attention","att:attention-0.2","bert-0.3") + d(480,"say","look around, take what matters","att:looks-0.2","bert-0.3") + d(330,"say","Inside BERT,<br>an open model","bert","learn-0.3") + d(530,"mid q","layer 7, head 11. The rest goes to other words and marks.","tired","learn-0.3")
 + d(330,"say","Learned by filling gaps","learn","care-0.3") + d(330,"say","1 of 144 parts","care","quiz-0.4") + d(480,"mid","picked because it shows this link so well","care:picked-0.2","quiz-0.4"),
 [(400,"say","What is “it”?")], [(660,"eq red","the bag","answer")],
 "Attention: each word looks at the words that matter to it", "G2 Query, key and value", KIT + IN + SENT + r"""
const TI = [[21.2, 33.5, .9, 1.7], [.2, 4.3, 6.0], [1.3, .5, .2, 0, 1.3]], WI = [[2.5, 1.3, .5, 1.1], [.7, 27.2, 58.1], [.9, .2, .2, 0, .4]];
const A = G(), LK = G(A), R3 = three([["The", "animal", "did", "not"], ["cross", "the", "street"], ["because", "it", "was", "too", "tired"]], A), all = R3.flatMap((r) => r.all), it = R3[2].all[1], an = R3[0].all[1], st = R3[1].all[2], last5 = R3[2].all[4], wd = put(tile(last5.w, 104, "wide", RED, A), last5.X, last5.Y);
const pd = put(dog(A), an.X, 160, 0.95), rd = G(A); box(st.X + 130, 480, 250, 100, GREY, rd, { rx: 8 }); ln(`M${st.X + 150} 530H${st.X + 370}`, CREAM, 10, rd, { "stroke-dasharray": "34 24" });
const links = R3.flatMap((r, i) => r.all.map((e, j) => (e === it ? null : Object.assign(link(it, e, LK), { i, j })))).filter(Boolean);
const pa = T(an.X + an.w / 2 + 20, 190, "", "lg red", A, "start"), ps = T(st.X + 255, 440, "", "lg red", A), marks = "tired";
const B = G(), gaps = [["The cat", "on the mat.", "sat"], ["She drank a cup of", ".", "tea"], ["The sun rises in the", ".", "east"], ["He lost his", "on the bus.", "keys"]].map(([a, b, w], i) => { const g = G(B), y = 210 + i * 200, wa = wide(a), ww = 150, x0 = 560 - (wa + ww + 30 + wide(b)) / 2; T(x0, y + 17, a, "", g, "start"); g.k = put(tile(ww, 90, w, RED, g), x0 + wa + 15 + ww / 2 + 4, y); g.h = put(tile(ww, 90, "?", INK, g), x0 + wa + 15 + ww / 2 + 4, y); T(x0 + wa + ww + 36, y + 17, b, "", g, "start"); return g; });
const Cc = G(), hd = Array.from({ length: 144 }, (_, i) => dot(565 - 5.5 * 74 + (i % 12) * 74, 130 + Math.floor(i / 12) * 74, 26, i === 6 * 12 + 10 ? RED : GREY, Cc));
const Q = G(), QL = G(Q), q3 = three([["The", "cup", "did", "not"], ["fit", "in", "the", "bag"], ["because", "it", "was", "too", "small"]], Q), qi = q3[2].all[1]; set(qi.box, { fill: GOLD }); set(qi.say, { class: "bare" }); const ql = link(qi, q3[1].all[3], QL, RED);
lesson((t) => {
  const last = t > at("end-0.3"); op(A, last ? go("end-0.2") : show(0.1, "learn-0.3"));
  const w1 = ["the", "animal", "did", "not", "cross", "the#2", "street", "because", "it", "was", "too", "tired"]; all.forEach((e, i) => op(e, go(`open:${w1[i]}-0.15`, 0.3)));
  const n = t < at("wide") ? 0 : t < at("bert:here") ? 1 : 0, W = last ? 0 : track(0, ["wide:wide-0.3", 0.5, 1], ["tired-0.2", 0.5, 0], ["flip:wide-0.2", 0.5, 1]);
  op(wd, W); op(last5, W > 0.5 ? 0 : go("open:tired-0.15", 0.3)); const gold = go("open:what-0.2"); set(it.box, { fill: gold > 0.5 ? GOLD : INK }); set(it.say, { class: gold > 0.5 ? "bare" : "on" }); put(it, it.X, it.Y, 1 + 0.12 * show("open:what-0.2", "open:what+0.8"));
  const real = last ? 1 : go("bert:look-0.2"), look = last ? 0 : show("same:needs-0.2", "bert:look-0.4");
  links.forEach((e) => { const s = mix(TI[e.i][e.j], WI[e.i][e.j], W) / 100, main = e.i === 0 && e.j === 1 ? go("animal-0.1") * (1 - W) : e.i === 1 && e.j === 2 ? go("wide:street-0.2") * W : 0, early = main * (1 - look); set(e, { stroke: GOLD }); const vis = Math.max(real * (s > 0.004 ? 1 : 0) * (last ? 1 : go("bert:it-0.2")), look * 0.75, (1 - real) * early); e.to(real > 0.01 ? s * real : look > 0.05 ? mix(0.2 * main, 0.09, look) : 0.2, vis); });
  const pv = last ? 1 : show("tired:animal-0.2", "flip-0.1") + go("flip:animal-0.2"), a = mix(33.49, 1.27, W), b = mix(6.0, 58.1, W); set(pa, { text: a.toFixed(0) + "%" }); op(pa, pv); set(ps, { text: b.toFixed(0) + "%" }); op(ps, last ? 1 : show("tired:street-0.2", "flip-0.1") + go("flip:street-0.2"));
  op(pd, 0.25 + 0.75 * (1 - W) * go("open:animal-0.1")); op(rd, go("open:street-0.1") * (0.3 + 0.7 * W));
  op(B, show("learn-0.1", "care-0.3")); gaps.forEach((g, i) => { op(g, go(aft("learn", i * 0.3), 0.4)); const k = go(aft("learn:filling", i * 0.45), 0.4); op(g.h, 1 - k); op(g.k, k); });
  op(Cc, show("care-0.1", "quiz-0.4")); set(hd[82], { r: 26 + 10 * go("care-0.1") });
  op(Q, show("quiz-0.1", "end-0.4")); ql.to(0.35, go("answer-0.1"));
});""")

# ---------------------------------------------------------------- G2
page("G2-query-key-value", "Query, key and value", "signs-0.3",
 d(330,"say","Compare your note with every sign","signs","take-0.3") + d(330,"say","It fits: take the goods","take","names-0.3") + d(330,"say red","query: your note","names:query-0.4","word-0.3") + d(460,"say blue","key: the sign","names:key-0.4","word-0.3") + d(590,"say shade","value: the goods","names:value-0.4","word-0.3")
 + d(330,"say","The word “it” asks","word","keys-0.3") + d(330,"say","Every word holds up a key","keys","match-0.3") + d(330,"say","Better fit, louder voice","match","mix-0.3") + d(330,"say","It takes a mix","mix","numbers-0.3")
 + d(330,"say","Three lists of numbers","numbers","all-0.3") + d(530,"mid","made with learned weights","numbers:learned-0.2","all-0.3") + d(330,"say","All words, at the same time","all","quiz-0.4"),
 [(400,"say","You search: “space”"), (500,"mid q","query, key, value?")], [(660,"mid red","query: your search","answer"), (735,"mid blue","key: the title","answer:title-0.3"), (810,"mid shade","value: what is inside","answer:inside-0.3")],
 "Ask with the query. Match the key. Take the value.", "G3 Attention with real numbers", KIT + IN + r"""
const stall = (x, name, c, p) => { const g = put(G(p), x, 0); box(-100, 210, 12, 330, INK, g); box(88, 210, 12, 330, INK, g); for (let i = 0; i < 5; i++) add("path", { d: `M${-110 + i * 44} 130H${-66 + i * 44}V210Q${-88 + i * 44} 240 ${-110 + i * 44} 210Z`, fill: i % 2 ? CREAM : c, stroke: INK, "stroke-width": 3 }, g); box(-108, 450, 216, 120, "#b58a58", g, { rx: 6 }); g.sign = put(tile(184, 78, name, CREAM, g, "bare", { stroke: BLUE, "stroke-width": 6 }), 0, 292); g.goods = put(G(g), 0, 410); return g; };
const jar = (p) => { const g = G(p); box(-34, -30, 68, 72, GOLD, g, { rx: 12, stroke: INK, "stroke-width": 5 }); box(-28, -48, 56, 20, INK, g, { rx: 5 }); return g; };
const fruit = (p) => { const g = G(p); dot(-26, 14, 26, RED, g); dot(28, 14, 26, GREEN, g); dot(2, -18, 26, "#d9822b", g); return g; };
const shoe = (p) => { const g = G(p); add("path", { d: "M-50 34V-24H-14Q-6 2 24 6Q52 10 52 34Z", fill: INK }, g); return g; };
const ham = (p) => { const g = G(p); box(-8, -22, 16, 64, "#8a5a33", g); box(-40, -42, 80, 30, GREY, g, { rx: 5 }); return g; };
const A = G(), names = ["Fruit", "Shoes", "Honey", "Tools"], fits = [0.35, 0, 1, 0], sts = names.map((n, i) => stall(212 + i * 232, n, [RED, BLUE, GOLD, GREEN][i], A)); [fruit, shoe, jar, ham].forEach((f, i) => { sts[i].p = f(sts[i].goods); });
const me = man(RED, A), note = G(A); box(-160, -56, 320, 112, CREAM, note, { rx: 8, stroke: RED, "stroke-width": 6 }); T(0, 16, "something sweet", "sm bare", note); const beam = ln("", RED, 10, A, { "stroke-dasharray": "18 14" }), fly = jar(A), got = tick(0, 0, A), lab = [["query", "red", 0, 0], ["key", "blue", 0, 0], ["value", "shade", 0, 0]].map(([s, c]) => T(0, 0, s, "lg " + c, A));
const B = G(), BL = G(B), wt = [["animal", ["a thing that", "can be tired"], RED, 0.67], ["street", ["a place", ""], BLUE, 0.1], ["tired", ["a feeling", ""], GOLD, 0.26]].map(([w, k, c, s], i) => { const x = 245 + i * 315, g = G(B); g.t = put(tile(220, 100, w, INK, g), x, 130); g.k = G(g); box(x - 145, 205, 290, 150, CREAM, g.k, { rx: 12, stroke: BLUE, "stroke-width": 6 }); T(x, k[1] ? 268 : 298, k[0], "sm bare", g.k); T(x, 328, k[1], "sm bare", g.k); g.l = ln(`M${x} 362C${x} 520 560 480 560 640`, c, 8, BL); g.v = [0, 1, 2].map(() => dot(0, 0, 14, c, g)); g.x = x; g.s = s; g.c = c; return g; });
const iq = G(B); box(330, 640, 460, 110, CREAM, iq, { rx: 12, stroke: RED, "stroke-width": 6 }); T(560, 712, "which thing am I?", "bare", iq); const itt = put(tile(130, 104, "it", GOLD, B, "bare"), 560, 820), cup = G(B); box(300, 905, 520, 90, CREAM, cup, { rx: 14, stroke: INK, "stroke-width": 6 }); const seg = wt.map((g) => box(0, 911, 0, 78, g.c, cup));
const N = G(), nt = put(tile(260, 110, "animal", INK, N), 560, 130), nv = [["query", [.6, -.3, .9, .2, -.8, .4], "red"], ["key", [-.5, .8, .1, -.9, .3, .6], "blue"], ["value", [.9, .4, -.6, .2, .7, -.2], "shade"]].map(([s, v, c], i) => { const y = 400 + i * 210, g = G(N); T(330, y + 18, s, "lg " + c, g, "end"); g.s = strip(v, 380, y - 45, 90, 90, g, { gap: 8 }); ln(`M560 190C560 260 ${640} 260 ${640} ${y - 60}`, INK, 0, g); return g; }), nar = arr(GOLD, N, 18), nl = T(610, 285, "× learned weights", "sm shade", N, "start");
const D = G(), DL = G(D), dr = row(["because", "it", "was", "too", "tired"], 560, 640, D, { h: 110, pad: 50 }), pairs = []; dr.all.forEach((a, i) => dr.all.forEach((b, j) => { if (i !== j) pairs.push([ln(arc(a.X, b.X, 580, 90 + 75 * Math.abs(i - j)), [RED, GOLD, BLUE, GREEN, GREY][i], 7, DL), i, j]); }));
const Q = G(), sb = G(Q); box(230, 110, 660, 110, CREAM, sb, { rx: 55, stroke: RED, "stroke-width": 7 }); T(300, 184, "space", "", sb, "start"); dot(810, 158, 22, CREAM, sb, { stroke: INK, "stroke-width": 8 }); ln("M826 176L846 198", INK, 9, sb);
const bks = [["Cooking", RED], ["Birds", GREEN], ["The Space Atlas", BLUE], ["Trains", "#8a5a33"], ["Poems", GREY]].map(([s, c], i) => { const g = G(Q), x = 200 + i * 140; box(x, 380, 120, 480, c, g, { rx: 8 }); add("text", { x: 0, y: 0, "text-anchor": "middle", class: "on", text: s, transform: `translate(${x + 78} 620) rotate(-90)` }, g); g.x = x; return g; }); box(140, 860, 840, 24, INK, Q); const pg = G(Q); box(480, 380, 330, 480, CREAM, pg, { rx: 8, stroke: GOLD, "stroke-width": 8 }); dot(645, 540, 70, GOLD, pg); add("ellipse", { cx: 645, cy: 540, rx: 120, ry: 26, fill: "none", stroke: INK, "stroke-width": 8, transform: "rotate(-16 645 540)" }, pg); ln("M530 700H760M530 750H760M530 800H690", INK, 7, pg);
lesson((t) => {
  op(A, show(0.1, "word-0.3")); const xs = track(-60, [0.3, 1.8, 300], ["signs:fruit-0.4", 0.5, 300], ["signs:shoes-0.3", 0.5, 444], ["signs:honey-0.3", 0.5, 676], ["signs:tools-0.3", 0.5, 870], ["take-0.1", 0.8, 676]); put(me, xs, 830, 1.05); const nx = Math.max(265, Math.min(860, xs)); put(note, nx, 680); op(note, go("open:note-0.3"));
  const w = ["fruit", "shoes", "honey", "tools"], cur = w.findIndex((k, i) => t >= at(`signs:${k}-0.1`) && t < (i < 3 ? at(`signs:${w[i + 1]}-0.1`) : at("signs.end+0.4"))), target = t > at("take") ? 2 : cur; if (target >= 0) set(beam, { d: `M${nx} 622L${212 + target * 232} 338`, "stroke-width": 6 + 12 * fits[target] }); op(beam, target >= 0 && t < at("word") ? (fits[target] || 0.25) : 0);
  sts.forEach((g, i) => { op(g, go(aft("open:market", -0.3 + i * 0.15), 0.4)); const k = target === i ? fits[i] : 0; put(g.sign, 0, 292, 1 + 0.12 * k); set(g.sign.box, { fill: k > 0.5 ? "#f3d98f" : CREAM }); });
  const f = go("take:take-0.2", 1); put(fly, mix(676, 676 + 130, f), mix(410, 830, f) - 60 * Math.sin(Math.PI * f), 1 + 0.2 * f); op(fly, go("take-0.1", 0.1)); op(sts[2].p, 0); op(sts[2].p, 1 - go("take-0.1", 0.1)); put(got, 0, 0); set(got, { d: "M0 0" });
  put(lab[0], nx - 250, 700); set(lab[0], { "text-anchor": "end" }); put(lab[0], nx - 178, 705); op(lab[0], go("names:query-0.4")); put(lab[1], 676, 90); op(lab[1], go("names:key-0.4")); put(lab[2], 955, 850); op(lab[2], go("names:value-0.4"));
  op(B, show("word-0.1", "numbers-0.3")); op(itt, go("word:it-0.2")); op(iq, go("word:which-0.3")); wt.forEach((g, i) => { op(g.t, go(["word", "word", "word"][i])); op(g.k, go(["keys:animal-0.2", "keys:street-0.2", "keys:place+0.4"][i])); const m = go("match:better-0.2"), v = go("match:value-0.2"); set(g.l, { "stroke-width": 4 + 44 * g.s }); op(g.l, m * 0.75); g.v.forEach((e, j) => { const u = ((t * 0.55 + j / 3) % 1), x = mix(g.x, 560, 3 * u * u - 2 * u ** 3), y = mix(362, 636, u); set(e, { cx: x, cy: y, r: 6 + 22 * g.s }); op(e, v * Math.sin(Math.PI * u)); }); });
  const c = go("mix-0.1"); op(cup, c); let x = 306; [0, 2, 1].forEach((i) => { const k = go(["mix:lot-0.2", "mix:others-0.2", "mix:little-0.2"][i], 0.8), W = 508 * wt[i].s / 1.03 * k; set(seg[i], { x, width: W }); x += W; });
  op(N, show("numbers-0.1", "all-0.3")); nv.forEach((g, i) => op(g, go(["numbers:query-0.2", "numbers:key-0.2", "numbers:value-0.2"][i]))); const a = go("numbers:made-0.2"); nar.to(560, 195, 560, mix(200, 335, a)); op(nar, a); op(nl, go("numbers:weights-0.5"));
  const last = t > at("end-0.3"); op(D, last ? go("end-0.2") : show("all-0.1", "quiz-0.4")); pairs.forEach(([e, i, j]) => op(e, 0.8 * (last ? 1 : go(aft("all:every", i * 0.3 + j * 0.06), 0.4))));
  op(Q, show("quiz-0.1", "end-0.4")); const o = go("answer:inside-0.4"); op(pg, o); bks.forEach((g, i) => op(g, i > 2 ? 1 - o : 1)); set(bks[2].firstChild, { stroke: GOLD, "stroke-width": 12 * go("answer:title-0.3") });
});""")

# ---------------------------------------------------------------- G3
page("G3-attention-with-real-numbers", "Attention with real numbers", "q-0.3",
 d(330,"say","“it” has a query","q","score-0.3") + d(430,"say blue","other words have keys","q:three-0.2","score-0.3") + d(330,"say","1. Score","score","scale-0.3") + d(430,"mid","multiply, then add","score:multiply-0.2","scale-0.3") + d(530,"say red","bigger = better fit","others:bigger-0.2","scale-0.3")
 + d(330,"say","2. Scale","scale","soft-0.3") + d(430,"mid","four numbers, and √4 = 2","scale:four-0.2","soft-0.3") + d(330,"say","3. Shares","soft","mix-0.3") + d(430,"title red","softmax","soft:softmax-0.4","mix-0.3") + d(590,"mid","all positive, adding up to 1","soft:every-0.2","mix-0.3")
 + d(330,"say","4. Mix the values","mix","quiz-0.4") + d(530,"say red","mostly animal, a touch of tired","new:mostly-0.2","quiz-0.4"),
 [(400,"say","What is the score?")], [(660,"eq red","3 + 2 = 5","answer")],
 "Score, scale, share, mix", "G4 Many heads", KIT + IN + r"""
const cells = (v, x, y, p, { w = 72, c = INK, fill = CREAM, cls = "bare" } = {}) => { const g = G(p); g.c = v.map((a, i) => { const e = put(tile(w - 6, 78, String(a), fill, g, cls, { rx: 8, stroke: c, "stroke-width": 5 }), x + i * w + w / 2, y); e.X = x + i * w + w / 2; e.Y = y; return e; }); return g; };
const K = [["animal", [2, 0, 1, 1], 6, 3, 67], ["street", [0, 3, 1, 1], 2, 1, 9], ["tired", [1, 1, 2, 0], 4, 2, 24]], q = [2, 0, 1, 1], Y = [430, 580, 730];
const A = G(), qt = put(tile(150, 96, "it", GOLD, A, "bare"), 195, 170), qc = cells(q, 320, 170, A, { c: RED }), ql = T(464, 95, "query", "sm red", A), kl = T(464, 355, "keys", "sm blue", A), rows = K.map(([w, k], i) => { const g = G(A); put(tile(190, 92, w, INK, g), 195, Y[i]); g.k = cells(k, 320, Y[i], g, { c: BLUE }); return g; });
const col = (x, h, f) => { const g = G(A); g.h = T(x, 355, h, "sm q", g); g.v = K.map((r, i) => T(x, Y[i] + 18, f(r), "", g)); return g; }, c1 = col(690, "score", (r) => String(r[2])), c2 = col(800, "÷ 2", (r) => String(r[3])), c3 = col(935, "share", (r) => r[4] + "%"), work = T(560, 900, "", "", A), hl = add("rect", { x: 310, y: 120, width: 80, height: 0, rx: 10, fill: "none", stroke: GOLD, "stroke-width": 9 }, A), fx = [1, 0].length && T(560, 990, "", "sm q", A);
const V = [[3, 0, 1, 0], [0, 0, 0, 3], [0, 2, 1, 0]], B = G(), order = [0, 2, 1], br = order.map((i, n) => { const g = G(B), y = 200 + n * 170, s = K[i][4]; g.b = box(120, y - 45, 0, 90, [RED, BLUE, GOLD][i], g, { rx: 8 }); g.n = T(338, y + 18, s + "%", i === 2 ? "bare" : "", g); T(430, y + 18, "×", "", g); T(740, y - 58, "", "sm", g); g.v = cells(V[i], 470, y, g, { w: 96, c: [RED, BLUE, GOLD][i] }); T(880, y + 16, K[i][0], "sm", g, "start"); return g; }), eqs = ln("M200 640H1000", INK, 6, B), it2 = put(tile(150, 100, "it", GOLD, B, "bare"), 330, 790), res = cells(["2.0", "0.5", "0.9", "0.3"], 470, 790, B, { w: 96, c: INK }), rn = T(660, 930, "the new “it”", "", B), vl = T(662, 115, "values", "sm shade", B);
const Q = G(), qa = cells([1, 2], 420, 330, Q, { w: 150, c: RED }), qb = cells([3, 1], 420, 560, Q, { w: 150, c: BLUE }); T(380, 348, "query", "red", Q, "end"); T(380, 578, "key", "blue", Q, "end"); const qw = T(560, 800, "1×3 + 2×1 = 5", "lg red", Q);
lesson((t) => {
  const last = t > at("end-0.3"); op(A, last ? 0 : show(0.1, "mix-0.3")); op(qt, go("q:it-0.3")); op(qc, go("q:two-0.2")); op(ql, go("q:query-0.2")); rows.forEach((g, i) => op(g, go(aft("q:three", i * 0.25)))); op(kl, go("q:keys-0.2"));
  if (t < at("q")) { op(qt, go(1)); op(ql, go(1.4)); op(qc, go(1.4)); }
  const two = ["score:two-0.2", "score:zero-0.2", "score:one-0.2", "score:one#2-0.2"], n = two.filter((m) => t > at(m)).length, s1 = t > at("score") && t < at("others:street-0.2"); set(hl, { x: 320 + (Math.max(1, n) - 1) * 72, width: 72, height: 370, y: 116 }); op(hl, s1 && n ? 1 - go("score:six-0.2") : 0);
  const parts = q.map((a, i) => `${a}×${K[0][1][i]}`); let s = s1 ? parts.slice(0, n).join(" + ") + (t > at("score:six-0.2") ? " = 6" : "") : t > at("others:tired-0.2") ? "2×1 + 0×1 + 1×2 + 1×0 = 4" : "2×0 + 0×3 + 1×1 + 1×1 = 2"; set(work, { text: s }); op(work, s1 ? go("score:two-0.2") : show("others-0.1", "scale-0.2"));
  op(c1.h, go("score:score-0.2")); c1.v.forEach((e, i) => op(e, go(["score:six-0.2", "others:street-0.0", "others:tired-0.0"][i] === "" ? "score" : ["score:six-0.2", "others:two-0.2", "others:four-0.2"][i]))); op(c2.h, go("scale:divide-0.2")); c2.v.forEach((e, i) => op(e, go(["scale:three-0.2", "scale:one-0.2", "scale:two#2-0.2"][i]))); op(c3.h, go("soft:shares-0.2")); c3.v.forEach((e, i) => { op(e, go(["shares:sixty-0.2", "shares:nine-0.2", "shares:twenty-0.2"][i])); e.setAttribute("class", i ? "" : "red"); });
  op(B, last ? go("end-0.2") : show("mix-0.1", "quiz-0.4")); br.forEach((g, n) => { const i = order[n], k = last ? 1 : go(["mix:sixty-0.2", "mix:twenty-0.2", "mix:nine-0.2"][n], 0.7); op(g, k); set(g.b, { width: (260 * K[i][4]) / 100 * k * 0.9 }); }); const r = last ? 1 : go("mix:add-0.2"); op(eqs, r); op(res, r); op(it2, r); op(rn, last ? 1 : go("new:news-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); op(qa, go("quiz:one-0.2")); op(qb, go("quiz:three-0.2")); op(qw, go("answer:one-0.4"));
});""")

# ---------------------------------------------------------------- G4
page("G4-many-heads", "Many heads", "heads-0.3",
 d(330,"say","Together they see more","heads","sent-0.3") + d(530,"say red","One look = one head","heads:called-0.6","sent-0.3") + d(330,"say","Two real heads<br>from GPT-2","sent","prev-0.3") + d(530,"mid q","It cuts “Mina” into two pieces","sent:mina-0.2","prev-0.3") + d(330,"say","Head 1: look at the word before","prev","ind-0.3")
 + d(330,"say","Head 2: seen this before? What came next?","ind","cat-0.3") + d(330,"say","The story repeats","cat","num-0.3") + d(330,"eq red","12 × 12 = 144","num:hundred-0.6","join-0.3") + d(480,"say","heads in the smallest GPT-2","num:hundred-0.6","join-0.3") + d(330,"say","Joined, then passed on","join","learned-0.3")
 + d(330,"say","Nobody gave them their jobs","learned","quiz-0.4") + d(530,"mid","some can go with little harm","learned:removed-0.6","quiz-0.4"),
 [(400,"say","Which kind of head?")], [(660,"say red","the second: look back, see what came next","answer")],
 "Many heads, many ways of looking, all at once", "G5 No peeking ahead", KIT + IN + r"""
const ball = (p) => { const g = G(p); dot(0, 0, 34, CREAM, g, { stroke: INK, "stroke-width": 6 }); add("path", { d: "M0 -14L13 -4L8 12H-8L-13 -4Z", fill: INK }, g); ln("M0 -14V-32M13 -4L31 -9M8 12L19 27M-8 12L-19 27M-13 -4L-31 -9", INK, 5, g); return g; };
const A = G(); box(110, 200, 900, 430, GREEN, A, { rx: 16 }); ln("M560 200V630M910 300H1010M910 530H1010M910 300V530", CREAM, 6, A); dot(560, 415, 70, "none", A, { stroke: CREAM, "stroke-width": 6 }); const kp = put(man(GOLD, A), 950, 420, 0.55), bl = ball(A), clk = put(G(A), 560, 110); dot(0, 0, 66, CREAM, clk, { stroke: INK, "stroke-width": 8 }); const h1 = ln("M0 0V-46", INK, 7, clk), h2 = ln("M0 0H30", RED, 7, clk); const sight = [RED, GOLD, BLUE].map((c) => ln("", c, 9, A, { "stroke-dasharray": "20 14" })), fr = [RED, GOLD, BLUE].map((c, i) => put(man(c, A), 280 + i * 280, 860, 1.05));
const B = G(), BL = G(B), r1 = row(["M", "ina", "fed", "the", "cat", "."], 540, 390, B, { h: 104 }), r2 = row(["Then", "M", "ina", "fed", "the"], 540, 780, B, { h: 104 }), tk = [...r1.all, ...r2.all];
const lk = (i, j, s, c) => { const a = tk[i], b = tk[j], same = a.Y === b.Y; return ln(same ? arc(a.X, b.X, a.Y - 54, 80 + 30 * Math.abs(i - j)) : `M${a.X} ${a.Y - 54}C${a.X} ${a.Y - 200} ${b.X} ${b.Y + 200} ${b.X} ${b.Y + 54}`, c, 3 + 22 * s, BL); };
const P1 = tk.slice(1).map((_, i) => lk(i + 1, i, 0.6, RED)), P2 = [[7, 1, .44], [8, 2, .89], [9, 3, .93], [10, 4, .76]].map(([a, b, s]) => lk(a, b, s, GOLD)), P3 = [[4, 0], [10, 4], [6, 5], [8, 7], [3, 1]].map(([a, b]) => lk(a, b, 0.25, BLUE));
const Cc = G(), c2 = row(["Then", "M", "ina", "fed", "the", "?"], 550, 250, Cc, { h: 104, fill: [INK, INK, INK, INK, INK, GOLD], cls: ["on", "on", "on", "on", "on", "bare"] }), ck = put(tile(c2.all[5].w + 40, 110, "cat", RED, Cc), c2.all[5].X + 20, 250), cb = hbars([["cat", 51.1], ["dog", 6.4], ["kitten", 2.6]], Cc, { y: 480, dy: 150, h: 94, s: 10 });
const D = G(), hx = (j) => 230 + j * 66, hy = (i) => 900 - i * 66, hds = Array.from({ length: 144 }, (_, n) => dot(hx(n % 12), hy(Math.floor(n / 12)), 23, GREY, D)); T(200, hy(0) + 16, "layer 1", "sm q", D, "end").setAttribute("style", "font-size:34px"); T(200, hy(11) + 14, "layer 12", "sm q", D, "end").setAttribute("style", "font-size:34px"); T(593, 985, "12 heads in each layer", "sm q", D); const up = arr(GOLD, D, 16), one = 4 * 12 + 11, two = 5 * 12 + 5, off = [3, 17, 22, 30, 41, 50, 58, 71, 76, 88, 93, 101, 110, 124, 133];
const Q = G(), QL = G(Q), q1 = row(["Harry", "Potter", "…"], 560, 340, Q, { h: 116 }), q2 = row(["Harry", "?"], 560, 760, Q, { h: 116, fill: [INK, GOLD], cls: ["on", "bare"] }), a1 = ln(`M${q2.all[0].X} 700C${q2.all[0].X} 540 ${q1.all[1].X} 560 ${q1.all[1].X} 400`, GOLD, 22, QL), qp = put(tile(q1.all[1].w, 116, "Potter", RED, Q), q2.all[1].X + 70, 760);
lesson((t) => {
  op(A, show(0.1, "sent-0.3")); const bx = 420 + 230 * Math.sin(t * 0.9), by = 440 + 90 * Math.sin(t * 1.7); put(bl, bx, by); put(kp, 950, 415 + 40 * Math.sin(t * 1.3), 0.55); h1.setAttribute("transform", `rotate(${t * 6})`); h2.setAttribute("transform", `rotate(${t * 0.5})`); [[bx, by + 36], [945, 480], [560, 182]].forEach(([x, y], i) => { set(sight[i], { d: `M${280 + i * 280} 740L${x} ${y}` }); op(sight[i], go(["open:ball-0.3", "open:goalkeeper-0.3", "open:clock-0.3"][i])); });
  const last = t > at("end-0.3"); op(B, last ? go("end-0.2") : show("sent-0.1", "cat-0.3")); tk.forEach((e, i) => op(e, last ? 1 : go(aft("sent", 0.3 + i * 0.2), 0.3)));
  P1.forEach((e, i) => op(e, last ? 0.9 : 0.9 * show(aft("prev:every", i * 0.12), "ind-0.2"))); P2.forEach((e, i) => op(e, last ? 0.9 : 0.95 * go(i === 3 ? "ind:last-0.2" : aft("ind:checks", i * 0.2)))); P3.forEach((e) => op(e, last ? 0.8 : 0)); [[10, "ind:last-0.2"], [4, "ind:cat-0.2"]].forEach(([i, m]) => { const k = !last && go(m) > 0.5; set(tk[i].box, { fill: k ? (i === 4 ? RED : GOLD) : INK }); set(tk[i].say, { class: k && i !== 4 ? "bare" : "on" }); });
  op(Cc, show("cat-0.1", "num-0.3")); cb.b.forEach((q, i) => { const k = go(aft("cat:next", i * 0.2), 0.8); cb.to(i, q.v * k, k); }); const c = go("cat:cat-0.1"); op(ck, c); op(c2.all[5], 1 - c);
  op(D, show("num-0.1", "quiz-0.4")); hds.forEach((e, n) => { const r = Math.floor(n / 12), gone = off.includes(n) ? go("learned:removed-0.2") : 0, wave = show("join-0.1", "learned-0.3") * clamp(1 - Math.abs(r - (t - at("join")) * 2.6)); op(e, (n < 12 ? go(aft("num:twelve", (n % 12) * 0.05), 0.3) : go(aft("num:twelve#2", r * 0.07), 0.3)) * (1 - 0.85 * gone)); const h = n === one || n === two; set(e, { fill: wave > 0.1 ? GOLD : h && t > at("num:hundred") ? RED : GREY, r: 23 + 5 * wave }); });
  const u = clamp((t - at("join")) * 2.6 / 11); up.to(1018, 910, 1018, mix(860, 170, u)); op(up, show("join-0.1", "learned-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); const a = go("answer:finds-0.2"); op(a1, a); const p = go("answer:potter-0.2"); op(qp, p); op(q2.all[1], 1 - p);
});""")

# ---------------------------------------------------------------- G5
page("G5-no-peeking-ahead", "No peeking ahead", "model-0.3",
 d(330,"say","See the answer? Just copy it.","model","cover-0.3") + d(330,"say","Cover what comes later","cover","grid-0.3") + d(530,"mid","only itself and the words before","cover:itself-0.3","grid-0.3") + d(330,"say","Row: looks<br>Column: is looked at","grid:every-0.2","how-0.3") + d(530,"mid q","GPT-2 Small, all heads and layers averaged","grid:every-0.2","how-0.3")
 + d(330,"say","Before the shares: −∞","how:minus-0.6","many-0.3") + d(530,"say red","After: exactly 0%","how:share-0.2","many-0.3") + d(330,"say","One sentence, five exercises","many","write-0.3") + d(330,"say","The next word does not exist yet","write","back-0.3") + d(330,"say","No going back","back","both-0.3") + d(530,"mid","it can only correct itself later","back:correct-0.3","both-0.3")
 + d(330,"say","Both ways: good for reading","both:look-0.3","quiz-0.4") + d(530,"say red","Only back: needed for writing","both:writing-0.4","quiz-0.4"),
 [(400,"say","What may “sat” look at?")], [(660,"eq red","The, cat, sat","answer")],
 "Look back, never ahead", "H1 One block", KIT + IN + r"""
const W6 = ["The", "cat", "sat", "on", "the", "mat"], M6 = [[1], [.91, .09], [.76, .13, .12], [.68, .08, .14, .09], [.63, .08, .1, .11, .08], [.61, .04, .07, .09, .09, .09]];
const A = G(); sheet(200, 110, 720, 830, A); T(560, 210, "TEST", "lg bare", A); const qs = [["1.  7 × 8 =", "56"], ["2.  Capital of Japan:", "Tokyo"], ["3.  Opposite of hot:", "cold"], ["4.  12 + 30 =", "42"]].map(([a, b], i) => { const g = G(A); T(250, 350 + i * 130, a, "bare", g, "start"); g.a = T(870, 350 + i * 130, b, "bare red", g, "end"); return g; }), mk = T(560, 890, "4 / 4", "lg red bare", A);
const B = G(), br = row(W6, 560, 330, B, { h: 116, gap: 12 }), mat = br.all[5], cov = br.all.map((e) => put(tile(e.w + 10, 124, "", GOLD, B, "bare", { stroke: INK, "stroke-width": 5 }), e.X, e.Y)), rb = bot(B), arcs = br.all.map((a, i) => ln(arc(br.all[2].X, a.X, 270, 60 + 40 * Math.abs(i - 2)), RED, 10, B)), say = bubble(520, 560, 300, 130, B, "l"), sy = T(670, 645, "“mat”", "bare", B), eye = ln("", RED, 8, B, { "stroke-dasharray": "16 12" });
const D = G(), cx = (j) => 340 + j * 118, cy = (i) => 250 + i * 118, gr = W6.map((w, i) => { const g = G(D); T(260, cy(i) + 16, w, "sm", g, "end"); g.c = W6.map((_, j) => { const v = M6[i][j], q = G(g); box(cx(j) - 55, cy(i) - 55, 110, 110, j > i ? SOFT : CREAM, q, { rx: 8, stroke: j > i ? SOFT : INK, "stroke-width": 3 }); if (j <= i) { box(cx(j) - 55, cy(i) - 55, 110, 110, RED, q, { rx: 8, "fill-opacity": v }); const tx = T(cx(j), cy(i) + 13, (v * 100).toFixed(0) + "%", v > 0.7 ? "on" : "bare", q); tx.setAttribute("style", "font-size:36px"); } return q; }); return g; }), ch = W6.map((w, j) => T(cx(j), 165, w, "sm", D));
const S = G(), sc = [1.2, 0.4, 2.0, 0.9, 1.7, 0.3], sh = ["27%", "12%", "61%", "0%", "0%", "0%"], cols = W6.map((w, j) => { const x = 170 + j * 156, g = G(S); put(tile(136, 92, w, j === 2 ? GOLD : INK, g, j === 2 ? "bare" : "on"), x, 230); g.a = T(x, 440, fix(sc[j], 1), "", g); g.m = T(x, 440, "−∞", "lg blue", g); g.b = T(x, 800, sh[j], j > 2 ? "blue" : "red", g); g.r = box(x - 50, 740, 100, 0, RED, g, { rx: 6 }); return g; }); T(110, 340, "scores of “sat” (made up)", "sm q", S, "start"); const s2 = T(110, 545, "shares", "sm q", S, "start");
const E = G(), ex = [1, 2, 3, 4, 5].map((n, i) => { const g = G(E), y = 170 + i * 175, r = row(W6.slice(0, n + 1), 560, y, g, { h: 100, gap: 10, pad: 38 }); const dx = 130 - r.x0; r.all.forEach((e) => put(e, e.X + dx, y)); const z = r.all[n]; set(z.box, { fill: GOLD }); set(z.say, { class: "bare", text: "?" }); g.z = z.say; g.k = put(tile(z.w, 100, W6[n], RED, g), z.X + dx, y); return g; });
const H = G(), hr = row(["The", "cat", "sat", "on"], 440, 420, H, { h: 116 }), nx = put(tile(150, 116, "", SOFT, H, "bare", { stroke: GREY, "stroke-width": 5, "stroke-dasharray": "14 12" }), hr.x1 + 100, 420), hb = put(bot(H), 560, 800, 1.1), lks = hr.all.map((e) => { const g = put(G(H), e.X, 330, 0.8); ln("M-18 -10V-28A18 20 0 0 1 18 -28V-10", INK, 8, g); box(-28, -12, 56, 42, GOLD, g, { rx: 6, stroke: INK, "stroke-width": 4 }); return g; }), bk = ln(`M560 670C560 560 ${hr.all[1].X} 620 ${hr.all[1].X} 500`, BLUE, 10, H, { "stroke-dasharray": "20 14" }), bx = cross((560 + hr.all[1].X) / 2 - 10, 590, H, RED, 1.4);
const F2 = G(), two = [["BERT", 400, true], ["GPT", 830, false]].map(([n, y, b]) => { const g = G(F2); T(120, y - 210, n, "lg", g, "start"); const r = row(W6, 560, y, g, { h: 100, gap: 10 }); r.all.forEach((e, i) => { if (b ? i !== 2 : i < 2) ln(arc(r.all[2].X, e.X, y - 52, 50 + 32 * Math.abs(i - 2)), i < 2 ? RED : BLUE, 9, g); }); set(r.all[2].box, { fill: GOLD }); set(r.all[2].say, { class: "bare" }); return g; });
const Q = G(), qr = row(W6, 560, 520, Q, { h: 120, gap: 12 }); set(qr.all[2].box, { fill: GOLD }); set(qr.all[2].say, { class: "bare" }); const qa = [0, 1].map((i) => ln(arc(qr.all[2].X, qr.all[i].X, 458, 110 + 60 * (2 - i)), RED, 12, Q)), qc = [3, 4, 5].map((i) => put(tile(qr.all[i].w + 8, 126, "", GREY, Q), qr.all[i].X, 520));
lesson((t) => {
  op(A, show(0.1, "model-0.3")); qs.forEach((g, i) => { op(g, go(1 + i * 0.2, 0.3)); op(g.a, go(aft("open:answers", i * 0.2), 0.3)); }); op(mk, go("open:full-0.2"));
  op(B, show("model-0.1", "grid-0.3")); put(rb, 330, 790, 1.1); const c = go("cover-0.1"); rb.look(mix(0.9, 0.1, c), -0.9, t); set(eye, { d: `M420 740L${mat.X} 395` }); op(eye, show("model:see-0.2", "cover-0.2")); op(say, show("model:copy-0.3", "cover-0.2")); op(sy, show("model:copy-0.3", "cover-0.2")); br.all.forEach((e, i) => { op(e, go(aft("model", i * 0.12), 0.3)); if (i === 2) { const g = go("cover:each-0.1") > 0.5; set(e.box, { fill: g ? GOLD : INK }); set(e.say, { class: g ? "bare" : "on" }); } }); cov.forEach((e, i) => op(e, i === 5 ? show("model:guessing-0.2", "model:see-0.2") + go("cover:cover-0.1") : i > 2 ? go("cover:cover-0.1") : 0)); arcs.forEach((e, i) => op(e, i < 2 ? go("cover:before-0.2") : 0));
  const last = t > at("end-0.3"); op(D, last ? go("end-0.2") : show("grid-0.1", "how-0.3")); gr.forEach((g, i) => { op(g, last ? 1 : go(aft("grid:every", i * 0.18), 0.3)); g.c.forEach((q, j) => op(q, last || j <= i ? 1 : 0.35 + 0.65 * go("grid:covered-0.2"))); }); ch.forEach((e, j) => op(e, last ? 1 : go(aft("grid:column", j * 0.08), 0.3)));
  op(S, show("how-0.1", "many-0.3")); const m = go("how:minus-0.2"), v = go("how:share-0.2"); cols.forEach((g, j) => { op(g.a, j > 2 ? 1 - m : 1); op(g.m, j > 2 ? m : 0); op(g.b, v); const h = v * [135, 60, 305, 0, 0, 0][j] * 0.6; set(g.r, { y: 740 - h, height: h }); }); op(s2, v);
  op(E, show("many-0.1", "write-0.3")); ex.forEach((g, i) => { const a = ["many:after-0.2", "many:after#2-0.2", "many:so-0.3", "many:so-0.1", "many:so+0.1"][i]; op(g, go(aft("many", 0.3 + i * 0.15), 0.4)); const k = go(["many:cat-0.1", "many:sat-0.1", "many:so-0.2", "many:so+0.0", "many:so+0.2"][i], 0.3); op(g.k, k); op(g.z, 1 - Math.min(1, k * 4)); });
  op(H, show("write-0.1", "both-0.3")); hb.look(mix(0.8, -0.6, go("back-0.1")), -0.8, t); lks.forEach((g, i) => op(g, go(aft("back:cannot", i * 0.1), 0.3))); op(bk, go("back:change-0.3")); op(bx, go("back:change")); 
  op(F2, show("both-0.1", "quiz-0.4")); op(two[0], go("both")); op(two[1], go("both:writing-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); const a = go("answer-0.1"); qa.forEach((e) => op(e, a)); qc.forEach((e) => op(e, go("answer:covered-0.3")));
});""")
