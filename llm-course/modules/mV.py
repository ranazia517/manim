"""Module V: teaching a model your job (fine-tuning)"""
from buildkit import *

script("V1-prompt-search-or-fine-tune", title="Prompt, search or fine-tune?", yt="Prompt, RAG or Fine-Tuning? How to Choose | ABC of LLMs V1",
 about="A model does not do what you need. You can write a better prompt, let it search your documents, or train it further, which is called fine-tuning. This lesson gives a simple order to try them in, and one question that settles most cases: is it missing a fact, or a habit?",
 learn=["Three ways to fix a model that does not do your job", "Why to try the cheap fix first", "Facts go in a document, habits can be trained", "Why training is a poor way to teach fresh facts"],
 refs=["Ovadia and others, Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs (2023): https://arxiv.org/abs/2312.05934", "Gekhman and others, Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations? (2024): https://arxiv.org/abs/2405.05904"],
 tags=["fine-tuning vs RAG", "fine-tuning", "RAG", "prompting"],
 lines=[
 ("open", "Your model answers customers. But it gets your prices wrong, and it sounds like a robot. Should you train it?", .8, "Should you train it?"),
 ("three", "There are three fixes. One, tell it better. That is a prompt. Two, let it look things up. That is search. Three, train it more. That is fine-tuning.", 1.1, "Three fixes"),
 ("order", "Try them in that order. A new prompt takes minutes. Search takes days. Training needs examples, tests, and care, again and again.", 1.1),
 ("ask", "Then ask one question. Is it missing a fact, or a habit?", 1, "A fact, or a habit?"),
 ("fact", "Your price list is a fact. It changes. Put it in a document, and let the model read it. New price? Change one line.", 1.1),
 ("habit", "A habit is how it works. Always this form. Always this tone. Always one of these ten labels. A habit can be trained.", 1.1),
 ("study", "Researchers compared the two. For knowing facts, looking them up beat training by a clear margin.", 1, "What researchers found"),
 ("risk", "And another team found a danger. Models trained on many new facts learn them slowly, and then make up more answers.", 1.1),
 ("both", "You can use both. Train the habit. Look up the facts.", 1),
 ("quiz", "Your turn. A shop's opening hours change every month. Prompt with a document, or fine-tuning?", 4.5, "Your turn"),
 ("answer", "A document. The hours are a fact, and they keep changing.", 1),
 ("end", "Look up the facts. Train the habits.", 1)])

script("V2-lora", title="LoRA: a small add-on", yt="LoRA Explained: Train 0.2% of a Model | ABC of LLMs V2",
 about="Training every number in a model is heavy. LoRA leaves the model as it is, and trains a small add-on beside it. This lesson shows the trick with real sizes from a small open model, Qwen 3 with 0.6 billion numbers: we train 1.1 million numbers, about one in 500.",
 learn=["Why full fine-tuning is heavy", "How two thin tables make one big change", "The real numbers: 24,576 instead of 2,097,152", "Why one model can have many add-ons, and what QLoRA adds"],
 refs=["Hu and others, LoRA: Low-Rank Adaptation of Large Language Models (2021): https://arxiv.org/abs/2106.09685", "Dettmers and others, QLoRA: Efficient Finetuning of Quantized LLMs (2023): https://arxiv.org/abs/2305.14314", "Hugging Face PEFT library: https://huggingface.co/docs/peft", "Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B", "Our setup: rank 8 on the query and value tables of all 28 layers, 1,146,880 trainable numbers of 597,196,800, counted on 22 December 2026"],
 tags=["LoRA", "QLoRA", "PEFT", "fine-tuning"],
 lines=[
 ("open", "Here is a small model. It has six hundred million numbers. To teach it one new job, must we change them all?", .8, "Change them all?"),
 ("full", "We could. That is full fine-tuning. But it needs a lot of memory, and you must store a whole new model for each job.", 1),
 ("trick", "LoRA has a better idea. Freeze the model. Do not touch it. Train a small add-on beside it.", 1.1, "A small add-on"),
 ("grid", "Look at one table inside the model. It has more than two million numbers. We want to change it a little.", 1),
 ("thin", "So we make two thin tables. One is tall, one is wide. Multiply them, and you get a full-size change.", 1.2),
 ("count", "But the thin tables have only about twenty-five thousand numbers. That is eighty-five times fewer.", 1.1),
 ("total", "In our whole model, we train one million numbers, of six hundred million. One in every five hundred.", 1.1, "One in 500"),
 ("swap", "The add-on is one small file. So one model can have many. One for law letters, one for shop messages. Swap them in a moment.", 1.1),
 ("qlora", "And there is Q-LoRA. It also squeezes the frozen model to four bits. So larger models fit on one graphics card.", 1, "QLoRA"),
 ("quiz", "Your turn. Three jobs, one model. With LoRA, how many full models do you store?", 4.5, "Your turn"),
 ("answer", "One. And three small add-ons beside it.", 1),
 ("end", "Keep the big model. Train the small add-on.", 1)])

# ---------------------------------------------------------------- V1
page("V1-prompt-search-or-fine-tune", "Prompt, search or fine-tune?", "three-0.3",
 d(330,"say","three ways to fix it","three","order-0.3") + d(330,"say","cheap first","order","ask-0.3") + d(330,"say red","a fact, or a habit?","ask","fact-0.3")
 + d(330,"say","a fact: put it in a document","fact","habit-0.3") + d(330,"say","a habit: this you can train","habit","study-0.3")
 + d(300,"say","for facts, looking up won","study","risk-0.3") + d(480,"mid q","Ovadia and others, 2023","study","risk-0.3")
 + d(300,"say red","many new facts: more made-up answers","risk","both-0.3") + d(480,"mid q","Gekhman and others, 2024","risk","both-0.3")
 + d(330,"say","or use both","both","quiz-0.4"),
 [(400,"say","New hours each month: document or training?")], [(640,"say red","A document. It is a fact.","answer")],
 "Look up the facts. Train the habits.", "V2 LoRA: a small add-on", BUILD + r"""
const doc = (p, t, rows, w = 380, h = 440) => { const g = G(p); sheet(-w / 2, -h / 2, w, h, g); T(0, -h / 2 + 75, t, "bare", g); para(-w / 2 + 45, -h / 2 + 160, rows, "bare", g, "start", 75); return g; };
const A = sc(0.1, "three-0.3"); face(put(bot(A), 250, 560, 1.2)); bubble(430, 180, 590, 330, A, "l"); para(480, 280, ["The mug costs $7.", "Request processed."], "bare", A, "start", 110); ap(cross(930, 265, A, RED, 1.2), "open:wrong-0.2"); ap(T(725, 600, "price: wrong", "red", A), "open:wrong-0.2"); ap(T(725, 680, "tone: a robot", "red", A), "open:robot-0.2");
const icon = (p, i) => { const g = G(p); if (i === 0) { bubble(-110, -85, 220, 130, g, "l"); ln("M-70 -45H70M-70 -10H30", GREY, 10, g); } else if (i === 1) { sheet(-75, -90, 150, 180, g); ln("M-45 -50H45M-45 -20H45M-45 10H20", GREY, 9, g); dot(45, 45, 42, "none", g, { stroke: INK, "stroke-width": 12 }); ln("M75 75L115 115", INK, 16, g); } else { put(bot(g), -20, 20, 0.75); ln("M30 105H130", INK, 12, g); box(22, 72, 20, 66, INK, g, { rx: 5 }); box(118, 72, 20, 66, INK, g, { rx: 5 }); } return g; };
const N3 = [["1. prompt", "tell it better", BLUE, "three-0.1", "minutes", 90], ["2. search", "let it look up", GREEN, "three:two-0.2", "days", 300], ["3. fine-tuning", "train it more", RED, "three:three-0.2", "again and again", 480]];
const B = sc("three-0.1", "order-0.3"); N3.forEach(([a, b, c, m], i) => { const g = G(B), y = 200 + i * 290; box(100, y - 115, 920, 240, CREAM, g, { rx: 24, stroke: c, "stroke-width": 7 }); put(icon(g, i), 260, y, 0.9); T(440, y - 5, a, "lg bare", g, "start"); T(440, y + 70, b, "q bare", g, "start"); ap(g, i === 2 ? "three:train-0.3" : m); });
const O = sc("order-0.1", "ask-0.3"); N3.forEach(([a, , c, , w, l], i) => { const y = 210 + i * 270; T(110, y - 30, a, "bare", O, "start"); hbar(110, y + 40, l, 90, c, O, ["order:minutes-0.2", "order:days-0.2", "order:training-0.2"][i], w, 0.8); }); T(560, 940, "a sketch, not measured", "sm q", O);
const K = sc("ask-0.1", "fact-0.3"); face(put(bot(K), 560, 700, 1.3), 0, -0.6); pop(chip("a fact?", BLUE, K, "lg on", 190, 400), 310, 280, "ask:fact-0.2"); pop(chip("a habit?", RED, K, "lg on", 190, 400), 810, 280, "ask:habit-0.2");
const F = sc("fact-0.1", "habit-0.3"); const pl = put(doc(F, "price list", ["mug", "bowl", "teapot"], 480, 460), 350, 380); const pr = [["$9", -0], ["$14", 1], ["$32", 2]].map(([s], i) => T(520, 310 + i * 75, s, "bare", F, "end")); const nw = T(520, 310, "$10", "red bare", F, "end"); ap(nw, "fact:change-0.1"); ap(arr(610, 440, 740, 500, GOLD, F, 18), "fact:read-0.2"); face(put(bot(F), 860, 580, 1.15), -0.7); ap(T(350, 720, "change one line", "red", F), "fact:change-0.1");
const H = sc("habit-0.1", "study-0.3", true); [["the same form", "Name, order, problem", BLUE, "habit:form-0.3"], ["the same tone", "“Dear Sara, …”", GREEN, "habit:tone-0.3"], ["one of ten labels", "delivery · payment · …", RED, "habit:labels-0.4"]].forEach(([a, b, c, m], i) => { const g = G(H), y = 120 + i * 285; box(100, y, 920, 235, CREAM, g, { rx: 24, stroke: c, "stroke-width": 7 }); T(150, y + 100, a, "lg bare", g, "start"); T(150, y + 180, b, "q bare", g, "start"); tick(930, y + 115, g, c, 1.5); ap(g, i ? m : "habit-0.1"); });
const S = sc("study-0.1", "risk-0.3"); [["look it up", 420, GREEN, 310, "study:looking-0.2"], ["train it in", 210, RED, 810, "study:training-0.2"]].forEach(([s, h, c, x, m]) => { const e = box(x - 130, 780, 260, 0, c, S, { rx: 10 }); ANIM.push(() => { const k = go(m, 0.9); set(e, { y: 780 - h * k, height: h * k }); }); T(x, 860, s, "", S); }); ln("M110 783H1010", INK, 7, S); T(560, 130, "right answers on facts", "bare", S); T(560, 950, "a sketch of the result", "sm q", S);
const R1 = sc("risk-0.1", "both-0.3"); face(put(bot(R1), 250, 480, 1.25), 0.7); const fs = [["true", GREEN], ["true", GREEN], ["made up", RED], ["true", GREEN], ["made up", RED], ["made up", RED]].map(([s, c], i) => ap(put(chip(s, c, R1, "on", 110, 300), 760, 130 + i * 145), `risk:${["trained", "learn", "make", "make", "make", "make"][i]}+${(i * 0.2).toFixed(1)}`));
const U = sc("both-0.1", "quiz-0.4"); face(put(bot(U), 560, 380, 1.3)); [["the habit: trained", RED, 300, "both:habit-0.2"], ["the facts: looked up", BLUE, 820, "both:facts-0.2"]].forEach(([s, c, x, m]) => pop(chip(s, c, U, "on", 150, 460), x, 760, m));
const Q = sc("quiz-0.1", "end-0.4"); put(doc(Q, "open", ["Mon  9 to 5", "Tue  9 to 5", "Sun  closed"], 460, 430), 350, 360); const cal = T(350, 690, "", "red", Q); face(put(bot(Q), 850, 420, 1.1), -0.6); ap(tick(610, 200, Q, GREEN, 1.6), "answer:document-0.2");
run((t) => { op(pr[0], 1 - go("fact:change-0.1", 0.3)); set(cal, { text: ["January", "February", "March", "April"][Math.floor(t / 1.2) % 4] }); });""")

# ---------------------------------------------------------------- V2
page("V2-lora", "LoRA: a small add-on", "full-0.3",
 d(330,"say","full fine-tuning: change it all","full","trick-0.3") + d(300,"say red","LoRA: freeze it, train an add-on","trick","grid-0.3")
 + d(270,"say","one table of the model","grid","thin-0.3") + d(380,"mid","2,097,152 numbers","grid:million-0.2","total-0.3") + d(270,"say","two thin tables","thin","total-0.3") + d(460,"mid red","24,576 numbers","count:twenty-five".replace("twenty-five","only"),"total-0.3")
 + d(300,"say","we train 1 in 500","total","swap-0.3") + d(480,"mid q","1.1 of 597 million, Qwen 3 (0.6B), our own setup","total","swap-0.3")
 + d(330,"say","one model,<br>many add-ons","swap","qlora-0.3") + d(330,"say","QLoRA: also squeeze to 4 bits","qlora","quiz-0.4"),
 [(400,"say","Three jobs with LoRA: how many full models?")], [(640,"say red","One, and three add-ons","answer")],
 "Keep the big model. Train the small add-on.", "V3 Good examples beat many", BUILD + r"""
const cells = (p, n, m, s, c, seed = 3) => { const g = G(p), r = rng(seed), L3 = []; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const e = box((j - m / 2) * s + 2, (i - n / 2) * s + 2, s - 4, s - 4, c, g, { rx: 4, opacity: (0.3 + 0.7 * r()).toFixed(2) }); L3.push(e); } g.cells = L3; return g; };
const A = sc(0.1, "full-0.3"); const big = put(cells(A, 14, 22, 40, BLUE), 560, 400); ap(T(560, 790, "600,000,000 numbers", "lg", A), "open:hundred-0.4"); ap(T(560, 890, "change them all?", "red", A), "open:all-0.4");
const F = sc("full-0.1", "trick-0.3"); [0, 1, 2].forEach((i) => { const g = G(F); cells(g, 7, 7, 38, [BLUE, GREEN, RED][i], i + 4); T(0, 200, ["job 1", "job 2", "job 3"][i], "", g); put(g, 230 + i * 330, 350); ap(g, i ? `full:whole+${i * 0.4}` : "full-0.1"); }); ap(T(560, 740, "three jobs, three whole models", "", F), "full:store-0.2"); ap(hbar(110, 840, 880, 80, RED, F, "full:memory-0.2", "", 1), "full:memory-0.2"); ap(T(560, 940, "a lot of memory", "red", F), "full:memory-0.2");
const K = sc("trick-0.1", "grid-0.3"); const fz = put(cells(K, 11, 11, 54, BLUE), 400, 420); ap(put(lock(K), 400, 430, 1.9), "trick:freeze-0.2"); ap(T(400, 800, "frozen", "blue lg", K), "trick:freeze-0.2"); const add1 = put(cells(K, 11, 2, 54, RED, 8), 850, 420); ap(add1, "trick:small-0.2"); ap(T(850, 800, "add-on", "red lg", K), "trick:small-0.2");
const D = sc("grid-0.1", "total-0.3"); const W0 = put(cells(D, 8, 16, 34, BLUE), 560, 250); T(560, 80, "1,024 rows, 2,048 columns", "bare", D); const pl1 = ap(T(560, 460, "+", "xl", D), "thin:two-0.2"); const tall = cells(D, 8, 1, 34, RED, 5), wide = cells(D, 1, 16, 34, RED, 6); put(tall, 190, 660); put(wide, 620, 660); ap(tall, "thin:tall-0.2"); ap(wide, "thin:wide-0.2"); ap(T(275, 675, "×", "lg", D), "thin:wide-0.2"); const prod = put(cells(D, 8, 16, 34, "#e39a86", 7), 620, 660); ap(prod, "thin:get-0.1", "count-0.2"); ap(T(620, 835, "a full-size change", "red", D), "thin:get-0.1", "count-0.2"); ap(T(560, 880, "8 × 1,024 + 8 × 2,048 = 24,576", "bare", D), "count:only-0.3"); ap(T(560, 965, "85 times fewer", "red", D), "count:times-0.4");
const E = sc("total-0.1", "swap-0.3", true); const dots = []; for (let i = 0; i < 500; i++) dots.push(box(110 + (i % 25) * 36, 110 + Math.floor(i / 25) * 36, 28, 28, "#a9c3dd", E, { rx: 4 })); const hot = box(110 + 12 * 36, 110 + 9 * 36, 28, 28, RED, E, { rx: 4 }); const hr = dot(110 + 12 * 36 + 14, 110 + 9 * 36 + 14, 46, "none", E, { stroke: RED, "stroke-width": 10 }); ap(hot, "total:one-0.2"); ap(hr, "total:every-0.2"); T(560, 900, "one square = 1.2 million numbers", "sm q", E);
const S = sc("swap-0.1", "qlora-0.3"); put(cells(S, 9, 9, 54, BLUE), 340, 430); T(340, 750, "one model", "", S); const ad = [["law letters", RED, "swap:law-0.2"], ["shop messages", GREEN, "swap:shop-0.2"], ["poems", "#744a61", "swap:swap-0.3"]].map(([s, c, m], i) => { const g = G(S); cells(g, 9, 1, 54, c, i + 2); T(0, i === 1 ? 375 : 300, s, "sm", g); ap(g, i ? m : "swap-0.1"); return g; });
const Z = sc("qlora-0.1", "quiz-0.4"); [["frozen, 16 bits", 640, BLUE, 260, "qlora-0.1"], ["frozen, 4 bits", 160, BLUE, 640, "qlora:squeezes-0.2"], ["add-on", 26, RED, 940, "qlora-0.1"]].forEach(([s, h, c, x, m]) => { const g = G(Z); box(x - 110, 800 - h, 220, h, c, g, { rx: 8 }); T(x, 870, s, "sm", g); ap(g, m); }); ln("M110 803H1050", INK, 7, Z); ap(arr(400, 480, 520, 580, GOLD, Z, 18), "qlora:squeezes-0.2");
const Q = sc("quiz-0.1", "end-0.4"); const qm = put(cells(Q, 8, 8, 52, BLUE), 330, 380); [RED, GREEN, "#744a61"].forEach((c, i) => { const g = put(cells(Q, 8, 1, 52, c, i), 690 + i * 130, 380); T(0, 270, "job " + (i + 1), "sm", g); }); ap(T(330, 720, "1", "xl blue", Q), "answer:one-0.2"); ap(T(820, 760, "3 add-ons", "red", Q), "answer:three-0.2");
run((t) => { big.cells.forEach((e, i) => op(e, 0.35 + 0.6 * Math.abs(Math.sin(t * 0.8 + i * 1.7)))); ad.forEach((g, i) => { const seat = i === 0 ? 1 - go("swap:shop-0.4", 0.6) : i === 1 ? go("swap:shop-0.4", 0.6) - go("swap:swap-0.1", 0.6) : go("swap:swap-0.1", 0.6); put(g, 640 + (1 - seat) * [180, 345, 0][i], 430, 1); }); });""")
