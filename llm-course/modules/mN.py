"""Module N, Making it cheaper and faster: words and pictures of its six lessons."""
from kit2 import *

script("N1-mixture-of-experts", title="Mixture of experts", yt="Mixture of Experts: Why Huge AI Models Can Be Fast | ABC of LLMs N1",
 about="Some of the biggest models use only a small part of themselves for each token. Like a hospital with many doctors, a small router sends every token to a few experts. Real numbers from Mixtral, DeepSeek-V3 and Kimi K2.",
 learn=["Why using every number for every token is wasteful", "What the router and the experts do", "Total size and active size in real models", "What the experts are, and are not"],
 refs=["Jiang et al., Mixtral of Experts, 8 experts, 2 used, 47 billion total, 13 billion active (2024): https://arxiv.org/abs/2401.04088", "DeepSeek-AI, DeepSeek-V3, 671 billion total, 37 billion active (2024): https://arxiv.org/abs/2412.19437", "Kimi Team, Kimi K2, 1.04 trillion total, 32 billion active (2025): https://arxiv.org/abs/2507.20534"],
 tags=["mixture of experts", "MoE", "Mixtral", "DeepSeek V3"],
 lines=[
 ("open", "You walk into a hospital with a sore ear. Do all two hundred doctors look at you? No. The front desk sends you to one or two.", .9, "The hospital"),
 ("dense", "In a simple language model, everybody looks. Every number inside it works on every single token. For a big model, that is slow and costly.", 1.1, "Everybody works"),
 ("moe", "A mixture of experts does it the hospital's way. Part of each layer is split into groups, called experts. A small router looks at each token, and picks a few of them.", 1.2, "The router"),
 ("mix", "The open model Mixtral has eight experts in each layer, and uses two of them for each token. So it holds forty seven billion numbers, but only thirteen billion work at a time.", 1.2, "Real numbers"),
 ("big", "Later models go further. DeepSeek V three holds six hundred and seventy one billion, and uses thirty seven. Kimi K two holds about a thousand billion, and uses thirty two.", 1.1),
 ("gain", "So you get the knowledge of a very large model, at nearly the speed of a small one.", 1),
 ("price", "But not for free. All the experts must still sit in memory, ready to be called. You need the whole hospital.", 1.1, "The catch"),
 ("not", "And do not take the name too seriously. The experts are not a doctor, a lawyer and a cook. Nobody gives them a subject. They split the work in ways that are often hard to name.", 1.2, "Not real experts"),
 ("quiz", "Your turn. A model has a hundred billion numbers and uses ten for each token. What needs a hundred, the memory or the work?", 4.5, "Your turn"),
 ("answer", "The memory. The work is that of a model of ten billion.", 1),
 ("end", "Many experts, but only a few at a time.", 1)])

script("N2-quantisation", title="Quantisation", yt="Quantization: Shrinking an AI to Fit Your Laptop | ABC of LLMs N2",
 about="A model is a huge pile of numbers. Do they all need to be so exact? In this lesson we round a real model more and more, and watch what happens to its answers, until it breaks.",
 learn=["Why rounding saves memory", "What 8-bit and 4-bit mean", "How a real model behaves at 8, 4, 3 and 2 bits", "What to look for when you download a model"],
 refs=["Our own test: GPT-2 Large, its weights rounded in groups of 32: https://huggingface.co/openai-community/gpt2-large", "Dettmers et al., LLM.int8() (2022): https://arxiv.org/abs/2208.07339", "Frantar et al., GPTQ (2022): https://arxiv.org/abs/2210.17323"],
 tags=["quantization", "4-bit model", "run AI locally", "GGUF"],
 lines=[
 ("open", "How far is the Moon? You could say, three hundred and eighty four thousand, four hundred kilometres. Or, about four hundred thousand. Often, about is good enough.", .9, "About is enough"),
 ("nums", "A model is a very long list of numbers like this one. Each is usually stored with sixteen bits. That is sixteen tiny switches.", 1.1, "Sixteen switches"),
 ("round", "Quantisation means rounding them, so that each needs fewer switches. With eight, there are two hundred and fifty six possible steps. With four, only sixteen.", 1.1, "Rounding"),
 ("save", "It saves a lot. A model of seventy billion numbers needs a hundred and forty gigabytes at sixteen bits. At four bits, thirty five.", 1.1),
 ("test", "But does it still work? We rounded a real model, GPT-2, and asked for the capital of Japan.", .9, "Our test"),
 ("fine", "At eight bits, Tokyo. At four bits, still Tokyo, and nearly as good on our test text.", 1),
 ("odd", "At three bits, it writes, Tokyo, but the capital of Japan is not Tokyo. Hmm.", 1),
 ("break", "And at two bits it only says, to, to, to, to, to.", 1.1),
 ("why", "Small rounding errors, up and down, mostly cancel each other out. Big ones do not. Clever methods round with more care, and can go lower.", 1.1),
 ("use", "This is how large models fit on a laptop or a phone. When you download one, look for names like Q four, or four bit. Smaller files, a little less sharp.", 1.1, "On your laptop"),
 ("quiz", "Your turn. A model takes sixteen gigabytes at sixteen bits. How much at four?", 4.5, "Your turn"),
 ("answer", "Four gigabytes. A quarter of the switches, a quarter of the space.", 1),
 ("end", "Round the numbers. Save the space. Stop before it breaks.", 1)])

script("N3-distillation", title="Distillation: big teacher, small student", yt="Distillation: How Small AIs Learn From Big Ones | ABC of LLMs N3",
 about="A small model can learn from a big one, and end up better than if it had learned alone. The secret is that the teacher shows all its guesses, not only the right answer. See the real guesses of two sizes of GPT-2.",
 learn=["What a teacher and a student model are", "Why a list of chances teaches more than one word", "What a well-known small student kept", "When copying is not allowed"],
 refs=["Hinton, Vinyals and Dean, Distilling the Knowledge in a Neural Network (2015): https://arxiv.org/abs/1503.02531", "Sanh et al., DistilBERT, 40% smaller, 97% kept, 60% faster (2019): https://arxiv.org/abs/1910.01108",
       "DeepSeek-AI, DeepSeek-R1, with six small distilled models (2025): https://arxiv.org/abs/2501.12948", "OpenAI, Terms of Use, seen 22 December 2026: https://openai.com/policies/row-terms-of-use/", "Anthropic, Consumer Terms, seen 22 December 2026: https://www.anthropic.com/legal/consumer-terms",
       "The chances on screen are real, from GPT-2 Large: https://huggingface.co/openai-community/gpt2-large"],
 tags=["distillation", "small language models", "teacher student", "DistilBERT"],
 lines=[
 ("open", "A great cook could give you a recipe. Or she could stand next to you, and tell you what she is thinking. From which do you learn more?", .9, "A good teacher"),
 ("idea", "Distillation is like the second way. A big model is the teacher. A small one is the student.", .9, "Teacher and student"),
 ("text", "From a book, the student sees only one right word. For breakfast, she ate a bowl of, cereal.", 1, "What a book shows"),
 ("soft", "The teacher shows its whole list of chances. Cereal, sixteen percent. Oatmeal, eleven. Porridge, four and a half. Rice, nearly three. And bricks, almost zero.", 1.2, "What a teacher shows"),
 ("more", "That says much more. It says that oatmeal would be fine as well, that rice is possible, and that bricks are not food.", 1.1),
 ("train", "So the student tries to copy the whole list, for millions of sentences. Or simpler, it learns from texts that the teacher has written.", 1),
 ("real", "It works well. In twenty nineteen, a student called DistilBERT was forty percent smaller than its teacher, sixty percent faster, and kept ninety seven percent of its test skills.", 1.2, "A real student"),
 ("now", "Many small models today have had such a teacher. But the student may also copy its mistakes. And some companies, like OpenAI and Anthropic, forbid using their answers to train a rival.", 1.1, "Two warnings"),
 ("quiz", "Your turn. The teacher believes something that is false. What will the student learn?", 4.5, "Your turn"),
 ("answer", "The same false thing. A student is only as good as its lessons.", 1),
 ("end", "Big models teach. Small models travel.", 1)])

script("N4-faster-attention", title="Faster attention", yt="How AI Reads a Million Words Without Getting Stuck | ABC of LLMs N4",
 about="In plain attention, every token looks at every token before it. Twice the text means four times the work. Three ideas help: sharing keys, looking at fewer tokens, and keeping a running summary.",
 learn=["Why twice the text is four times the work", "What shared keys save", "How sparse attention skips pairs", "What linear attention does differently"],
 refs=["Ainslie et al., GQA, Grouped-Query Attention (2023): https://arxiv.org/abs/2305.13245", "Grattafiori et al., The Llama 3 Herd of Models, 128 query heads and 8 key-value heads in the largest (2024): https://arxiv.org/abs/2407.21783",
       "DeepSeek-AI, DeepSeek-V3.2 with sparse attention (2025): https://arxiv.org/abs/2512.02556", "Katharopoulos et al., Transformers are RNNs, linear attention (2020): https://arxiv.org/abs/2006.16236"],
 tags=["sparse attention", "linear attention", "GQA", "long context"],
 lines=[
 ("open", "Ten people meet, and everyone shakes hands with everyone. Forty five handshakes. With twenty people, it is a hundred and ninety.", .9, "Handshakes"),
 ("att", "Attention is like that. Every token looks back at every token before it. Twice the text, four times the work.", 1.1, "Four times the work"),
 ("long", "For a thousand tokens, that is half a million looks. For a million tokens, five hundred billion. In every layer. So people looked for shortcuts.", 1.2),
 ("share", "The first shortcut is sharing. A model has many attention heads. Each asks its own question, and used to keep its own list of keys.", 1, "1. Share the keys"),
 ("group", "Now a group of heads shares one list. In the largest Llama three, a hundred and twenty eight heads share eight lists. The memory store becomes sixteen times smaller.", 1.1),
 ("sparse", "The second is to look at less. Look at your near neighbours, and at a few far tokens that seem important. Skip the rest. This is sparse attention. DeepSeek and others use it.", 1.2, "2. Look at less"),
 ("linear", "The third is to stop looking back at all. Keep a running summary, and update it with every new token. This is linear attention. Twice the text, only twice the work.", 1.2, "3. Keep a summary"),
 ("cost", "Nothing is free. If you skip or summarise, you can miss a detail. So many new models mix the methods, fast layers with a few full ones.", 1.1, "The catch"),
 ("quiz", "Your turn. With full attention, you make a text three times as long. How much more work is it?", 4.5, "Your turn"),
 ("answer", "Nine times. Three times as many tokens, and each looks at three times as many.", 1),
 ("end", "Share, skip, or summarise.", 1)])

script("N5-guess-ahead-then-check", title="Guess ahead, then check", yt="Speculative Decoding and Batching, Simply | ABC of LLMs N5",
 about="A big model writes slowly, one token at a time. But checking several tokens at once is almost as quick as writing one. So a small, fast model guesses ahead, and the big one checks. See a real run, and why the answer stays the same.",
 learn=["Why checking is faster than writing", "How a small model drafts for a big one", "What happened in a real run", "How batching serves many people at once"],
 refs=["Leviathan, Kalman and Matias, Fast Inference from Transformers via Speculative Decoding, 2 to 3 times faster, same output (2022): https://arxiv.org/abs/2211.17192", "Yu et al., Orca, serving many requests in batches (2022): https://www.usenix.org/conference/osdi22/presentation/yu",
       "The run on screen is real: GPT-2 guesses, GPT-2 Large checks: https://huggingface.co/openai-community/gpt2-large"],
 tags=["speculative decoding", "batching", "LLM speed", "inference"],
 lines=[
 ("open", "Finish this. The first man to walk on the. You had the next word before I finished. Many words are easy to guess.", .9, "Easy to guess"),
 ("slow", "But a big model treats every token as equally hard. It carries out its full work for each one, one after another. That is slow.", 1),
 ("check", "Here is the trick. To check five tokens at once takes it hardly longer than to write one, because they can be checked side by side.", 1.1, "Checking is quick"),
 ("draft", "So we add a small, fast model. It runs ahead and guesses the next four tokens. Then the big one checks all four at once.", 1.1, "Guess and check"),
 ("rule", "Good guesses stay. At the first wrong one, it stops, and writes its own token instead. Then the small one runs ahead again.", 1.1),
 ("run", "The first man to walk on the Moon was. The small model guesses, a man named John. Wrong, says the big one, and writes, Neil. Next guess, Armstrong, who was. Three are right. After nine rounds they had thirty six tokens. Alone, the big one needs thirty six rounds.", 1.2, "A real run"),
 ("same", "And the best part. The text is the same as if the big model had written it alone. In the first paper, it came two to three times as fast.", 1.1),
 ("batch", "Services use a second trick, called batching. Like a bus, the chip carries the questions of many people at once, instead of driving a taxi for each.", 1.1, "The bus"),
 ("quiz", "Your turn. When does guessing ahead help more? With a common phrase, or with a list of random numbers?", 4.5, "Your turn"),
 ("answer", "With a common phrase. Random numbers cannot be guessed.", 1),
 ("end", "Small one guesses. Big one checks. You wait less.", 1)])

script("N6-other-designs", title="Other designs", yt="Beyond Transformers: Mamba and Text Diffusion | ABC of LLMs N6",
 about="Almost every famous language model is a transformer that writes from left to right. But there are other ways. One keeps a small running memory. One starts with a blurred page and makes all of it clear at once.",
 learn=["What a state-space model such as Mamba keeps", "How a text diffusion model writes", "What each is good at", "Why the transformer still leads in December 2026"],
 refs=["Gu and Dao, Mamba (2023): https://arxiv.org/abs/2312.00752", "Nie et al., LLaDA, Large Language Diffusion Models (2025): https://arxiv.org/abs/2502.09992", "Google DeepMind, DiffusionGemma, an experimental open model, seen 22 December 2026: https://deepmind.google/models/gemma/diffusiongemma/"],
 tags=["Mamba", "state space model", "text diffusion", "DiffusionGemma"],
 lines=[
 ("open", "Almost every model in this course is a transformer. It looks back at all the words, and writes from left to right. Is that the only way? No.", .9, "Another way?"),
 ("ssm", "Think of listening to a long story. You do not keep every word. You keep a feeling of what is going on, and change it with each sentence.", 1, "The listener"),
 ("mamba", "State-space models work like that. They carry a small memory of fixed size. The best known is called Mamba. A longer text does not make each step slower.", 1.1),
 ("weak", "But a small memory must forget something. So several newer models mix both. Many Mamba layers, and a few with full attention.", 1),
 ("diff", "Now a second idea. Think of a sculptor. First a rough block, and then the whole figure gets clearer, everywhere at once.", 1, "The sculptor"),
 ("text", "Text diffusion models write like that. They start with a row of blanks, and fill in many words at the same time, over a few rounds.", 1.1),
 ("fast", "This can be very fast. In twenty twenty six, Google showed an open experiment, DiffusionGemma. It works on two hundred and fifty six tokens at once, and is up to four times as fast.", 1.2, "Very fast"),
 ("still", "Still, in December twenty twenty six, most of the best known models are transformers. Will that change? Nobody knows. It is an open race.", 1.1, "An open race"),
 ("quiz", "Your turn. One model writes word after word. The other makes a whole page clearer at once. Which one is the diffusion model?", 4.5, "Your turn"),
 ("answer", "The second. It works on the whole page together.", 1),
 ("end", "There is more than one way to write.", 1)])

# ---------------------------------------------------------------- N1
page("N1-mixture-of-experts", "Mixture of experts", "dense-0.3",
 d(330,"say","every number works on every token","dense","moe-0.3") + d(330,"say","a router picks<br>a few experts","moe:router-0.4","mix-0.3") + d(300,"mid q","Mixtral, 2024","mix","big-0.3") + d(400,"say","holds 47 billion","mix:forty-0.3","big-0.3") + d(500,"say red","uses 13 billion","mix:thirteen-0.3","big-0.3")
 + d(330,"say","holds much,<br>uses little","big","price-0.3") + d(330,"say","all of them sit in memory","price","not-0.3") + d(330,"say","nobody gives them a subject","not:nobody-0.3","quiz-0.4"),
 [(400,"say","Holds 100, uses 10."), (490,"say","Which one needs 100?")], [(640,"eq red","the memory","answer")],
 "Many experts, but only a few at a time.", "N2 Quantisation", KIT2 + r"""
const A = G(), dc = Array.from({ length: 40 }, (_, i) => { const [x, y] = cell(i, 8, 150, 420, 117, 130); return put(man([BLUE, GREEN, INK, "#805600"][i % 4], A), x, y, 0.42); }), pt = put(man(RED, A), 200, 190, 0.8), dk = put(tile(300, 120, "front desk", INK, A, "on"), 560, 200), ap = ln("M270 200H400", RED, 12, A), ps = [[617, 420], [968, 680]].map(([x, y]) => ln(`M560 262L${x} ${y - 70}`, GOLD, 14, A)); T(330, 120, "", "", A);
const net = (p, x0, y0, cols, rows, dx, dy, r) => Array.from({ length: cols * rows }, (_, i) => dot(x0 + (i % cols) * dx, y0 + Math.floor(i / cols) * dy, r, PALE, p));
const B = G(), bn = net(B, 150, 300, 14, 9, 63, 63, 22), bt = put(tile(200, 100, "cat", BLUE, B, "lg on"), 560, 160), bc = T(560, 950, "all of them work, for every token", "sm q", B);
const EX = (p) => Array.from({ length: 8 }, (_, i) => { const [x, y] = cell(i, 4, 210, 560, 235, 220), g = put(G(p), x, y); g.b = box(-100, -92, 200, 184, PALE, g, { rx: 20 }); g.d = Array.from({ length: 9 }, (_, j) => dot(-50 + (j % 3) * 50, -48 + Math.floor(j / 3) * 48, 15, CREAM, g)); g.at = [x, y]; g.on = (k, c = RED) => { g.b.setAttribute("fill", k > 0.5 ? c : PALE); }; return g; });
const C = G(), ce = EX(C), rt = put(tile(260, 110, "router", GOLD, C, "lg bare"), 560, 300), ct = G(C), ctb = put(tile(230, 100, "", BLUE, ct, "lg on"), 560, 130), ca = [0, 1].map(() => ln("", GOLD, 14, C)); ln("M560 185V240", GOLD, 12, C); C.appendChild(rt); T(560, 960, "8 experts in one layer", "sm q", C);
const D = G(), rows = [["Mixtral", 47, 13], ["DeepSeek-V3", 671, 37], ["Kimi K2", 1040, 32]].map(([s, a, b], i) => { const g = G(D), y = 130 + i * 320; T(110, y, s, "lg", g, "start"); g.a = hbar(110, y + 35, 110, INK, g); g.b = hbar(110, y + 35, 110, RED, g); g.t = T(110, y + 200, `${a.toLocaleString("en")} billion inside, ${b} billion at work`, "sm q", g, "start"); g.v = [a, b]; return g; }), mx = Array.from({ length: 8 }, (_, i) => { const [x, y] = cell(i, 4, 215, 580, 230, 230); return put(tile(190, 190, "", PALE, D, "bare"), x, y); });
const F = G(), hsp = G(F); box(150, 180, 820, 700, INK, hsp, { rx: 20 }); T(560, 260, "memory", "lg on", hsp); const fe = Array.from({ length: 8 }, (_, i) => { const [x, y] = cell(i, 4, 265, 440, 197, 230); return put(tile(170, 190, "expert", i === 1 || i === 6 ? RED : GREY, hsp, "sm on"), x, y); });
const H = G(), hl = [["doctor", "+"], ["lawyer", "§"], ["cook", "○"]].map(([s, c], i) => { const g = put(G(H), 235 + i * 325, 330); put(man([BLUE, INK, GREEN][i], g), 0, 0, 1.2); T(0, 220, s, "", g); g.x = cross(0, 20, g, RED, 3); return g; }), hw = ["“the”, “a”", "brackets", "ends of words", "???"].map((s, i) => { const [x, y] = cell(i, 2, 320, 740, 480, 140); return put(tile(430, 110, s, PALE, H, "bare"), x, y); });
const Q = G(), q1 = G(Q), q2 = G(Q); T(110, 230, "the memory", "lg", q1, "start"); T(110, 580, "the work", "lg", q2, "start"); const g1 = net(q1, 130, 290, 20, 5, 46, 46, 17), g2 = net(q2, 130, 640, 20, 5, 46, 46, 17); const qr = box(95, 150, 940, 360, NIL, Q, { rx: 30, stroke: GOLD, "stroke-width": 12 });
const TK = ["cat", "runs", "blue", "2026", "and"], PK = [[1, 6], [3, 4], [0, 5], [2, 7], [1, 4]];
lesson((t) => {
  op(A, show(0.1, "dense-0.3")); dc.forEach((g, i) => op(g, i === 4 || i === 23 ? 1 : 1 - 0.75 * go("open:no-0.1"))); const w = go("open:front-0.3"); op(dk, 0.3 + 0.7 * w); put(pt, 60 + 140 * go(0.3, 2.5), 190 + 7 * Math.abs(Math.sin(t * 4)), 0.8); op(ap, w); ps.forEach((e) => op(e, go("open:sends-0.2")));
  op(B, show("dense-0.1", "moe-0.3")); bn.forEach((e, i) => e.setAttribute("fill", Math.sin(t * 6 - (i % 14) * 0.5) > -0.2 ? RED : "#e08a76"));
  const e = t > at("end-0.5"); op(C, Math.max(show("moe-0.1", "mix-0.3"), go("end-0.2"))); const s0 = e ? at("end-0.5") : at("moe:looks-0.3"), k = Math.max(0, t - s0), j = Math.floor(k / 1.1) % 5, live = t > s0; set(ctb.say, { text: TK[j] }); ce.forEach((g, i) => g.on(live && PK[j].includes(i) ? 1 : 0)); ca.forEach((l2, i) => { const [x, y] = ce[PK[j][i]].at; l2.setAttribute("d", `M560 350L${x} ${y - 95}`); op(l2, live ? 1 : 0); }); op(rt, e ? 1 : 0.35 + 0.65 * go("moe:router-0.3"));
  op(D, show("mix-0.1", "price-0.3")); mx.forEach((g, i) => { op(g, go("mix:eight-0.4") * (1 - go("big-0.2", 0.4))); g.box.setAttribute("fill", t > at("mix:two-0.2") && PK[Math.floor(t / 1.1) % 5].includes(i) ? RED : PALE); }); rows.forEach((g, i) => { const m = ["mix-0.1", "big:deepseek-0.3", "big:kimi-0.3"][i], u = go(m, 0.9); g.a.to(900 * g.v[0] / 1040 * u); g.b.to(900 * g.v[1] / 1040 * go(["mix:thirteen-0.3", "big:thirty-0.3", "big:thirty#2-0.3"][i])); op(g, i ? go(m) : 1); });
  op(F, show("price-0.1", "not-0.3")); fe.forEach((g, i) => op(g, go(`price+${(0.1 + i * 0.25).toFixed(2)}`)));
  op(H, show("not-0.1", "quiz-0.4")); hl.forEach((g, i) => { op(g, 1); put(g, 235 + i * 325, 330 + 10 * Math.sin(t * 2.4 + i)); op(g.x, go(["not:doctor-0.1", "not:lawyer-0.1", "not:cook-0.1"][i], 0.3)); }); hw.forEach((g, i) => op(g, go(`not:split+${(i * 0.5).toFixed(1)}`)));
  op(Q, show("quiz-0.1", "end-0.4")); const n1 = 100 * line("answer:memory-0.3", 0.8), n2 = 10 * line("answer:work-0.3", 0.6); g1.forEach((x, i) => x.setAttribute("fill", i < n1 ? INK : PALE)); g2.forEach((x, i) => x.setAttribute("fill", i < n2 ? RED : PALE)); op(qr, go("answer:memory-0.1"));
});""")

# ---------------------------------------------------------------- N2
page("N2-quantisation", "Quantisation", "nums-0.3",
 d(330,"say","16 bits:<br>16 tiny switches","nums:sixteen-0.3","round-0.3") + d(330,"say","fewer switches, fewer steps","round","save-0.3") + d(300,"mid q","70 billion numbers","save","test-0.3") + d(400,"say","16 bits: 140 GB","save:hundred-0.3","test-0.3") + d(500,"say red","4 bits: 35 GB","save:thirty-0.3","test-0.3")
 + d(300,"mid q","GPT-2 Large, rounded by us","test","why-0.3") + d(450,"say","The capital of Japan is …","test:capital-0.3","why-0.3") + d(330,"say","small errors cancel out","why","use-0.3") + d(330,"say","Look for Q4 or 4-bit","use:q-0.4","quiz-0.4"),
 [(400,"say","16 GB at 16 bits."), (490,"say","How much at 4 bits?")], [(640,"eq red","4 GB","answer")],
 "Round the numbers. Save the space. Stop before it breaks.", "N3 Distillation", KIT2 + r"""
const A = G(), ea = put(globe(A), 190, 520, 1), mo = G(A); dot(930, 520, 45, SOFT, mo, { stroke: GREY, "stroke-width": 6 }); dot(915, 508, 9, GREY, mo); dot(945, 535, 7, GREY, mo); ln("M310 520H865", GOLD, 9, A, { "stroke-dasharray": "20 18" }); const an = T(560, 420, "384,400 km", "lg", A), aa = T(610, 650, "about 400,000 km", "lg red", A), as = dot(0, 520, 15, RED, A);
const B = G(), wn = ["−0.0583", "0.0560", "−0.0474", "−0.0332", "−0.0208", "−0.0288", "0.0485", "0.0048", "−0.0832", "0.0472", "0.0537", "0.0476", "0.0232", "0.0499", "0.0643", "−0.0110"].map((s, i) => { const [x, y] = cell(i, 4, 225, 170, 225, 100); return T(x, y, s, i ? "" : "red", B); }); T(560, 570, "real numbers from inside GPT-2 Large", "sm q", B); const sw = Array.from({ length: 16 }, (_, i) => { const g = put(G(B), 125 + i * 58, 740); const on = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1][i]; box(-22, -46, 44, 92, on ? RED : GREY, g, { rx: 22 }); dot(0, on ? -23 : 23, 16, CREAM, g); return g; }), sl = T(560, 880, "one number, 16 switches", "", B);
const C = G(), stair = (n, y, h, c, p) => { let s = `M120 ${y}`; for (let i = 0; i < n; i++) s += `L${120 + (i / n) * 870} ${y - ((i + 0.5) / n) * h}L${120 + ((i + 1) / n) * 870} ${y - ((i + 0.5) / n) * h}`; return ln(s, c, 10, p); }, c1 = G(C), c2 = G(C); stair(256, 420, 300, BLUE, c1); T(120, 130, "8 bits: 256 steps", "", c1, "start"); stair(16, 900, 300, RED, c2); T(120, 610, "4 bits: 16 steps", "red", c2, "start"); const b1 = dot(0, 0, 20, GOLD, C), b2 = dot(0, 0, 20, GOLD, C);
const D = G(), d1 = hbar(110, 250, 150, INK, D), d2 = hbar(110, 590, 150, RED, D), dt = [T(110, 210, "16 bits", "lg", D, "start"), T(110, 550, "4 bits", "lg red", D, "start")], dn = [T(1010, 480, "140 GB", "lg", D, "end"), T(360, 690, "35 GB", "lg red", D, "start")];
const E = G(), LO = [["16 bits", "Tokyo", 2.30, INK], ["8 bits", "Tokyo", 2.30, BLUE], ["4 bits", "Tokyo", 2.35, BLUE], ["3 bits", "Tokyo, but … is not Tokyo.", 2.54, "#805600"], ["2 bits", "to to to to to to", 8.65, RED]], er = LO.map(([a, s, l, c], i) => { const g = G(E), y = 130 + i * 170; put(tile(180, 110, a, c, g, "on"), 190, y); T(310, y + 19, s, i === 4 ? "red" : "", g, "start"); return g; }); T(560, 1000, "", "", E);
const F = G(), P0 = 480, er2 = Array.from({ length: 24 }, (_, i) => { const v = [0.6, -0.8, 0.3, -0.4, 0.9, -0.5, -0.7, 0.8, 0.2, -0.3, 0.5, -0.6, 0.4, -0.9, 0.7, -0.2, 0.8, -0.6, -0.4, 0.6, -0.5, 0.3, 0.7, -0.9][i]; const e = box(120 + i * 37, 0, 26, 0, v > 0 ? BLUE : RED, F, { rx: 4 }); e.v = v; return e; }); ln("M95 480H1025", INK, 6, F); const fs = T(560, 910, "sum: almost zero", "lg", F), fu = T(120, 150, "a little too high", "sm", F, "start"), fd = T(120, 800, "a little too low", "sm red", F, "start");
const H = G(), lap = G(H); box(230, 220, 660, 440, INK, lap, { rx: 26 }); box(258, 248, 604, 384, CREAM, lap, { rx: 10 }); add("path", { d: "M150 690H970L1025 760H95Z", fill: GREY }, lap); const lb = put(bot(H), 560, 460, 1.2), hf = put(tag("model-Q4", RED, H, "on", 110), 560, 880);
const Q = G(), qa = box(150, 200, 820, 230, INK, Q, { rx: 14 }), qg = [1, 2, 3].map((i) => ln(`M${150 + i * 205} 200V430`, CREAM, 6, Q)), qb = box(150, 590, 205, 230, RED, Q, { rx: 14 }); T(560, 160, "16 bits: 16 GB", "lg", Q); const qt = T(400, 725, "?", "xl red", Q, "start");
const Z = G(), zn = ["−0.0583", "−0.058", "−0.06"].map((s, i) => T(560, 250 + i * 190, s, ["lg", "lg", "xl red"][i], Z)), zh = [900, 560, 260].map((w, i) => box(560 - w / 2, 285 + i * 190, w, 34, [INK, BLUE, RED][i], Z, { rx: 8 }));
lesson((t) => {
  op(A, show(0.1, "nums-0.3")); op(an, go("open:three-0.3")); op(aa, go("open:about-0.2")); put(mo, 0, 6 * Math.sin(t * 1.6)); set(as, { cx: 310 + 555 * ((t * 0.25) % 1) });
  op(B, show("nums-0.1", "round-0.3")); wn.forEach((e, i) => op(e, clamp((t - at("nums")) * 9 - i + 1))); sw.forEach((g, i) => op(g, clamp((t - at("nums:sixteen") + 0.3) * 14 - i))); op(sl, go("nums:sixteen-0.2"));
  op(C, show("round-0.1", "save-0.3")); { const f = (t * 0.2) % 1, q = (Math.floor(f * 16) + 0.5) / 16; set(b1, { cx: 120 + 870 * f, cy: 395 - 300 * f }); set(b2, { cx: 120 + 870 * f, cy: 875 - 300 * q }); } op(c1, 0.25 + 0.75 * go("round:eight-0.3")); op(c2, 0.15 + 0.85 * go("round:four-0.3"));
  op(D, show("save-0.1", "test-0.3")); const a = go("save:hundred-0.5", 0.9), b = go("save:thirty-0.5", 0.7); d1.to(20 + 870 * a); d2.to(20 + 202 * b); op(dn[0], a); op(dn[1], b);
  op(E, show("test-0.1", "why-0.3")); er.forEach((g, i) => op(g, go(["test:asked-0.3", "fine:eight-0.3", "fine:four-0.3", "odd:three-0.3", "break:two-0.3"][i])  * 0.88 + 0.12));
  op(F, show("why-0.1", "use-0.3")); const big = go("why:big-0.2", 0.7); er2.forEach((e, i) => { const k = go(`why+${(i * 0.08).toFixed(2)}`, 0.3), h = Math.abs(e.v) * mix(110, 290, big) * k; const hh = h * (1 + 0.06 * Math.sin(t * 3 + i * 1.7)); set(e, { y: e.v > 0 ? 480 - hh : 480, height: hh }); }); set(fs, { text: big > 0.5 ? "big errors: too much" : "sum: almost zero", o: go("why:cancel-0.3") }); op(fu, 1); op(fd, 1);
  op(H, show("use-0.1", "quiz-0.4")); lb.look(Math.sin(t), 0, t); op(hf, go("use:names-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); set(qt, { text: go("answer:four-0.2") > 0.5 ? "4 GB" : "?" }); qg.forEach((e) => op(e, go("answer:quarter-0.3")));
  op(Z, go("end-0.2")); zn.forEach((e, i) => { const k = go(`end+${i * 0.8}`); op(e, k); op(zh[i], k); });
});""")

# ---------------------------------------------------------------- N3
page("N3-distillation", "Distillation: big teacher, small student", "idea-0.3",
 d(330,"say","big teacher,<br>small student","idea","text-0.3") + d(330,"say","a book shows one word","text","soft-0.3") + d(300,"say","a teacher shows all its guesses","soft","train-0.3") + d(500,"mid q","real chances from GPT-2 Large","soft","train-0.3") + d(330,"say","copy the whole list","train:copy-0.3","real-0.3")
 + d(330,"say","DistilBERT, 2019","real","now-0.3") + d(330,"say","It may copy mistakes, too","now:mistakes-0.6","quiz-0.4") + d(520,"mid q","terms seen 22 December 2026","now:companies-0.2","quiz-0.4"),
 [(400,"say","The teacher is wrong."), (490,"say","What does it learn?")], [(640,"say red","the same false thing","answer")],
 "Big models teach. Small models travel.", "N4 Faster attention", KIT2 + r"""
const LS = [["cereal", 16.2], ["oatmeal", 10.6], ["porridge", 4.5], ["rice", 2.6], ["bricks", 0]], chart = (p, x0, y0, w, c) => LS.map(([s, v], i) => { const g = G(p), y = y0 + i * 118; T(x0 + 235, y + 17, s, "", g, "end"); g.b = hbar(x0 + 260, y - 34, 68, c, g); g.n = T(0, y + 17, "", "", g, "start"); g.v = v; g.w = w; g.x = x0 + 260; g.set = (k) => { const q = Math.max(3, (g.v / 16.2) * w) * k; g.b.to(q); set(g.n, { x: g.x + q + 16, text: v < 0.05 ? "almost 0" : v.toFixed(1) + "%", o: k }); }; return g; });
const A = G(), a1 = G(A), a2 = G(A); sheet(110, 230, 400, 520, a1); T(310, 320, "Recipe", "lg bare", a1); ln("M170 400H450M170 470H420M170 540H450M170 610H360", GREY, 15, a1); const ck = put(man(RED, a2), 800, 640, 1.4); add("path", { d: "M735 500C680 480 690 400 750 405C765 350 835 350 850 405C910 400 920 480 865 500V530H735Z", fill: CREAM, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, a2); bubble(560, 170, 460, 130, a2, "r"); T(790, 253, "A bit more salt …", "bare", a2);
const B = G(), bt = put(bot(B), 380, 480, 2.1), bs = put(bot(B, RED), 860, 640, 0.95); T(380, 780, "teacher", "lg", B); T(860, 820, "student", "lg red", B); const bw = [0, 1, 2].map((i) => { const g = G(B); doc(70, 92, g, "#f4e3b8", 3); return g; });
const C = G(); sheet(110, 170, 900, 200, C); T(560, 292, "For breakfast, she ate a bowl of …", "bare", C); const c1 = put(tile(330, 140, "cereal", BLUE, C, "lg on"), 560, 500), cs = put(bot(C, RED), 560, 800, 1.2);
const D = G(); T(560, 130, "she ate a bowl of …", "", D); const dl = chart(D, 95, 250, 470, INK), dg = LS.map((_, i) => i < 4 ? tick(1000, 245 + i * 118, D, GREEN, 0.9) : cross(1000, 245 + i * 118, D, RED, 0.9));
const E = G(), et = put(bot(E), 210, 210, 0.95), es = put(bot(E, RED), 210, 720, 0.75), eb = [16.2, 10.6, 4.5, 2.6, 0.2], e1 = eb.map((v, i) => box(420 + i * 115, 380 - v * 16, 80, v * 16, INK, E, { rx: 5 })), e2 = eb.map((v, i) => box(420 + i * 115, 0, 80, 0, RED, E, { rx: 5 })); ln("M390 380H1010M390 880H1010", INK, 6, E); T(700, 450, "teacher’s list", "sm q", E); T(700, 950, "student’s list", "sm red", E); const st = [6, 5, 6.5, 7, 6];
const F = G(), rr = [["size", 60, "40% smaller"], ["time", 62.5, "60% faster"], ["test skills", 97, "97% kept"]].map(([s, v, w], i) => { const g = G(F), y = 140 + i * 325; T(110, y, s, "lg", g, "start"); box(110, y + 30, 900, 44, PALE, g, { rx: 8 }); box(110, y + 82, 9 * v, 64, RED, g, { rx: 8 }); T(110, y + 205, w, "red", g, "start"); return g; });
const H = G(), h1 = G(H), h2 = G(H); put(bot(h1), 270, 300, 1); put(bot(h1, RED), 270, 720, 0.8); [["2 + 2 = 5", 300, 0], ["2 + 2 = 5", 720, 1]].forEach(([s, y]) => { bubble(430, y - 100, 400, 130, h1, "l"); T(630, y - 17, s, "lg bare", h1); }); sheet(200, 160, 720, 600, h2); T(560, 260, "Terms of use", "lg bare", h2); ln("M270 340H850M270 400H800", GREY, 15, h2); para(270, 520, ["Do not use the answers", "to train a rival model."], "red bare", h2, "start", 84); T(560, 850, "in short, for OpenAI and Anthropic", "sm q", h2);
const Q = G(), qa = put(bot(Q), 260, 330, 1.2), qb = put(bot(Q, RED), 260, 780, 0.9); bubble(430, 180, 560, 140, Q, "l"); T(710, 272, "Bats are blind.", "lg bare", Q); const q2 = G(Q); bubble(430, 650, 560, 140, q2, "l"); const qt = T(710, 742, "???", "lg bare", q2);
const Z = G(), zt = put(bot(Z), 330, 480, 2), zp = G(Z); box(730, 280, 260, 480, INK, zp, { rx: 36 }); box(750, 330, 220, 370, CREAM, zp, { rx: 10 }); const zs = put(bot(zp, RED), 860, 530, 0.8);
lesson((t) => {
  op(A, show(0.1, "idea-0.3")); op(a2, 0.25 + 0.75 * go("open:she-0.3")); op(a1, 1 - 0.55 * go("open:she"));
  op(B, show("idea-0.1", "text-0.3")); bt.look(0.8, 0.3, t); bs.look(-0.8, -0.3, t); bw.forEach((g, i) => { const k = (t * 0.6 + i / 3) % 1; put(g, mix(590, 770, k), mix(400, 580, k) - 40 * Math.sin(k * 3.1), 0.9); op(g, Math.sin(Math.PI * k) * go("idea:teacher-0.3")); });
  op(C, show("text-0.1", "soft-0.3")); op(c1, go("text:cereal-0.3")); cs.look(0, -0.9, t);
  op(D, show("soft-0.1", "train-0.3")); dl.forEach((g, i) => { op(g, 1); g.set(go(["soft:cereal-0.2", "soft:oatmeal-0.2", "soft:porridge-0.2", "soft:rice-0.2", "soft:bricks-0.2"][i], 0.6)); op(dg[i], go(["more-0.1", "more:oatmeal-0.2", "more:oatmeal", "more:rice-0.2", "more:bricks-0.2"][i])); });
  op(E, show("train-0.1", "real-0.3")); const k = go("train:copy-0.2", 2.4); e2.forEach((e, i) => { const h = mix(st[i], eb[i], k) * 16; set(e, { y: 880 - h, height: h }); }); es.look(0.6, -0.8, t);
  op(F, show("real-0.1", "now-0.3")); rr.forEach((g, i) => op(g, 0.15 + 0.85 * go(["real:forty-0.3", "real:sixty-0.3", "real:kept-0.3"][i])));
  op(H, show("now-0.1", "quiz-0.4")); op(h1, 1 - go("now:companies-0.4")); op(h2, go("now:companies-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); set(qt, { text: go("answer:false-0.3") > 0.5 ? "Bats are blind." : "???" }); qb.look(0.4, -0.8, t);
  op(Z, go("end-0.2")); op(zp, go("end:small-0.3") * 0.8 + 0.2); zt.look(0.7, 0, t); zs.look(-0.7, 0, t);
});""")

# ---------------------------------------------------------------- N4
page("N4-faster-attention", "Faster attention", "att-0.3",
 d(330,"say","twice the text,<br>four times the work","att:twice-0.3","share-0.3") + d(560,"mid q","1,000 tokens: 500,000 looks","long:thousand-0.3","share-0.3") + d(640,"mid red","1 million: 500 billion","long:million#2-0.3","share-0.3") + d(330,"say","1. share the keys","share","sparse-0.3") + d(480,"mid q","largest Llama 3, 2024","group:largest-0.3","sparse-0.3")
 + d(330,"say","2. look at less","sparse","linear-0.3") + d(480,"mid q","sparse attention","sparse:sparse-0.3","linear-0.3") + d(330,"say","3. keep a summary","linear","cost-0.3") + d(480,"mid q","linear attention","linear:linear-0.3","cost-0.3") + d(330,"say","shortcuts can miss a detail","cost","quiz-0.4"),
 [(400,"say","3 times the text."), (490,"say","How much more work?")], [(640,"eq red","9 times","answer")],
 "Share, skip, or summarise.", "N5 Guess ahead, then check", KIT2 + r"""
const ring = (p, n, r, cx, cy, w) => { const at2 = (i) => [cx + r * Math.sin((i / n) * 2 * Math.PI), cy - r * Math.cos((i / n) * 2 * Math.PI)], g = G(p); g.l = []; for (let i = 0; i < n; i++) for (let j = 0; j < i; j++) { const a = at2(i), b = at2(j); g.l.push(ln(`M${a[0].toFixed(1)} ${a[1].toFixed(1)}L${b[0].toFixed(1)} ${b[1].toFixed(1)}`, GOLD, w, g)); } for (let i = 0; i < n; i++) { const [x, y] = at2(i); dot(x, y, n > 10 ? 24 : 34, BLUE, g); } return g; };
const A = G(), r1 = ring(A, 10, 330, 560, 460, 5), r2 = ring(A, 20, 330, 560, 460, 3), an = T(560, 960, "", "lg", A);
const grid = (p, n, x, y, s, f = () => 1, c = RED) => { const g = G(p); g.c = []; for (let r = 0; r < n; r++) for (let k = 0; k <= r; k++) { const e = box(x + k * s, y + r * s, s * 0.86, s * 0.86, f(r, k) ? c : PALE, g, { rx: s * 0.12 }); e.r = r; e.f = f(r, k); g.c.push(e); } return g; };
const B = G(), b1 = grid(B, 8, 120, 640, 32), b2 = grid(B, 16, 470, 384, 32); T(248, 960, "8 tokens", "", B); T(726, 960, "16 tokens", "", B); const bn = [T(248, 590, "36 looks", "sm q", B), T(640, 340, "136 looks", "sm red", B)];
const C = G(), hd = Array.from({ length: 8 }, (_, i) => put(tile(100, 130, "?", BLUE, C, "lg on"), 145 + i * 118, 230)), k1 = Array.from({ length: 8 }, (_, i) => { const g = G(C); put(tile(100, 130, "key", "#805600", g, "sm on"), 145 + i * 118, 600); ln(`M${145 + i * 118} 300V530`, GOLD, 9, g); return g; }), k2 = [0, 1].map((i) => { const g = G(C), x = 322 + i * 472; put(tile(300, 130, "shared keys", "#805600", g, "on"), x, 600); for (let j = 0; j < 4; j++) ln(`M${145 + (i * 4 + j) * 118} 300L${x} 530`, GOLD, 9, g); return g; }), cl = T(560, 820, "", "lg", C), cs = T(560, 900, "", "sm q", C); T(560, 120, "heads, each with its question", "sm q", C);
const D = G(), d1 = grid(D, 18, 170, 120, 44, (r, k) => r - k < 4 || (k * 7 + r * 3) % 17 === 0 || k === 0); T(560, 990, "red: looked at. grey: skipped", "sm q", D);
const E = G(), ew = ["Once", "upon", "a", "time", "a", "cat", "sat"].map((s, i) => put(tile(124, 96, s, INK, E, "sm on"), 0, 0)), es = put(G(E), 560, 560); sheet(-230, -150, 460, 300, es, "#f4e3b8"); T(0, -70, "summary so far", "bare", es); const el = [0, 1, 2].map((i) => ln(`M-170 ${-10 + i * 50}H${[170, 120, 60][i]}`, GREY, 14, es)), en = T(560, 860, "one step for each token", "", E);
const F = G(), fl = Array.from({ length: 10 }, (_, i) => { const full = i % 5 === 4; return put(tile(640, 74, full ? "full attention" : "fast layer", full ? RED : BLUE, F, "on"), 560, 910 - i * 88); });
const Q = G(), qg = grid(Q, 4, 150, 560, 60), q3 = grid(Q, 12, 470, 200, 45), qa = [T(270, 880, "the text", "", Q), T(740, 880, "3 times as long", "", Q)], qn = T(740, 160, "9 times", "lg red", Q);
const Z = G(), zi = [["share", "#805600"], ["skip", RED], ["summarise", BLUE]].map(([s, c], i) => put(tile(640, 190, s, c, Z, "lg on"), 560, 230 + i * 250));
lesson((t) => {
  op(A, show(0.1, "att-0.3")); const w = go("open:twenty-0.3"); op(r1, 1 - w); op(r2, w); r1.l.forEach((e, i) => op(e, clamp((t - at("open:shakes") + 0.3) * 40 - i))); r2.l.forEach((e, i) => op(e, clamp((t - at("open:twenty")) * 110 - i))); set(an, { text: w > 0.5 ? "20 people, 190 handshakes" : "10 people, 45 handshakes", o: Math.max(go("open:forty-0.3") * (1 - w), go("open:hundred-0.4")) });
  op(B, show("att-0.1", "share-0.3")); b1.c.forEach((e) => op(e, clamp((t - at("att")) * 6 - e.r))); b2.c.forEach((e) => op(e, clamp((t - at("att:twice") + 0.3) * 9 - e.r))); op(bn[0], go("att:every-0.2")); op(bn[1], go("att:four-0.2")); 
  op(C, show("share-0.1", "sparse-0.3")); const s = go("group:shares-0.3", 0.7); k1.forEach((g, i) => op(g, go("share:keep-0.4") * (1 - s))); k2.forEach((g) => op(g, s)); hd.forEach((g, i) => put(g, 145 + i * 118, 230 + 5 * Math.sin(t * 3 + i))); set(cl, { text: "128 heads, 8 lists", o: go("group:hundred-0.3") }); set(cs, { text: "the store is 16 times smaller", o: go("group:sixteen-0.3") });
  op(D, show("sparse-0.1", "linear-0.3")); const a = go("sparse:near-0.3", 0.8), b = go("sparse:few-0.3", 0.8); d1.c.forEach((e, i) => { const near = e.f && true; e.setAttribute("fill", t < at("sparse:look#2-0.2") ? RED : e.f ? RED : PALE); });
  op(E, show("linear-0.1", "cost-0.3")); const p = (t - at("linear:summary")) / 0.9; ew.forEach((g, i) => { const k = clamp(p - i * 0.9); put(g, mix(155 + i * 135, 560, k), mix(200, 470, k), 1 - 0.7 * k); op(g, k > 0.9 ? 0 : 1); }); el.forEach((e, i) => op(e, clamp(p - i * 1.5))); put(es, 560, 560, 1 + 0.02 * Math.sin(t * 6)); op(en, go("linear:twice-0.3"));
  op(F, show("cost-0.1", "quiz-0.4")); fl.forEach((g, i) => op(g, go(`cost+${(0.1 + i * 0.25).toFixed(2)}`)));
  op(Q, show("quiz-0.1", "end-0.4")); q3.c.forEach((e) => op(e, clamp((t - at("quiz:three") + 0.2) * 12 - e.r))); op(qa[1], go("quiz:three-0.2")); op(qn, go("answer:nine-0.1"));
  op(Z, go("end-0.2")); zi.forEach((g, i) => op(g, 0.2 + 0.8 * go(["end:share-0.1", "end:skip-0.1", "end:summarise-0.1"][i])));
});""")

# ---------------------------------------------------------------- N5
page("N5-guess-ahead-then-check", "Guess ahead, then check", "slow-0.3",
 d(330,"say","one full round of work for each token","slow","check-0.3") + d(330,"say","checking side by side is quick","check","draft-0.3") + d(330,"say","small one guesses,<br>big one checks","draft","run-0.3")
 + d(300,"mid q","GPT-2 guesses,<br>GPT-2 Large checks","run","same-0.3") + d(480,"say red","36 tokens in 9 rounds","run:nine-0.3","same-0.3") + d(330,"say","2 to 3 times as fast","same","batch-0.3") + d(480,"mid q","first paper, 2022","same:paper-0.3","batch-0.3") + d(330,"say","batching: one bus,<br>many people","batch","quiz-0.4"),
 [(400,"say","When does guessing"), (490,"say","help more?")], [(640,"say red","with a common phrase","answer")],
 "Small one guesses. Big one checks. You wait less.", "N6 Other designs", KIT2 + r"""
const A = G(), aw = ["The first man", "to walk on the"], at3 = para(150, 330, aw, "lg", A, "start", 130), am = put(tile(330, 130, "Moon", BLUE, A, "lg on"), 815, 440), ab = put(bot(A), 330, 780, 1.1), ah = put(tag("easy!", GREEN, A, "on", 100), 640, 760);
const B = G(), bb = put(bot(B), 240, 440, 1.5), W5 = ["Neil", "Armstrong", ",", "who", "walked"], bt = W5.map((s, i) => put(tile(270, 96, s, INK, B, "on"), 800, 200 + i * 130)), bg2 = put(engine(B), 240, 760, 1.5);
const C = G(), ct = W5.map((s, i) => put(tile(180, 96, s, BLUE, C, "sm on"), 185 + i * 188, 560)), cb = put(bot(C), 560, 270, 1.5), cl = W5.map((_, i) => ln(`M${mix(480, 640, i / 4)} 430L${185 + i * 188} 505`, GOLD, 9, C)), ck = W5.map((_, i) => tick(185 + i * 188, 680, C, GREEN, 1.4)), cc = T(560, 830, "all in one round", "lg", C);
const RD = [["", ["a", "man", "named", "John"], 0, "Neil"], ["", ["Armstrong", ",", "who", "was"], 3, "walked"], ["", ["on", "the", "Moon", "in"], 3, "on"]];
const D = G(), dS = put(bot(D, RED), 180, 260, 0.7), dB = put(bot(D), 180, 620, 1.15); T(180, 385, "small, fast", "sm red", D); T(180, 790, "big, slow", "sm q", D); T(330, 130, "The first man to walk on the Moon was", "sm q", D, "start"); const dr = RD.map(([_, g4, ok, fix], r) => { const g = G(D); g.t = g4.map((s, i) => { const e = put(tile(172, 90, s, RED, g, "sm on"), 415 + i * 182, 270); e.k = i < ok ? tick(415 + i * 182, 400, g, GREEN, 1.1) : cross(415 + i * 182, 400, g, RED, i > ok ? 0.01 : 1); return e; }); g.f = put(tile(220, 96, fix, INK, g, "on"), 440 + ok * 182 > 900 ? 900 : 440 + ok * 182, 620); g.a = T(330, 540, "the big one writes:", "sm q", g, "start"); return g; });
const S = ["Neil", "Armstrong", ",", "who", "walked", "on", "the", "Moon", "on", "July", "20", ",", "1969", ".", "¶", "¶", "The", "first", "man", "to", "walk", "on", "the", "Moon", "was", "Neil", "Armstrong", ",", "who", "walked", "on", "the", "Moon", "on", "July", "20"], BIG = [0, 4, 8, 10, 15, 20, 25, 30, 35], E = G(), es = S.map((s, i) => { const [x, y] = cell(i, 6, 172, 200, 155, 110); return put(tile(146, 84, s, BIG.includes(i) ? INK : RED, E, "sm on"), x, y); }); T(110, 900, "red: guessed by the small one, 27", "sm red", E, "start"); T(110, 965, "dark: written by the big one, 9", "sm", E, "start"); T(110, 110, "36 tokens, 9 rounds", "", E, "start");
const F = G(), f1 = G(F), f2 = G(F); T(110, 200, "big one alone", "lg", f1, "start"); T(110, 540, "with a small helper", "lg red", f2, "start"); const b1 = hbar(110, 240, 110, INK, f1), b2 = hbar(110, 580, 110, RED, f2), fs = T(560, 850, "the same words", "lg", F);
const H = G(), bus = G(H); box(-400, -190, 800, 330, RED, bus, { rx: 44 }); const bw = Array.from({ length: 6 }, (_, i) => { box(-370 + i * 125, -150, 108, 130, CREAM, bus, { rx: 14 }); const g = put(G(bus), -316 + i * 125, -52); dot(0, -28, 24, [BLUE, GREEN, INK, "#805600", BLUE, GREEN][i], g); box(-34, -2, 68, 34, [BLUE, GREEN, INK, "#805600", BLUE, GREEN][i], g, { rx: 12 }); return g; }); for (const x of [-250, 250]) { dot(x, 140, 62, INK, bus); dot(x, 140, 26, GREY, bus); } T(0, 75, "one trip, many questions", "on", bus); const rd = ln("M95 730H1025", INK, 8, H), tx = [0, 1, 2].map((i) => put(car(GOLD, H), 0, 0, 0.42));
const Q = G(), qa = put(tile(820, 200, "Once upon a …", BLUE, Q, "lg on"), 560, 320), qb = put(tile(820, 200, "7 3 9 1 4 …", INK, Q, "lg on"), 560, 640), qr = box(125, 195, 870, 250, NIL, Q, { rx: 34, stroke: GOLD, "stroke-width": 14 });
lesson((t) => {
  op(A, show(0.1, "slow-0.3")); typed(at3, aw, 8 * line("open:the-0.2", 2)); op(am, go("open:you-0.1", 0.3)); op(ah, go("open:easy-0.3")); ab.look(0.3, -0.8, t);
  op(B, show("slow-0.1", "check-0.3")); bt.forEach((g, i) => op(g, go(`slow+${(0.6 + i * 1.25).toFixed(2)}`))); put(bg2, 240, 760, 1.5); put(bg2.gear, 0, 4, 1, t * 140); bb.look(0.8, 0, t);
  op(C, show("check-0.1", "draft-0.3")); const c = go("check:check-0.2"); ct.forEach((g, i) => op(g, 1)); cl.forEach((e) => op(e, c * (0.6 + 0.4 * Math.sin(t * 5)))); ck.forEach((e) => op(e, go("check:side-0.4"))); op(cc, go("check:side-0.4")); cb.look(0, 0.9, t);
  op(D, show("draft-0.1", "run:after-0.3")); const inRun = t > at("run-0.2"), nx = go("run:next-0.3", 0.4), third = 0; dr.forEach((g, r) => op(g, r === 0 ? 1 - nx : r === 1 ? nx : 0)); const s1 = "draft:guesses", s2 = "rule:stay", s3 = "rule:writes";
  dr[0].t.forEach((e, i) => { op(e, go(`${s1}+${(i * 0.22).toFixed(2)}`, 0.25)); op(e.k, i === 0 ? go("rule:wrong-0.2") : 0); }); op(dr[0].f, go("rule:writes-0.2")); op(dr[0].a, go("rule:writes-0.2"));
  dr[1].t.forEach((e, i) => { op(e, go(`run:armstrong+${(i * 0.2 - 0.2).toFixed(1)}`.replace("+-", "-"), 0.25)); op(e.k, go("run:three-0.2")); }); op(dr[1].f, go("run:three+0.5")); op(dr[1].a, go("run:three+0.5")); dS.look(0.8, 0, t); dB.look(0.8, -0.6, t);
  op(E, show("run:after-0.1", "same-0.3")); const n = 36 * line("run:after", 2.6); es.forEach((g, i) => op(g, clamp(n - i)));
  op(F, show("same-0.1", "batch-0.3")); const p = Math.max(0, t - at("same")); b1.to(Math.min(890, 890 * p / 7)); b2.to(Math.min(890, 890 * p / 2.8)); op(f1, 1); op(fs, go("same:text-0.2"));
  op(H, show("batch-0.1", "quiz-0.4")); put(bus, mix(-600, 560, go("batch-0.1", 1.3)), 560 + 3 * Math.sin(t * 14)); [...ct, ...dr[1].t, ...es].forEach((g) => { if (g.say.textContent.length > 7) g.say.style.fontSize = "33px"; }); tx.forEach((g, i) => { op(g, go("batch:taxi-0.3")); put(g, 220 + i * 340, 960, 0.42); });
  op(Q, show("quiz-0.1", "end-0.4")); op(qa, 0.2 + 0.8 * go("quiz:common-0.3")); op(qb, (0.2 + 0.8 * go("quiz:list-0.3")) * (1 - 0.6 * go("answer"))); op(qr, go("answer"));
  if (t > at("end-0.3")) { op(E, go("end-0.2")); es.forEach((g) => op(g, 1)); }
});""")

# ---------------------------------------------------------------- N6
page("N6-other-designs", "Other designs", "ssm-0.3",
 d(330,"say","keep the feeling, not every word","ssm","mamba-0.3") + d(330,"say","state-space models","mamba","diff-0.3") + d(450,"say red","Mamba, 2023","mamba:mamba-0.3","diff-0.3") + d(600,"mid q","some new models mix both","weak:mix-0.3","diff-0.3") + d(330,"say","clearer everywhere at once","diff","fast-0.3") + d(560,"say red","text diffusion","text","fast-0.3")
 + d(300,"mid q","DiffusionGemma, Google, 2026, experimental","fast:diffusiongemma-0.4","still-0.3") + d(480,"say","256 tokens at once","fast:two-0.3","still-0.3") + d(580,"say red","up to 4 times as fast","fast:four-0.4","still-0.3") + d(330,"say","an open race","still","quiz-0.4") + d(450,"mid q","December 2026","still","quiz-0.4"),
 [(400,"say","Which one is the"), (490,"say","diffusion model?")], [(640,"eq red","the second","answer")],
 "There is more than one way to write.", "O1 How a model sees", KIT2 + r"""
const TX = ["The cat sat by", "the window and", "saw a red bird."], ALL = TX.join(" ").split(" "), pageT = (p, x, y) => { const g = put(G(p), x, y); sheet(-215, -190, 430, 380, g); g.w = TX.map((s, r) => { let cx = -180; return s.split(" ").map((w) => { const wd = w.length * 23 + 8, e = T(cx, -80 + r * 95, w, "sm bare", g, "start"), b = box(cx - 4, -115 + r * 95, wd, 48, GREY, g, { rx: 8 }); cx += wd + 14; return { e, b }; }); }).flat(); return g; };
const A = G(), aw = ["Once", "upon", "a", "time", "there", "was", "a"].map((s, i) => put(tile(124, 96, s, INK, A, "sm on"), 155 + i * 135, 620)), ar = [0, 1, 2, 3, 4, 5].map((i) => ln(`M965 565Q${(965 + 155 + i * 135) / 2} ${565 - 60 * (6 - i) - 40} ${155 + i * 135} 565`, GOLD, 8, A)), ab = put(bot(A), 560, 860, 0.8), aq = T(560, 130, "transformer", "lg", A);
const B = G(), bm = put(man(BLUE, B), 300, 640, 1.9), bh = G(B); bubble(480, 120, 520, 330, bh, "l"); const bf = [["A dog is lost.", RED], ["It is raining.", BLUE], ["A light!", GREEN]].map(([s, c]) => T(740, 300, s, "lg", bh)), bs = Array.from({ length: 5 }, (_, i) => put(tag("word", GREY, B, "on sm", 70), 0, 0));
const C = G(), cw = ["The", "cat", "sat", "on", "the", "mat"].map((s, i) => put(tile(140, 92, s, INK, C, "on"), 160 + i * 160, 190)), cb = put(G(C), 160, 520); box(-110, -130, 220, 260, BLUE, cb, { rx: 26 }); T(0, -150, "memory", "sm q", cb); const cc = Array.from({ length: 12 }, (_, i) => { const [x, y] = cell(i, 3, -62, -84, 62, 56); return box(x - 22, y - 22, 44, 44, CREAM, cb, { rx: 8 }); }), ct = T(560, 790, "same size, however long the text", "", C), cm = G(C); [0, 1, 2, 3, 4, 5, 6].forEach((i) => put(tile(118, 80, i === 6 ? "full" : "M", i === 6 ? RED : BLUE, cm, "on"), 170 + i * 130, 920));
const D = G(), dg = Array.from({ length: 180 }, (_, i) => { const [x, y] = cell(i, 12, 285, 160, 50, 50); return { e: box(x - 23, y - 23, 46, 46, GREY, D, { rx: 4 }), x, y }; }); const inFig = (x, y) => { const X = x - 560, Y = y - 500; return (X * X / 170 ** 2 + (Y + 120) ** 2 / 150 ** 2 < 1) || (X * X / 235 ** 2 + (Y - 300) ** 2 / 260 ** 2 < 1) || (Math.abs(X) < 75 && Y < 150 && Y > 0); };
const E = G(), ep = pageT(E, 560, 480); put(ep, 560, 480, 1.9); const er = T(560, 960, "", "lg", E);
const F = G(), fg = Array.from({ length: 256 }, (_, i) => { const [x, y] = cell(i, 32, 125, 640, 28, 38); return box(x - 11, y - 15, 23, 30, PALE, F, { rx: 4 }); }), fo = Array.from({ length: 32 }, (_, i) => box(114 + i * 28, 285, 23, 30, PALE, F, { rx: 4 })); T(110, 220, "word after word", "lg", F, "start"); T(110, 570, "256 at once", "lg red", F, "start");
const H = G(), lanes = [["transformer", INK, 0.72], ["state-space", BLUE, 0.5], ["diffusion", RED, 0.45]].map(([s, c, v], i) => { const g = G(H), y = 260 + i * 260; ln(`M95 ${y + 95}H1025`, GREY, 6, g); T(110, y - 60, s, "", g, "start"); g.b = put(bot(g, c), 200, y, 0.75); g.v = v; g.y = y; return g; }), fin = ln("M1000 170V900", INK, 10, H, { "stroke-dasharray": "24 24" });
const Q = G(), q1 = pageT(Q, 320, 420), q2 = pageT(Q, 800, 420); T(320, 710, "first", "lg", Q); T(800, 710, "second", "lg", Q); const qr = box(565, 205, 470, 560, NIL, Q, { rx: 34, stroke: GOLD, "stroke-width": 14 });
const OR = [4, 9, 1, 7, 0, 10, 5, 2, 8, 3, 6], fillW = (g, k, seq) => g.w.forEach((w, i) => { const v = clamp(k * 11 - (seq ? i : OR[i % 11])); op(w.e, v); op(w.b, 1 - v); });
lesson((t) => {
  op(A, show(0.1, "ssm-0.3")); aw.forEach((g, i) => op(g, go(`${(0.2 + i * 0.35).toFixed(2)}`, 0.3))); ar.forEach((e, i) => op(e, go("open:looks-0.3") * (0.55 + 0.45 * Math.sin(t * 4 + i)))); ab.look(-0.6, -0.8, t);
  op(B, show("ssm-0.1", "mamba-0.3")); bs.forEach((g, i) => { const k = (t * 0.5 + i / 5) % 1; put(g, mix(60, 230, k) + 40, mix(150 + i * 60, 520, k), 1 - 0.7 * k); op(g, Math.sin(Math.PI * k)); }); const q = Math.min(2, Math.floor(Math.max(0, t - at("ssm")) / 2.6)); bf.forEach((e, i) => op(e, i === q ? 1 : 0));
  op(C, show("mamba-0.1", "diff-0.3")); const p = ((t - at("mamba")) * 0.8) % 6, pi = Math.max(0, p); put(cb, 160 + Math.min(5, pi) * 160, 460); cc.forEach((e, i) => e.setAttribute("fill", (Math.floor(pi) * 5 + i * 7) % 4 < 2 ? CREAM : GOLD)); cw.forEach((g, i) => op(g, i <= pi + 0.3 ? 1 : 0.3)); op(ct, go("mamba:fixed-0.3")); op(cm, go("weak:mix-0.3"));
  op(D, show("diff-0.1", "text-0.3")); const k = go("diff:rough-0.2", 4); dg.forEach((c, i) => { const f = inFig(c.x, c.y); op(c.e, f ? 1 : 1 - clamp(k * 1.8 - ((i * 37) % 10) / 12)); c.e.setAttribute("fill", f && k > ((i * 53) % 10) / 10 ? "#805600" : GREY); });
  op(E, show("text-0.1", "fast-0.3")); const s = Math.max(0, t - at("text:fill") + 0.3), rn = Math.min(4, Math.floor(s / 0.9)); fillW(ep, rn / 4 + 0.001, false); set(er, { text: s > 0 && rn > 0 ? "round " + rn : "all blank" });
  op(F, show("fast-0.1", "still-0.3")); const fk = Math.max(0, t - at("fast")); fo.forEach((e, i) => e.setAttribute("fill", i < fk * 2.6 ? INK : PALE)); const fr = go("fast:works-0.2", 1.6); fg.forEach((e, i) => e.setAttribute("fill", fr * 10 > (i * 37) % 10 + 0.01 ? RED : PALE));
  op(H, show("still-0.1", "quiz-0.4")); const h = clamp((t - at("still")) / 7); lanes.forEach((g) => put(g.b, 200 + 860 * g.v * h, g.y + 5 * Math.abs(Math.sin(t * 7 + g.y)), 0.75));
  op(Q, show("quiz-0.1", "end-0.4")); fillW(q1, clamp((t - at("quiz")) / 3), true); fillW(q2, Math.floor(clamp((t - at("quiz:other") + 0.2) / 2) * 4) / 4, false); op(qr, go("answer"));
  if (t > at("end-0.3")) { op(Q, go("end-0.2")); op(qr, 0); fillW(q1, 1, true); fillW(q2, 1, false); }
});""")
