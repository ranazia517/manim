"""Module A, Meet the machine that writes: words and pictures of its five lessons."""
from kit import *

GPT3 = "Brown et al., Language Models are Few-Shot Learners (2020): https://arxiv.org/abs/2005.14165"
GPT2 = "Radford et al., Language Models are Unsupervised Multitask Learners, the GPT-2 paper (2019): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf"
B1B = "3Blue1Brown, Large Language Models explained briefly: https://www.3blue1brown.com/lessons/mini-llm"
HALL = "Kalai et al., Why Language Models Hallucinate (2025): https://arxiv.org/abs/2509.04664"

script("A1-what-is-an-llm", title="What is a large language model?", yt="What Is an LLM? Explained for Everyone | ABC of LLMs A1",
 about="You type a question and an answer appears. Who wrote it? This lesson takes the name large language model apart, one word at a time, with no maths and no computer knowledge needed.",
 learn=["What LLM stands for", "What each of the three words means", "Where the model learned its language", "Why it writes answers instead of looking them up"],
 refs=[GPT3, "Kimi Team, Kimi K2, a model with one trillion parameters (2025): https://arxiv.org/abs/2507.20534", "Llama Team, The Llama 3 Herd of Models, trained on about 15 trillion tokens of text (2024): https://arxiv.org/abs/2407.21783", B1B],
 tags=["what is an LLM", "what is ChatGPT", "language model", "AI for kids"],
 lines=[
 ("ask", "You type a question. Why is the sky blue? A moment later an answer appears, word by word.", 1.2, "Who is writing?"),
 ("who", "Nobody is sitting there typing. The answer is written by a computer program. It is called a large language model, or LLM for short.", .9),
 ("words", "Let us take that name apart.", .5, "The name, word by word"),
 ("language", "Language, because it works with words. English, Urdu, Arabic, and even computer code.", .9),
 ("model", "Model, because it is a pattern made of numbers. It is not a list of answers.", .9),
 ("learned", "It learned that pattern by reading. Books, web pages, articles and code. More text than you could read in thousands of years.", 1, "How it learned"),
 ("large", "And large, because the pattern holds billions of numbers. Some models hold a trillion.", 1.2),
 ("make", "So when you ask, the model does not pull a finished answer out of a drawer. It writes a new one, using the pattern.", 1, "Writing, not looking up"),
 ("quiz", "Your turn. Is an LLM more like a library, or more like a writer who has read the whole library?", 4.5, "Your turn"),
 ("answer", "The writer. It does not keep the books. It keeps what it learned from them, and it can remember wrongly.", 1),
 ("end", "An LLM is a program that learned from text, and writes more of it.", 1)])

script("A2-guess-the-next-word", title="Guess the next word", yt="The One Simple Game Behind Every AI Answer | ABC of LLMs A2",
 about="Finish this sentence: the cat sat on the... You just did what a language model does. This lesson shows the real chances one model gives to each next word, and how a whole sentence grows from one small guess at a time.",
 learn=["How an LLM writes one word at a time", "What it means to give every word a chance", "Real next-word chances from the model GPT-2", "Why guessing well needs knowledge"],
 refs=[GPT2, "The chances on screen were computed with GPT-2 Large: https://huggingface.co/openai-community/gpt2-large", B1B, "Models work with pieces of words, called tokens. Lesson E1 explains them."],
 tags=["next word prediction", "how ChatGPT works", "language model", "GPT-2"],
 lines=[
 ("start", "Finish this sentence. The cat sat on the.", 1.6, "Finish the sentence"),
 ("you", "Perhaps you thought of mat, or bed, or floor. You did not think of Tuesday.", .8),
 ("game", "A language model plays the same game. It gives every word it knows a chance.", .7, "Every word gets a chance"),
 ("bars", "These are real numbers from an older model, called GPT-2. Edge, eight in a hundred. Floor, seven. Bed, five.", .8),
 ("low", "Mat? Less than one in a hundred. And Tuesday? Almost never.", 1.1),
 ("pick", "Let us take the top word, edge, and add it to the sentence.", .8, "Add it and repeat"),
 ("loop", "Then the model plays again, with the longer sentence. And again. The cat sat on the edge of the bed, staring at the ceiling.", 1.3),
 ("why", "It sounds too simple. But to guess well, you must know a lot.", .6, "Why guessing needs knowledge"),
 ("fact", "The capital of Japan is. For that, you need a fact. Two plus three is. For that, you need a sum. The thief was. For that, you must follow the whole story.", 1),
 ("so", "So by learning to guess, the model picks up grammar, facts, and some reasoning.", 1),
 ("quiz", "Your turn. What comes next? Twinkle, twinkle, little.", 4, "Your turn"),
 ("answer", "Star. You have heard it so often that you are almost sure. GPT-2 is too. It says ninety two in a hundred.", 1),
 ("end", "Guess the next word, add it, and repeat.", 1)])

script("A3-what-can-it-do", title="What can it do today?", yt="What Can AI Do Today? One Lost Cat, Six Jobs | ABC of LLMs A3",
 about="Mina has lost her cat, Biscuit. Follow her through one afternoon and see six things that today's language models can help with: writing, translating, explaining, seeing, talking and coding.",
 learn=["Six everyday jobs for a language model", "How models work with photos and speech, not only text", "What tools such as web search add", "Why you still check the result"],
 refs=["OpenAI, GPT-4o System Card, a model for text, pictures and sound (2024): https://arxiv.org/abs/2410.21276", "Gemini Team, Gemini, a Family of Highly Capable Multimodal Models (2023): https://arxiv.org/abs/2312.11805", "Schick et al., Toolformer, Language Models Can Teach Themselves to Use Tools (2023): https://arxiv.org/abs/2302.04761"],
 tags=["what can ChatGPT do", "uses of AI", "AI translation", "multimodal AI"],
 lines=[
 ("open", "This is Biscuit. Mina cannot find him anywhere. Let us see how a language model can help her.", .8, "A lost cat"),
 ("write", "First, it writes. Mina gives it a few facts, and it makes a poster.", 1, "Six jobs"),
 ("translate", "It translates. Now the neighbours can read the poster in Urdu.", 1.1),
 ("explain", "It explains. Her little brother asks why cats hide, and he gets an answer that he understands.", 1),
 ("see", "It sees. Many models can look at a photo. An orange cat, under a blue car.", 1.1),
 ("talk", "It listens and speaks. So Mina can ask for help while she walks.", 1),
 ("code", "And it writes computer code. Here it makes a small web page, where people can say that they saw him.", 1.1),
 ("tools", "Give it tools, and it can also search the web, or put a reminder in a calendar.", .9, "Tools and checks"),
 ("note", "Not every model does every job, and each job can go wrong. So Mina reads the poster before she prints it.", 1),
 ("quiz", "Your turn. Which job does not fit? Fix the spelling. Make it shorter. Or tell her exactly where Biscuit is now.", 4.5, "Your turn"),
 ("answer", "Where he is now. The model has no way to know that. It could only guess.", 1),
 ("end", "It works with words, pictures and sound. You check the result.", 1)])

script("A4-what-can-it-not-do", title="What can it not do?", yt="5 Things AI Cannot Do (Know Before You Trust It) | ABC of LLMs A4",
 about="A language model writes so smoothly that it is easy to think it knows everything. Here are five limits in plain words, so you know when to trust it and when to check.",
 learn=["Why its knowledge stops at a date", "How it can be wrong and still sound sure", "What it does and does not know about you", "Why a new chat starts empty", "Why words about feelings are not proof of feelings"],
 refs=[HALL, "NASA, Earth's Moon, on average 384,400 km away: https://science.nasa.gov/moon/facts/", "Cheng et al., Dated Data, Tracing Knowledge Cutoffs in Large Language Models (2024): https://arxiv.org/abs/2403.12958", "Butlin et al., Consciousness in Artificial Intelligence (2023): https://arxiv.org/abs/2308.08708"],
 tags=["limits of AI", "AI hallucination", "can I trust ChatGPT", "knowledge cutoff"],
 lines=[
 ("open", "It writes so well that you could think it knows everything. It does not. Here are five limits.", .7, "Five limits"),
 ("news", "One. Its learning stopped on a certain day. Without a web search, it has not heard this morning's news.", 1),
 ("wrong", "Two. It can be wrong and still sound sure. It was built to write likely words, not to check the truth.", 1.1),
 ("you", "Three. It does not know you. It sees only what is in the chat, and what the app has saved or connected.", 1),
 ("remember", "Four. It does not learn from you while you talk. A new chat starts with an empty page, unless the app keeps notes.", 1.1),
 ("feel", "Five. It can write, I am sad. That is no proof that it feels sad. It has read how people write about feelings.", 1),
 ("use", "None of this means that you should not use it. It tells you when to check.", 1, "When to check"),
 ("quiz", "Your turn. You ask for today's bus times, in an app that cannot search the web. Can you trust the answer?", 4.5, "Your turn"),
 ("answer", "No. The times could be old, or made up. Ask the bus company.", 1),
 ("end", "Great with words. Not a source of truth on its own.", 1)])

script("A5-model-chatbot-app", title="Model, chatbot, app", yt="GPT vs ChatGPT: Model, App and You | ABC of LLMs A5",
 about="People say: I asked the AI. But three things work together: a model, an app, and you. Think of an engine, a car and a driver, and a lot of confusing names suddenly make sense.",
 learn=["The difference between a model and an app", "Why GPT and ChatGPT are not the same thing", "Why one model gives different answers in different apps", "Who is responsible for what"],
 refs=["OpenAI, Models: https://platform.openai.com/docs/models", "Anthropic, Models overview: https://docs.claude.com/en/docs/about-claude/models/overview", "Google, Gemini models: https://ai.google.dev/gemini-api/docs/models"],
 tags=["GPT vs ChatGPT", "AI model vs app", "chatbot", "Claude", "Gemini"],
 lines=[
 ("open", "People say, I asked the AI. But three different things work together there. Think of a car.", .8, "Engine, car, driver"),
 ("model", "The model is the engine. It turns words into more words. On its own, it has no buttons and no chat window.", 1),
 ("app", "The app is the car around it. The buttons, the chat window, your old chats, the web search.", 1),
 ("driver", "And you are the driver. You choose where to go, and you watch the road.", 1),
 ("names", "This explains the names. ChatGPT is an app. GPT is the family of models inside it. Claude and Gemini use one name for both.", 1.1, "Sorting out the names"),
 ("same", "One engine can sit in many cars. The same model can run a chatbot, a help desk, and a phone app.", 1),
 ("swap", "And one car can change engines. Many apps let you pick a fast model, or a stronger one.", 1.1),
 ("why", "It helps when something goes wrong. No web search? That is the app. A silly mistake? Probably the model. A vague question? That one is on us.", 1, "Finding the problem"),
 ("quiz", "Your turn. The same model gives different answers in two apps. How can that be?", 4.5, "Your turn"),
 ("answer", "Each app gives it different instructions, tools and settings. And there is some chance in every answer.", 1),
 ("end", "The model is the engine. The app is the car. You are driving.", 1)])

# ---------------------------------------------------------------- A1
page("A1-what-is-an-llm", "What is a large language model?", "who-0.3",
 d(330,"say","Who wrote this?","who","who:called-0.3") + d(330,"say","a large language model","who:called","words-0.3") + d(530,"big red","LLM","who:short-0.5","words-0.3")
 + d(300,"title","<span id='w1'>large</span>","words","make-0.3") + d(440,"title","<span id='w2'>language</span>","words","make-0.3") + d(580,"title","<span id='w3'>model</span>","words","make-0.3")
 + d(780,"mid","works with words","language:words-0.4","model-0.3") + d(780,"mid","a pattern of numbers","model:pattern","learned-0.3") + d(780,"mid","learned by reading","learned","large-0.3") + d(780,"mid","billions of numbers,<br>sometimes a trillion","large:billions-0.3","make-0.3")
 + d(330,"mid q","You ask a question","make","make:drawer-0.7") + d(330,"say","not looked up","make:drawer-0.5","quiz-0.4") + d(480,"say red","written new","make:writes-0.2","quiz-0.4"),
 [(400,"say","a library, or"), (490,"say","a writer who read it?")], [(640,"eq red","the writer","answer")],
 "It learned from text, and writes more of it", "A2 Guess the next word", KIT + r"""
// The chat.
const A = G(), q = bubble(330, 110, 640, 130, A, "r", BLUE, BLUE), qt = T(650, 193, "", "on", A), me = put(man(BLUE, A), 940, 390, 0.8), said = ["Sunlight has many", "colours. The air spreads", "blue light the most, so", "we see blue everywhere."], ab = bubble(300, 520, 700, 330, A, "l", CREAM), at4 = para(345, 600, said, "bare", A), b1 = bot(A);
const QUEST = "Why is the sky blue?";
// Language, model, reading, size.
const B = G(), langs = [["Hello", 300, 230, RED], ["سلام", 780, 270, BLUE], ["Bonjour", 215, 540, INK], ["مرحبا", 860, 560, GREEN], ["print(\"hi\")", 420, 800, INK], ["Hola", 800, 830, RED]].map(([s, x, y, c], i) => { const g = tile(s.length * 26 + 110, 130, s, c, B, i === 4 ? "mono on" : "on", { rx: 65 }); g.at = [x, y]; return g; }), b2 = bot(B);
const M = G(), rnd = rng(5), dots = Array.from({ length: 400 }, (_, i) => { const u = rnd(); return dot(0, 0, 1, u < 0.2 ? RED : u < 0.4 ? BLUE : u < 0.55 ? GREEN : INK, M, { "fill-opacity": 0.82 + 0.18 * rnd() }); }), few = Array.from({ length: 16 }, (_, i) => T(0, 0, (rnd() * 2 - 1).toFixed(2).replace("-", "−"), "sm on", M));
const K = G(), shelf = Array.from({ length: 14 }, (_, i) => { const g = book(52 + 16 * rnd(), 170 + 70 * rnd(), [RED, BLUE, GOLD, INK, GREEN][i % 5], K); g.r = rnd(); return g; }), b3 = bot(K); T(560, 960, "books, web pages, articles, code", "sm q", K);
// The drawer and the paper strip.
const D = G(), dr = G(D); for (let i = 0; i < 3; i++) { box(150, 300 + i * 150, 330, 134, SOFT, dr, { rx: 10, stroke: INK, "stroke-width": 6 }); box(270, 350 + i * 150, 90, 20, INK, dr, { rx: 10 }); } T(315, 840, "answers", "sm q", dr); const no = cross(315, 515, D, RED, 5.5), clip = add("clipPath", { id: "strip" }, D); box(560, 512, 480, 480, INK, clip); const sg = add("g", { "clip-path": "url(#strip)" }, D), paper = G(sg); box(600, 0, 390, 400, CREAM, paper, { stroke: INK, "stroke-width": 5 }); const pt = para(630, 90, ["Sunlight has", "many colours.", "The air spreads", "blue light most…"], "sm bare", paper, "start", 76), b4 = put(bot(D), 795, 420, 1.35);
// Library or writer.
const Q = G(), l1 = G(Q), l2 = G(Q); for (let r = 0; r < 3; r++) { let x = 130; for (let i = 0; i < 6; i++) { const w = 38 + 14 * rnd(); put(book(w, 120 + 34 * rnd(), [RED, BLUE, GOLD, INK, GREEN][(i * 2 + r) % 5], l1), x + w / 2, 430 + r * 190); x += w + 6; } ln(`M115 ${434 + r * 190}H460`, INK, 10, l1); } T(288, 900, "a library", "", l1); const wr = put(man(RED, l2), 790, 520, 1.6); box(620, 690, 350, 20, INK, l2, { rx: 8 }); box(700, 640, 150, 50, CREAM, l2, { stroke: INK, "stroke-width": 5 }); ln("M860 560L800 660", GOLD, 14, l2); T(795, 900, "a writer", "", l2); const ring = add("rect", { x: 585, y: 270, width: 420, height: 680, rx: 40, fill: "none", stroke: GOLD, "stroke-width": 12 }, Q);
lesson((t) => {
  const a = show(0.1, "words-0.3"); op(A, a); set(qt, { text: QUEST.slice(0, Math.floor(QUEST.length * line("ask:why-0.1", 1.3))) }); op(q, go("ask:type-0.2")); op(ab, go("ask:answer-0.3")); typed(at4, said, count(said) * line("ask:answer", 3)); op(me, 1); put(b1, 185, 860 + 5 * Math.sin(t * 2), 0.95 * (1 + 0.14 * show("who:program-0.2", "who:program+1.4"))); b1.look(0.5, -0.4, t);
  const hue = (id, from, to) => { const k = t >= at("words") && t < at("language") - 0.2 ? 1 : show(from, to, 0.3); $(id).style.color = k > 0.5 ? RED : "#8b8474"; }; hue("w1", "large", "make-0.3"); hue("w2", "language", "model-0.2"); hue("w3", "model", "large-0.2");
  op(B, show("words", "model-0.3")); put(b2, 550, 520 + 6 * Math.sin(t * 2), 1.5); b2.look(Math.sin(t), 0, t); langs.forEach((g, i) => { const k = go(["language:words", "language:urdu", "language:words+0.2", "language:arabic", "language:code", "language:words+0.4"][i], 0.5); put(g, mix(550, g.at[0], k), mix(520, g.at[1], k), k); op(g, k); });
  const mo = Math.max(show("model-0.1", "learned-0.3"), show("large-0.1", "make-0.3")), z = t > at("learned") ? track(0, ["large:billions-0.3", 2.6, 1]) : 0; op(M, mo); if (mo) { const s = mix(235, 46, z), n = 20; dots.forEach((e, i) => { const c = (i % n) - 9.5, r = Math.floor(i / n) - 9.5, x = 560 + c * s, y = 540 + r * s, vis = x > 90 && x < 1030 && y > 80 && y < 1010; set(e, { cx: x, cy: y, r: Math.max(14, mix(92, 17, z)), o: vis ? 1 : 0 }); }); few.forEach((e, i) => { const x = 560 + ((i % 4) - 1.5) * 235, y = 540 + (Math.floor(i / 4) - 1.5) * 235; set(e, { x, y: y + 15, o: z < 0.02 ? go("model:numbers-0.2") : 0 }); }); }
  op(K, show("learned-0.1", "large-0.3")); put(b3, 780, 480, 1.7); b3.look(-0.9, 0.2, t); shelf.forEach((g, i) => { const k = clamp((t - at("learned:reading") - i * 0.36) / 1.5), e = k * k; put(g, mix(130 + (i % 7) * 62, 780, e), mix(i < 7 ? 420 : 760, 560, e) - 130 * Math.sin(Math.PI * k), 1 - 0.8 * e, 40 * e); op(g, k >= 1 ? 0 : 1); });
  op(D, show("make-0.1", "quiz-0.4")); op(no, go("make:drawer", 0.3)); op(dr, 1 - 0.55 * go("make:writes")); op(paper, go("make:writes-0.2", 0.2)); put(paper, 0, mix(110, 512, line("make:writes", 3.2)) ); b4.look(0, 0.8, t);
  op(Q, show("quiz-0.1", "end-0.4")); op(l1, go("quiz:library-0.3") * (1 - 0.65 * go("answer"))); op(l2, go("quiz:writer-0.3")); op(ring, go("answer"));
  if (t > at("end-0.3")) { op(A, go("end-0.2")); typed(at4, said, count(said)); op(me, 1); }
});""", css="#art text.on.mono{fill:var(--paper)}")

# ---------------------------------------------------------------- A2
page("A2-guess-the-next-word", "Guess the next word", "you-0.3",
 d(330,"say","You just made a guess","you","game-0.3") + d(330,"say","every word gets a chance","game:every-0.2","pick-0.3") + d(560,"mid q","real numbers from GPT-2,<br>a model from 2019","bars","pick-0.3")
 + d(330,"say","1. guess","pick","why-0.3") + d(430,"say","2. add","pick:add-0.2","why-0.3") + d(530,"say red","3. repeat","loop:again-0.3","why-0.3")
 + d(330,"say","To guess well, you must know a lot","why:know-0.6","so-0.3") + d(330,"say","grammar","so:grammar-0.2","quiz-0.4") + d(430,"say","facts","so:facts-0.2","quiz-0.4") + d(530,"say","some reasoning","so:reasoning-0.2","quiz-0.4"),
 [(400,"say","What comes next?")], [(640,"eq red","star: 92%","answer:star")],
 "Guess the next word, add it, repeat", "A3 What can it do today?", KIT + r"""
const row = (words, y, p, w0 = 34) => { let x = 0; const g = G(p), out = words.map((s) => { const w = s.length * 25 + w0; const e = tile(w, 100, s, INK, g); e.x = x + w / 2; e.w = w; x += w + 14; return e; }); out.forEach((e) => put(e, e.x, 0)); g.w = x - 14; put(g, 560 - g.w / 2, y); g.all = out; return g; };
const A = G(), S1 = row(["The", "cat", "sat", "on", "the", "?"], 190, A), hole = S1.all[5]; set(hole.box, { fill: GOLD }); hole.say.setAttribute("class", "bare"); const kitty = put(cat(A), 560, 620, 2.1), cloud = [["mat", 230, 430], ["bed", 890, 430], ["floor", 210, 760], ["Tuesday", 880, 800]].map(([s, x, y], i) => { const g = tile(s.length * 26 + 90, 110, s, i === 3 ? CREAM : BLUE, A, i === 3 ? "bare q" : "on", i === 3 ? { stroke: GREY, "stroke-width": 5, "stroke-dasharray": "12 10", rx: 50 } : { rx: 50 }); g.at = [x, y]; return g; }), xT = cross(880, 800, A, RED, 2.4);
const B = G(), data = [["edge", 8.3], ["floor", 6.8], ["bed", 5.0], ["couch", 3.3], ["mat", 0.5], ["Tuesday", 0.0003]], bar = data.map(([w, v], i) => { const y = 340 + i * 112, g = G(B); T(320, y + 17, w, "", g, "end"); g.r = box(350, y - 36, 0, 72, i ? BLUE : RED, g, { rx: 8 }); g.n = T(0, y + 17, "", "q sm", g, "start"); g.v = v; return g; });
const D = G(), story = ["The cat sat on the edge", "of the bed, staring", "at the ceiling."]; box(110, 180, 900, 330, CREAM, D, { rx: 26, stroke: INK, "stroke-width": 6 }); const st = para(165, 285, story, "bare", D, "start", 84), rb = bot(D), loop = add("path", { fill: "none", stroke: GOLD, "stroke-width": 16, "stroke-linecap": "round" }, D), head = add("path", { fill: GOLD, d: "M-34 -8L34 -8L0 48Z" }, D);
const E = G(), qs = [["The capital of Japan is", "Tokyo", "a fact", BLUE], ["Two plus three is", "five", "a sum", RED], ["The thief was", "the gardener", "the whole story", GREEN]].map(([s, a, w, c], i) => { const g = G(E), y = 250 + i * 270; box(105, y - 95, 910, 210, CREAM, g, { rx: 24, stroke: PALE, "stroke-width": 5 }); g.s = T(150, y - 10, s + " …", "bare", g, "start"); g.a = T(150, y + 70, a, "bare", g, "start"); set(g.a, { style: `fill:${c}` }); g.w = T(975, y + 70, w, "bare q sm", g, "end"); return g; });
const Q = G(), S2 = row(["Twinkle,", "twinkle,", "little", "?"], 420, Q), h2 = S2.all[3]; set(h2.box, { fill: GOLD }); h2.say.setAttribute("class", "bare"); const star = add("path", { fill: GOLD, stroke: INK, "stroke-width": 8, "stroke-linejoin": "round", d: "M" + Array.from({ length: 10 }, (_, i) => { const a = -Math.PI / 2 + (i * Math.PI) / 5, r = i % 2 ? 62 : 140; return `${(r * Math.cos(a)).toFixed(1)} ${(r * Math.sin(a)).toFixed(1)}`; }).join("L") + "Z" }, Q);
const W0 = 5, total = count(story);
lesson((t) => {
  op(A, show(0.1, "bars-0.4")); S1.all.forEach((e, i) => { const k = go(["start:the", "start:cat", "start:sat", "start:on", "start:the#2", "start.end"][i], 0.3); op(e, k); }); op(kitty, 1); cloud.forEach((g, i) => { const k = go(["you:mat", "you:bed", "you:floor", "you:tuesday"][i], 0.4); op(g, k); put(g, g.at[0], g.at[1] + 6 * Math.sin(t * 1.6 + i), 0.6 + 0.4 * k); }); op(xT, go("you:tuesday+0.5", 0.3));
  if (t > at("bars-0.4")) { op(A, show("bars-0.4", "pick:add-0.4")); op(kitty, 0); cloud.forEach((g) => op(g, 0)); op(xT, 0); }
  op(B, show("bars", "pick:add-0.4")); const when = ["bars:edge", "bars:floor", "bars:bed", "bars:bed+0.6", "low:mat", "low:tuesday"]; bar.forEach((g, i) => { const k = go(when[i], 0.7), w = 62 * g.v * k; set(g.r, { width: Math.max(w, k ? 4 : 0) }); set(g.n, { x: 370 + w, text: i === 5 ? "0.0003%" : (g.v * k).toFixed(1) + "%", o: k }); op(g, t > at("pick") && i ? 1 - 0.6 * go("pick") : 1); });
  op(D, show("pick:add-0.1", "why-0.3")); const n = t < at("loop") ? W0 + go("pick:sentence-0.3", 0.1) : W0 + 1 + clamp((t - at("loop:cat")) / (at("loop.end") - at("loop:cat"))) * (total - W0 - 1) ; typed(st, story, Math.max(W0, t > at("loop:cat") ? Math.floor(n + 0.01) : n)); put(rb, 560, 790, 1.3); rb.look(Math.sin(t * 2) * 0.6, -0.9, t);
  const lk = go("loop:again-0.4", 0.7); set(loop, { d: "M190 545C90 640 120 800 370 800M750 800C1010 800 1030 640 935 590", o: lk }); put(head, 928, 580, 1, 150); op(head, lk);
  op(E, show("why-0.1", "quiz-0.4")); qs.forEach((g, i) => { op(g.s, go(["fact:the", "fact:two", "fact:the#2"][i], 0.4)); op(g.a, go(["fact:fact", "fact:sum", "fact:follow"][i])); op(g.w, go(["fact:fact", "fact:sum", "fact:follow"][i])); });
  op(Q, show("quiz-0.1", "end-0.4")); S2.all.forEach((e, i) => op(e, go(["quiz:twinkle", "quiz:twinkle#2", "quiz:little", "quiz.end"][i], 0.3) * 0.75 + 0.25)); const s = go("answer:star", 0.5); set(h2.say, { text: s > 0.1 ? "★" : "?" }); put(star, 560, 740, s * (1 + 0.05 * Math.sin(t * 5)), 8 * Math.sin(t * 2)); op(star, s);
  if (t > at("end-0.3")) { op(D, go("end-0.2")); typed(st, story, total); set(loop, { o: 1 }); op(head, 1); }
});""")

# ---------------------------------------------------------------- A3
page("A3-what-can-it-do", "What can it do today?", "write-0.3",
 "".join(d(330,"title red",w,i,o) + d(490,"say",x,i,o) for w, x, i, o in [
  ("write","a poster from a few facts","write","translate-0.3"), ("translate","from English to Urdu","translate","explain-0.3"), ("explain","for a child, or an expert","explain","see-0.3"),
  ("see","what is in a photo","see","talk-0.3"), ("talk","with your voice","talk","code-0.3"), ("code","a small web page","code","tools-0.3"), ("use tools","web search, calendar","tools","note-0.3")])
 + d(330,"say","Not every model does every job","note","note:mina-0.3") + d(330,"say red","Read before you print","note:mina","quiz-0.4"),
 [(400,"say","Which job does not fit?")], [(640,"eq red","“Where is he?”","answer")],
 "It works with words, pictures and sound. You check.", "A4 What can it not do?", KIT + r"""
const poster = (p) => { const g = G(p); sheet(-270, -390, 540, 780, g); const t = [T(0, -255, "LOST", "xl red bare", g), T(0, 170, "Biscuit", "lg bare", g), T(0, 250, "orange, and a little shy", "bare", g), T(0, 330, "Please call Mina", "bare blue", g)]; put(cat(g), 0, -60, 1.25); g.t = t; return g; };
const A = G(), big = put(cat(A), 560, 540, 2.6), mina = put(man(BLUE, A), 230, 840, 1.1), ask = bubble(150, 520, 300, 130, A, "l"), askT = T(300, 603, "Biscuit?", "bare", A);
const P = poster("art"), en = ["LOST", "Biscuit", "orange, and a little shy", "Please call Mina"], ur = ["گمشدہ بلی", "بسکٹ", "نارنجی اور شرمیلی", "مینا کو فون کریں"];
const E = G(), kid = put(man(GREEN, E), 880, 830, 0.95), k1 = bubble(520, 520, 420, 130, E, "r", GREEN, GREEN), k1t = T(730, 603, "Why do cats hide?", "on", E), r1 = put(bot(E), 210, 860, 1), k2 = bubble(110, 150, 780, 270, E, "l"), exp = ["Small, dark places feel safe.", "Nobody can surprise a cat", "that sits under a car."], k2t = para(155, 240, exp, "bare", E, "start", 72);
const S = G(); sheet(130, 150, 860, 600, S); box(160, 180, 800, 540, "#cfe0ea", S); box(160, 590, 800, 130, "#b9b2a2", S); const c1 = put(car(BLUE, S), 560, 660, 1.08), hid = put(cat(S), 565, 650, 0.62), eye = add("rect", { x: 470, y: 565, width: 190, height: 145, fill: "none", stroke: GOLD, "stroke-width": 9, rx: 12 }, S), cap = T(560, 870, "", "", S), capt = ["an orange cat, under a blue car"];
const K = G(); box(390, 160, 340, 660, INK, K, { rx: 50 }); box(412, 215, 296, 540, CREAM, K, { rx: 20 }); const wave = Array.from({ length: 9 }, (_, i) => box(440 + i * 27, 485, 15, 10, i % 2 ? RED : BLUE, K, { rx: 7 })), v1 = bubble(110, 240, 250, 120, K, "l", BLUE, BLUE), v1t = T(235, 318, "Where first?", "sm on", K), v2 = bubble(760, 480, 265, 180, K, "r"), v2t = para(785, 555, ["Look under", "cars nearby."], "sm bare", K, "start", 60), m2 = put(man(BLUE, K), 190, 560, 0.9);
const W = G(); sheet(110, 170, 900, 660, W); box(110, 170, 900, 76, INK, W, { rx: 14 }); [RED, GOLD, GREEN].forEach((c, i) => dot(155 + i * 42, 208, 13, c, W)); const src = ["<h1>Have you", "  seen him?</h1>", "<img cat>", "<button>", "  I saw him", "</button>"], cl = src.map((s, i) => add("text", { x: 145, y: 330 + i * 78, class: "mono", "xml:space": "preserve", text: s, style: "font-size:36px" }, W)), web = G(W); box(560, 246, 447, 581, SOFT, web); T(783, 340, "Have you seen him?", "sm bare", web); put(cat(web), 783, 515, 0.95); const bt = put(tile(270, 92, "I saw him", RED, web), 783, 715);
const Z = G(), r2 = put(bot(Z), 560, 560, 1.4), gl = G(Z); dot(0, 0, 80, CREAM, gl, { stroke: INK, "stroke-width": 16 }); ln("M58 58L125 125", INK, 26, gl); T(0, 16, "web", "sm bare", gl); const cal = G(Z); sheet(-110, -110, 220, 220, cal); box(-110, -110, 220, 60, RED, cal, { rx: 12 }); T(0, 50, "18:00", "bare", cal); const l1 = ln("M330 560H395", GOLD, 14, Z), l2 = ln("M725 560H790", GOLD, 14, Z);
const Q = G(), opts = ["Fix the spelling", "Make it shorter", "Tell me where he is"].map((s, i) => put(tile(640, 140, s, [INK, INK, INK][i], Q), 480, 320 + i * 210)), marks = [tick(900, 320, Q, GREEN, 1.6), tick(900, 530, Q, GREEN, 1.6), cross(905, 740, Q, RED, 1.6)];
const pen = ln("M285 0H0", RED, 9, P), okT = T(0, 0, "Biscuit", "red bare", P);
lesson((t) => {
  op(A, show(0.1, "write-0.3")); put(big, 610, 420 + 6 * Math.sin(t * 2), 2.3); op(ask, go("open:mina-0.2")); op(askT, go("open:mina-0.2"));
  const pv = Math.max(show("write-0.1", "explain-0.3"), show("note-0.1", "quiz-0.4"), go("end-0.2")), nt = t > at("note-0.2") && t < at("quiz"), u = t > at("translate:urdu-0.6") && t < at("explain"); op(P, pv); put(P, 560, 540, 1.12); const q = go("translate:urdu-0.6", 0.5), sq = t > at("translate") && t < at("explain") ? Math.abs(2 * q - 1) : 1; P.t.forEach((e, i) => { set(e, { text: u ? (q > 0.5 ? ur : en)[i] : nt && i === 1 ? "Biscut" : en[i], o: (t < at("translate") ? go(["write:facts", "write:facts+0.4", "write:makes", "write:poster"][i]) : 1) * sq }); if (i === 0) e.style.fontSize = u && q > 0.5 ? "100px" : ""; });
  const fixd = nt ? go("note:reads", 0.5) : 0; set(pen, { d: `M-110 145H${-110 + 220 * fixd}`, o: fixd ? 1 : 0 }); set(okT, { x: 160, y: 104, o: fixd });
  op(E, show("explain-0.1", "see-0.3")); const kq = go("explain:asks-0.5"); op(k1, kq); op(k1t, kq); op(k2, go("explain:gets-0.9")); typed(k2t, exp, count(exp) * line("explain:gets-0.6", 1.7)); r1.look(0.8, -0.2, t);
  op(S, show("see-0.1", "talk-0.3")); op(eye, go("see:orange")); typed([cap], capt, count(capt) * line("see:orange-0.3", 1.6));
  op(K, show("talk-0.1", "code-0.3")); wave.forEach((e, i) => { const h = 20 + 110 * Math.abs(Math.sin(t * 5 + i * 0.9) * Math.cos(t * 2.3 + i)); set(e, { y: 485 - h / 2, height: h }); }); op(v1, go("talk:mina")); op(v1t, go("talk:mina")); op(v2, go("talk:while-0.3")); v2t.forEach((e) => op(e, go("talk:while-0.3")));
  op(W, show("code-0.1", "tools-0.3")); cl.forEach((e, i) => set(e, { text: src[i].slice(0, Math.max(0, Math.floor(16 * (line("code:code", 2.6) * 6 - i)))) })); op(web, go("code:page-0.3")); put(bt, 783, 715, 1 + 0.06 * show("code:saw-0.2", "code:saw+0.8"));
  op(Z, show("tools-0.1", "note-0.3")); r2.look(track(0, ["tools:search-0.2", 0.4, -1], ["tools:reminder-0.3", 0.5, 1]), 0, t); op(gl, go("tools:search-0.3")); put(gl, 215, 545, 1); op(l1, go("tools:search-0.3")); op(cal, go("tools:reminder-0.4")); put(cal, 910, 560, 1); op(l2, go("tools:reminder-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); opts.forEach((g, i) => op(g, go(["quiz:fix", "quiz:make", "quiz:tell"][i], 0.3) * 0.85 + 0.15)); marks.forEach((e, i) => op(e, go(i === 2 ? "answer" : "answer+1", 0.3)));
});""")

# ---------------------------------------------------------------- A4
page("A4-what-can-it-not-do", "What can it not do?", "news-0.3",
 "".join(d(290 + 100*k,"say",f"{k+1}. {w}",i,"use-0.3") for k, (w, i) in enumerate([("old news","news"), ("sure, but wrong","wrong"), ("does not know you","you"), ("starts empty","remember"), ("no proof of feelings","feel")]))
 + d(330,"say","Know when to check","use","quiz-0.4"),
 [(400,"say","Bus times today,"), (490,"say","with no web search?")], [(640,"eq red","do not trust it","answer")],
 "Great with words. Not a source of truth on its own.", "A5 Model, chatbot, app", KIT + r"""
const O = G(), rb = bot(O), five = [1, 2, 3, 4, 5].map((n) => put(tile(110, 110, n, [RED, BLUE, GREEN, INK, "#805600"][n - 1], O), 240 + (n - 1) * 160, 860));
const N = G(), rn = put(bot(N), 300, 330, 1.2), bl = box(130, 640, 520, 90, BLUE, N, { rx: 10 }); T(390, 702, "what it read", "on", N); const br = box(650, 640, 340, 90, "none", N, { rx: 10, stroke: GREY, "stroke-width": 6, "stroke-dasharray": "14 12" }), stop = G(N); ln("M650 570V800", RED, 12, stop); T(650, 875, "learning stopped", "red", stop); const news = G(N); sheet(700, 250, 280, 300, news); T(840, 325, "NEWS", "bare", news); ln("M735 365H945M735 410H945M735 455H945M735 500H870", GREY, 10, news); T(820, 703, "today ?", "bare", news);
const X = G(), rx = put(bot(X), 220, 800, 1.2), xb = bubble(180, 230, 800, 250, X, "l"), xs = ["The Moon is", "40 kilometres away."], xt = para(235, 335, xs, "lg bare", X, "start", 96), strike = ln("M235 405H920", RED, 14, X), real = T(690, 740, "really: about", "", X), rea2 = T(690, 840, "384,400 km", "lg red", X);
const Y = G(); sheet(110, 210, 470, 640, Y); box(110, 210, 470, 80, INK, Y, { rx: 14 }); T(345, 268, "this chat", "on sm", Y); [[170, 350, 380, BLUE], [140, 470, 330, SOFT], [220, 590, 330, BLUE], [140, 710, 300, SOFT]].forEach(([x, y, w, c]) => box(x, y, w, 84, c, Y, { rx: 28 })); const out = [["your name", 800, 280], ["your day", 830, 440], ["your health", 800, 600]].map(([s, x, y]) => put(tile(330, 110, s + " ?", CREAM, Y, "bare q", { stroke: GREY, "stroke-width": 5, "stroke-dasharray": "14 12" }), x, y)), memo = G(Y); box(660, 720, 320, 170, GOLD, memo, { rx: 8 }); T(820, 795, "saved by", "bare", memo); T(820, 855, "the app", "bare", memo);
const M = G(), pg = [130, 590].map((x, i) => { const g = G(M); sheet(x, 200, 400, 580, g); T(x + 200, 860, i ? "a new chat" : "yesterday", "q", g); return g; }); box(210, 250, 290, 90, BLUE, pg[0], { rx: 28 }); T(355, 310, "I am Sara.", "on", pg[0]); box(160, 370, 290, 90, SOFT, pg[0], { rx: 28 }); T(305, 430, "Hello, Sara!", "bare", pg[0]); box(250, 490, 250, 90, BLUE, pg[0], { rx: 28 }); box(160, 610, 300, 90, SOFT, pg[0], { rx: 28 }); const mq = T(790, 520, "Who are you?", "bare q", M), stick = G(M); box(-120, -65, 240, 130, GOLD, stick, { rx: 8 }); T(0, 17, "Sara", "bare", stick);
const F = G(), rf = put(bot(F), 250, 760, 1.4), fb = bubble(300, 200, 420, 180, F, "l"), ft = T(510, 310, "I am sad.", "lg bare", F), heart = add("path", { d: "M0 70C-130 -20 -80 -110 0 -45C80 -110 130 -20 0 70Z", fill: "none", stroke: RED, "stroke-width": 9, "stroke-dasharray": "16 13" }, F), hq = T(0, 12, "?", "lg red bare", F), fk = [["tears", RED], ["alone", BLUE], ["sad", INK], ["miss you", GREEN]].map(([s, c], i) => { const g = put(book(100, 330 - (i % 2) * 40, c, F), 640 + i * 115, 880); add("text", { x: 0, y: 0, "text-anchor": "middle", class: "on", text: s, transform: "translate(17 -150) rotate(-90)" }, g); return g; });
const U = G(), uses = [["Ideas for a birthday", 1], ["A kinder email", 1], ["How much medicine?", 0], ["Today’s news", 0]].map(([s, ok], i) => { const g = G(U), y = 210 + i * 190; box(110, y, 900, 150, CREAM, g, { rx: 22, stroke: PALE, "stroke-width": 5 }); T(160, y + 92, s, "bare", g, "start"); put(tile(250, 90, ok ? "go ahead" : "check", ok ? GREEN : RED, g), 860, y + 75); return g; });
const Q = G(); box(260, 180, 600, 620, INK, Q, { rx: 24 }); T(560, 270, "BUS 12", "lg on", Q); const tm = ["08:15", "08:45", "09:15"].map((s, i) => T(560, 420 + i * 125, s, "lg on", Q)); box(540, 800, 40, 170, INK, Q); const qx = cross(560, 520, Q, RED, 8);
lesson((t) => {
  op(O, show(0.1, "news-0.3")); put(rb, 560, 440 + 6 * Math.sin(t * 2), 1.8); rb.look(Math.sin(t * 1.3), 0, t); five.forEach((g, i) => op(g, go(`open:five-${(0.1 - i * 0.12).toFixed(2)}`.replace("--", "+"), 0.3)));
  op(N, show("news-0.1", "wrong-0.3")); op(stop, go("news:stopped")); op(br, go("news:day")); op(news, go("news:heard-0.4")); rn.look(0.7, 0.6, t);
  op(X, show("wrong-0.1", "you-0.3")); typed(xt, xs, count(xs) * line("wrong:wrong-0.4", 1.8)); rx.look(0.5, -0.5, t); const k = go("wrong:check", 0.5); set(strike, { d: `M235 405H${235 + 690 * k}`, o: k ? 1 : 0 }); op(real, go("wrong:truth-0.3")); op(rea2, go("wrong:truth-0.3"));
  op(Y, show("you-0.1", "remember-0.3")); out.forEach((g, i) => op(g, go(`you:know+${i * 0.3}`))); op(memo, go("you:saved-0.2"));
  op(M, show("remember-0.1", "feel-0.3")); op(pg[1], go("remember:new-0.3")); op(mq, show("remember:empty-0.2", "remember:notes-0.6")); const s = go("remember:notes-0.6", 0.9); put(stick, mix(355, 790, s), mix(295, 330, s), 1, -6 * s); op(stick, clamp(s * 4));
  op(F, show("feel-0.1", "use-0.3")); op(fb, go("feel:write-0.2")); op(ft, go("feel:i", 0.3)); rf.look(0.3, -0.4, t); const h = go("feel:proof-0.4"); put(heart, 870, 280, 1.15); put(hq, 870, 280); op(heart, h); op(hq, h); fk.forEach((g, i) => op(g, go(`feel:read+${i * 0.25}`)));
  op(U, show("use-0.1", "quiz-0.4")); uses.forEach((g, i) => op(g, go(i < 2 ? `use+${0.3 + i * 0.5}` : `use:check-${0.7 - (i - 2) * 0.4}`)));
  op(Q, show("quiz-0.1", "end-0.4")); op(qx, go("answer", 0.3)); tm.forEach((e, i) => op(e, 1 - 0.6 * go("answer")));
  if (t > at("end-0.3")) { op(O, go("end-0.2")); five.forEach((g) => op(g, 0)); }
});""")

# ---------------------------------------------------------------- A5
page("A5-model-chatbot-app", "Model, chatbot, app", "model-0.3",
 d(290,"say red","Model: the engine","model","names-0.3") + d(410,"say blue","App: the car","app","names-0.3") + d(530,"say","You: the driver","driver","names-0.3")
 + d(330,"say","ChatGPT is an app","names:chatgpt","same-0.3") + d(430,"say","GPT is the model","names:gpt","same-0.3") + d(580,"mid q","one name for both:<br>Claude, Gemini","names:claude","same-0.3")
 + d(330,"say","one engine, many cars","same","swap-0.3") + d(330,"say","one car, many engines","swap","why-0.3") + d(330,"say","What went wrong, and where?","why","quiz-0.4"),
 [(400,"say","Same model, two apps,"), (490,"say","different answers?")], [(640,"say red","other instructions, tools and settings, and chance","answer")],
 "The model is the engine. The app is the car. You drive.", "B1 Talking machines before AI", KIT + r"""
const label = (x, y, s, c, p, w) => { const g = put(tile(w || s.length * 25 + 60, 84, s, c, p), x, y); return g; };
const A = G(), road = ln("M95 800H1025", INK, 8, A), c0 = car(BLUE, A), e0 = engine(A), dr = put(man(RED, c0.seat), 14, -28, 0.44), bits = [["buttons", 225, 260], ["chat window", 500, 150], ["old chats", 845, 150], ["web search", 860, 260]].map(([s, x, y]) => label(x, y, s, BLUE, A)), lm = label(560, 780, "the model", RED, A), io = [T(200, 555, "words in", "", A), T(920, 555, "words out", "", A)], ar = [add("path", { d: arrow(305, 540, 420, 540, 16), fill: GOLD }, A), add("path", { d: arrow(700, 540, 805, 540, 16), fill: GOLD }, A)];
const N = G(), rowsN = [["ChatGPT", "GPT"], ["Claude", "Claude"], ["Gemini", "Gemini"]].map(([a, m], i) => { const g = G(N), y = 350 + i * 310, c = put(car([GREEN, "#b0522d", BLUE][i], g), 420, y, 0.85); put(engine(c.nose), 0, 0, 0.95); T(425, y - 78, a, "on", g); ln(`M620 ${y - 100}H700`, INK, 0, g); g.m = G(g); T(720, y - 160, "app: " + a, "", g.m, "start"); T(720, y - 80, "model: " + m, "red", g.m, "start"); return g; });
const S = G(), es = put(engine(S), 560, 250, 1.7), lines3 = [0, 1, 2].map((i) => ln(`M560 345L${230 + i * 330} 560`, GOLD, 10, S)), c3 = ["chatbot", "help desk", "phone app"].map((s, i) => { const g = G(S), x = 230 + i * 330; put(car([BLUE, GREEN, RED][i], g), x, 740, 0.48); T(x, 830, s, "", g); return g; });
const W = G(), cw = put(car(BLUE, W), 560, 640, 1.3), ea = engine(W, GOLD), eb = engine(W, RED), la = T(0, 0, "fast", "", W), lb = T(0, 0, "stronger", "red", W); ln("M95 640H1025", INK, 8, W);
const Y = G(), ys = [["No web search", "the app", BLUE], ["A silly mistake", "the model", RED], ["A vague question", "us", INK]].map(([s, w, c], i) => { const g = G(Y), y = 180 + i * 260; box(110, y, 900, 200, CREAM, g, { rx: 22, stroke: PALE, "stroke-width": 5 }); T(310, y + 118, s, "bare", g, "start"); g.w = put(tile(240, 90, w, c, g), 870, y + 100); const ic = put(G(g), 205, y + 105); if (i === 0) put(car(BLUE, ic), 0, 45, 0.25); if (i === 1) put(engine(ic, RED), 0, 5, 0.95); if (i === 2) put(man(INK, ic), 0, 0, 0.65); return g; });
const Q = G(), two = [["“Be brief.”", "Paris.", BLUE], ["“Teach a child.”", "Paris! It is a big city…", GREEN]].map(([ins, ans, c], i) => { const g = G(Q), y = 480 + i * 440; const k = put(car(c, g), 330, y, 0.72); put(engine(k.nose), 0, 0, 0.95); g.i = T(600, y - 190, ins, "red", g, "start"); T(600, y - 90, ans, i ? "sm" : "", g, "start"); return g; }); T(560, 130, "Capital of France?", "q", Q);
lesson((t) => {
  const end = t > at("end-0.3"); op(A, end ? go("end-0.2") : show(0.1, "names-0.3")); const out = track(0, ["model-0.2", 0.7, 1], ["app-0.1", 0.8, 0]), x = 560 + (t < at("model") ? 8 * Math.sin(t * 9) * 0.2 : 0), carO = 1 - go("model-0.2", 0.4) + go("app:car-0.3", 0.5), drive = end ? 0 : go("driver:where-0.2", 3); put(c0, x, 800, 1.35); op(c0, clamp(carO)); c0.roll(-(t < at("model") ? t * 160 : drive * 900 + (end ? (t - at("end")) * 160 : 0)));
  set(road, { "stroke-dasharray": "120 40", "stroke-dashoffset": (t < at("model") ? -t * 160 : -drive * 900 - (end ? (t - at("end")) * 160 : 0)).toFixed(1), o: clamp(carO) }); put(e0, mix(560 - 222 * 1.35, 560, out), mix(800 - 112 * 1.35, 530, out), mix(1.25, 2, out)); e0.turn(t * 120); op(lm, out * go("model:model", 0.3)); io.concat(ar).forEach((e, i) => op(e, out * go(i % 2 ? "model:words#2" : "model:words", 0.3))); op(dr, end ? 1 : Math.max(1 - go("model-0.2"), go("driver"))); bits.forEach((g, i) => op(g, go(["app:buttons", "app:chat", "app:old", "app:web"][i], 0.3)));
  op(N, show("names-0.1", "same-0.3")); rowsN.forEach((g, i) => { op(g, go(["names:chatgpt-0.4", "names:claude-0.3", "names:gemini-0.3"][i])); op(g.m, go(["names:gpt-0.2", "names:one", "names:one"][i])); });
  op(S, show("same-0.1", "swap-0.3")); es.turn(t * 120); lines3.forEach((e, i) => op(e, go(["same:chatbot", "same:help", "same:phone"][i]))); c3.forEach((g, i) => op(g, go(["same:chatbot", "same:help", "same:phone"][i])));
  op(W, show("swap-0.1", "why-0.3")); const a = go("swap:stronger-0.8", 0.8), xn = 560 - 222 * 1.3, yn = 640 - 112 * 1.3; put(ea, mix(xn, 230, a), mix(yn, 850, a), 1.25); put(eb, mix(560, xn, a), mix(850, yn, a), 1.25); put(la, mix(xn, 230, a), 990); op(la, a); put(lb, 560, 990); op(lb, go("swap:pick") * (1 - a)); op(eb, go("swap:pick"));
  op(Y, show("why-0.1", "quiz-0.4")); ys.forEach((g, i) => { op(g, go(["why:no", "why:a", "why:a#2"][i], 0.4) * 0.8 + 0.2); op(g.w, go(["why:app-0.2", "why:model-0.4", "why:us-0.3"][i])); });
  op(Q, show("quiz-0.1", "end-0.4")); two.forEach((g) => op(g.i, go("answer:instructions-0.3")));
});""")
