"""Module B, How we got here: words and pictures of its five lessons."""
from kit import *

VAS = "Vaswani et al., Attention Is All You Need (2017): https://arxiv.org/abs/1706.03762"

script("B1-talking-machines", title="Talking machines before AI", yt="ELIZA: The 1966 Chatbot That Fooled People | ABC of LLMs B1",
 about="Computers were chatting with people in 1966. A program called ELIZA seemed to listen with great care, and some people opened their hearts to it. Look inside, and you find only a handful of rules.",
 learn=["Who built ELIZA, and when", "How a rule turns your words into a reply", "Why ELIZA understood nothing", "Why hand-written rules were not enough"],
 refs=["Joseph Weizenbaum, ELIZA, a Computer Program for the Study of Natural Language Communication (1966): https://doi.org/10.1145/365153.365168", "Joseph Weizenbaum, Computer Power and Human Reason (1976), a book on how people reacted to ELIZA"],
 tags=["ELIZA", "first chatbot", "history of AI", "Joseph Weizenbaum"],
 lines=[
 ("open", "Computers were talking long before ChatGPT. In 1966, Joseph Weizenbaum built a program called ELIZA.", .8, "1966"),
 ("chat", "You typed, I need some help. And ELIZA replied, What would it mean to you if you got some help?", 1),
 ("wow", "It felt like someone was listening with great care. Some people opened their hearts to it.", .8),
 ("trick", "But look inside, and you find only rules. Find the words, I need. Keep what comes after them. Put that into a ready-made sentence.", 1, "Look inside"),
 ("apply", "So, I need a holiday, becomes, What would it mean to you if you got a holiday?", 1),
 ("none", "And when no rule matched, it had a few polite lines ready. Such as, please go on.", .9),
 ("rules", "For decades, many talking programs worked this way. People wrote every rule by hand.", .8, "Why rules were not enough"),
 ("limit", "But there are far too many ways to say the same thing. Nobody can write a rule for each one.", 1),
 ("quiz", "Your turn. You type, I need a new bicycle. What does ELIZA say?", 4.5, "Your turn"),
 ("answer", "What would it mean to you if you got a new bicycle? You just ran the program in your head.", 1),
 ("end", "The first chatbots followed rules. They did not learn.", 1)])

script("B2-counting-words", title="Counting words", yt="How Your Phone Guesses the Next Word (N-grams) | ABC of LLMs B2",
 about="The oldest way to guess the next word is to count. We take Alice in Wonderland, count what follows each word, and build the smallest language model there is. Then we let it write, and see why it was not enough.",
 learn=["How counting can predict the next word", "What an n-gram model is", "Real counts from Alice in Wonderland", "Why looking back only a few words fails"],
 refs=["Lewis Carroll, Alice's Adventures in Wonderland, the text we counted: https://www.gutenberg.org/ebooks/11", "Claude Shannon, A Mathematical Theory of Communication (1948), which writes text this way: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x", "Jurafsky and Martin, Speech and Language Processing, chapter on n-gram language models (free): https://web.stanford.edu/~jurafsky/slp3/"],
 tags=["n-gram", "predictive text", "bigram model", "Alice in Wonderland", "language model"],
 lines=[
 ("phone", "Your phone guesses your next word. How can a machine do that? The oldest trick is to count.", .8, "Guess by counting"),
 ("book", "Take one book, Alice in Wonderland. It has about twenty seven thousand words.", .8),
 ("count", "Find every the, and write down the word that comes next. Queen, sixty five times. King, sixty. Gryphon, fifty three.", 1.1, "What comes after the?"),
 ("white", "Now look at the word white. It comes thirty times. And twenty two times, the next word is rabbit.", .9),
 ("guess", "So after white, guess rabbit. This is a tiny language model. It is called an n-gram model.", .9),
 ("chain", "Now let it write a whole line by itself.", 3.6, "Let it write"),
 ("odd", "It sounds a bit like English, but it means nothing.", .7),
 ("why", "It looks back at one word only. It has already forgotten how the sentence began.", .9),
 ("more", "Looking back three or four words helps. But most longer phrases were never written before. Then there is nothing to count.", 1),
 ("quiz", "Your turn. In this book, the word mock comes fifty six times. What follows it?", 4.5, "Your turn"),
 ("answer", "Turtle, every single time. The Mock Turtle is one of the characters.", 1),
 ("end", "Count what came next before, and guess it again.", 1)])

script("B3-learn-from-examples", title="Machines that learn from examples", yt="How Machines Learn From Examples, Explained Visually | ABC of LLMs B3",
 about="Is a comment kind or angry? Instead of writing rules, we show a machine many examples and let it find the pattern. Watch a line move, mistake by mistake, until it works. That is the idea behind every neural network.",
 learn=["Why rules break so easily", "What it means to train on examples", "How mistakes move the machine", "How this leads to neural networks and LLMs"],
 refs=["Frank Rosenblatt, The Perceptron (1958): https://doi.org/10.1037/h0042519", "LeCun, Bengio and Hinton, Deep Learning, Nature (2015): https://doi.org/10.1038/nature14539", "Google, Machine Learning Crash Course (free): https://developers.google.com/machine-learning/crash-course"],
 tags=["machine learning explained", "neural network", "training data", "learning from examples"],
 lines=[
 ("open", "Is this comment kind, or angry? You know at once. How could a computer know?", .9, "Kind or angry?"),
 ("rule", "First idea. Write a rule. If it says good, it is kind. Then someone writes, not good at all.", 1),
 ("flip", "Second idea. Show the machine many comments, each with the right answer. Let it find the pattern.", .9, "Learn from examples"),
 ("plot", "Each dot is one comment. Further right means more warm words. Further up means more harsh words. Blue ones are kind, red ones are angry.", 1),
 ("start", "The machine draws a line to split them. The first line is bad.", .7),
 ("learn", "Every mistake pushes the line a little. Then it tries again, and again. Nobody tells it where the line belongs.", 1.6),
 ("fresh", "Now comes a new comment. It lands on the kind side. So the machine says, kind.", 1),
 ("net", "A neural network does this with a huge number of small parts. It can find patterns far more twisted than a line.", 1, "From a line to an LLM"),
 ("llm", "An LLM is a neural network too. Its examples come from text, and the right answer is always the next word.", 1),
 ("quiz", "Your turn. All its examples were about films. Now it gets a comment about a restaurant. Will it do as well?", 4.5, "Your turn"),
 ("answer", "Maybe not. It only knows what its examples showed it. Something new can trip it up.", 1),
 ("end", "Do not write the rules. Show the examples.", 1)])

script("B4-the-transformer", title="2017: the transformer", yt="The 2017 Idea Behind ChatGPT: The Transformer | ABC of LLMs B4",
 about="In 2017, eight researchers at Google published a paper with a bold name: Attention Is All You Need. Its design, the transformer, lets words look at each other. Nearly every large language model still uses it.",
 learn=["Why older networks forgot the start of a sentence", "What attention does, in one example", "Why transformers train so much faster", "Where the transformer is used today"],
 refs=[VAS, "Levesque, Davis and Morgenstern, The Winograd Schema Challenge, the source of the trophy puzzle (2012): https://cdn.aaai.org/ocs/4492/4492-21843-1-PB.pdf", "Jay Alammar, The Illustrated Transformer: https://jalammar.github.io/illustrated-transformer/"],
 tags=["transformer", "attention is all you need", "how ChatGPT works", "attention mechanism"],
 lines=[
 ("open", "The trophy does not fit in the bag, because it is too big. What is too big?", 1.3, "What is it?"),
 ("you", "The trophy. You looked back through the sentence, and joined it to the right word.", 1),
 ("before", "Older networks read one word after another. By the end of a long text, the beginning had faded.", 1, "Before 2017"),
 ("paper", "In 2017, eight researchers at Google published a paper. Attention is all you need. Their design is called the transformer.", 1, "The transformer"),
 ("look", "In a transformer, words look at each other directly. Each word finds out which others matter to it. So it can look straight at trophy.", 1.2),
 ("fast", "And there is a second gift. Words need not wait in line. Many small calculators can work at the same time, so training is much faster.", 1.2),
 ("use", "It was built to translate. Soon it was writing stories and code. Nearly every large language model today is built on it.", 1, "Where it is today"),
 ("quiz", "Your turn. Change one word. The trophy does not fit in the bag, because it is too small. What is too small?", 4.5, "Your turn"),
 ("answer", "The bag. One small change, and it now points to another word.", 1),
 ("end", "The big idea of 2017: let the words look at each other.", 1)])

script("B5-gpt-1-to-today", title="From GPT-1 to today", yt="From GPT-1 to Today: How AI Grew So Fast | ABC of LLMs B5",
 about="In June 2018, GPT-1 was a small dot. Two years later, GPT-3 was about 1,500 times bigger. See the sizes side by side, the day ChatGPT opened the door to everyone, and what has changed since.",
 learn=["How fast the GPT models grew, drawn to scale", "What was new about ChatGPT", "What models learned to do after 2022", "Why size is no longer the whole story"],
 refs=["OpenAI, Improving Language Understanding by Generative Pre-Training, GPT-1 (2018): https://openai.com/index/language-unsupervised/", "Radford et al., Language Models are Unsupervised Multitask Learners, GPT-2 (2019): https://openai.com/index/better-language-models/", "Brown et al., Language Models are Few-Shot Learners, GPT-3 (2020): https://arxiv.org/abs/2005.14165", "OpenAI, Introducing ChatGPT (30 November 2022): https://openai.com/index/chatgpt/", "OpenAI, GPT-4 Technical Report, which reads pictures and gives no size (2023): https://arxiv.org/abs/2303.08774", "OpenAI, Learning to Reason with LLMs (2024): https://openai.com/index/learning-to-reason-with-llms/"],
 tags=["history of ChatGPT", "GPT-1", "GPT-3", "timeline of AI"],
 lines=[
 ("one", "June 2018. OpenAI makes GPT-1. It holds 117 million numbers. Let us draw it as a small dot.", 1, "Small beginnings"),
 ("two", "2019. GPT-2 has one and a half billion.", 1),
 ("three", "2020. GPT-3 has 175 billion. Show it a few examples, and it can do tasks that it was not trained for.", 1.3),
 ("chat", "Then, at the end of November 2022, comes ChatGPT. A model trained to be helpful, in a simple chat window. Now anyone can use one.", 1, "ChatGPT opens the door"),
 ("race", "Others join in. Claude, Gemini, Llama, DeepSeek, Qwen, and many more.", 1),
 ("new", "And the models learn new things. To look at pictures. To work through a hard problem in steps. To use tools and finish longer jobs.", 1, "New abilities"),
 ("size", "Are they still growing? Many companies no longer say how big their models are. And better training can matter as much as size.", 1),
 ("quiz", "Your turn. How many times bigger was GPT-3 than GPT-1? Ten, one hundred, or more than a thousand?", 4.5, "Your turn"),
 ("answer", "More than a thousand. About fifteen hundred times bigger, in only two years.", 1),
 ("end", "First they grew. Then they became helpful. Now they use tools.", 1)])

# ---------------------------------------------------------------- B1
page("B1-talking-machines", "Talking machines before AI", "chat-0.3",
 d(330,"big","1966","chat","trick-0.3") + d(540,"say","ELIZA, by Joseph Weizenbaum","chat","trick-0.3")
 + d(330,"say","1. find “I need”","trick","none-0.3") + d(430,"say","2. keep the rest","trick:keep","none-0.3") + d(530,"say","3. fill the gap","trick:put","none-0.3") + d(680,"mid q","no understanding needed","apply:would","none-0.3")
 + d(330,"say","no rule fits?<br>a polite line","none","rules-0.3") + d(330,"say","rules, written by hand","rules","limit-0.3") + d(330,"say red","too many ways to say it","limit","quiz-0.4"),
 [(400,"say","“I need a new bicycle.”"), (490,"say","What does ELIZA say?")], [(640,"say red","… if you got a new bicycle?","answer")],
 "The first chatbots followed rules. They did not learn.", "B2 Counting words", KIT + r"""
// An old screen that shows typed lines.
const screen = (p) => { const g = G(p); box(110, 130, 900, 640, "#b9b2a2", g, { rx: 44 }); box(160, 180, 800, 540, INK, g, { rx: 26 }); box(460, 770, 200, 70, "#a39c8c", g); box(300, 838, 520, 40, "#b9b2a2", g, { rx: 14 }); return g; };
const mono = (y, p, fill) => add("text", { x: 205, y, class: "mono", "xml:space": "preserve", style: `fill:${fill};font-size:46px` }, p);
const say = (els, lines, k) => { let n = Math.floor(k * lines.join("").length); els.forEach((e, i) => { set(e, { text: lines[i].slice(0, Math.max(0, n)) }); n -= lines[i].length; }); };
const A = G(); screen(A); const you = ["> I need some help."], her = ["WHAT WOULD IT MEAN", "TO YOU IF YOU GOT", "SOME HELP?"], ye = [mono(280, A, "#e2a413")], he = [390, 460, 530].map((y) => mono(y, A, CREAM)), cur = box(205, 600, 26, 44, CREAM, A), hi = mono(280, A, CREAM), fan = [0, 1, 2].map((i) => put(man([RED, BLUE, GREEN][i], A), 330 + i * 230, 950, 0.62)), hearts = [0, 1, 2].map(() => add("path", { d: "M0 26C-48 -8 -30 -42 0 -18C30 -42 48 -8 0 26Z", fill: RED }, A));
// The rule at work: what follows "I need" drops into the ready-made sentence.
const B = G(), things = ["some help", "a holiday", "a new bicycle"], top1 = put(tile(260, 120, "I need", RED, B), 260, 260), key = G(B), mv = things.map((s) => tile(s.length * 25 + 80, 120, s, BLUE, B)), gap = add("rect", { x: 330, y: 760, width: 460, height: 140, rx: 18, fill: "none", stroke: BLUE, "stroke-width": 7, "stroke-dasharray": "16 13" }, B), tmpl = [T(560, 600, "What would it mean to you", "", B), T(560, 690, "if you got", "", B), T(830, 850, "?", "lg", B)], hat = [T(260, 160, "find", "red sm", B), T(640, 160, "keep", "blue sm", B), T(560, 510, "the ready-made sentence", "q sm", B)], down = add("path", { d: arrow(560, 350, 560, 450, 18), fill: GOLD }, B);
const N = G(); screen(N); const n1 = [mono(300, N, "#e2a413")], n1t = ["> The sky looks green."], n2 = [mono(440, N, CREAM)], n2t = ["PLEASE GO ON."];
const S = G(), cards = Array.from({ length: 12 }, (_, i) => { const g = G(S); sheet(-190, -75, 380, 150, g); T(-160, -10, "if: " + ["I need …", "I am …", "my mother …", "I feel …", "you are …", "I want …", "always", "I dreamed …", "because", "perhaps", "yes", "no"][i], "sm bare", g, "start"); T(-160, 48, "say: …", "sm bare q", g, "start"); return g; }), wr = put(man(INK, S), 145, 880, 0.7);
const W = G(), ways = [["Help me!", 280, 220], ["I’m stuck.", 790, 200], ["Can someone help?", 370, 420], ["I could use a hand", 720, 610], ["Any ideas?", 260, 640], ["What do I do now?", 420, 850], ["SOS", 890, 420], ["Lost again…", 860, 830]].map(([s, x, y], i) => { const g = tile(s.length * 24 + 70, 110, s, [BLUE, INK, GREEN][i % 3], W, "on", { rx: 55 }); g.at = [x, y]; return g; });
lesson((t) => {
  const end = t > at("end-0.3"); op(A, end ? go("end-0.2") : show(0.1, "trick-0.3")); say([hi], ["HELLO. I AM ELIZA."], t < at("chat-0.2") ? clamp((t - 0.5) / 1.6) : 0); say(ye, you, line("chat", 1.8)); say(he, her, line("chat:what", 3)); op(cur, t % 1 < 0.55 ? 1 : 0); set(cur, { x: 205, y: t < at("chat") ? 320 : t < at("chat:what") ? 340 : 580 });
  fan.forEach((g, i) => op(g, end ? 1 : go(`wow+${i * 0.25}`))); hearts.forEach((h, i) => { const k = ((t + i * 0.7) % 2.2) / 2.2; put(h, 330 + i * 230 + 60, 890 - 60 * k, 0.8); op(h, end ? 0 : go("wow:hearts") * (1 - k)); });
  const q = t > at("quiz-0.2"), bo = q ? show("quiz-0.1", "end-0.4") : show("trick-0.1", "none-0.3"); op(B, bo); const cut = q ? go("quiz:i-0.2") : 1; op(top1, q ? go("quiz:i-0.2") : go("trick")); const w1 = q ? go("answer:if", 0.9) : t < at("apply") ? go("trick:put", 0.9) : go("apply:becomes", 0.9), which = q ? 2 : t < at("apply-0.1") ? 0 : 1;
  mv.forEach((g, i) => { op(g, i === which ? (q ? go("quiz:a", 0.3) : which ? go("apply:holiday", 0.3) : 1) : 0); put(g, mix(640, 560, w1), mix(260, 830, w1)); }); op(hat[0], q ? 0 : go("trick:find")); op(hat[1], q ? 0 : go("trick:keep")); const tm = q ? 1 : go("trick:put-0.3"); [gap, down, hat[2], ...tmpl].forEach((e) => op(e, tm)); op(top1.box, q || t > at("trick:find") ? 1 : 0.6);
  op(N, show("none-0.1", "rules-0.3")); say(n1, n1t, line("none+0.3", 1.2)); say(n2, n2t, line("none:please", 1));
  op(S, show("rules-0.1", "limit-0.3")); cards.forEach((g, i) => { const k = go(`rules+${(i * 0.32).toFixed(2)}`, 0.5); put(g, mix(200, 420 + (i % 2) * 410, k) , mix(800, 180 + Math.floor(i / 2) * 145, k), k, 0); op(g, k); });
  op(W, show("limit-0.1", "quiz-0.4")); ways.forEach((g, i) => { const k = go(`limit:many+${(i * 0.3 - 0.4).toFixed(2)}`.replace("+-", "-"), 0.4); put(g, g.at[0], g.at[1] + 7 * Math.sin(t * 1.5 + i * 2), k); op(g, k); });
});""")

# ---------------------------------------------------------------- B2
page("B2-counting-words", "Counting words", "book-0.3",
 d(330,"say","one book","book","count-0.3") + d(430,"say","27,000 words","book:twenty","count-0.3") + d(330,"say","what comes after <span class='red'>the</span>?","count","white-0.3") + d(530,"mid q","1,643 times in the book","count:write","white-0.3")
 + d(330,"say","after <span class='red'>white</span>:","white","chain-0.3") + d(430,"eq","rabbit, 22 of 30","white:rabbit-0.3","chain-0.3","font-size:82px") + d(590,"say","an n-gram model","guess:n-gram-0.5","chain-0.3")
 + d(330,"say","It writes","chain","why-0.3") + d(430,"say","… but means nothing","odd:means","why-0.3") + d(330,"say","It sees one word back","why","more-0.3") + d(330,"say","longer phrases:<br>nothing to count","more","quiz-0.4"),
 [(400,"say","after <span class='red'>mock</span>:"), (490,"say","56 times. What follows?")], [(640,"eq red","turtle, 56 of 56","answer")],
 "Count what came next, and guess it again", "B3 Machines that learn from examples", KIT + r"""
const A = G(); box(330, 110, 460, 860, INK, A, { rx: 60 }); box(355, 175, 410, 720, CREAM, A, { rx: 22 }); box(420, 250, 320, 90, BLUE, A, { rx: 40 }); const typedT = T(580, 312, "", "on", A), sug = ["later", "soon", "there"].map((s, i) => { const g = put(tile(124, 84, s, SOFT, A, "bare sm"), 424 + i * 136, 545); return g; }); for (let r = 0; r < 4; r++) for (let i = 0; i < 9 - r; i++) box(374 + i * 42 + r * 21, 610 + r * 62, 35, 50, PALE, A, { rx: 7 }); const count1 = ["34", "21", "9"];
const B = G(); const bk = put(book(420, 640, RED, B), 560, 880), t1 = T(560, 480, "Alice in", "lg on", B), t2 = T(560, 575, "Wonderland", "lg on", B), t3 = T(560, 680, "1865", "on", B);
const rowsC = [["queen", 65], ["king", 60], ["gryphon", 53], ["hatter", 51], ["duchess", 38], ["dormouse", 34]], Cc = G(), the = put(tile(200, 120, "the", RED, Cc), 230, 190), q1 = put(tile(120, 120, "?", GOLD, Cc, "bare"), 415, 190), cb = rowsC.map(([w, v], i) => { const y = 350 + i * 108, g = G(Cc); T(330, y + 17, w, "", g, "end"); g.r = box(360, y - 34, 0, 68, i ? BLUE : INK, g, { rx: 8 }); g.n = T(0, y + 17, "", "q sm", g, "start"); g.v = v; return g; });
const D = G(), wt = put(tile(230, 120, "white", RED, D), 250, 190), wr = put(tile(250, 120, "rabbit", INK, D), 530, 190), dots = Array.from({ length: 30 }, (_, i) => dot(190 + (i % 6) * 145, 390 + Math.floor(i / 6) * 118, 42, GREY, D)), key = [["rabbit 22", INK, 190], ["kid 5", GOLD, 480], ["other 3", GREY, 690]].map(([s, c, x]) => { const g = G(D); dot(x, 990, 20, c, g); T(x + 36, 1006, s, "sm", g, "start"); return g; });
const E = G(); sheet(120, 200, 880, 560, E); const story = ["Alice she had come", "the mock turtle", "persisted the king’s crown", "on a large pool"], st = para(180, 325, story, "lg bare", E, "start", 118); st.forEach((e) => { e.style.fontSize = "74px"; }); const shade = [0, 1, 2, 3].map((i) => box(135, 245 + i * 118, i < 3 ? 850 : 300, 112, CREAM, E)), eye = add("rect", { x: 446, y: 612, width: 160, height: 100, rx: 14, fill: "none", stroke: RED, "stroke-width": 9 }, E), ev = T(523, 850, "it sees only this word", "red", E);
const F = G(), ph = [["the white rabbit", 21], ["the white rabbit read", 2], ["the white rabbit smiled", 0]].map(([s, n], i) => { const g = G(F), y = 230 + i * 240; box(105, y, 910, 170, CREAM, g, { rx: 22, stroke: PALE, "stroke-width": 5 }); T(150, y + 102, s, "bare", g, "start"); T(880, y + 112, n, "lg bare " + (n ? "blue" : "red"), g); T(560, y + 102, "", "", g); return g; }), fh = T(970, 175, "times in the book", "q sm", F, "end");
const Q = G(), qm = [put(tile(240, 130, "mock", RED, Q), 400, 330), put(tile(260, 130, "?", GOLD, Q, "bare"), 680, 330)], tur = G(Q); add("path", { d: "M-190 60Q-180 -110 0 -115Q180 -110 190 60Z", fill: GREEN }, tur); ln("M-100 50L-60 -60L60 -60L100 50M-60 -60L-90 -100M60 -60L90 -100", CREAM, 7, tur); box(-190, 56, 380, 26, "#2d5a38", tur, { rx: 13 }); dot(235, 10, 52, "#6fa06f", tur); dot(252, -4, 8, INK, tur); for (const x of [-120, 120]) box(x - 30, 78, 60, 60, "#6fa06f", tur, { rx: 20 });
lesson((t) => {
  op(A, show(0.1, "book-0.3")); set(typedT, { text: "See you …" }); sug.forEach((g, i) => { op(g, go(`open`.length ? "phone:guesses" : 0)); const k = i === 1 ? show("phone:next", "phone.end+0.4") : 0; set(g.box, { fill: k > 0.5 ? GOLD : SOFT }); });
  op(B, show("book-0.1", "count-0.3")); op(t1, go("book:alice")); op(t2, go("book:wonderland-0.2")); op(t3, go("book:wonderland"));
  op(Cc, show("count-0.1", "white-0.3")); op(q1, go("count:comes-0.4")); const wn = ["count:queen", "count:king", "count:gryphon", "count:three+0.3", "count:three+0.6", "count:three+0.9"]; cb.forEach((g, i) => { const k = go(wn[i], 0.6), w = 8.6 * g.v * k; op(g, k); set(g.r, { width: w }); set(g.n, { x: 380 + w, text: Math.round(g.v * k) }); });
  op(D, show("white-0.1", "chain-0.3")); const c = line("white:twenty-0.4", 1.6) * 30; dots.forEach((e, i) => { op(e, clamp((t - at("white:thirty-0.5")) * 12 - i * 0.3)); set(e, { fill: i < c && i < 22 ? INK : i < c && i < 27 ? GOLD : GREY }); }); key.forEach((g, i) => op(g, go(`white:rabbit+${i * 0.3}`))); op(wr, go("guess:rabbit")); put(wt, 250, 190);
  op(E, show("chain-0.1", "more-0.3")); typed(st, story, count(story) * line("chain:line", 4.4)); const b = go("why:one", 0.5); shade.forEach((e) => op(e, 0.82 * b)); op(eye, b); op(ev, b); if (b > 0.5) { }
  op(F, show("more-0.1", "quiz-0.4")); op(fh, go("more:three")); ph.forEach((g, i) => op(g, go(["more", "more:helps", "more:never"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); qm.forEach((g, i) => op(g, go(["quiz", "quiz:what-0.2"][i]))); const s = go("answer", 0.5); set(qm[1].say, { text: s > 0.3 ? "turtle" : "?" }); put(tur, mix(300, 560, go("answer", 2.5)), 720, 1.25); op(tur, s);
  if (t > at("end-0.3")) { op(D, go("end-0.2")); }
});""")

# ---------------------------------------------------------------- B3
page("B3-learn-from-examples", "Machines that learn from examples", "rule-0.3",
 d(330,"say","Idea 1: a rule","rule","flip-0.3") + d(480,"mid","if it says “good”,<br>then it is kind","rule:if-0.2","flip-0.3") + d(330,"say","Idea 2: examples","flip","plot-0.3")
 + d(330,"say","one dot, one comment","plot","start-0.3") + d(450,"mid","<span class='blue'>blue: kind</span><br><span class='red'>red: angry</span>","plot:blue-0.2","start-0.3") + d(330,"say","a first, bad line","start","learn-0.3") + d(330,"say","every mistake moves it","learn","fresh-0.3") + d(330,"say","a new comment:","fresh","net-0.3") + d(430,"eq blue","kind","fresh:says","net-0.3")
 + d(330,"say","many small parts, twisted patterns","net","llm-0.3") + d(330,"say","The answer is always the next word","llm","quiz-0.4"),
 [(400,"say","trained on films,"), (490,"say","tested on food?")], [(640,"eq red","maybe not","answer")],
 "Do not write the rules. Show the examples.", "B4 2017: the transformer", KIT + r"""
const card = (p, s, w = 620) => { const g = G(p); sheet(-w / 2, -70, w, 140, g); g.say = T(0, 17, s, "bare", g); return g; };
const A = G(), c1 = put(card(A, "Best film I have ever seen!", 740), 560, 230), c2 = put(card(A, "What a waste of two hours.", 740), 560, 500), l1 = put(tile(190, 90, "kind", BLUE, A), 560, 360), l2 = put(tile(190, 90, "angry", RED, A), 560, 630), pc = put(bot(A), 560, 880, 0.9), qm = [T(400, 880, "?", "lg", A), T(720, 880, "?", "lg", A)];
const B = G(), d1 = put(card(B, "So good!", 420), 330, 300), d2 = put(card(B, "Not good at all.", 480), 350, 560), r1 = put(tile(190, 90, "kind", BLUE, B), 800, 300), r2 = put(tile(190, 90, "kind", BLUE, B), 800, 560), a1 = add("path", { d: arrow(560, 300, 690, 300, 14), fill: GOLD }, B), a2 = add("path", { d: arrow(608, 560, 690, 560, 14), fill: GOLD }, B), ok = tick(950, 300, B, GREEN, 1.3), no = cross(950, 560, B, RED, 1.4);
const F = G(), pile = [["Loved it", 1], ["So boring", 0], ["What a joy", 1], ["Awful", 0], ["Made me smile", 1], ["I want my money back", 0]].map(([s, k], i) => { const g = G(F); sheet(-230, -52, 460, 104, g); set(T(0, 16, s, "bare sm", g), {}); box(-230, -52, 24, 104, k ? BLUE : RED, g); return g; }), fb = put(bot(F), 860, 540, 1.3);
// Dots, and a line found by gradient descent on the logistic loss.
const P = G(), U = rng(11), Z = gauss(U), pts = Array.from({ length: 28 }, (_, i) => { const k = i % 2; return [clamp((k ? 0.68 : 0.33) + 0.12 * Z()) * 0.94 + 0.03, clamp((k ? 0.3 : 0.68) + 0.12 * Z()) * 0.94 + 0.03, k]; }), X = (x) => 130 + 860 * x, Y = (y) => 900 - 780 * y;
ln("M130 100V900H1010", INK, 6, P); T(1000, 975, "more warm words →", "sm q", P, "end"); const yt = T(0, 0, "more harsh words →", "sm q", P, "end"); yt.setAttribute("transform", "translate(95 110) rotate(-90)");
const half = add("path", { fill: BLUE, "fill-opacity": 0.09 }, P), sep = ln("", INK, 9, P), dt = pts.map(([x, y, k]) => dot(X(x), Y(y), 19, k ? BLUE : RED, P)), rg = pts.map(([x, y]) => dot(X(x), Y(y), 31, "none", P, { stroke: GOLD, "stroke-width": 7 })), nw = dot(0, 0, 26, GOLD, P, { stroke: INK, "stroke-width": 6 });
let w = [-1.4, -3.2, 2.6]; const snaps = [w]; for (let s = 0; s < 260; s++) { const gr = [0, 0, 0]; for (const [x, y, k] of pts) { const p = 1 / (1 + Math.exp(-(w[0] * x + w[1] * y + w[2]))), e = p - k; gr[0] += e * x; gr[1] += e * y; gr[2] += e; } w = w.map((v, i) => v - (1.6 * gr[i]) / pts.length * 4); snaps.push(w); }
const clipHalf = (w) => { const c = [[0, 0], [1.02, 0], [1.02, 1], [0, 1]], f = ([x, y]) => w[0] * x + w[1] * y + w[2], out = [], cut = []; c.forEach((a, i) => { const b = c[(i + 1) % 4], fa = f(a), fb = f(b); if (fa >= 0) out.push(a); if (fa * fb < 0) { const u = fa / (fa - fb), m = [a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1])]; out.push(m); cut.push(m); } }); const s = (q) => q.map(([x, y]) => `${X(x).toFixed(1)} ${Y(y).toFixed(1)}`).join("L"); return [out.length ? "M" + s(out) + "Z" : "", cut.length > 1 ? "M" + s(cut) : ""]; };
// A small network and a twisted border.
const N = G(), lay = [2, 5, 5, 1], np = lay.map((n, i) => Array.from({ length: n }, (_, j) => [170 + i * 155, 540 + (j - (n - 1) / 2) * 130])), wires = []; for (let i = 0; i < 3; i++) for (const a of np[i]) for (const b of np[i + 1]) wires.push([i, ln(`M${a}L${b}`, GREY, 4, N)]); const nodes = np.flatMap((l, i) => l.map(([x, y]) => [i, dot(x, y, 30, [INK, BLUE, BLUE, RED][i], N)]));
const tw = G(N); box(720, 320, 300, 440, CREAM, tw, { rx: 14, stroke: INK, "stroke-width": 5 }); add("path", { d: "M720 640Q800 560 780 480Q760 380 860 400Q960 420 930 520Q905 620 1020 600V746Q1020 760 1006 760H734Q720 760 720 746Z", fill: BLUE, "fill-opacity": 0.25 }, tw); ln("M720 640Q800 560 780 480Q760 380 860 400Q960 420 930 520Q905 620 1020 600", INK, 7, tw); [[770, 690, 1], [850, 480, 1], [860, 640, 1], [960, 690, 1], [880, 560, 1], [750, 400, 0], [830, 350, 0], [980, 400, 0], [985, 520, 0], [750, 540, 0]].forEach(([x, y, k]) => dot(x, y, 14, k ? BLUE : RED, tw));
const E = G(), ex = [["The cat sat on the", "edge"], ["Twinkle, twinkle, little", "star"], ["Once upon a", "time"], ["See you", "soon"]].map(([s, a], i) => { const g = G(E), y = 210 + i * 200; box(105, y, 910, 150, CREAM, g, { rx: 22, stroke: PALE, "stroke-width": 5 }); T(150, y + 92, s + " …", "bare", g, "start"); g.a = put(tile(190, 96, a, RED, g), 895, y + 75); return g; });
const Q = G(), film = G(Q); box(-170, -120, 340, 240, INK, film, { rx: 16 }); for (let i = 0; i < 6; i++) for (const y of [-104, 76]) box(-152 + i * 54, y, 34, 28, CREAM, film, { rx: 5 }); add("path", { d: "M-30 -45L50 0L-30 45Z", fill: GOLD }, film); T(0, 200, "examples: films", "", film); put(film, 330, 480); const plate = G(Q); dot(0, 0, 135, CREAM, plate, { stroke: INK, "stroke-width": 8 }); dot(0, 0, 85, SOFT, plate); ln("M-185 -110V120M-205 -110V-40H-165V-110", INK, 9, plate); ln("M185 120V-110Q150 -60 185 0", INK, 9, plate); T(0, 200, "now: a restaurant", "", plate); put(plate, 790, 480);
lesson((t) => {
  op(A, show(0.1, "rule-0.3")); op(l1, go("open:kind")); op(l2, go("open:angry")); op(pc, go("open:how")); qm.forEach((e) => op(e, go("open:computer")));
  op(B, show("rule-0.1", "flip-0.3")); op(d1, go("rule:good-0.3")); [a1, r1, ok].forEach((e, i) => op(e, go(`rule:kind+${i * 0.2}`, 0.3))); op(d2, go("rule:not-0.3")); op(a2, go("rule:all+0.1", 0.3)); op(r2, go("rule:all+0.3", 0.3)); op(no, go("rule:all+0.8", 0.3));
  op(F, show("flip-0.1", "plot-0.3")); pile.forEach((g, i) => { const k = clamp((t - at("flip:show") - i * 0.75) / 0.9), e = k * k * (3 - 2 * k); put(g, mix(340, 800, e), mix(220 + i * 125, 620, e), 1 - 0.85 * e); op(g, k >= 1 ? 0 : 1); }); fb.look(-0.9, 0, t);
  op(P, show("plot-0.1", "net-0.3")); const m = t < at("learn") ? 0 : 260 * line("learn:pushes", at("learn.end") - at("learn:pushes") + 0.6) ** 2, i0 = Math.floor(m), W = snaps[i0].map((v, i) => mix(v, (snaps[i0 + 1] || snaps[i0])[i], m - i0)), [h, l] = clipHalf(W), lo = go("start:draws"); set(half, { d: h || "M0 0", o: lo }); set(sep, { d: l || "M0 0", o: lo });
  dt.forEach((e, i) => op(e, clamp((t - at("plot:dot")) * 8 - i * 0.35))); rg.forEach((e, i) => { const [x, y, k] = pts[i]; op(e, (W[0] * x + W[1] * y + W[2] > 0 ? 1 : 0) !== k ? go("start:bad-0.2") * (t > at("fresh") ? 0 : 1) : 0); }); const f = go("fresh:lands-0.5", 0.7); set(nw, { cx: X(0.82), cy: mix(60, Y(0.42), f), o: show("fresh:new", "net-0.3") });
  op(N, show("net-0.1", "llm-0.3")); const ph = (t * 1.1) % 4; wires.forEach(([i, e]) => set(e, { stroke: Math.abs(ph - i - 0.5) < 0.5 ? GOLD : GREY, "stroke-width": Math.abs(ph - i - 0.5) < 0.5 ? 6 : 3 })); op(tw, go("net:patterns-0.3"));
  op(E, show("llm-0.1", "quiz-0.4")); ex.forEach((g, i) => { op(g, go(`llm+${(i * 0.5).toFixed(2)}`)); op(g.a, go(`llm:next+${(i * 0.25).toFixed(2)}`, 0.3)); });
  op(Q, show("quiz-0.1", "end-0.4")); op(film, go("quiz:films-0.3")); op(plate, go("quiz:restaurant-0.4"));
  if (t > at("end-0.3")) { op(P, go("end-0.2")); }
});""")

# ---------------------------------------------------------------- B4
page("B4-the-transformer", "2017: the transformer", "you-0.3",
 d(330,"say","You looked back","you","before-0.3") + d(330,"say","before 2017: one word after another","before","paper-0.3") + d(290,"big","2017","paper","look-0.3") + d(500,"say","“Attention Is All You Need”","paper:attention-0.2","look-0.3") + d(720,"say red","the transformer","paper:transformer-0.5","look-0.3")
 + d(330,"say","words look at each other","look","fast-0.3") + d(560,"mid q","line widths drawn by hand to show the idea","look:each","fast-0.3") + d(330,"say","no waiting in line","fast","use-0.3") + d(430,"say red","much faster training","fast:faster-0.6","use-0.3") + d(330,"say","one design, many uses","use","use:nearly-0.3") + d(330,"say","in nearly every LLM today","use:nearly","quiz-0.4"),
 [(400,"say","“… because it is too small.”")], [(640,"eq red","the bag","answer")],
 "Let the words look at each other", "B5 From GPT-1 to today", KIT + r"""
// The sentence, word by word, in three rows.
const A = G(), rows = [["The", "trophy", "does", "not"], ["fit", "in", "the", "bag,"], ["because", "it", "is", "too", "big."]], webs = G(A), arc = ln("", RED, 16, A), arc2 = ln("", BLUE, 16, A), ws = rows.flatMap((r, j) => { const wd = r.map((s) => s.length * 31 + 50), sum = wd.reduce((a, b) => a + b, 0) + (r.length - 1) * 18; let x = 560 - sum / 2; return r.map((s, i) => { const g = tile(wd[i], 120, s, CREAM, A, "bare", { stroke: INK, "stroke-width": 5 }); g.say.style.fontSize = "66px"; g.at = [x + wd[i] / 2, 250 + j * 290]; put(g, ...g.at); x += wd[i] + 18; g.w = s; return g; }); }), IT = 9, TR = 1, BAG = 7, start = ["the", "trophy", "does", "not", "fit", "in", "the#2", "bag", "because", "it", "is", "too", "big"];
const from = [ws[IT].at[0], ws[IT].at[1] - 60], to = [ws[TR].at[0], ws[TR].at[1] + 60], tb = ws[BAG].at, thin = ws.flatMap((a, i) => ws.map((b, j) => [i, j]).filter(([i, j]) => i !== j && (i * 5 + j * 7) % 4 === 0)).map(([i, j]) => [i, j, ln(`M${ws[i].at}Q${(ws[i].at[0] + ws[j].at[0]) / 2 + 30} ${(ws[i].at[1] + ws[j].at[1]) / 2 - 90} ${ws[j].at}`, GOLD, 3 + ((i * 3 + j) % 4) * 3, webs)]);
const curveTo = ([x0, y0], [x1, y1], k) => { let d = ""; const cx = Math.min(x0, x1) - 540, cy = (y0 + y1) / 2; for (let i = 0; i <= 40; i++) { const u = (i / 40) * k, v = 1 - u; d += (i ? "L" : "M") + (v * v * x0 + 2 * u * v * cx + u * u * x1).toFixed(1) + " " + (v * v * y0 + 2 * u * v * cy + u * u * y1).toFixed(1); } return d; };
const P = G(); sheet(250, 100, 620, 660, P); T(560, 230, "Attention Is", "lg bare", P); T(560, 325, "All You Need", "lg bare", P); for (let i = 0; i < 7; i++) box(310 + (i === 0 ? 0 : 0), 400 + i * 44, i === 6 ? 300 : 500, 14, PALE, P, { rx: 7 }); const ppl = Array.from({ length: 8 }, (_, i) => put(man([RED, BLUE, GREEN, INK][i % 4], P), 175 + i * 110, 890, 0.55));
const F = G(); T(300, 150, "in line", "q", F); T(790, 150, "all at once", "q", F); ln("M560 110V960", PALE, 5, F); const q1 = Array.from({ length: 12 }, (_, i) => box(0, 0, 70, 56, BLUE, F, { rx: 10 })), one = box(235, 560, 130, 130, INK, F, { rx: 20 }), grid = Array.from({ length: 12 }, (_, i) => [box(615 + (i % 3) * 130, 240 + Math.floor(i / 3) * 170, 104, 104, INK, F, { rx: 16 }), box(632 + (i % 3) * 130, 264 + Math.floor(i / 3) * 170, 70, 56, RED, F, { rx: 10 })]);
const U = G(), hub = put(tile(420, 150, "transformer", RED, U), 560, 540), outs = [["translate", 270, 230], ["stories", 850, 230], ["code", 230, 850], ["chat", 880, 850], ["pictures", 560, 930]].map(([s, x, y], i) => { const g = G(U), dx = x - 560, dy = y - 540, l = Math.hypot(dx, dy); add("path", { d: arrow(560 + (dx / l) * 130, 540 + (dy / l) * 105, x - (dx / l) * 90, y - (dy / l) * 75, 13), fill: GOLD }, g); put(tile(s.length * 25 + 90, 110, s, [BLUE, INK, GREEN, BLUE, INK][i], g), x, y); return g; }); U.appendChild(hub);
lesson((t) => {
  const quiz = t > at("quiz-0.2"), end = t > at("end-0.3"), be = t > at("before-0.2") && t < at("paper-0.2"), lk = t > at("look-0.2") && t < at("fast"); op(A, end ? go("end-0.2") : t < at("before") ? 1 : t < at("paper") ? show("before-0.1", "paper-0.3") : t < at("fast") ? show("look-0.1", "fast-0.3") : show("quiz-0.1", "end-0.4"));
  const s = quiz ? go("quiz:small", 0.3) : 0; set(ws[12].say, { text: quiz ? (end ? "big." : "small.") : "big." }); ws[12].say.style.fontSize = quiz && !end ? "54px" : "66px"; set(ws[12].box, { fill: quiz && !end ? GOLD : CREAM });
  const pos = be ? track(-2, ["before:one", 4.6, 13]) : 0; ws.forEach((g, i) => { op(g, t < at("you") ? 0.15 + 0.85 * go("open:" + start[i], 0.3) : be ? Math.max(0.12, Math.exp(-((Math.max(0, pos - i)) ** 1.2) / 5) * (i <= pos ? 1 : 0.12)) : 1); const hot = !be && (i === IT ? 1 : quiz && !end ? i === BAG && t > at("answer") : i === TR && t > at("you") && !(lk && t < at("look:straight"))); set(g.box, { stroke: hot ? (i === IT ? RED : quiz && !end ? BLUE : RED) : INK, "stroke-width": hot ? 11 : 5 }); });
  const k = t < at("you") ? 0 : t < at("before") ? go("you:looked", 1) : lk ? go("look:straight-0.2", 0.9) : end ? 1 : 0; set(arc, { d: k ? curveTo(from, to, k) : "M0 0", o: k ? 0.9 : 0 }); const k2 = quiz && !end ? go("answer", 0.9) : 0, pb = [tb[0], tb[1] + 60], pf = from; set(arc2, { d: k2 ? `M${pf}L${mix(pf[0], pb[0], k2)} ${mix(pf[1], pb[1], k2)}` : "M0 0", o: k2 ? 0.9 : 0 });
  thin.forEach(([i, j, e]) => op(e, lk || end ? 0.8 * (end ? 1 : go(`look:look+${((i % 7) * 0.2).toFixed(1)}`)) : 0));
  op(P, show("paper-0.1", "look-0.3")); ppl.forEach((g, i) => op(g, go(`paper:eight+${(i * 0.12).toFixed(2)}`, 0.3)));
  op(F, show("fast-0.1", "use-0.3")); const c = Math.max(0, (t - at("fast:need")) * 1.15); q1.forEach((e, i) => { const u = i - c; const y = u > 0.5 ? 600 - Math.min(u, 9) * 0 - 0 : 600; const yy = u >= 0 ? 597 - Math.min(u, 6.2) * 72 : 597 + Math.min(-u, 1) * 200; set(e, { x: 265, y: yy, o: u > 5.2 ? 0 : u < -0.6 ? clamp(1 + (u + 0.6) * 4) : 1 }); set(e, { fill: Math.abs(u) < 0.4 ? GOLD : BLUE }); }); const gt = go("fast:many-0.2"), b = gt * (0.5 + 0.5 * Math.sin(t * 7)); grid.forEach(([a, r]) => { op(a, 0.25 + 0.75 * gt); set(r, { fill: b > 0.5 ? GOLD : RED, o: gt }); });
  op(U, show("use-0.1", "quiz-0.4")); outs.forEach((g, i) => op(g, go(["use:translate-0.2", "use:stories-0.2", "use:code-0.2", "use:nearly", "use:nearly+0.4"][i])));
});""")

# ---------------------------------------------------------------- B5
page("B5-gpt-1-to-today", "From GPT-1 to today", "one:117-0.6",
 d(290,"say","2018: GPT-1","one:117-0.3","chat-0.3") + d(375,"mid q","117 million numbers","one:117","chat-0.3") + d(480,"say blue","2019: GPT-2","two","chat-0.3") + d(565,"mid q","1.5 billion","two:one-0.2","chat-0.3") + d(670,"say red","2020: GPT-3","three","chat-0.3") + d(755,"mid q","175 billion","three:175-0.2","chat-0.3")
 + d(330,"say","30 November 2022","chat:november-0.2","race-0.3") + d(430,"say red","ChatGPT","chat:chatgpt-0.3","race-0.3") + d(330,"say","a race begins","race","new-0.3") + d(330,"say","new skills","new","size-0.3") + d(330,"say","Bigger? Many do not say.","size:many","quiz-0.4"),
 [(400,"say","GPT-3 next to GPT-1:"), (490,"say","× 10, × 100 or × 1,000?")], [(640,"eq red","about × 1,500","answer")],
 "First they grew. Then they became helpful. Now they use tools.", "C1 Your first prompt", KIT + r"""
// Circles whose area is the number of parameters.
const A = G(), R3 = 385, r1 = R3 * Math.sqrt(0.117 / 175), r2 = R3 * Math.sqrt(1.5 / 175), c3 = dot(625, 560, R3, RED, A), c1 = dot(150, 230, r1, INK, A), c2 = dot(150, 470, r2, BLUE, A), n1 = T(150, 180, "GPT-1", "", A), n2 = T(150, 400, "GPT-2", "", A), n3 = T(625, 580, "GPT-3", "xl on", A), foot = T(560, 1020, "the area shows the number of parameters", "sm q", A);
const B = G(); sheet(210, 120, 700, 560, B); box(210, 120, 700, 70, INK, B, { rx: 14 }); const u1 = G(B); box(480, 240, 390, 92, BLUE, u1, { rx: 34 }); T(675, 303, "Plan a picnic?", "on", u1); const lines2 = ["Of course! Sandwiches,", "fruit, a blanket and", "a plan B for rain."], bb = box(250, 370, 560, 240, SOFT, B, { rx: 34 }), rt = para(285, 440, lines2, "bare", B, "start", 68), crowd = Array.from({ length: 24 }, (_, i) => put(man([RED, BLUE, GREEN, INK, "#805600"][(i * 3) % 5], B), 130 + (i % 12) * 78, 800 + Math.floor(i / 12) * 120, 0.42));
const C2 = G(), nm = ["ChatGPT", "Claude", "Gemini", "Llama", "DeepSeek", "Qwen"].map((s, i) => put(tile(380, 150, s, [INK, "#b0522d", BLUE, GREEN, RED, "#805600"][i], C2), 330 + (i % 2) * 460, 280 + Math.floor(i / 2) * 230));
const D = G(), sk = ["look at pictures", "work in steps", "use tools"].map((s, i) => { const g = G(D), y = 130 + i * 300; box(105, y, 910, 250, CREAM, g, { rx: 24, stroke: PALE, "stroke-width": 5 }); T(420, y + 142, s, "lg bare", g, "start").style.fontSize = "76px"; const k = put(G(g), 250, y + 125); if (i === 0) { sheet(-105, -80, 210, 160, k, "#cfe0ea"); add("path", { d: "M-98 72L-30 -20L20 40L50 5L98 72Z", fill: GREEN }, k); dot(55, -38, 18, GOLD, k); } if (i === 1) { for (let j = 0; j < 4; j++) box(-105 + j * 54, 50 - j * 42, 48, 42 * (j + 1) - 10, BLUE, k, { rx: 6 }); } if (i === 2) { const e = put(engine(k, GOLD), 0, 5, 1.3); g.e = e; } return g; });
const S = G(), sz = [["GPT-3", 175, 230], ["newer model", 0, 730]].map(([s, v, x], i) => { const g = G(S); i ? dot(x, 480, 250, "none", g, { stroke: INK, "stroke-width": 8, "stroke-dasharray": "22 18" }) : dot(x, 480, 110, RED, g); T(x, 830, s, "", g); T(x, i ? 520 : 500, i ? "?" : "175 bn", i ? "xl" : "on", g); return g; });
lesson((t) => {
  const end = t > at("end-0.3"), q = t > at("quiz-0.2"); op(A, end ? 0 : q ? show("quiz-0.1", "end-0.4") : show(0.1, "chat-0.3")); const d1 = go("one:dot-0.4", 0.5); const intro = 1 - go("one:draw", 0.8); set(c1, { r: q ? r1 : mix(170, r1, 1 - intro), cx: q ? 150 : mix(560, 150, 1 - intro), cy: q ? 230 : mix(500, 230, 1 - intro), o: 1 }); op(n1, q ? 1 : go("one:dot-0.2")); const k2 = q ? 0 : go("two:one-0.2", 0.8), k3 = q ? 1 : go("three:175-0.4", 1.3); set(c2, { r: r2 * k2 }); op(n2, k2); set(c3, { r: R3 * k3 }); op(n3, k3); op(foot, q ? 1 : go("one:dot"));
  op(B, end ? go("end-0.2") : show("chat-0.1", "race-0.3")); op(u1, end ? 1 : go("chat:model")); op(bb, end ? 1 : go("chat:helpful-0.3")); typed(rt, lines2, end ? 99 : count(lines2) * line("chat:helpful", 2.4)); crowd.forEach((g, i) => op(g, end ? 1 : go(`chat:anyone+${(((i * 7) % 24) * 0.05 - 0.4).toFixed(2)}`.replace("+-", "-"), 0.3)));
  op(C2, show("race-0.1", "new-0.3")); nm.forEach((g, i) => op(g, i ? go(["", "race:claude", "race:gemini", "race:llama", "race:deepseek", "race:qwen"][i], 0.3) : go("race")));
  op(D, show("new-0.1", "size-0.3")); sk.forEach((g, i) => op(g, go(["new", "new:work-0.2", "new:use-0.2"][i]))); sk[2].e.turn(t * 90);
  op(S, show("size-0.1", "quiz-0.4")); op(sz[1], go("size:many-0.3"));
});""")
