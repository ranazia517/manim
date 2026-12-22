"""Module U: models on your own computer."""
from buildkit import *

DAY = "Checked on 22 December 2026."
OLLQ = "Ollama, Quickstart: https://docs.ollama.com/quickstart"
QWEN = "Qwen, Qwen3-8B-GGUF file sizes: https://huggingface.co/Qwen/Qwen3-8B-GGUF"

script("U1-open-weights-or-open-source", title="Open weights or open source?", yt="Open Weights vs Open Source AI: What You Really Get | ABC of LLMs U1",
 about="Many companies say their model is open. But open can mean very different things. This lesson uses a cake to show three levels: a model you can only visit, a model you can take home, and a model whose full recipe is shared. " + DAY,
 learn=["What open weights gives you", "What open source AI asks for on top", "Which well-known models share what, December 2026", "Two questions to ask about any open model"],
 refs=["Open Source Initiative, The Open Source AI Definition 1.0: https://opensource.org/ai/open-source-ai-definition", "Ai2, OLMo 3 (weights, data and code): https://allenai.org/olmo", "OpenAI, gpt-oss-20b model card: https://huggingface.co/openai/gpt-oss-20b", "Google, Gemma 4: https://ai.google.dev/gemma", "Qwen3 models: https://huggingface.co/Qwen"],
 tags=["open weights", "open source AI", "OLMo", "local LLM"],
 lines=[
 ("open", "This model is open, says the advert. Open how? Let us ask a cake.", .8, "Open how?"),
 ("closed", "Level one. The cake stays in the shop. You may order a slice, but you never see the kitchen. That is a closed model. You use it online.", 1, "Three levels"),
 ("weights", "Level two. You may take the whole cake home. You can eat it, share it, and put your own icing on top. These are open weights. You download the trained numbers.", 1),
 ("recipe", "Level three. You get the cake, the recipe, and the full story of the ingredients. Now others can check it, and bake it again. That is open source.", 1),
 ("rule", "The Open Source Initiative wrote this down. Weights, code, and enough detail about the training data to build something like it.", 1),
 ("who", "In December twenty twenty-six, most open models are level two. Qwen, Gemma, and O.S.S. from Open A.I. give you the weights.", 1, "Who shares what"),
 ("olmo", "Full recipes are rare. OLMo three, from the institute A.I. two, shares the weights, the data and the code.", 1),
 ("why", "Does it matter? To run a model at home, weights are enough. To check what it learned from, you need the recipe.", 1),
 ("quiz", "Your turn. You want to know if your own blog was in the training data. Are open weights enough?", 4.5, "Your turn"),
 ("answer", "No. The weights are only numbers. You need the list of ingredients, the training data.", 1),
 ("end", "Open weights is the cake. Open source is the cake and the recipe.", 1)])

script("U2-will-it-fit", title="Will it fit?", yt="Will This AI Model Run on My Computer? The Simple Sum | ABC of LLMs U2",
 about="Before you download a model, do one small sum. Count the numbers inside the model, multiply by the space each number takes, and compare with your memory. We do it for a real model with eight billion numbers, and show how rounding makes it three times smaller.",
 learn=["The sum: how many numbers, times bytes for each", "What quantisation is: rounding the numbers", "Real file sizes of Qwen3-8B, from 16.4 to 5.0 GB", "Why you must leave room for the conversation"],
 refs=["Qwen3-8B: 8,190,735,360 numbers, 36 layers: https://huggingface.co/Qwen/Qwen3-8B", QWEN, "The room for the conversation: 2 x 36 layers x 8 heads x 128 numbers x 2 bytes = 147,456 bytes a token, so 8,000 tokens take about 1.2 GB", "Dettmers and Zettlemoyer, The case for 4-bit precision (2022): https://arxiv.org/abs/2212.09720"],
 tags=["VRAM calculator", "quantization explained", "GGUF Q4", "run LLM locally"],
 lines=[
 ("open", "You found a model with eight billion numbers. Will it fit in your computer? One small sum tells you.", .8, "One small sum"),
 ("sum", "How many numbers, times the space for each one. Usually a number takes two bytes. Eight billion times two. Sixteen gigabytes.", 1.2),
 ("full", "But many laptops have only sixteen gigabytes of memory in all. The computer itself needs some too. It does not fit.", 1),
 ("round", "The trick is to round. Write three point one four one five nine as three point one. It is shorter, and nearly the same.", 1, "Round the numbers"),
 ("quant", "Doing this to a whole model is called quantisation. With one byte for each number, about eight point seven gigabytes. With about half a byte, only five.", 1.2),
 ("loss", "Rounding costs a little quality. Down to four bits, the loss is often small. Below that, answers can get worse quickly.", 1),
 ("room", "And leave room for the conversation. The model keeps notes on every token. For this model, eight thousand tokens take one gigabyte more.", 1.1, "Leave some room"),
 ("rule", "So here is a rule of thumb. At four bits, take the billions, and halve them. Then add a gigabyte or two.", 1.2),
 ("quiz", "Your turn. A model has seventy billion numbers. You have sixteen gigabytes. Does it fit at four bits?", 4.5, "Your turn"),
 ("answer", "Half of seventy is thirty-five. That is far too big. Look for one with twenty billion or fewer.", 1),
 ("end", "Count the numbers. Times the bytes. Leave some room.", 1)])

script("U3-run-one-tonight", title="Run one tonight", yt="Run an AI Model on Your Own Computer Tonight (Free) | ABC of LLMs U3",
 about="You can have a language model running at home this evening, free, and it works even without internet. We compare three ways: Ollama, LM Studio and llama.cpp, with the same questions for each, and show a real run. " + DAY,
 learn=["What Ollama, LM Studio and llama.cpp are", "Which one fits which person", "The one command that starts a model", "What speed to expect without a graphics card"],
 refs=[OLLQ, "LM Studio, docs and system requirements: https://lmstudio.ai/docs/app/system-requirements", "LM Studio, app terms: https://lmstudio.ai/app-terms", "llama.cpp: https://github.com/ggml-org/llama.cpp", "Our run: Qwen 3.5 (4B) in Ollama 0.40 on four processor cores, no graphics card, 22 December 2026: first word after 0.7 seconds, 128 pieces of text in 20.6 seconds"],
 tags=["Ollama tutorial", "LM Studio", "llama.cpp", "run AI offline"],
 lines=[
 ("open", "Tonight you can have your own language model. On your own computer. Free. And it works with no internet.", .8, "A model at home"),
 ("three", "Three tools are popular. They all run the same kind of model files. The difference is how you drive them.", 1, "Three tools"),
 ("studio", "L.M. Studio is an app with windows and buttons. You search, you click download, you chat. It is free to use, but its code is not open.", 1),
 ("ollama", "Ollama is one short command. It is also good for programs, because your code can talk to it.", 1),
 ("cpp", "Llama C.P.P. is an engine that many of these tools build on. It is open, with the most switches to turn. Best if you like to tinker.", 1),
 ("run", "Let us use Ollama. Install it. Open a terminal, and type. Ollama run, and the name of a model.", 1.1, "A real run"),
 ("wait", "The first time, it downloads the file. Here that is about three gigabytes. After that, it stays on your computer.", 1),
 ("ask", "Then you just ask. On our plain computer, with no graphics card, it wrote about six pieces of text each second. Slow, but readable.", 1.2),
 ("small", "Start small. A small model that answers now is better than a big one that will not load.", 1),
 ("quiz", "Your turn. Your uncle wants to try this, but he has never used a terminal. Which tool would you give him?", 4.5, "Your turn"),
 ("answer", "L.M. Studio. He can do it all with the mouse.", 1),
 ("end", "One download, one question, and the model is yours to try.", 1)])

script("U4-read-the-licence", title="Read the licence", yt="Can I Sell an App Built on an Open AI Model? | ABC of LLMs U4",
 about="An open model still comes with rules. Some licences allow almost everything, others set limits on big companies, names or uses. This lesson shows four questions to ask, and what the licences of well-known models say. " + DAY + " This is general information, not legal advice.",
 learn=["Four questions to ask of any licence", "What Apache 2.0 and MIT allow", "What the Llama 4 licence adds", "Why two versions of one family can differ"],
 refs=["Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0", "MIT License: https://opensource.org/license/mit", "Llama 4 Community License Agreement: https://dev.meta.ai/llama/llama4/license/", "Gemma 4 license: https://ai.google.dev/gemma/docs/gemma_4_license", "Gemma terms of use, for Gemma 1 to 3: https://ai.google.dev/gemma/terms", "DeepSeek-V3.2, MIT: https://huggingface.co/deepseek-ai/DeepSeek-V3.2"],
 tags=["AI license", "Apache 2.0", "Llama license", "commercial use AI"],
 lines=[
 ("open", "You built an app on a free model. Now you want to sell it. May you? The answer is in a small file, called the licence.", .8, "The small file"),
 ("four", "Ask it four questions. May I sell? May I change it? Must I name the maker? And is anything forbidden?", 1, "Four questions"),
 ("easy", "Two licences are easy. Apache two point oh, and M.I.T. You may sell, and you may change. Keep the licence text and the credit with it.", 1, "Easy ones"),
 ("whoeasy", "In December twenty twenty-six, Qwen three point five and Gemma four use Apache. DeepSeek uses M.I.T.", 1),
 ("llama", "Others write their own. Llama four, from Meta, is free for most people. But you must show the words, built with Llama.", 1, "Own rules"),
 ("big", "A company with more than seven hundred million users a month must ask Meta first. And some uses are forbidden.", 1),
 ("version", "Rules can change with the version. Gemma three has Google's own terms. Gemma four has Apache. Same family, different rules.", 1),
 ("care", "So read the file that comes with your exact model. For a real business, ask a lawyer.", 1),
 ("quiz", "Your turn. You sell a homework app made with Llama four. What must people see?", 4.5, "Your turn"),
 ("answer", "The words, built with Llama. Leave them out, and you break the licence.", 1),
 ("end", "Free to download does not mean free of rules.", 1)])

script("U5-your-computer-or-the-cloud", title="Your computer or the cloud?", yt="Local AI vs Cloud AI: Privacy, Price, Speed, Quality | ABC of LLMs U5",
 about="Should the model run on your own computer, or on someone else's? We compare them on four things: privacy, price, speed and quality, with numbers we measured and prices from the makers' own pages. " + DAY,
 learn=["What leaves your computer, and what does not", "How the price works on each side", "Speed: measured numbers", "Why a small model can be enough"],
 refs=["OpenAI, API pricing: https://openai.com/api/pricing/", "Anthropic, pricing: https://claude.com/pricing", "Google, Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing", "Our test: 20 short customer messages sorted into 4 teams by Qwen 3.5 (4B), all 20 correct, 3.5 seconds each, four processor cores and no graphics card, December 2026", "The price sum: 1,000 questions of 500 tokens in and 300 out, at 0.10 and 0.50 dollars a million (small) and 8 and 40 dollars a million (large)"],
 tags=["local LLM vs cloud", "AI privacy", "Ollama vs ChatGPT", "AI cost"],
 lines=[
 ("open", "Your own computer, or the cloud? Neither one always wins. Let us weigh four things.", .8, "Four things to weigh"),
 ("privacy", "First, privacy. At home, your words need not leave the room. In the cloud, they travel to a company. Read its rules on what it keeps.", 1, "Privacy and price"),
 ("price", "Second, price. At home you pay for the machine and the electricity. In the cloud you pay for each question. A thousand short ones cost from twenty cents to sixteen dollars.", 1.1),
 ("speed", "Third, speed. Our small computer wrote about six pieces of text a second. Big servers are much faster. A good graphics card helps a lot.", 1, "Speed and quality"),
 ("quality", "Fourth, quality. The strongest models are too large for a home computer. For hard problems, the cloud usually wins.", 1),
 ("enough", "But many jobs are not hard. We asked a small home model to sort twenty customer messages. It got all twenty right.", 1.1),
 ("both", "You can also mix. Private notes at home. Hard questions in the cloud.", 1, "Use both"),
 ("quiz", "Your turn. A doctor wants to tidy up private notes about patients. Where would you start?", 4.5, "Your turn"),
 ("answer", "On a computer the clinic controls. Then check the result, and the privacy laws where they work.", 1),
 ("end", "Home for private and simple. Cloud for big and hard.", 1)])

CAKE = r'''
const cake = (p, slice = false) => { const g = G(p); add("ellipse", { cx: 0, cy: 92, rx: 190, ry: 26, fill: SOFT, stroke: INK, "stroke-width": 5 }, g); box(-140, -40, 280, 125, "#d9a066", g, { rx: 14 }); box(-140, 10, 280, 22, CREAM, g); add("path", { d: "M-150 -30Q-150 -72 -110 -72H110Q150 -72 150 -30V-6Q130 20 110 -6Q90 -26 70 4Q50 26 30 -4Q10 -24 -10 6Q-30 28 -50 -2Q-70 -24 -90 6Q-112 26 -130 -4Z", fill: "#e58a9b" }, g); [-90, -30, 30, 90].forEach((x) => dot(x, -88, 17, RED, g)); return g; };
const house = (p, c = GREEN) => { const g = G(p); add("path", { d: "M-260 0L0 -190L260 0Z", fill: c }, g); box(-215, 0, 430, 330, CREAM, g, { stroke: c, "stroke-width": 12 }); return g; };
const recipe = (p, t = "recipe") => { const g = G(p); sheet(-120, -150, 240, 300, g); T(0, -85, t, "bare", g); [0, 1, 2, 3].forEach((i) => ln(`M-80 ${-40 + i * 44}H${[80, 50, 80, 30][i]}`, GREY, 8, g)); return g; };
'''
# ---------------------------------------------------------------- U1
page("U1-open-weights-or-open-source", "Open weights or open source?", "closed-0.3",
 d(330,"say","1. closed: only a visit","closed","weights-0.3") + d(330,"say blue","2. open weights: take the cake home","weights","recipe-0.3") + d(330,"say red","3. open source: the recipe too","recipe","rule-0.3")
 + d(300,"say","The definition asks for three things","rule","who-0.3") + d(520,"mid q","Open Source Initiative,<br>version 1.0","rule","who-0.3")
 + d(330,"say","most: weights only","who","olmo-0.3") + d(330,"say red","a full recipe is rare","olmo","why-0.3") + d(480,"mid q","checked December 2026","who","why-0.3")
 + d(330,"say","run it: weights","why:run-0.2","quiz-0.4") + d(440,"say red","check it: recipe","why:check-0.2","quiz-0.4"),
 [(400,"say","Was your blog in the training data?")], [(640,"say red","The weights cannot tell you. See the data.","answer")],
 "The cake, or the cake and the recipe?", "U2 Will it fit?", BUILD + CAKE + r"""
const A = sc(0.1, "closed-0.3"); sway(cake(A), 560, 640, 1.5, 1.2); const sign = G(A); box(-190, -70, 380, 140, GREEN, sign, { rx: 18 }); T(0, 26, "OPEN", "lg on", sign); pop(sign, 560, 260, "open:open-0.2"); ap(T(850, 290, "how?", "lg red", A), "open:how-0.2");
const C1 = sc("closed-0.1", "weights-0.3"); box(330, 190, 680, 620, CREAM, C1, { rx: 10, stroke: INK, "stroke-width": 14 }); add("path", { d: "M300 190H1040L1010 100H330Z", fill: RED }, C1); T(670, 165, "shop", "on", C1); put(cake(C1), 670, 520, 1.15); T(670, 740, "kitchen: closed", "q", C1); put(man(BLUE, C1), 170, 680, 1); const sl = G(C1); add("path", { d: "M-50 40L50 40L0 -50Z", fill: "#d9a066" }, sl); add("path", { d: "M-22 -10L22 -10L0 -50Z", fill: "#e58a9b" }, sl); ap(mv(sl, [560, 560], ["closed:order", 1.6, [190, 480]]), "closed:order-0.4"); ap(T(170, 880, "online only", "sm q", C1), "closed:online-0.3");
const C2 = sc("weights-0.1", "recipe-0.3"); put(house(C2), 740, 420, 1.15); mv(cake(C2), [180, 610, 0.8], ["weights:whole-0.2", 1.8, [740, 640, 0.95]]); put(man(BLUE, C2), 180, 800, 0.9); const nm = para(740, 890, ["0.0213  −0.118  0.0047  …"], "sm mono", C2, "middle"); nm.forEach((e) => ap(e, "weights:numbers-0.4")); ap(T(740, 960, "billions of trained numbers", "sm q", C2), "weights:numbers-0.4");
const C3 = sc("recipe-0.1", "rule-0.3", true); sway(cake(C3), 330, 360, 1.15, 1); ap(put(recipe(C3), 800, 340, 1.25), "recipe:recipe-0.2"); const ing = G(C3); [["flour", SOFT], ["eggs", GOLD], ["sugar", CREAM]].forEach(([s, c], i) => { box(150 + i * 290, 700, 220, 220, c, ing, { rx: 20, stroke: INK, "stroke-width": 5 }); T(260 + i * 290, 825, s, "bare", ing); }); ap(ing, "recipe:ingredients-0.3");
const D = sc("rule-0.1", "who-0.3"); [["weights", BLUE, "rule:weights-0.2"], ["code", INK, "rule:code-0.2"], ["detail about the training data", RED, "rule:enough-0.2"]].forEach(([s, c, m], i) => { pop(chip(s, c, D, "on", 150, 780), 560, 260 + i * 250, m); });
const W = sc("who-0.1", "why-0.3"); T(640, 130, "weights", "blue", W); T(890, 130, "training data", "red", W); [["Qwen 3.5", "who:qwen-0.2", 0], ["Gemma 4", "who:gemma-0.2", 0], ["gpt-oss", "who:oss-0.2", 0], ["OLMo 3", "olmo:olmo-0.2", 1]].forEach(([s, m, k], i) => { const g = G(W), y = 270 + i * 185; box(100, y - 85, 920, 150, k ? SOFT : CREAM, g, { rx: 18, stroke: PALE, "stroke-width": 5 }); T(140, y + 10, s, "bare", g, "start"); tick(640, y - 5, g, GREEN, 1.4); if (k) tick(890, y - 5, g, GREEN, 1.4); else T(890, y + 8, "not shared", "sm q", g); ap(g, m); });
const Y = sc("why-0.1", "quiz-0.4"); const y1 = G(Y), y2 = G(Y); put(laptop(y1), 300, 380, 1.2); put(cake(y1), 300, 350, 0.45); T(300, 620, "run it", "blue", y1); put(recipe(y2), 800, 380, 1.1); const lens = G(y2); dot(0, 0, 80, "none", lens, { stroke: INK, "stroke-width": 16 }); ln("M58 58L120 120", INK, 22, lens); mv(lens, [770, 380], ["why:check", 2.5, [850, 460]]); T(800, 620, "check it", "red", y2); ap(y1, "why:run-0.4"); ap(y2, "why:check-0.4");
const Q = sc("quiz-0.1", "end-0.4"); win(110, 170, 400, 460, "my blog", Q); [0, 1, 2, 3, 4].forEach((i) => ln(`M150 ${300 + i * 60}H${[460, 400, 460, 340, 430][i]}`, GREY, 10, Q)); const r = rng(3); const nums = Array.from({ length: 6 }, (_, i) => T(790, 260 + i * 70, Array.from({ length: 2 }, () => (r() - 0.5).toFixed(3).replace("-", "−")).join("  "), "sm mono", Q)); T(310, 790, "in there?", "red", Q); ap(T(790, 740, "only numbers", "q", Q), "answer:only-0.2"); const dd = ap(chip("the training data", RED, Q, "on", 120, 560), "answer:list-0.2"); put(dd, 560, 880);
run();""")

# ---------------------------------------------------------------- U2
page("U2-will-it-fit", "Will it fit?", "sum-0.3",
 d(270,"say","8 billion numbers","sum:many","full-0.3") + d(370,"say","× 2 bytes each","sum:times-0.2","full-0.3") + d(500,"eq","= 16 GB","sum:sixteen-0.2","full-0.3")
 + d(330,"say","many laptops:<br>16 GB in all","full","round-0.3") + d(560,"say red","too big","full:fit-0.3","round-0.3")
 + d(330,"say","round each number","round","quant-0.3")
 + d(280,"say","quantisation","quant","room-0.3") + d(390,"mid","1 byte each: 8.7 GB","quant:one-0.2","room-0.3") + d(470,"mid red","half a byte: 5.0 GB","quant:half-0.2","room-0.3") + d(600,"mid q","file sizes of Qwen3-8B","quant:quantisation","room-0.3")
 + d(330,"say","leave room for the conversation","room","rule-0.3") + d(530,"mid q","8,000 tokens: about 1.2 GB for this model","room:eight-0.2","rule-0.3")
 + d(270,"say","rule of thumb, 4 bits","rule","quiz-0.4") + d(400,"eq","billions ÷ 2","rule:halve-0.3","quiz-0.4") + d(530,"eq red","+ 1 or 2 GB","rule:add-0.2","quiz-0.4"),
 [(400,"say","70 billion numbers in 16 GB, at 4 bits?")], [(640,"say red","35 GB: far too big","answer")],
 "Numbers × bytes, plus some room", "U3 Run one tonight", BUILD + r"""
const A = sc(0.1, "full-0.3"); put(laptop(A), 560, 700, 2); const cloudN = G(A), ra = rng(5); const ns = Array.from({ length: 24 }, (_, _i) => { const e = T(0, 0, (ra() * 2 - 1).toFixed(4).replace("-", "−"), "sm mono", cloudN); e.x0 = 200 + (_i % 4) * 240 + ra() * 40; e.y0 = 90 + Math.floor(_i / 4) * 58; return e; }); ap(T(560, 710, "?", "xl red", A), "open:fit-0.2", "sum-0.3"); ap(T(560, 700, "2 bytes × 8 billion", "bare", A), "sum:times-0.2");
// Bars of size against the laptop's memory.
const S = 45, B = sc("full-0.1", "round-0.3"), y0 = 900; const base2 = (g) => ln("M110 900H1010", INK, 6, g); base2(B); const tank = (g, x, w, gb, c, label, m) => { const e = G(g), h = gb * S; const r = box(x, y0 - h, w, h, c, e, { rx: 8 }); T(x + w / 2, y0 - h - 24, label, "", e); ap(e, m); return e; }; box(180, y0 - 16 * S, 260, 16 * S, CREAM, B, { rx: 8, stroke: INK, "stroke-width": 8 }); T(310, y0 - 16 * S - 26, "16 GB laptop", "", B); ap(box(184, y0 - 3 * S, 252, 3 * S - 4, GREY, B, { opacity: 0.5 }), "full:itself-0.3"); ap(T(310, y0 - 1.3 * S, "system", "sm bare", B), "full:itself-0.3"); tank(B, 650, 260, 16.4, RED, "model 16.4 GB", "full-0.1"); T(310, 965, "memory", "q", B);
const N = sc("round-0.1", "quant-0.3"); T(560, 330, "3.14159", "xl", N); ap(arr(560, 400, 560, 560, GOLD, N, 22), "round:three#2-0.3"); ap(T(560, 710, "3.1", "xl red", N), "round:three#2-0.1"); ap(T(560, 860, "shorter, nearly the same", "q", N), "round:shorter-0.2");
const K = sc("quant-0.1", "room-0.3", true); base2(K); ln(`M110 ${y0 - 16 * S}H1010`, GREY, 5, K, { "stroke-dasharray": "14 14" }); T(1010, y0 - 16 * S - 18, "16 GB", "sm q", K, "end"); tank(K, 170, 200, 16.4, INK, "", "quant-0.1"); T(270, 965, "2 bytes", "", K); tank(K, 460, 200, 8.71, BLUE, "8.7 GB", "quant:one-0.2"); ap(T(560, 965, "1 byte", "", K), "quant:one-0.2"); tank(K, 750, 200, 5.03, RED, "5.0 GB", "quant:half-0.2"); ap(T(850, 965, "about half", "", K), "quant:half-0.2"); T(270, y0 - 40, "16.4 GB", "on", K);
const M = sc("room-0.1", "rule-0.3"); base2(M); box(330, y0 - 16 * S, 420, 16 * S, CREAM, M, { rx: 8, stroke: INK, "stroke-width": 8 }); T(540, y0 - 16 * S - 26, "16 GB", "", M); box(336, y0 - 5.03 * S, 408, 5.03 * S - 4, RED, M); T(540, y0 - 95, "model 5.0 GB", "on", M); const nt = box(336, 0, 408, 0, GOLD, M), ntT = T(540, y0 - 7 * S, "notes on the chat", "bare", M); ap(ntT, "room:notes-0.2");
const U = sc("rule-0.1", "quiz-0.4"); [["8 billion", BLUE, 8, "rule:take-0.2"], ["÷ 2 = 4 GB", RED, 4, "rule:halve-0.2"], ["+ 2 GB = 6 GB", GOLD, 6, "rule:add-0.2"]].forEach(([s, c, v, m], i) => hbar(120, 250 + i * 240, v * 55, 120, c, U, m, s, 0.8, ""));
const Q = sc("quiz-0.1", "end-0.4"); ln("M110 930H1010", INK, 6, Q); box(200, 930 - 16 * 22, 230, 16 * 22, CREAM, Q, { rx: 8, stroke: INK, "stroke-width": 8 }); T(315, 930 - 16 * 22 - 24, "16 GB", "", Q); const big = box(640, 0, 260, 0, RED, Q, { rx: 8 }), bigT = ap(T(770, 930 - 35 * 22 - 20, "35 GB", "red", Q), "answer:is"), qm = ap(T(770, 800, "70 billion ?", "", Q), "quiz", "answer");
run((t) => { const f = track(0, ["sum:sixteen-0.4", 1.4, 1]); ns.forEach((e, i) => { const k = clamp(f * 1.6 - i * 0.02); set(e, { x: mix(e.x0, 560, k), y: mix(e.y0 + 8 * Math.sin(t * 1.3 + i), 650, k), o: 1 - k }); }); const h = 1.2 * S * go("room:eight", 1.2) + 14 * go("room:notes", 0.8); set(nt, { y: y0 - 5.03 * S - h, height: h }); const q = 35 * 22 * go("answer", 1); set(big, { y: 930 - q, height: q }); });""")

# ---------------------------------------------------------------- U3
page("U3-run-one-tonight", "Run one tonight", "three-0.3",
 d(300,"say","same kind of files, driven in different ways","three","studio-0.3")
 + d(300,"say blue","LM Studio","studio","ollama-0.3") + d(410,"mid","windows and buttons, free, closed code","studio","ollama-0.3")
 + d(300,"say red","Ollama","ollama","cpp-0.3") + d(410,"mid","one command, and good for programs","ollama","cpp-0.3")
 + d(300,"say","llama.cpp","cpp","run-0.3") + d(410,"mid","the engine: open code, most settings","cpp","run-0.3") + d(620,"mid q","all three: Windows, Mac<br>and Linux, December 2026","three","run-0.3")
 + d(330,"say","one line starts it","run","ask-0.3") + d(450,"mid q","3.3 GB, once","wait:three-0.3","ask-0.3")
 + d(330,"say","about 6 pieces a second","ask:six-0.3","small-0.3") + d(530,"mid q","Qwen 3.5 (4B), four cores, no graphics card","ask:plain-0.2","small-0.3")
 + d(330,"say red","start small","small","quiz-0.4"),
 [(400,"say","Never used a terminal: which tool?")], [(640,"say red","LM Studio: it is all mouse and buttons","answer")],
 "One download, one question", "U4 Read the licence", BUILD + r"""
const A = sc(0.1, "three-0.3"); const lp = G(A); put(laptop(lp), 0, 0, 2.2); face(put(bot(lp), 0, -55, 1.05)); put(lp, 560, 540); const moon = G(A); add("path", { d: "M30 -80A85 85 0 1 0 60 70A68 68 0 1 1 30 -80Z", fill: GOLD }, moon); put(moon, 130, 150); const wifi = G(A); [30, 62, 94].forEach((r) => ln(`M${-r * 0.8} ${-r * 0.7}A${r} ${r} 0 0 1 ${r * 0.8} ${-r * 0.7}`, INK, 13, wifi)); dot(0, 0, 13, INK, wifi); ln("M-90 -100L90 20", RED, 15, wifi); put(wifi, 890, 270); ap(wifi, "open:internet-0.5");
const TH = sc("three-0.1", "run-0.3"); const cards = [["LM Studio", BLUE, "three-0.1"], ["Ollama", RED, "three+0.5"], ["llama.cpp", INK, "three+1"]].map(([s, c, m], i) => { const g = G(TH), y = 90 + i * 310; box(100, y, 920, 280, CREAM, g, { rx: 24, stroke: c, "stroke-width": 8 }); T(140, y + 85, s, "lg bare", g, "start"); return [ap(g, m), y, g]; });
(([, y, g]) => { [["search", 145], ["download", 420], ["chat", 740]].forEach(([s, x], i) => { box(x, y + 140, [230, 270, 210][i], 95, BLUE, g, { rx: 48 }); T(x + [115, 135, 105][i], y + 202, s, "on", g); }); })(cards[0]); (([, y, g]) => { box(140, y + 135, 840, 105, INK, g, { rx: 12 }); T(170, y + 202, "ollama run qwen3.5:4b", "mono on", g, "start"); })(cards[1]); (([, y, g]) => { [0, 1, 2, 3, 4, 5].forEach((i) => { const x = 200 + i * 140; ln(`M${x} ${y + 130}V${y + 245}`, GREY, 10, g); dot(x, y + 150 + ((i * 37) % 75), 24, GOLD, g, { stroke: INK, "stroke-width": 5 }); }); })(cards[2]);
[["studio", "ollama-0.2"], ["ollama", "cpp-0.2"], ["cpp", "run-0.4"]].forEach(([a, b], i) => ap(box(84, 74 + i * 310, 952, 312, "none", TH, { rx: 32, stroke: GOLD, "stroke-width": 14 }), a, b)); 
const W = sc("run-0.1", "ask-0.3"); win(95, 150, 930, 620, "terminal", W, INK, "#3d434d"); const cm = code(140, 320, [["$ ollama run qwen3.5:4b", CREAM]], W, 48); keys(cm, "run:ollama#2-0.2", 1.8); ap(T(140, 440, "downloading", "on", W, "start"), "wait:first-0.2"); const pb = G(W); box(140, 490, 760, 60, "#3d434d", pb, { rx: 10 }); const fill = box(140, 490, 0, 60, GOLD, pb, { rx: 10 }), pct = T(140, 640, "", "on", pb, "start"); ap(pb, "wait:first-0.2");
const K = sc("ask-0.1", "small-0.3", true); win(95, 90, 930, 780, "terminal", K, INK, "#3d434d"); T(140, 240, ">>> Why do cats purr?", "mono on", K, "start"); const rp = ["Cats purr primarily to express", "contentment and soothe themselves", "or others when they are in pain", "or distress."]; talk(para(140, 360, rp, "on", K, "start", 86), rp, "ask:ask+0.6", 4); put(cat(K), 860, 720, 0.7);
const SM = sc("small-0.1", "quiz-0.4"); face(put(bot(SM), 300, 640, 0.9)); T(300, 830, "3 GB: answers", "", SM); ap(tick(300, 400, SM, GREEN, 2.4), "small:answers-0.2"); const hv = G(SM); face(put(bot(hv, GREY), 790, 560, 2)); T(790, 830, "40 GB: will not load", "", hv); ap(hv, "small:big-0.3"); ap(cross(790, 200, SM, RED, 2.4), "small:load-0.3");
const Q = sc("quiz-0.1", "end-0.4"); put(man(GREEN, Q), 240, 620, 1.7); T(240, 890, "uncle", "q", Q); const qc = [["LM Studio", BLUE], ["Ollama", RED], ["llama.cpp", INK]].map(([s, c], i) => put(chip(s, c, Q, "on", 140, 440), 750, 260 + i * 230)); pale(qc[1], "answer"); pale(qc[2], "answer"); ap(tick(1010, 262, Q, GREEN, 1.2), "answer");
run((t) => { const k = clamp((t - at("wait:downloads")) / 3.4); set(fill, { width: 760 * k }); set(pct, { text: (3.3 * k).toFixed(1) + " of 3.3 GB" }); });""")

# ---------------------------------------------------------------- U4
page("U4-read-the-licence", "Read the licence", "four-0.3",
 d(330,"say","four questions","four","easy-0.3")
 + d(330,"say","Apache 2.0 and MIT: sell, change, keep the credit","easy","llama-0.3") + d(620,"mid q","checked December 2026","whoeasy","llama-0.3")
 + d(330,"say red","Llama 4: Meta’s own rules","llama","version-0.3") + d(530,"mid q","Llama 4 Community License, checked December 2026","llama","version-0.3")
 + d(330,"say","same family, different rules","version","care-0.3") + d(330,"say","read the file of your exact model","care","quiz-0.4") + d(530,"mid q","this is general information, not legal advice","care","quiz-0.4"),
 [(400,"say","You sell an app made with Llama 4")], [(640,"say red","Show the words “Built with Llama”","answer")],
 "Free to download, not free of rules", "U5 Your computer or the cloud?", BUILD + r"""
const paper = (p, t = "LICENSE") => { const g = G(p); sheet(-150, -200, 300, 400, g); T(0, -120, t, "bare", g); for (let i = 0; i < 6; i++) ln(`M-105 ${-70 + i * 40}H${[105, 90, 105, 60, 100, 40][i]}`, GREY, 7, g); return g; };
const A = sc(0.1, "four-0.3"); const ph = G(A); box(-150, -280, 300, 560, INK, ph, { rx: 40 }); box(-128, -235, 256, 460, CREAM, ph, { rx: 14 }); face(put(bot(ph), 0, -60, 0.8)); T(0, 130, "my app", "bare", ph); put(ph, 290, 500, 1.1); const tag = G(A); box(-120, -60, 240, 120, GOLD, tag, { rx: 14 }); T(0, 22, "$ 5", "lg bare", tag); pop(tag, 290, 150, "open:sell-0.2"); pop(paper(A), 780, 520, "open:small-0.2", 1.3);
const F = sc("four-0.1", "easy-0.3", true); [["May I sell?", "four:sell-0.2"], ["May I change it?", "four:change-0.2"], ["Must I name the maker?", "four:name-0.3"], ["Is anything forbidden?", "four:forbidden-0.5"]].forEach(([s, m], i) => { const g = G(F), y = 110 + i * 220; box(100, y, 920, 180, CREAM, g, { rx: 22, stroke: INK, "stroke-width": 5 }); dot(190, y + 90, 48, [BLUE, GREEN, GOLD, RED][i], g); T(190, y + 108, String(i + 1), i === 2 ? "bare" : "on", g); T(280, y + 110, s, "bare", g, "start"); ap(g, m); });
const E = sc("easy-0.1", "llama-0.3"); [["Apache 2.0", 300, "easy:apache-0.2"], ["MIT", 810, "easy:mit-0.3"]].forEach(([s, x, m]) => { const g = G(E); sheet(x - 220, 90, 440, 430, g); T(x, 180, s, "lg bare", g); ap(g, m); [["sell", "easy:sell-0.2"], ["change", "easy:change-0.2"], ["keep the text", "easy:keep-0.2"]].forEach(([q, k], i) => { ap(tick(x - 150, 265 + i * 95, g, GREEN, 1), k); ap(T(x - 95, 283 + i * 95, q, "bare", g, "start"), k); }); }); [["Qwen 3.5", 300, 640, "whoeasy:qwen-0.2"], ["Gemma 4", 300, 780, "whoeasy:gemma-0.2"], ["DeepSeek V3.2", 810, 640, "whoeasy:deepseek-0.2"]].forEach(([s, x, y, m]) => pop(chip(s, BLUE, E, "on", 110, 400), x, y, m));
const M = sc("llama-0.1", "version-0.3"); const la = ph.cloneNode(true); M.appendChild(la); put(la, 270, 420, 1); const bw = G(M); box(-150, -45, 300, 90, GOLD, bw, { rx: 10 }); T(0, 14, "Built with Llama", "sm bare", bw); pop(bw, 270, 790, "llama:built-0.2"); const bg = G(M); for (let i = 0; i < 12; i++) put(man([BLUE, GREEN, INK, "#744a61"][i % 4], bg), 610 + (i % 4) * 120, 180 + Math.floor(i / 4) * 130, 0.5); T(790, 590, "over 700 million a month:", "", bg); T(790, 660, "ask Meta first", "red", bg); ap(bg, "big-0.1"); const fb = G(M); dot(790, 830, 78, CREAM, fb, { stroke: RED, "stroke-width": 18 }); ln("M735 775L845 885", RED, 18, fb); T(790, 965, "some uses forbidden", "sm q", fb); ap(fb, "big:some-0.2");
const V = sc("version-0.1", "care-0.3"); [["Gemma 3", "Google’s own terms", RED, 290, "version:three-0.4"], ["Gemma 4", "Apache 2.0", GREEN, 830, "version:four-0.4"]].forEach(([s, q, c, x, m]) => { const g = G(V); put(paper(g, s), x, 420, 1.25); T(x, 760, q, "", g).setAttribute("style", `fill:${c}`); ap(g, m); }); ap(arr(500, 420, 620, 420, GOLD, V, 20), "version:four-0.4");
const Z = sc("care-0.1", "quiz-0.4"); put(paper(Z), 560, 480, 1.9); const ln2 = G(Z); dot(0, 0, 110, "none", ln2, { stroke: BLUE, "stroke-width": 20 }); ln("M80 80L170 170", BLUE, 28, ln2);
const Q = sc("quiz-0.1", "end-0.4"); const lb = ph.cloneNode(true); Q.appendChild(lb); put(lb, 560, 460, 1.3); const qb = put(G(Q), 560, 720, 1); box(-230, -55, 460, 110, CREAM, qb, { rx: 12, stroke: RED, "stroke-width": 6, "stroke-dasharray": "16 12" }); ap(T(0, 24, "?", "lg red", qb), "quiz", "answer"); ap(T(0, 18, "Built with Llama", "bare", qb), "answer:built-0.2");
run((t) => put(ln2, 470 + 90 * Math.sin(t * 0.9), 380 + ((t * 45) % 260), 1));""")

# ---------------------------------------------------------------- U5
page("U5-your-computer-or-the-cloud", "Your computer or the cloud?", "privacy-0.3",
 d(300,"say","1. privacy","privacy","speed-0.3") + d(410,"say","2. price","price","speed-0.3") + d(540,"mid q","1,000 short questions: $0.20 to $16, December 2026","price:thousand-0.2","speed-0.3")
 + d(300,"say","3. speed","speed","enough-0.3") + d(410,"say","4. quality","quality","enough-0.3")
 + d(330,"say","small can be enough","enough","both-0.3") + d(450,"mid q","Qwen 3.5 (4B), our own test,<br>December 2026","enough:twenty-0.2","both-0.3")
 + d(330,"say","use both","both","quiz-0.4"),
 [(400,"say","Private notes about patients: where?")], [(640,"say red","On a computer the clinic controls","answer")],
 "Simple or private: home. Hard: cloud.", "V1 Prompt, search or fine-tune?", BUILD + r"""
const cloud = (p, c = BLUE) => { const g = G(p); add("path", { d: "M-150 70A72 72 0 0 1 -138 -70A98 98 0 0 1 48 -108A84 84 0 0 1 150 -28A54 54 0 0 1 140 70Z", fill: c }, g); return g; };
const home = (p, c = GREEN) => { const g = G(p); add("path", { d: "M-150 -20L0 -140L150 -20H120V100H-120V-20Z", fill: c }, g); box(-28, 20, 56, 80, CREAM, g); return g; };
const H = G(); put(home(H), 270, 210, 1.05); put(cloud(H), 830, 220, 1.05); T(270, 390, "your computer", "", H); T(830, 390, "the cloud", "", H); ANIM.push(() => op(H, 1 - show("enough-0.3", "end-0.2")));
const A = sc(0.1, "privacy-0.3"); const qA = T(550, 260, "or", "lg q", A); ["privacy", "price", "speed", "quality"].forEach((s, i) => pop(chip(s, [INK, INK, INK, INK][i], A, "on", 110, 210), 190 + i * 240, 640, `open:four+${i * 0.25}`));
const row = (a, b, m1, m2, l, r, y, c1 = "", c2 = "") => { const g = sc(a, b); ap(T(270, y, l, c1, g), m1); ap(T(830, y, r, c2, g), m2); return g; };
const P1 = row("privacy-0.1", "speed-0.3", "privacy:home-0.2", "privacy:travel-0.2", "stays in the room", "travels to a company", 500); const env = G(P1); box(-60, -40, 120, 80, CREAM, env, { rx: 6, stroke: INK, "stroke-width": 6 }); ln("M-60 -36L0 14L60 -36", INK, 6, env); mv(env, [400, 270, 0.9], ["privacy:travel-0.2", 1.4, [690, 270, 0.9]]); ap(env, "privacy:travel-0.5");
const P2 = row("price-0.1", "speed-0.3", "price:machine-0.2", "price:each-0.2", "machine + electricity", "pay per question", 640); ap(T(830, 740, "$0.20 to $16", "red", P2), "price:thousand-0.2"); ap(T(830, 800, "for 1,000", "sm q", P2), "price:thousand-0.2");
const P3 = row("speed-0.1", "enough-0.3", "speed:small-0.2", "speed:servers-0.3", "about 6 pieces a second", "much faster", 500); const d1 = dot(0, 0, 18, GREEN, P3), d2 = dot(0, 0, 18, BLUE, P3); ln("M110 560H430M670 560H990", GREY, 6, P3);
row("quality-0.1", "enough-0.3", "quality:large-0.3", "quality:strongest-0.2", "small models", "the largest models", 690); const P4 = sc("quality-0.1", "enough-0.3"); put(bot(P4), 270, 890, 0.55); put(bot(P4), 830, 880, 0.9);
const N = sc("enough-0.1", "both-0.3"); face(put(bot(N), 180, 250, 0.9), 0.3, 0.2); const oks = Array.from({ length: 20 }, (_, i) => { const x = 380 + (i % 5) * 135, y = 130 + Math.floor(i / 5) * 150, g = G(N); box(x, y, 115, 80, CREAM, g, { rx: 10, stroke: INK, "stroke-width": 5 }); ln(`M${x + 20} ${y + 28}H${x + 95}M${x + 20} ${y + 52}H${x + 70}`, GREY, 7, g); ap(tick(x + 85, y + 78, g, GREEN, 0.8), `enough:got+${(i * 0.05).toFixed(2)}`); return g; }); ap(T(640, 850, "20 of 20 right", "lg red", N), "enough:right-0.2");
const O = sc("both-0.1", "quiz-0.4", true); put(home(O), 270, 260, 1.2); put(cloud(O), 830, 280, 1.2); ap(put(chip("private notes", GREEN, O, "on", 120, 400), 270, 620), "both:private-0.2"); ap(put(chip("hard questions", BLUE, O, "on", 120, 400), 830, 620), "both:hard-0.2"); arr(420, 450, 680, 450, GOLD, O, 14); arr(680, 500, 420, 500, GOLD, O, 14);
const Q = sc("quiz-0.1", "end-0.4"); const nq = G(Q); sheet(-130, -160, 260, 320, nq); T(0, -90, "patient", "bare", nq); [0, 1, 2, 3].forEach((i) => ln(`M-85 ${-40 + i * 45}H${[85, 60, 85, 40][i]}`, GREY, 8, nq)); mv(nq, [550, 640, 1], ["answer", 1.2, [270, 640, 1]]); ap(T(550, 260, "?", "xl red", Q), "quiz", "answer");  pop(lock(Q), 270, 860, "answer:controls", 0.9);
const sixes = 1 / 6; run((t) => { put(d1, 110 + 320 * ((t * 0.12) % 1), 560); put(d2, 670 + 320 * ((t * 1.1) % 1), 560); op(H, Math.max(1 - show("enough-0.3", "quiz-0.2"), 0) * (t > at("end-0.4") ? 1 - go("end-0.4") : 1)); });""")
