"""Module I, Choosing the next word: words and pictures of its five lessons."""
from kit import *
from inside import *
HOLTZ = "Holtzman et al., The Curious Case of Neural Text Degeneration, the paper behind top-p (2019): https://arxiv.org/abs/1904.09751"

script("I1-a-list-of-chances", title="A list of chances", yt="How Sure Is AI About the Next Word? | ABC of LLMs I1",
 about="Behind every word in an answer, there is a list of chances. Sometimes one word is almost certain. Sometimes hundreds are possible. See three real lists from GPT-2, and learn what they tell you, and what they do not.",
 learn=["What the model gives you before a word is picked", "The difference between a sure list and an open one", "Three real lists from GPT-2", "Why a high chance is not the same as true"],
 refs=[BIG, GPT2, "Kalai et al., Why Language Models Hallucinate (2025): https://arxiv.org/abs/2509.04664"],
 tags=["next token probabilities", "AI confidence", "language model", "probability"],
 lines=[
 ("open", "Before a model writes a word, it makes a list. Every token it knows, and a chance for each one.", 1, "A list behind every word"),
 ("tea", "I would like a cup of. GPT-2 says coffee, forty seven percent. Tea, twenty seven. All the others share what is left.", 1.2, "Three real lists"),
 ("once", "Now, once upon a. Time gets ninety seven percent. There is almost nothing to choose.", 1.1),
 ("food", "And, my favourite food is. Now the list is almost flat. The, four percent. Chicken, three. Sushi, two. Hundreds of words are possible.", 1.2),
 ("sum", "In every list, the chances add up to one hundred percent. If one word gets more, the others get less.", 1),
 ("shape", "So the shape of the list tells you something. One tall bar means the model has little doubt about the word. Many short bars mean that it could go many ways.", 1.1, "What the shape tells you"),
 ("true", "But careful. Likely is not the same as true. If the training text repeats a mistake, the mistake becomes likely.", 1.1),
 ("next", "The list is not the answer yet. Somebody has to pick. A small program does that, and it has a few settings.", 1),
 ("quiz", "Your turn. Which list is flatter? One, two, three. Or, yesterday I met.", 4.5, "Your turn"),
 ("answer", "Yesterday I met. It could be anyone. After one, two, three, you expect four.", 1),
 ("end", "Before every word, a list of chances.", 1)])

script("I2-temperature", title="Temperature", yt="What Is Temperature in AI? Careful vs Creative | ABC of LLMs I2",
 about="One small setting makes the same model careful or wild. It is called temperature. See what it does to a real list of chances, and read what GPT-2 writes when it is cold, normal and far too hot.",
 learn=["What temperature does to the chances", "What low and high settings feel like", "Real text at three temperatures", "Which setting suits which job", "Why low temperature does not mean true"],
 refs=[BIG, HOLTZ, "Ackley, Hinton and Sejnowski, A Learning Algorithm for Boltzmann Machines, where the idea of temperature comes from (1985): https://doi.org/10.1207/s15516709cog0901_7"],
 tags=["temperature", "LLM temperature", "AI creativity", "sampling"],
 lines=[
 ("open", "The same model can be careful, or wild. One small setting decides. It is called temperature.", 1, "One setting"),
 ("one", "Here is a real list again. The cat sat on the. At temperature one, the chances stay as they are. Edge has eight percent, floor has seven.", 1.1, "What it does to the chances"),
 ("cold", "Turn it down to zero point two. The strong get stronger. Edge jumps to sixty five percent, and most others disappear.", 1.2),
 ("hot", "Turn it up to two. Now the list is almost flat. Edge falls to half a percent, and strange words get their chance.", 1.2),
 ("math", "It is done with one small step. Before softmax, all the scores are divided by the temperature.", 1),
 ("tcold", "What does that sound like? Cold. The cat sat on the edge of the bed, staring at the ceiling.", 1, "Cold, normal, hot"),
 ("tone", "At one. The cat sat on the steps outside Caswell's principal's office. More surprising.", 1),
 ("thot", "At two. The cat sat on the Makerwear slide bar catapult. That is too hot.", 1.2),
 ("use", "So use a low temperature for facts, code and forms. Use a higher one for ideas and stories. Many chat apps set it for you.", 1, "Which one to use"),
 ("not", "But cold does not mean true. It only means that the model sticks to its favourite.", 1),
 ("quiz", "Your turn. You want ten names for a new cafe. Low temperature, or higher?", 4, "Your turn"),
 ("answer", "Higher. With a low one, you may get the same few names again and again.", 1),
 ("end", "Low is careful, high is surprising. Neither one means true.", 1)])

script("I3-top-k-and-top-p", title="Top-k and top-p", yt="Top-k and Top-p Explained With Real Numbers | ABC of LLMs I3",
 about="A model gives a small chance to thousands of silly words. Together they add up. Two simple filters cut them off: top-k keeps a fixed number of words, and top-p keeps as many as it needs. See why the difference matters.",
 learn=["Why unlikely words are a problem", "What top-k does", "What top-p does", "Why top-p adapts to the sentence", "How the two work with temperature"],
 refs=[HOLTZ, "Fan, Lewis and Dauphin, Hierarchical Neural Story Generation, which used top-k (2018): https://arxiv.org/abs/1805.04833", BIG],
 tags=["top-k", "top-p", "nucleus sampling", "LLM settings"],
 lines=[
 ("open", "The cat sat on the. Outside the best one hundred words, every single word is very unlikely. But there are fifty thousand of them.", 1, "The long tail"),
 ("tail", "Together, they hold twenty nine percent. So nearly one time in three, a strange word could slip in.", 1.1),
 ("cut", "So we cut off the tail. There are two ways to do it.", .8),
 ("topk", "The first is top k. Keep the best few, for example ten, and throw away the rest. The ones that stay share the full one hundred percent.", 1.1, "Top-k: a fixed number"),
 ("prob", "Simple. But is ten the right number? After, once upon a, ten is far too many. Only time makes sense. After, my favourite food is, ten is too few.", 1.2),
 ("topp", "The second way is top p. Go down the list, and add up the chances, until you reach ninety percent, for example. Then stop.", 1.1, "Top-p: as many as it needs"),
 ("adapt", "Now the cut adapts. After once upon a, it keeps one single word. After, the cat sat on the, it keeps seven hundred and eighty one.", 1.2),
 ("both", "You can use these filters together with temperature. First shape the list, then cut it, then pick.", 1, "Using them"),
 ("tip", "If you use a chat app, you will rarely see these settings. If you build with a model, start with the maker's advice, and change one thing at a time.", 1),
 ("quiz", "Your turn. The chances are fifty, thirty, fifteen and five percent. With top p at eighty percent, how many words stay?", 5, "Your turn"),
 ("answer", "Two. Fifty plus thirty makes eighty.", 1),
 ("end", "Top-k keeps a fixed number. Top-p keeps as many as it needs.", 1)])

script("I4-same-question-different-answer", title="Same question, different answer", yt="Why AI Gives a Different Answer Every Time | ABC of LLMs I4",
 about="Ask the same question twice and you may get two different answers. That is not a fault. A little chance is built in. See the same model start the same story five times, and learn when a changing answer is a warning.",
 learn=["Why the same question can give different answers", "How one small choice changes everything after it", "What a random seed is", "Why even temperature zero is not always the same", "How to use this to check an answer"],
 refs=[BIG, "The stories were written with temperature 0.8 and top-p 0.9.", "Horace He and Thinking Machines Lab, Defeating Nondeterminism in LLM Inference (2025): https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/", "Manakul, Liusie and Gales, SelfCheckGPT, asking several times to spot made-up facts (2023): https://arxiv.org/abs/2303.08896"],
 tags=["why AI answers change", "random seed", "nondeterminism", "ChatGPT different answers"],
 lines=[
 ("open", "You ask a question. You ask it again, word for word. And the answer is different. Is it broken?", 1, "Is it broken?"),
 ("dice", "No. When the model picks a word, it rolls a kind of dice. Likely words win often, but not always.", 1.1),
 ("story", "Here is GPT-2, with the same beginning each time. The little robot opened the door, and saw a.", .9, "One beginning, many stories"),
 ("ends", "A man sitting there. A bright red beam of light. A bundle of letters and cash. A wet washcloth.", 1.2),
 ("fork", "One different word, and the whole story turns. Every later word depends on the words before it. So small changes grow.", 1.1),
 ("seed", "Computer dice are not truly random. They start from a number, called the seed. Same seed, same settings, same machine, and you usually get the same text.", 1.1, "Can you stop it?"),
 ("zero", "What if you set the temperature to zero, and always take the top word? Even then, answers can differ a little.", .9),
 ("lab", "In a test from 2025, one model was asked the same thing a thousand times at temperature zero. It gave eighty different answers. The reason was how the computers share their work.", 1.2),
 ("good", "For ideas, this is a gift. Ask again, and get something new. For facts, it is a useful test. Ask three times. If the fact keeps changing, do not trust it.", 1, "Use it to check"),
 ("quiz", "Your turn. You ask three times for a date, and you get the same date three times. Is it surely right?", 4.5, "Your turn"),
 ("answer", "No. It could make the same mistake three times. Check it somewhere else.", 1),
 ("end", "A little chance in every word. Ask again, and check.", 1)])

script("I5-why-answers-appear-bit-by-bit", title="Why answers appear bit by bit", yt="Why ChatGPT Types Its Answers Bit by Bit | ABC of LLMs I5",
 about="The words appear one after another, as if someone were typing. It is not a show. The model really makes its answer one token at a time. And how does it know when to stop? With a special token that means: I am done. See its real chance rise from zero to 99.9 percent.",
 learn=["Why answers arrive bit by bit", "What streaming is", "How a model knows when to stop", "Why an answer sometimes breaks off", "Why you can press stop early"],
 refs=["The chances on screen were computed with Qwen2.5 0.5B Instruct, a small open chat model: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct", "Qwen Team, Qwen2.5 Technical Report (2024): https://arxiv.org/abs/2412.15115", "Brysbaert, How many words do we read per minute? (2019), about 238 for silent reading: https://doi.org/10.1016/j.jml.2019.104047"],
 tags=["streaming", "stop token", "end of sequence", "why ChatGPT types"],
 lines=[
 ("open", "Why do the words appear bit by bit, as if somebody were typing?", 1, "Is it a show?"),
 ("real", "It is not only a show. The model really makes its answer one token at a time. When the first word appears, the last one does not exist yet.", 1.1),
 ("wait", "The app could wait until everything is finished, and show it all at once. But then you would look at an empty screen.", 1, "Streaming"),
 ("stream", "So it sends you each piece as soon as it is ready, often a few at a time. This is called streaming. You read about four words in a second, so you can start right away.", 1.1),
 ("stop", "But how does the model know when to stop? It has a special token that means, I am done. You never see it.", 1, "Knowing when to stop"),
 ("ask", "Here is a small chat model. We ask, what is the capital of Japan? And we watch the chance of that hidden token.", 1),
 ("rise", "The capital of Japan is Tokyo. All the way, the chance is practically zero. Then comes the full stop, and it jumps to ninety nine point nine percent. So it stops.", 1.2),
 ("limit", "There is also a limit from outside. If an answer reaches the longest length allowed, it breaks off, even in the middle of a sentence.", 1.1, "When it breaks off"),
 ("tip", "Then you can often just write, continue. And if an answer goes the wrong way, press stop. You need not wait for the end.", 1),
 ("quiz", "Your turn. An answer breaks off in the middle of a sentence. Did the model choose to stop?", 4, "Your turn"),
 ("answer", "Probably not. More likely it hit the length limit, or the connection was lost.", 1),
 ("end", "One token at a time, until the token that says, done.", 1)])

LISTS = r"""
const CATP = [8.33, 6.84, 5.0, 4.29, 4.11, 3.34, 2.65, 1.76, 1.45, 1.42, 1.38, 1.22, 1.17, 1.15, 1.12, 1.1, 0.99, 0.91, 0.88, 0.87, 0.76, 0.75, 0.75, 0.64, 0.59, 0.57, 0.52, 0.51, 0.49, 0.47, 0.47, 0.45, 0.43, 0.41, 0.41, 0.4, 0.37, 0.37, 0.36, 0.36, 0.35, 0.34, 0.33, 0.32, 0.3, 0.3, 0.29, 0.27, 0.27, 0.25, 0.25, 0.25, 0.24, 0.23, 0.23, 0.23, 0.22, 0.22, 0.21, 0.21, 0.2, 0.19, 0.19, 0.19, 0.18, 0.18, 0.18, 0.17, 0.16, 0.16, 0.16, 0.16, 0.16, 0.15, 0.15, 0.15, 0.15, 0.14, 0.14, 0.14, 0.14, 0.14, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13, 0.12, 0.12, 0.12, 0.11, 0.11, 0.11, 0.11, 0.11, 0.11, 0.11, 0.1];
// A white card with lines of text, its left edge at x, centred on y.
const card = (x, y, w, lines, p, { edge = INK, cls = "bare", lh = 64 } = {}) => { const g = G(p), h = lines.length * lh + 50; sheet(x, y - h / 2, w, h, g, CREAM, edge); g.t = para(x + 32, y - h / 2 + 25 + lh * 0.72, lines, cls, g, "start", lh); g.h = h; return g; };
// A die, about 110 wide, centred; d.to(n) shows n eyes.
const die = (p, c = CREAM) => { const g = G(p); box(-55, -55, 110, 110, c, g, { rx: 22, stroke: INK, "stroke-width": 6 }); const q = [[-28, -28], [28, 28], [28, -28], [-28, 28], [0, 0], [-28, 0], [28, 0]].map(([x, y]) => dot(x, y, 10, INK, g)); const on = { 1: [4], 2: [0, 1], 3: [0, 1, 4], 4: [0, 1, 2, 3], 5: [0, 1, 2, 3, 4], 6: [0, 1, 2, 3, 5, 6] }; g.to = (n) => q.forEach((e, i) => op(e, on[n].includes(i) ? 1 : 0)); g.to(5); return g; };
"""
# ---------------------------------------------------------------- I1
page("I1-a-list-of-chances", "A list of chances", "tea-0.3",
 d(330,"say","Two favourites","tea","once-0.3") + d(330,"say","Almost nothing to choose","once","food-0.3") + d(330,"say","Almost flat","food","sum-0.3") + d(430,"mid","hundreds of words are possible","food:hundreds-0.2","sum-0.3") + d(930,"mid q","real numbers, GPT-2 Large","tea","sum-0.3") + d(330,"say","Always 100% in total","sum","shape-0.3")
 + d(330,"say","One tall bar: little doubt","shape:tall-0.4","true-0.3") + d(530,"say","Many short bars: many ways to go","shape:many-0.2","true-0.3") + d(330,"title red","likely ≠ true","true:likely-0.2","next-0.3") + d(330,"say","Now somebody has to pick","next","quiz-0.4"),
 [(400,"say","Which list is flatter?")], [(660,"say red","Yesterday I met …","answer")],
 "Before every word, a list of chances", "I2 Temperature", KIT + IN + LISTS + r"""
const A = G(), rb = put(bot(A), 260, 560, 1.2), sh = G(A); sheet(470, 170, 520, 760, sh); const sl = [["edge", 8.3], ["floor", 6.8], ["bed", 5.0], ["table", 4.3], ["ground", 4.1], ["couch", 3.3], ["sofa", 2.7], ["bench", 1.8]].map(([w, v], i) => { const g = G(sh), y = 250 + i * 80; T(690, y, w, "sm bare", g, "end"); box(710, y - 32, v * 26, 40, BLUE, g, { rx: 6 }); return g; }); T(730, 900, "…", "bare", sh);
const mk = (text, items, o) => { const g = G(); g.q = T(110, 190, text, "lg", g, "start"); g.q.setAttribute("style", "font-size:70px"); g.h = hbars(items, g, o); return g; };
const L1 = mk("I would like a cup of …", [["coffee", 46.8], ["tea", 26.6], ["your", 1.6], ["hot", 1.3], ["water", 1.0]], { y: 340, dy: 135, h: 90, s: 11 }), L2 = mk("Once upon a …", [["time", 97.4], ["all others", 2.6]], { x: 370, y: 380, dy: 180, h: 110, s: 5 }), L3 = mk("My favourite food is …", [["the", 3.9], ["a", 3.7], ["chicken", 2.7], ["fish", 2.5], ["sushi", 2.4], ["pizza", 1.9], ["curry", 1.3]], { y: 310, dy: 102, h: 70, s: 11 }), Ls = [L1, L2, L3];
const S = G(), sb = [["cup of", [46.8, 26.6, 1.6, 1.3, 1.0, 22.7]], ["upon a", [97.4, 2.6]], ["food is", [3.9, 3.7, 2.7, 2.5, 2.4, 1.9, 1.3, 81.6]]].map(([w, v], i) => { const g = G(S), y = 270 + i * 260; T(110, y - 70, "… " + w, "sm", g, "start"); let x = 110; g.r = v.map((a, k) => { const r = box(x, y - 45, a * 8.6 - 2, 100, k === v.length - 1 ? SOFT : [RED, BLUE, GOLD, GREEN, "#7a4a8c", GREY, "#8a5a33"][k], g, { rx: 4 }); r.X = x; r.W = a * 8.6 - 2; x += a * 8.6; return r; }); return g; }); T(110, 985, "grey: all the other tokens", "sm q", S, "start"); const st = T(970, 985, "= 100%", "red", S, "end");
const H = G(), s1 = G(H), s2 = G(H); [92, 3, 2, 1, 1, 1].forEach((v, i) => box(130 + i * 62, 780 - v * 6, 48, v * 6, i ? BLUE : RED, s1, { rx: 5 })); base(110, 500, 780, s1); [17, 15, 14, 13, 12, 11].forEach((v, i) => box(630 + i * 62, 780 - v * 6, 48, v * 6, BLUE, s2, { rx: 5 })); base(610, 1000, 780, s2); T(305, 870, "sure of the word", "sm", s1); T(805, 870, "wide open", "sm", s2);
const V = G(), bb = bubble(130, 200, 860, 220, V, "l"); para(560, 300, ["You can see the Great Wall", "of China from the Moon."], "bare", V, "middle", 76); const vr = put(bot(V), 250, 680, 1.15), vt = T(690, 620, "often written, so: likely", "sm", V), vx = G(V); T(720, 740, "but false", "lg red", vx); cross(500, 712, vx);
const N = G(), nb = put(tile(300, 130, "the list", BLUE, N), 260, 330), nd = put(die(N), 560, 560), nw = put(tile(260, 130, "a word", RED, N), 860, 800), n1 = arr(GOLD, N, 18), n2 = arr(GOLD, N, 18), kn = [0, 1, 2].map((i) => { const g = put(G(N), 220 + i * 170, 800); dot(0, 0, 58, INK, g); g.k = ln("M0 -18V-46", GOLD, 12, g); return g; }), kl = T(390, 920, "a few settings", "sm q", N);
const Q = G(), q1 = put(G(Q), 0, 0), q2 = G(Q); T(110, 180, "One, two, three, …", "", q1, "start"); T(110, 640, "Yesterday I met …", "", q2, "start"); const h1 = hbars([["four", 60.4], ["or", 3.1], ["and", 1.7]], q1, { y: 280, dy: 100, h: 66, s: 9 }), h2 = hbars([["with", 23.1], ["a", 20.3], ["the", 5.6]], q2, { y: 740, dy: 100, h: 66, s: 9 });
lesson((t) => {
  op(A, show(0.1, "tea-0.3")); rb.look(0.9, -0.2, t); op(sh, go("open:makes-0.4")); sl.forEach((g, i) => op(g, go(aft("open:every", i * 0.16 - 0.2), 0.3)));
  const last = t > at("end-0.3"); const vis = [show("tea-0.1", "once-0.3"), show("once-0.1", "food-0.3"), show("food-0.1", "sum-0.3")], cue = [["tea:coffee-0.2", "tea:tea-0.2", "tea:others-0.2", "tea:others+0.0", "tea:others+0.2"], ["once:time-0.2", "once:nothing-0.4"], ["food:the-0.2", "food:the+0.4", "food:chicken-0.2", "food:chicken+0.4", "food:sushi-0.2", "food:sushi+0.4", "food:hundreds-0.2"]]; Ls.forEach((g, i) => { op(g, i === 0 && last ? go("end-0.2") : vis[i]); g.h.b.forEach((q, k) => { const u = last ? 1 : go(cue[i][k], 0.7); g.h.to(k, q.v * u, u); }); });
  op(S, show("sum-0.1", "shape-0.3")); sb.forEach((g, i) => { const u = go(aft("sum:every", i * 0.4 - 0.2), 1.4); g.r.forEach((r) => set(r, { x: (110 + (r.X - 110) * u).toFixed(1), width: Math.max(0, r.W * u).toFixed(1) })); }); op(st, go("sum:hundred-0.3"));
  op(H, show("shape-0.1", "true-0.3")); op(s1, go("shape-0.1")); op(s2, go("shape:many-0.2"));
  op(V, show("true-0.1", "next-0.3")); op(vt, go("true:repeats-0.2")); op(vx, go("true:true-0.1")); vr.look(0.5, -0.8, t);
  op(N, show("next-0.1", "quiz-0.4")); const a = go("next:pick-0.4"), b = go("next:program-0.2"), c = go("next:settings-0.4"); n1.to(360, 405, mix(362, 500, a), mix(407, 505, a)); op(n1, a); op(nd, a); nd.to([5, 2, 6, 1, 4, 3][Math.floor(t * 3) % 6]); put(nd, 560, 560, 1.15, 12 * Math.sin(t * 6)); n2.to(620, 625, mix(622, 760, b), mix(627, 720, b)); op(n2, b); op(nw, b); kn.forEach((g, i) => { op(g, c); set(g.k, { transform: `rotate(${(-60 + 50 * i + 20 * Math.sin(t + i)).toFixed(1)})` }); }); op(kl, c);
  op(Q, show("quiz-0.1", "end-0.4")); op(q1, go("quiz:one-0.2")); op(q2, go("quiz:yesterday-0.2")); [[h2, "answer-0.1"], [h1, "answer:one-0.2"]].forEach(([h, m]) => h.b.forEach((q, i) => { const u = go(aft(m.slice(0, m.lastIndexOf("-")), i * 0.12), 0.7); h.to(i, q.v * u, u); }));
});""")

# ---------------------------------------------------------------- I2
page("I2-temperature", "Temperature", "one-0.3",
 d(330,"say","Temperature 1: unchanged","one:temperature-0.2","cold-0.3") + d(330,"say blue","0.2: the strong get stronger","cold","hot-0.3") + d(330,"say red","2: almost flat","hot","math-0.3") + d(330,"say","One small step before softmax","math","tcold-0.3") + d(330,"say","What does it sound like?","tcold","use-0.3") + d(530,"mid q","written by GPT-2 Large","tcold","use-0.3")
 + d(330,"say","Pick it for the job","use","not-0.3") + d(330,"say","Cold is not the same as true","not","quiz-0.4"),
 [(400,"say","Ten names for a cafe?")], [(660,"eq red","higher","answer")],
 "Low is careful, high is surprising. Neither means true.", "I3 Top-k and top-p", KIT + IN + LISTS + r"""
// A thermometer; m.to(T) from 0 to 2.
const meter = (x, y0, y1, p) => { const g = G(p); box(x - 26, y0, 52, y1 - y0, CREAM, g, { rx: 26, stroke: INK, "stroke-width": 7 }); dot(x, y1 + 26, 54, RED, g, { stroke: INK, "stroke-width": 7 }); g.f = box(x - 12, y0, 24, 0, RED, g, { rx: 10 }); const Y = (v) => y1 - 30 - (v / 2) * (y1 - y0 - 60); g.f2 = g; [0, 1, 2].forEach((v) => { ln(`M${x + 34} ${Y(v)}H${x + 56}`, INK, 5, g); T(x + 72, Y(v) + 15, String(v), "sm q", g, "start"); }); g.b = g.childNodes[1]; g.to = (v) => { const c = v < 0.6 ? BLUE : v < 1.4 ? GOLD : RED; set(g.f, { y: Y(v), height: y1 - Y(v) + 6, fill: c }); set(g.b, { fill: c }); }; return g; };
const names = ["edge", "floor", "bed", "table", "ground", "couch", "sofa", "bench"], P1 = [8.3, 6.8, 5.0, 4.3, 4.1, 3.3, 2.7, 1.8], PC = [65.3, 24.4, 5.1, 2.4, 1.9, 0.7, 0.2, 0.03], PH = [0.54, 0.49, 0.42, 0.39, 0.38, 0.34, 0.3, 0.25];
const A = G(), am = meter(560, 130, 850, A), wv = T(700, 200, "wild", "red lg", A, "start"), cv = T(700, 800, "careful", "blue lg", A, "start");
const B = G(); T(110, 130, "The cat sat on the …", "", B, "start"); const bm = meter(150, 260, 850, B), hb = hbars(names.map((w, i) => [w, P1[i]]), B, { x: 480, y: 250, dy: 95, h: 64, s: 6.2, fill: BLUE, say: (v) => (v < 0.095 ? "almost 0" : v.toFixed(1) + "%") }), tv = T(150, 990, "", "lg", B);
const M = G(), ms = [["scores", 170, INK], ["÷ temperature", 420, GOLD], ["softmax", 670, INK], ["chances", 900, RED]].map(([w, y, c], i) => put(tile(460, 120, w, c, M, i === 1 ? "bare" : "on"), 560, y)), ma = [0, 1, 2].map((i) => { const y = [170, 420, 670][i], a = arr(GREY, M, 16); a.to(560, y + 66, 560, [420, 670, 900][i] - 66); return a; });
const K = G(), kc = [[0.2, ["The cat sat on the edge of the", "bed, staring at the ceiling."], BLUE], [1, ["The cat sat on the steps outside", "Caswell's principal's office."], GOLD], [2, ["The cat sat on the Makerwear", "slide bar catapult …"], RED]].map(([v, l, c], i) => { const g = G(K), y = 230 + i * 290; dot(150, y, 58, c, g); T(150, y + 18, String(v), i === 1 ? "bare" : "on", g); card(240, y, 770, l, g, { edge: c }); return g; });
const U = G(), uc = [["low", BLUE, ["facts", "code", "forms"]], ["higher", RED, ["ideas", "stories", "names"]]].map(([h, c, l], i) => { const g = G(U), x = 320 + i * 470; box(x - 200, 170, 400, 700, CREAM, g, { rx: 30, stroke: c, "stroke-width": 8 }); T(x, 290, h, "lg bare " + (i ? "red" : "blue"), g); g.l = l.slice(0, i ? 2 : 3).map((s, k) => put(tile(300, 110, s, c, g), x, 420 + k * 150)); return g; });
const N = G(), nb = bubble(160, 180, 800, 180, N, "l"), nt = T(560, 292, "The capital of Australia is Sydney.", "bare", N); nt.setAttribute("style", "font-size:50px"); const nr = put(bot(N, BLUE), 280, 620, 1.3), nx = G(N); T(720, 560, "same answer", "", nx); T(720, 630, "every time,", "", nx); T(720, 720, "still wrong", "red lg", nx);
const Q = G(), cup = G(Q); add("path", { d: "M-90 -60H90V20Q90 90 0 90Q-90 90 -90 20Z", fill: INK }, cup); ln("M90 -30Q150 -30 140 20Q130 50 86 44", INK, 16, cup); ln("M-40 -100Q-60 -130 -40 -160M20 -100Q0 -130 20 -160", GREY, 11, cup); put(cup, 540, 300, 1.2); const ql = T(300, 510, "low", "blue", Q), qh = T(790, 510, "higher", "red", Q), qa = ["The Corner Cafe", "The Corner Cafe", "The Cozy Corner"].map((s, i) => card(110, 600 + i * 130, 400, [s], Q, { edge: BLUE, cls: "sm bare", lh: 52 })), qb = ["Paper Boat", "Slow Tuesday", "Third Spoon"].map((s, i) => card(600, 600 + i * 130, 400, [s], Q, { edge: RED, cls: "sm bare", lh: 52 }));
lesson((t) => {
  const last = t > at("end-0.3"); op(A, last ? go("end-0.2") : show(0.1, "one-0.3")); am.to(last ? track(0.2, ["end:high-0.2", 0.8, 1.9]) : 1 + 0.8 * Math.sin((t - 1) * 1.1)); op(cv, last ? go("end:low-0.1") : go("open:careful-0.2")); op(wv, last ? go("end:high-0.1") : go("open:wild-0.2"));
  op(B, show("one-0.1", "math-0.3")); const c = track(0, ["cold:turn-0.1", 1.6, 1]) * (1 - go("hot:turn-0.1", 0.8)), h = go("hot:turn+0.5", 1.2), v = 1 - 0.8 * c + h; bm.to(v); set(tv, { text: v.toFixed(1) }); hb.b.forEach((q, i) => { const p = Math.exp(Math.log(P1[i]) + c * Math.log(PC[i] / P1[i]) + h * Math.log(PH[i] / P1[i])), k = go(i === 0 ? "one:edge-0.2" : i === 1 ? "one:floor-0.2" : aft("one:floor", i * 0.12), 0.6); hb.to(i, p * k, k); });
  op(M, show("math-0.1", "tcold-0.3")); ms.forEach((e, i) => op(e, go(["math-0.1", "math:divided-0.2", "math:divided+0.6", "math:divided+1.0"][i]))); ma.forEach((e, i) => op(e, go(["math:divided-0.2", "math:divided+0.6", "math:divided+1.0"][i])));
  op(K, show("tcold-0.1", "use-0.3")); kc.forEach((g, i) => op(g, go(["tcold:cold-0.3", "tone-0.1", "thot-0.1"][i])));
  op(U, show("use-0.1", "not-0.3")); op(uc[0], go("use:low-0.3")); op(uc[1], go("use:higher-0.3")); uc[0].l.forEach((e, i) => op(e, go(["use:facts-0.2", "use:code-0.2", "use:forms-0.2"][i]))); uc[1].l.forEach((e, i) => op(e, go(["use:ideas-0.2", "use:stories-0.2"][i])));
  op(N, show("not-0.1", "quiz-0.4")); nr.look(0.6, -0.8, t); op(nx, go("not:sticks-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); op(ql, go("quiz:low-0.2")); op(qh, go("quiz:higher-0.2")); qb.forEach((e, i) => op(e, go(aft("answer", i * 0.2 - 0.1)))); qa.forEach((e, i) => op(e, go(aft("answer:same", i * 0.25 - 0.3))));
});""")

# ---------------------------------------------------------------- I3
page("I3-top-k-and-top-p", "Top-k and top-p", "tail-0.3",
 d(330,"say","The tail holds 29%","tail","cut-0.3") + d(430,"mid","50,157 unlikely words together","tail","cut-0.3") + d(330,"say","Cut off the tail","cut","topk-0.3") + d(330,"title red","top-k","topk:top-0.2","topp-0.3") + d(480,"say","keep the best 10","topk:ten-0.4","prob-0.3") + d(480,"say","Is 10 the right number?","prob:ten-0.4","topp-0.3")
 + d(330,"title blue","top-p","topp:top-0.2","both-0.3") + d(480,"say","add up until 90%","topp:reach-0.3","adapt-0.3") + d(480,"say","The cut adapts","adapt","both-0.3") + d(330,"say","Shape, cut, pick","both","tip-0.3") + d(330,"say","Change one thing at a time","tip:change-0.3","quiz-0.4"),
 [(400,"say","Top-p at 80%"), (500,"mid q","How many words stay?")], [(660,"eq red","two","answer")],
 "Top-k: a fixed number. Top-p: as many as it needs.", "I4 Same question, different answer", KIT + IN + LISTS + r"""
const A = G(); T(110, 150, "The cat sat on the …", "", A, "start"); const bx = (i) => 110 + i * 7.6, br = CATP.map((v, i) => box(bx(i), 720 - v * 58, 6.4, v * 58, i < 10 ? RED : BLUE, A)), tl = box(870, 712, 160, 8, GOLD, A), tx = T(1030, 790, "and 50,157 more →", "sm shade", A, "end"), bl = T(110, 790, "the best 100", "sm blue", A, "start"); base(100, 1030, 722, A);
const tb = G(A), t1 = box(110, 860, 660, 100, BLUE, tb, { rx: 8 }), t2 = box(776, 860, 260, 100, GOLD, tb, { rx: 8 }); T(440, 927, "best 100: 71%", "on", tb); T(906, 927, "29%", "bare", tb); const sc = G(A); ln("M0 -560V60", INK, 7, sc, { "stroke-dasharray": "20 14" }); dot(-26, 84, 24, "none", sc, { stroke: INK, "stroke-width": 9 }); dot(26, 84, 24, "none", sc, { stroke: INK, "stroke-width": 9 }); 
const K = G(), kn = ["edge", "floor", "bed", "table", "ground", "couch", "sofa", "bench", "counter", "side"], ks = hbars(kn.map((w, i) => [w, CATP[i]]), K, { x: 340, y: 130, dy: 92, h: 62, s: 26, fill: RED });
const Rr = G(), r1 = G(Rr), r2 = G(Rr); T(110, 160, "Once upon a …", "", r1, "start"); T(110, 640, "My favourite food is …", "", r2, "start"); const okk = [put(tile(150, 92, "time", RED, r1), 185, 270)]; const bad = Array.from({ length: 9 }, (_, i) => put(tile(150, 92, "?", GREY, r1), 185 + ((i + 1) % 5) * 172, 270 + Math.floor((i + 1) / 5) * 112)); const rt = T(110, 500, "1 good word, 9 too many", "sm red", r1, "start"), fw = ["the", "a", "chicken", "fish", "sushi", "pizza", "curry"], ff = Array.from({ length: 10 }, (_, i) => put(tile(150, 92, fw[i] || "…", INK, r2), 185 + (i % 5) * 172, 750 + Math.floor(i / 5) * 112)); ff.forEach((e, i) => e.say.setAttribute("style", `font-size:${i === 2 ? 40 : 44}px`)); const rt2 = T(110, 985, "and hundreds of good words are lost", "sm red", r2, "start");
const P = G(), ps = [["coffee", 46.8], ["tea", 26.6], ["your", 1.6], ["hot", 1.3], ["water", 1.0]], vals = [46.8, 26.6, 1.6, 1.3, 1.0]; T(110, 130, "A made-up list", "sm q", P, "start"); const PL = [45, 25, 12, 8, 5, 3, 2], cum = PL.map((_, i) => PL.slice(0, i + 1).reduce((a, c) => a + c, 0)), pr = PL.map((v, i) => { const g = G(P), y = 220 + i * 100; g.r = box(200 + (cum[i] - v) * 7.6, y - 40, v * 7.6 - 3, 80, i < 4 ? RED : GREY, g, { rx: 6 }); T(180, y + 16, v + "%", "sm", g, "end"); return g; }), pl = ln(`M${200 + 90 * 7.6} 160V880`, BLUE, 8, P, { "stroke-dasharray": "20 14" }), pt = T(200 + 90 * 7.6, 940, "90%", "blue lg", P), pc = T(0, 0, "", "sm bare", P);
const D = G(), d1 = G(D), d2 = G(D); T(110, 150, "Once upon a …", "", d1, "start"); T(1010, 150, "1 word", "red", d1, "end"); dot(130, 230, 16, RED, d1); T(110, 370, "The cat sat on the …", "", d2, "start"); T(1010, 370, "781 words", "red", d2, "end"); const dd = add("path", { fill: RED }, d2), dpos = Array.from({ length: 781 }, (_, i) => [118 + (i % 44) * 20.6, 430 + Math.floor(i / 44) * 29]);
const F1 = G(), fs = [["1. shape", "temperature", GOLD], ["2. cut", "top-k or top-p", BLUE], ["3. pick", "roll the dice", RED]].map(([a, b, c], i) => { const g = G(F1), y = 240 + i * 300; box(180, y - 95, 600, 190, c, g, { rx: 26 }); T(480, y - 10, a, i ? "on" : "bare", g); T(480, y + 56, b, i ? "on sm" : "bare sm", g); if (i < 2) { const a2 = arr(GREY, g, 18); a2.to(480, y + 102, 480, y + 198); } return g; }), kb = [0, 1, 2].map((i) => { const g = put(G(F1), 900, 240 + i * 300); dot(0, 0, 66, INK, g); g.k = ln("M0 -22V-52", GOLD, 13, g); return g; });
const Q = G(), qv = [50, 30, 15, 5], qr = qv.map((v, i) => { const g = G(Q), y = 240 + i * 150; T(230, y + 18, v + "%", "", g, "end"); g.r = box(260, y - 50, v * 13, 100, BLUE, g, { rx: 8 }); return g; }), qs = T(560, 900, "50 + 30 = 80", "lg red", Q);
lesson((t) => {
  op(A, show(0.1, "topk-0.3")); br.forEach((e, i) => op(e, go(0.8 + i * 0.012, 0.3))); [tl, tx].forEach((e) => op(e, go("open:fifty-0.4"))); op(bl, go("open:best-0.2")); op(tb, go("tail:twenty-0.3")); const cc = go("cut:cut-0.2", 0.8); put(sc, 868, mix(-200, 700, cc)); op(sc, cc); cc > 0 && op(tx, 1 - clamp(cc * 3)); [tl, t2].forEach((e) => cc > 0.95 && op(e, 1 - 0.85 * go("cut:tail-0.1")));
  const last = t > at("end-0.3"); op(K, last ? 0 : show("topk-0.1", "prob-0.3")); const s = go("topk:share-0.2", 1); ks.b.forEach((q, i) => { const k = go(aft("topk", i * 0.08), 0.4); ks.to(i, q.v * (1 + (1 / 0.392 - 1) * s) * k, k); });
  op(Rr, show("prob-0.1", "topp-0.3")); op(r1, go("prob:once-0.3")); op(rt, go("prob:many-0.2")); bad.forEach((e, i) => cross && op(e, go(aft("prob:ten#2", i * 0.05 - 0.2), 0.3) * (1 - 0.6 * go("prob:only-0.2")))); op(r2, go("prob:my-0.2")); op(rt2, go("prob:few-0.2"));
  op(P, show("topp-0.1", "adapt-0.3")); const n = 7 * line("topp:add-0.2", 4); pr.forEach((g, i) => { op(g, 0.25 + 0.75 * (i < 4 ? go(aft("topp:add", i * 0.6 - 0.2), 0.4) : 0)); op(g, i < 4 ? 0.2 + 0.8 * go(aft("topp:add", i * 0.6 - 0.2), 0.4) : 0.35); }); op(pl, go("topp:ninety-0.4")); op(pt, go("topp:ninety-0.4"));
  op(D, last ? go("end-0.2") : show("adapt-0.1", "both-0.3")); op(d1, last ? 1 : go("adapt:once-0.2")); op(d2, last ? 1 : go("adapt:the#2-0.2")); const m = Math.round(781 * (last ? 1 : line("adapt:seven-0.3", 1.6))); set(dd, { d: dpos.slice(0, m).map(([x, y]) => `M${x - 7} ${y}a7 7 0 1 0 14 0a7 7 0 1 0 -14 0`).join("") });
  op(F1, show("both-0.1", "quiz-0.4")); fs.forEach((g, i) => op(g, go(["both:shape-0.2", "both:cut-0.2", "both:pick-0.2"][i]))); kb.forEach((g, i) => { op(g, go("tip:build-0.2") * (i < 2 ? 1 : 0)); set(g.k, { transform: `rotate(${i === 0 ? mix(-60, 20, go("tip:change-0.2", 1.2)) : 30})` }); });
  op(Q, show("quiz-0.1", "end-0.4")); qr.forEach((g, i) => { op(g, go(["quiz:fifty-0.2", "quiz:thirty-0.2", "quiz:fifteen-0.2", "quiz:five-0.2"][i]) * (i > 1 ? 1 - 0.75 * go("answer-0.1") : 1)); set(g.r, { fill: i < 2 && t > at("answer") ? RED : BLUE }); }); op(qs, go("answer:fifty-0.2"));
});""")

# ---------------------------------------------------------------- I4
page("I4-same-question-different-answer", "Same question, different answer", "dice-0.3",
 d(330,"say","A kind of dice","dice","story-0.3") + d(530,"mid","likely words win often, not always","dice:likely-0.2","story-0.3") + d(330,"say","One beginning","story","fork-0.3") + d(430,"say red","many stories","ends","fork-0.3") + d(530,"mid q","GPT-2 Large, temperature 0.8","story","fork-0.3") + d(330,"say","One word changes everything after it","fork","seed-0.3")
 + d(330,"title red","seed","seed:called-0.2","zero-0.3") + d(480,"say","same seed, usually the same text","seed:same-0.2","zero-0.3") + d(330,"say","Temperature 0: always the top word","zero:temperature-0.2","lab-0.3") + d(330,"title red","1,000 → 80","lab:eighty-0.3","good-0.3") + d(480,"say","times asked, different answers","lab:eighty-0.3","good-0.3") + d(650,"mid q","Thinking Machines Lab, 2025","lab:test-0.2","good-0.3")
 + d(330,"say","Ideas: a gift","good:ideas-0.2","quiz-0.4") + d(430,"say","Facts: a test","good:facts-0.2","quiz-0.4"),
 [(400,"say","3 times the same. Surely right?")], [(660,"eq red","no","answer")],
 "A little chance in every word. Ask again, and check.", "I5 Why answers appear bit by bit", KIT + IN + LISTS + r"""
const A = G(), aq = [0, 1].map((i) => { const g = G(A), y = 170 + i * 460; bubble(420, y - 70, 590, 130, g, "r", "#cfdcec"); T(715, y + 14, "Name a nice pet.", "bare", g); return g; }), aa = ["A cat. It is calm.", "A parrot. It can talk."].map((s, i) => { const g = G(A), y = 370 + i * 460; bubble(130, y - 70, 640, 130, g, "l"); T(450, y + 14, s, "bare", g); return g; });
const D = G(), dc = die(D), sg = [["edge", 45, RED], ["floor", 30, BLUE], ["bed", 17, GOLD], ["roof", 8, GREEN]]; let sx = 120; const seg = sg.map(([w, v, c], i) => { const W = v * 8.8, r = box(sx, 640, W - 4, 130, c, D, { rx: 8 }); if (i < 3) T(sx + W / 2, 722, w, i === 2 ? "bare" : "on", D); else T(sx + W / 2, 830, w, "sm", D); r.X = sx; r.W = W; sx += W; return r; }), ptr = add("path", { d: "M-30 -60H30L0 0Z", fill: INK }, D), dr = T(560, 960, "", "lg", D);
const S = G(), sh = card(110, 160, 900, ["The little robot opened the door", "and saw a …"], S), en = [["man sitting there. He was", "wearing a black suit."], ["bright red beam of light in the", "middle of the room."], ["bundle of letters and cash", "on the table."], ["wet washcloth lying there."]].map((l, i) => { const g = card(200, [385, 575, 765, 930][i], 810, l, S, { edge: [RED, BLUE, GOLD, GREEN][i], cls: "sm bare", lh: 56 }); return g; }), ea = en.map((g, i) => ln(`M150 262V${[385, 575, 765, 930][i]}H190`, [RED, BLUE, GOLD, GREEN][i], 8, S)); 
const F1 = G(), node = (x, y, s, c, d) => { const g = put(tile(wide(s, 48) + 44, 84, s, c, F1, c === GOLD ? "bare" : "on"), x, y); g.d = d; return g; }, tr = [[170, 540, "a", INK, 0], [370, 290, "man", RED, 1], [370, 790, "beam", BLUE, 1], [640, 170, "sitting", RED, 2], [640, 400, "with", RED, 2], [640, 680, "of", BLUE, 2], [640, 900, "came", BLUE, 2], [900, 110, "there", RED, 3], [900, 230, "alone", RED, 3], [900, 340, "a", RED, 3], [900, 460, "no", RED, 3], [900, 620, "light", BLUE, 3], [900, 740, "fire", BLUE, 3], [900, 850, "from", BLUE, 3], [900, 960, "down", BLUE, 3]], par = [-1, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], fl = tr.map((n, i) => { if (!i) return null; const p = tr[par[i]], w1 = wide(p[2], 48) / 2 + 22, w2 = wide(n[2], 48) / 2 + 22; const e = ln(`M${p[0] + w1} ${p[1]}C${(p[0] + n[0]) / 2} ${p[1]} ${(p[0] + n[0]) / 2} ${n[1]} ${n[0] - w2} ${n[1]}`, n[3], 9, F1); e.d = n[4]; return e; }), ft = tr.map((n) => node(...n));
const E = G(), er = [0, 1].map((r) => { const g = G(E), y = 270 + r * 400; put(tile(200, 130, "42", GOLD, g, "bare"), 210, y); T(210, y + 125, "seed", "sm q", g); g.d = [3, 5, 1, 6].map((n, i) => { const e = put(die(g), 440 + i * 165, y, 1.1); e.to(n); return e; }); T(690, y + 125, r ? "run 2" : "run 1", "sm q", g); return g; }), eq = T(560, 960, "the same rolls", "red lg", E);
const Z = G(), zh = hbars([["edge", 8.3], ["floor", 6.8], ["bed", 5.0]], Z, { y: 260, dy: 140, h: 90, s: 54 }), zp = tick(960, 250, Z), LB = G(), lg = add("path", { fill: BLUE }, LB), lh = add("path", { fill: RED }, LB), lp = Array.from({ length: 1000 }, (_, i) => [118 + (i % 40) * 22.6, 160 + Math.floor(i / 40) * 28]); T(110, 110, "asked 1,000 times", "sm blue", LB, "start"); const l8 = T(110, 960, "80 different answers", "red", LB, "start"), l8p = Array.from({ length: 80 }, (_, i) => [620 + (i % 16) * 26, 915 + Math.floor(i / 16) * 26]);
const O = G(), o1 = G(O), o2 = G(O); [["a kite shop", RED], ["a night train", BLUE], ["a talking tree", GREEN]].forEach(([s, c], i) => put(tile(290, 110, s, c, o1), 255 + i * 305, 300).say.setAttribute("style", "font-size:46px")); T(110, 190, "a story idea?", "", o1, "start"); T(110, 580, "a date?", "", o2, "start"); const od = ["1912", "1908", "1921"].map((s, i) => put(tile(290, 110, s, CREAM, o2, "bare", { stroke: INK, "stroke-width": 6 }), 255 + i * 305, 690)), ox = T(560, 880, "do not trust it", "red lg", o2);
const Q = G(), qd = [0, 1, 2].map((i) => put(tile(290, 130, "1912", CREAM, Q, "bare", { stroke: INK, "stroke-width": 6 }), 255 + i * 305, 400)), qb = book(150, 210, BLUE, Q), qt = T(560, 900, "check somewhere else", "", Q); put(qb, 560, 800);
const dots = (l, r) => l.map(([x, y]) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`).join("");
lesson((t) => {
  op(A, show(0.1, "dice-0.3")); op(aq[0], go("open:ask-0.2")); op(aa[0], go("open:question")); op(aq[1], go("open:again-0.3")); op(aa[1], go("open:answer-0.2"));
  op(D, show("dice-0.1", "story-0.3")); const rolls = [0.2, 0.62, 0.35, 0.88, 0.1, 0.55, 0.97, 0.3], k = Math.max(0, (t - at("dice:rolls")) / 1.1), j = Math.floor(k), f = clamp((k - j) * 2.2), hit = mix(j ? rolls[(j - 1) % 8] : 0.02, rolls[j % 8], f * f * (3 - 2 * f)), X = 120 + hit * 880, on = f > 0.97 && t > at("dice:rolls"); put(ptr, X, 630); put(dc, 560, 360 - 90 * Math.sin(Math.PI * f), 1.9, 360 * f); dc.to(on ? [2, 4, 3, 6, 1, 4, 6, 3][j % 8] : 1 + (Math.floor(t * 12) % 6)); const w = seg.findIndex((s) => X < s.X + s.W); seg.forEach((s, i) => op(s, !on || i === w ? 1 : 0.55)); set(dr, { text: on ? sg[w][0] : "" });
  op(S, show("story-0.1", "fork-0.3")); op(sh, go("story:the-0.3")); en.forEach((g, i) => { const m = go(["ends-0.1", "ends:bright-0.3", "ends:bundle-0.3", "ends:wet-0.3"][i]); op(g, m); op(ea[i], m); });
  const last = t > at("end-0.3"); op(F1, last ? go("end-0.2") : show("fork-0.1", "seed-0.3")); const lv = ["fork-0.1", "fork:different-0.2", "fork:every-0.2", "fork:grow-0.4"]; ft.forEach((e) => op(e, last ? 1 : go(lv[e.d]))); fl.forEach((e) => e && op(e, last ? 1 : go(lv[e.d])));
  op(E, show("seed-0.1", "zero-0.3")); er.forEach((g, r) => { op(g, go(r ? "seed:same-0.2" : "seed-0.1")); g.d.forEach((e, i) => op(e, go(aft(r ? "seed:same" : "seed:seed", i * 0.25), 0.3))); }); op(eq, go("seed:usually-0.2"));
  op(Z, show("zero-0.1", "lab-0.3")); zh.b.forEach((q, i) => { const u = go(aft("zero", i * 0.15), 0.6); zh.to(i, q.v * u, u * (i ? 1 - 0.6 * go("zero:always-0.2") : 1)); }); op(zp, go("zero:top-0.2")); op(LB, show("lab-0.1", "good-0.3")); set(lg, { d: dots(lp.slice(0, Math.round(1000 * line("lab:thousand-0.8", 2))), 8) }); const e8 = line("lab:eighty-0.3", 1); set(lh, { d: dots(l8p.slice(0, Math.round(80 * e8)), 9) }); op(l8, go("lab:eighty-0.3"));
  op(O, show("good-0.1", "quiz-0.4")); op(o1, go("good:ideas-0.2")); op(o2, go("good:facts-0.2")); od.forEach((e, i) => op(e, go(aft("good:three", i * 0.35 - 0.2), 0.3))); op(ox, go("good:trust-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); qd.forEach((e, i) => op(e, go(aft("quiz:same", i * 0.3 - 0.2), 0.3))); op(qb, go("answer:check-0.2")); op(qt, go("answer:check-0.2"));
});""")

# ---------------------------------------------------------------- I5
page("I5-why-answers-appear-bit-by-bit", "Why answers appear bit by bit", "real-0.3",
 d(330,"say","One token at a time","real:token-0.6","wait-0.3") + d(530,"mid","the last word does not exist yet","real:last-0.2","wait-0.3") + d(330,"say","Wait for everything?","wait","stream-0.3") + d(330,"title red","streaming","stream:called-0.2","stop-0.3") + d(480,"say","each piece as soon as it is ready","stream:called-0.2","stop-0.3")
 + d(330,"say","A hidden token: I am done","stop:special-0.2","ask-0.3") + d(330,"say","The chance of the stop token","ask","limit-0.3") + d(530,"mid q","Qwen2.5 0.5B, a small open chat model","ask:small-0.2","limit-0.3") + d(330,"say","A length limit from outside","limit","tip-0.3") + d(330,"say","You can go on, or stop it","tip","quiz-0.4"),
 [(400,"say","Did the model choose to stop?")], [(660,"eq red","probably not","answer")],
 "One token at a time, until the token that says: done", "J1 Where the text comes from", KIT + IN + LISTS + r"""
const W = ["The", "sea", "looks", "blue", "because", "water", "takes", "away", "red", "light", "."];
// A phone, 380 by 720; its screen group is g.s.
const phone = (x, y, p, k = 1) => { const g = put(G(p), x, y, k); box(-200, -370, 400, 740, INK, g, { rx: 46 }); box(-176, -320, 352, 640, CREAM, g, { rx: 16 }); g.s = G(g); return g; };
const A = G(), ab = bubble(130, 180, 860, 330, A, "l"), al = ["The sea looks blue because", "water takes away red light."], at2 = para(180, 300, al, "bare", A, "start", 90), cur = box(0, 0, 8, 60, RED, A), ar = put(bot(A), 260, 750, 1.15);
const B = G(), b1 = row(W.slice(0, 5), 560, 330, B, { h: 108 }), b2 = row(W.slice(5), 560, 540, B, { h: 108 }), bt = [...b1.all, ...b2.all], bh = bt.map((e) => put(tile(e.w, 108, "", "none", B, "bare", { stroke: GREY, "stroke-width": 5, "stroke-dasharray": "14 12" }), e.X, e.Y)), br = put(bot(B), 560, 830, 1);
const P = G(), p1 = phone(320, 500, P, 1.05), p2 = phone(800, 500, P, 1.05), sp = ln("M0 -50A50 50 0 1 1 -50 0", BLUE, 14, p1.s), l1 = T(320, 970, "all at once", "sm", P), l2 = T(800, 970, "bit by bit", "sm red", P), ptx = ["The sea looks", "blue because", "water takes", "away red light."], pt = para(-155, -230, ptx, "sm bare", p2.s, "start", 80), pa = para(-155, -230, ptx, "sm bare", p1.s, "start", 80);
const S = G(), sr = row(["Tokyo", "."], 330, 380, S, { h: 116 }), stp = put(tile(330, 116, "I am done", RED, S), 0, 380), gh = put(tile(346, 132, "", "none", S, "bare", { stroke: RED, "stroke-width": 6, "stroke-dasharray": "16 12" }), 0, 380), sb = put(bot(S), 330, 740, 1.1), sm = put(man(BLUE, S), 820, 740, 1.1), sq = T(820, 560, "you never see it", "sm q", S);
const Q5 = ["The", "capital", "of", "Japan", "is", "Tokyo", "."], R2 = G(), rq = card(110, 130, 900, ["What is the capital of Japan?"], R2, { edge: BLUE }), rr = row(Q5, 560, 330, R2, { h: 100, pad: 34, gap: 8 }), ax = ln("M130 860H1010", INK, 5, R2), rb = rr.all.map((e) => box(e.X - 36, 860, 72, 0, RED, R2, { rx: 5 })), rv = rr.all.map((e) => T(e.X, 840, "0%", "sm red", R2)), rl = T(560, 930, "chance that the model stops after this token", "sm q", R2); 
const Lm = G(), lt = ["Dear neighbours, on Friday", "we meet in the garden. Please", "bring a chair, a cup, and if", "you like, something to"], lp = para(150, 260, lt, "", Lm, "start", 105), lw = box(95, 640, 930, 26, INK, Lm), ll = T(560, 750, "longest length allowed", "sm", Lm), lh2 = G(Lm); [...Array(9)].forEach((_, i) => ln(`M${130 + i * 110} 668L${100 + i * 110} 700`, INK, 7, lh2));
const Tp = G(), t1 = G(Tp), t2 = G(Tp); bubble(420, 170, 560, 140, t1, "r", "#cfdcec"); T(700, 262, "Continue.", "bare", t1); T(110, 430, "… something to eat.", "", t1, "start"); dot(560, 720, 130, RED, t2); box(505, 665, 110, 110, CREAM, t2, { rx: 12 }); T(560, 930, "stop", "red lg", t2);
const Q = G(), qc = card(110, 330, 900, ["To bake the bread, first mix", "the flour with warm water and"], Q), qe = box(560, 345, 8, 0, RED, Q), qa = ["length limit", "lost connection"].map((s, i) => put(tile(400, 120, s, i ? GREY : RED, Q), 330 + i * 460, 660));
lesson((t) => {
  const last = t > at("end-0.3"); op(A, show(0.1, "real-0.3")); typed(at2, al, (t - 0.9) * 2.6); ar.look(0.5, -0.9, t); op(cur, 0);
  op(B, last ? go("end-0.2") : show("real-0.1", "wait-0.3")); const n = last ? 11 * line("end", 3) : line("real:makes-0.2", at("real.end") - at("real:makes") + 0.6) * 9; bt.forEach((e, i) => op(e, clamp((n - i) * 3))); bh.forEach((e, i) => op(e, 1 - clamp((n - i) * 3))); br.look(Math.sin(n), -0.9, t);
  op(P, show("wait-0.1", "stop-0.3")); set(sp, { transform: `rotate(${(t * 200) % 360})` }); const done = at("stream:start"), u = clamp((t - at("stream")) / (done - at("stream"))); op(sp, u < 1 ? 1 : 0); pa.forEach((e) => op(e, u >= 1 ? 1 : 0)); typed(pt, ptx, t > at("stream") ? 11 * u : 0); op(p2, go("stream-0.1")); op(l2, go("stream-0.1"));
  op(S, show("stop-0.1", "ask-0.3")); const sx = sr.x1 + 200; put(stp, sx, 380); put(gh, sx, 380); const v = go("stop:special-0.2") * (1 - 0.85 * go("stop:never-0.2")); op(stp, v); op(gh, go("stop:special-0.2")); op(sm, go("stop:you-0.2")); op(sq, go("stop:never-0.2")); sb.look(0.6, -0.8, t); 
  op(R2, show("ask-0.1", "limit-0.3")); op(rq, go("ask:what-0.3")); const wt = ["rise:the-0.1", "rise:capital-0.1", "rise:of-0.1", "rise:japan-0.1", "rise:is-0.1", "rise:tokyo-0.1", "rise:full-0.2"]; rr.all.forEach((e, i) => op(e, go(wt[i], 0.3))); op(ax, go("ask:watch-0.2")); op(rl, go("ask:watch-0.2")); rb.forEach((e, i) => { const h = i === 6 ? 99.9 * go("rise:jumps-0.2", 0.8) : 0; set(e, { y: 860 - h * 4, height: h * 4 }); set(rv[i], { text: i === 6 && h > 0.5 ? h.toFixed(1) + "%" : "0%", y: 838 - h * 4 }); op(rv[i], go(aft(wt[i].split("-")[0], 0.2), 0.3)); });
  op(Lm, show("limit-0.1", "tip-0.3")); typed(lp, lt, clamp((t - at("limit")) / (at("limit:breaks") - at("limit"))) * 24); [lw, ll, lh2].forEach((e) => op(e, go("limit:longest-0.4")));
  op(Tp, show("tip-0.1", "quiz-0.4")); op(t1, go("tip:continue-0.4")); op(t2, go("tip:press-0.3")); put(t2, 0, 0);
  op(Q, show("quiz-0.1", "end-0.4")); op(qe, 0); qa.forEach((e, i) => op(e, go(i ? "answer:connection-0.4" : "answer:length-0.2")));
});""")
