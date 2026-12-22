"""Module M, Memory: words and pictures of its four lessons."""
from kit2 import *

TA, TB, WA, WB = 50, 6, "fifty", "six"  # our test, in seconds
CL = "Anthropic, models overview and pricing, seen 22 December 2026: https://platform.claude.com/docs/en/about-claude/models/overview"
GE = "Google, Gemini API, long context, seen 22 December 2026: https://ai.google.dev/gemini-api/docs/long-context"
OA = "OpenAI, models, seen 22 December 2026: https://developers.openai.com/api/docs/models"
DS = "DeepSeek, models and pricing, seen 22 December 2026: https://api-docs.deepseek.com/quick_start/pricing"

script("M1-the-context-window", title="The context window", yt="The Context Window: How Much Can AI Read at Once? | ABC of LLMs M1",
 about="Everything a model can use while it answers has to fit on one desk. That desk is the context window. See what lies on it, how it grew from three pages to thousands, and what happens when it is full.",
 learn=["What the context window is", "What takes up space on it", "How big it is in December 2026", "What happens when it is full"],
 refs=[CL, GE, OA, DS, "Radford et al., GPT-2, 1,024 tokens (2019): https://huggingface.co/openai-community/gpt2", "Brown et al., GPT-3, 2,048 tokens (2020): https://arxiv.org/abs/2005.14165"],
 tags=["context window", "tokens", "AI memory", "long context"],
 lines=[
 ("open", "Imagine a student who can only use what lies on the desk. Nothing else. No drawer, no bag, no yesterday.", .9, "The desk"),
 ("model", "A language model works like that. While it answers, it can look at its desk, and at what training left in its numbers. The desk is called the context window.", 1.1),
 ("what", "What lies on it? The hidden note from the app. Your files. Your whole chat so far. Its own notes. And the answer that it is writing now.", 1.1, "What lies on it"),
 ("tokens", "The desk is measured in tokens. A token is a word, or a piece of one. A page is roughly five hundred.", 1),
 ("grew", "In twenty nineteen, GPT-2 had room for one thousand and twenty four. About two pages.", .9, "How it grew"),
 ("now", "In December twenty twenty six, large models from Anthropic, Google, OpenAI and DeepSeek offer about one million. Google says that is about eight novels.", 1.2),
 ("full", "But every desk ends. When a chat grows too long, something has to go. Some apps drop the oldest pages. Some write a short summary. Some ask you to start a new chat.", 1.1, "When it is full"),
 ("cost", "And a full desk is slow and costly. Each question sends the whole desk again, and you may pay for every page.", 1),
 ("tip", "So put on it what the job needs. The right page is better than the whole library.", 1, "A good habit"),
 ("quiz", "Your turn. You are deep in a very long chat, and the model has lost a rule from the start. What can you do?", 4.5, "Your turn"),
 ("answer", "Say the rule again. Or open a new chat, and begin with a short summary.", 1),
 ("end", "If it is not on the desk, the model cannot see it.", 1)])

script("M2-lost-in-the-middle", title="Lost in the middle", yt="Why AI Misses Things in Long Documents | ABC of LLMs M2",
 about="Give a model a long pile of pages, and it does not read every page equally well. In a famous study, the same fact was easy to find at the start, and much harder in the middle. Here is the picture, and what to do about it.",
 learn=["What the lost in the middle study found", "Why position can matter", "Why newer models are better, but not perfect", "Three habits for long documents"],
 refs=["Liu et al., Lost in the Middle, How Language Models Use Long Contexts, GPT-3.5-Turbo with 20 documents (2023): https://arxiv.org/abs/2307.03172", "Hong et al., Context Rot, Chroma (2025): https://research.trychroma.com/context-rot", GE],
 tags=["lost in the middle", "long context", "context rot", "long documents AI"],
 lines=[
 ("open", "You give a model twenty pages. One of them holds the answer. Does it matter which one?", .9, "Which page?"),
 ("study", "In twenty twenty three, researchers tried exactly this. Same question, same twenty texts. They only moved the one with the answer.", 1, "The study"),
 ("first", "When it came first, the model was right seventy six times in a hundred.", .9),
 ("mid", "In the middle, only fifty four.", .8),
 ("last", "And at the very end, it rose again, to sixty three.", .9),
 ("shape", "So the curve looks like a smile. Good at the start, better again at the end, and weak in the middle. In the middle it was even a little worse than with no texts at all.", 1.2, "Lost in the middle"),
 ("why", "Why? Attention has to share itself over everything on the desk. More pages mean more to compare, and more that looks almost right.", 1.1),
 ("newer", "Newer models are much better at finding one sentence in a huge pile. But tests in twenty twenty five still showed that answers get worse as the pile grows.", 1.1, "And today?"),
 ("do", "So help it. Give only the pages that matter. Put your question at the end, after the pages. And ask for the exact words it used.", 1.1, "Three habits"),
 ("quiz", "Your turn. You paste a very long report, and one rule is very important. Where do you put it?", 4.5, "Your turn"),
 ("answer", "At the start, or at the end. Or in both places. Not buried in the middle.", 1),
 ("end", "A longer desk is not the same as careful reading.", 1)])

script("M3-why-it-forgets", title="Why it forgets, and memory features", yt="Why AI Forgets You, and How Memory Works | ABC of LLMs M3",
 about="A model does not learn from your chat. When the chat ends, the desk is cleared. Yet some apps remember your name next week. This lesson shows how: with a notebook, and what that means for your privacy.",
 learn=["Why a model starts every chat new", "How a memory feature works", "Where to see and delete what is saved", "What not to store"],
 refs=["OpenAI, Memory FAQ, seen 22 December 2026: https://help.openai.com/en/articles/8590148-memory-faq", "Anthropic, chat search and memory, seen 22 December 2026: https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context",
       "Google, Gemini Apps help, seen 22 December 2026: https://support.google.com/gemini/answer/15637730"],
 tags=["AI memory", "ChatGPT memory", "privacy", "why AI forgets"],
 lines=[
 ("open", "On Monday you tell a model that your dog is called Momo. On Tuesday, in a new chat, it has no idea. Why?", .9, "Who is Momo?"),
 ("clear", "Because chatting does not change the model. Its numbers were fixed when the training ended. Your words were only on the desk, and a new chat has an empty desk.", 1.1, "An empty desk"),
 ("but", "But some apps do remember you. How can that be?", .8),
 ("note", "The app keeps a notebook. During a chat, it writes down something useful. Has a dog called Momo.", 1, "The notebook"),
 ("load", "When you open a new chat, the app quietly puts the right notes on the desk. The model reads them, and it seems to remember.", 1.1),
 ("so", "So the memory belongs to the app, not to the model. It is only text, and text can be read, changed, or deleted.", 1.1),
 ("where", "In December twenty twenty six, ChatGPT, Claude and Gemini all have such a memory. Look in the settings. There you can see what it knows, and switch it off.", 1.1, "In the settings"),
 ("care", "Look now and then. Notes can be wrong, or old. And deleting a chat may not delete the note that came from it.", 1, "Good to know"),
 ("quiz", "Your turn. Which of these should stay out of the notebook? You like short answers. You cook without nuts. Your bank password.", 4.5, "Your turn"),
 ("answer", "The password. Never put it in a chat at all.", 1),
 ("end", "The model forgets. The app takes notes.", 1)])

script("M4-the-cache", title="The cache that saves time", yt="KV Cache and Prompt Caching, Simply | ABC of LLMs M4",
 about="A model writes one token at a time, and each new token looks back at all the others. Doing that work again and again would be terribly slow. The cache keeps it. See the difference in a real test, and why the same idea makes long chats cheaper.",
 learn=["What work is repeated for every token", "What the KV cache keeps", "How much time it saved in a real test", "What prompt caching does to the price"],
 refs=["Our own test: GPT-2, one processor core, 100 new tokens after a text of 100, with and without the cache (about 50 and 6 seconds of computing): https://huggingface.co/openai-community/gpt2", "Anthropic, prompt caching, seen 22 December 2026: https://platform.claude.com/docs/en/build-with-claude/prompt-caching",
       "Google, Gemini API pricing, seen 22 December 2026: https://ai.google.dev/gemini-api/docs/pricing", OA, DS],
 tags=["KV cache", "prompt caching", "LLM inference", "AI cost"],
 lines=[
 ("open", "Imagine reading a book aloud. But before each new word, you must read the whole book again, from page one.", .9, "From page one?"),
 ("again", "A simple language model would work just like that. For every new token, it looks at all the tokens before it.", 1),
 ("count", "Say it reads a hundred tokens and writes a hundred more. Then it would process almost fifteen thousand tokens. For an answer of a hundred.", 1.1, "So much work"),
 ("keep", "But the old tokens have not changed. So their results have not changed. The trick is to keep them. For each token, the model saves two small lists, called the key and the value.", 1.2, "Keep the results"),
 ("name", "This store is the K V cache. Now each new token is processed only once, and it looks up the rest.", 1, "The KV cache"),
 ("test", "We tried it with a small model, GPT-2, on one computer core. It wrote a hundred new tokens. Without the cache, it took about fifty seconds. With the cache, about six.", 1.2, "Our test"),
 ("room", "There is a price. The store takes memory, and it grows with every token. That is one reason why very long texts are expensive.", 1.1),
 ("prompt", "The same idea works between questions. If many questions begin with the same long text, the service can keep that work. This is prompt caching.", 1.1, "Prompt caching"),
 ("price", "In December twenty twenty six, Anthropic, Google, OpenAI and DeepSeek all charge much less for text that is already in the cache. Often a tenth, or even less.", 1.1),
 ("quiz", "Your turn. You ask fifty questions about one long book. What comes first in each message, the book or the question?", 4.5, "Your turn"),
 ("answer", "The book. The start stays the same, so the work can be kept.", 1),
 ("end", "Do the work once. Keep it. Look it up.", 1)])

DESK = r"""
const desk = (p, y = 760) => { const g = G(p); box(95, y, 930, 44, "#805600", g, { rx: 8 }); box(150, y + 44, 36, 200, "#805600", g); box(934, y + 44, 36, 200, "#805600", g); return g; };
"""
# ---------------------------------------------------------------- M1
page("M1-the-context-window", "The context window", "model-0.3",
 d(330,"say","only what is on the desk","model:desk-0.3","what-0.3") + d(480,"say red","context window","model:context-0.2","what-0.3") + d(330,"say","all of this must fit","what","tokens-0.3")
 + d(330,"say","one page:<br>about 500 tokens","tokens","grew-0.3") + d(300,"mid q","2019, GPT-2","grew","now-0.3") + d(390,"say","1,024 tokens","grew:one-0.3","now-0.3") + d(300,"mid q","Anthropic, Google, OpenAI, DeepSeek,<br>December 2026","now","full-0.3") + d(540,"eq red","1,000,000","now:one-0.3","full-0.3")
 + d(330,"say","The desk is full","full","cost-0.3") + d(330,"say","full desk: slow and costly","cost","tip-0.3") + d(330,"say","only what the job needs","tip","quiz-0.4"),
 [(400,"say","It has lost a rule from"), (490,"say","the start. What now?")], [(640,"say red","say it again, or open a new chat","answer")],
 "If it is not on the desk, the model cannot see it.", "M2 Lost in the middle", KIT2 + DESK + r"""
const A = G(); desk(A); const am = put(man(BLUE, A), 560, 640, 1.9), ad = [0, 1, 2].map((i) => put(doc(150, 190, A, ["#f4e3b8", CREAM, CREAM][i]), 230 + i * 330, 690, 0.9, [-8, 5, 9][i])), ax = G(A); box(180, 120, 260, 150, SOFT, ax, { rx: 10, stroke: INK, "stroke-width": 5 }); dot(310, 195, 12, INK, ax); T(310, 330, "drawer", "sm q", ax); add("path", { d: "M690 160H930L950 280H670Z", fill: SOFT, stroke: INK, "stroke-width": 5 }, ax); ln("M750 160C750 90 870 90 870 160", INK, 9, ax); T(810, 330, "bag", "sm q", ax); const ac = [cross(310, 195, A, RED, 2.6), cross(810, 215, A, RED, 2.6)];
const B = G(); desk(B); const bb = put(bot(B), 560, 440, 2), bd = [0, 1, 2, 3].map((i) => put(doc(170, 210, B, ["#f4e3b8", CREAM, CREAM, "#cfe0ea"][i]), 210 + i * 235, 690, 0.8, [-6, 4, -3, 7][i]));
const C = G(); desk(C, 860); const pl = [["the app’s note", "#805600"], ["your files", GREEN], ["the chat so far", BLUE], ["its own notes", INK], ["the new answer", RED]].map(([s, c], i) => put(tile(760, 118, s, c, C, "lg on"), 560, 795 - i * 128));
const D = G(), dw = ["The", "win", "dow", "is", "open", "to", "day", "."].map((s, i) => { const [x, y] = cell(i, 4, 200, 220, 240, 140); return put(tile(210, 100, s, [BLUE, RED, RED, GREEN, INK, GOLD, GOLD, BLUE][i], D, i === 5 || i === 6 ? "bare" : "on"), x, y); }), dp = put(doc(260, 340, D, CREAM, 9), 380, 700), dn = T(570, 690, "≈ 500 tokens", "lg", D, "start");
const E = G(); desk(E, 860); const e2 = [0, 1].map((i) => put(doc(200, 260, E, CREAM, 6), 440 + i * 240, 710)), en = T(560, 500, "2 pages", "lg", E);
const F = G(), nv = [RED, BLUE, GREEN, GOLD, INK, "#805600", RED, BLUE].map((c, i) => put(book(88, 420 + (i * 53) % 90, c, F), 170 + i * 111, 800)); ln("M95 806H1025", INK, 12, F); const ft = T(560, 910, "about 8 novels", "lg", F), fs = T(560, 980, "Google’s own comparison", "sm q", F);
const H = G(); desk(H); const hp = Array.from({ length: 9 }, (_, i) => put(doc(210, 270, H, ["#f4e3b8", CREAM, "#cfe0ea"][i % 3], 5), 0, 0)), hs = put(G(H), 560, 560); sheet(-190, -130, 380, 260, hs, "#f4e3b8"); T(0, -50, "summary", "bare", hs); ln("M-130 0H130M-130 50H60", GREY, 14, hs); const hn = put(tag("new chat", BLUE, H, "on", 120), 560, 250);
const I = G(), ip = Array.from({ length: 6 }, (_, i) => put(doc(150, 190, I, CREAM, 5), 0, 0)), ib = put(bot(I), 880, 420, 1.3), ic = Array.from({ length: 6 }, (_, i) => put(coin(I, 38), 160 + i * 100, 850)); T(260, 200, "every question", "", I);
const J = G(); desk(J); const jl = Array.from({ length: 12 }, (_, i) => put(book(56, 210 + (i * 41) % 70, [RED, BLUE, GREEN, GOLD, INK][i % 5], J), 170 + i * 71, 330)), jp = put(doc(260, 330, J, "#f4e3b8", 6), 560, 590), jt = tick(730, 560, J, GREEN, 2.2);
const Q = G(), qp = Array.from({ length: 14 }, (_, i) => { const y = 0; const g = G(Q); box(i % 2 ? 480 : 130, -40, 510, 80, i % 2 ? BLUE : SOFT, g, { rx: 26 }); return g; }), qm = G(Q); box(110, 60, 900, 130, "#f4efe4", qm); const qr = put(tag("rule: no sugar", RED, qm, "on", 90), 390, 120), qu = G(Q); box(480, 810, 510, 100, RED, qu, { rx: 26 }); T(735, 877, "Remember: no sugar!", "sm on", qu);
const Z = G(); desk(Z); const zb = put(bot(Z), 560, 440, 1.9), zd = [put(doc(170, 210, Z, "#f4e3b8"), 260, 690, 0.8, -6), put(doc(170, 210, Z, CREAM), 860, 690, 0.8, 6)];
lesson((t) => {
  op(A, show(0.1, "model-0.3")); put(am, 560, 640 + 5 * Math.sin(t * 2), 1.9); op(ax, 0.9); op(ac[0], go("open:drawer-0.1", 0.3)); op(ac[1], go("open:bag-0.1", 0.3));
  op(B, show("model-0.1", "what-0.3")); bb.look(Math.sin(t * 1.2), 0.9, t);
  op(C, show("what-0.1", "tokens-0.3")); pl.forEach((g, i) => { const k = go(["what:hidden-0.3", "what:files-0.3", "what:chat-0.3", "what:notes-0.4", "what:answer-0.4"][i], 0.4); op(g, k); put(g, 560, 795 - i * 128 - 60 * (1 - k)); });
  op(D, show("tokens-0.1", "grew-0.3")); dw.forEach((g, i) => op(g, go(`tokens+${(i * 0.2).toFixed(1)}`, 0.3))); op(dp, go("tokens:page-0.4")); op(dn, go("tokens:five-0.3"));
  op(E, show("grew-0.1", "now-0.3")); e2.forEach((g, i) => { const k = go(`grew:one+${i * 0.4}`, 0.4); op(g, k); put(g, 440 + i * 240, 710 - 80 * (1 - k)); }); op(en, go("grew:two-0.2"));
  op(F, show("now-0.1", "full-0.3")); nv.forEach((g, i) => op(g, go(`now+${(0.6 + i * 0.7).toFixed(1)}`))); op(ft, go("now:eight-0.3")); op(fs, go("now:google#2-0.3"));
  op(H, show("full-0.1", "cost-0.3")); const dr = go("full:drop-0.2", 0.8), su = go("full:short-0.4", 0.6), nw = go("full:new-0.4", 0.5); hp.forEach((g, i) => { const a = go(`full+${(i * 0.12).toFixed(2)}`, 0.3), x = 170 + i * 98, y = 620 - (i % 2) * 25; const f = i < 3 ? dr : 0; put(g, x - 60 * f, y + 500 * f, 1, (i * 37) % 13 - 6 - 40 * f); op(g, a * (1 - f) * (1 - su)); }); op(hs, su * (1 - nw)); op(hn, nw);
  op(I, show("cost-0.1", "tip-0.3")); ip.forEach((g, i) => { const k = (t * 0.45 + i / 6) % 1; put(g, mix(160, 800, k), 430 + 30 * Math.sin(k * 6), 1 - 0.6 * k); op(g, Math.min(1, k * 6) * (k > 0.85 ? (1 - k) * 6.6 : 1)); }); ib.look(-0.8, 0, t); ic.forEach((g, i) => op(g, clamp((t - at("cost:pay")) * 4 - i)));
  op(J, show("tip-0.1", "quiz-0.4")); jl.forEach((g) => op(g, 1 - 0.65 * go("tip:right-0.2"))); op(jp, go("tip:right-0.3")); op(jt, go("tip:page"));
  op(Q, show("quiz-0.1", "end-0.4")); const an = go("answer:rule-0.3"), sc = 95 * Math.max(0, t - at("quiz")); qp.forEach((g, i) => { const y = 250 + ((i * 105 - sc * 0.6) % 1470 + 1470) % 1470; put(g, 0, y); op(g, y > 740 ? 0 : 1); }); op(qr, 1 - go("quiz:lost-0.2", 0.7)); op(qu, an);
  op(Z, go("end-0.2")); zb.look(0.9 * Math.sin(t * 1.4), 0.9, t);
});""")

# ---------------------------------------------------------------- M2
page("M2-lost-in-the-middle", "Lost in the middle", "study-0.3",
 d(300,"mid q","GPT-3.5 Turbo, 20 texts,<br>study from 2023","study","why-0.3") + d(480,"say","right answers","first","shape-0.3") + d(480,"say red","lost in the middle","shape","why-0.3") + d(620,"mid q","with no texts at all: 56%","shape:even-0.3","why-0.3")
 + d(330,"say","attention is shared out","why:share-0.3","newer-0.3") + d(330,"say","better, but not perfect","newer","do-0.3") + d(480,"mid q","18 models tested by Chroma, 2025","newer:tests-0.3","do-0.3")
 + d(300,"say","1. only what matters","do:only-0.3","quiz-0.4") + d(400,"say","2. question at the end","do:question-0.3","quiz-0.4") + d(500,"say","3. ask for exact words","do:exact-0.3","quiz-0.4"),
 [(400,"say","One important rule."), (490,"say","Where do you put it?")], [(640,"say red","at the start, or at the end","answer")],
 "A longer desk is not the same as careful reading.", "M3 Why it forgets", KIT2 + r"""
const A = G(), pg = Array.from({ length: 20 }, (_, i) => { const [x, y] = cell(i, 5, 190, 190, 185, 210); return put(doc(120, 160, A, CREAM, 4), x, y); }), mark = box(-72, -92, 144, 184, NIL, A, { rx: 14, stroke: RED, "stroke-width": 12 });
const B = G(), row = Array.from({ length: 20 }, (_, i) => put(doc(38, 66, B, CREAM, 3), 121 + i * 46.2, 200)), key = put(doc(44, 80, B, RED, 3), 121, 200), kt = T(560, 110, "20 texts, one holds the answer", "sm q", B), P = plane({ x: [1, 20], y: [40, 90], box: [170, 330, 820, 520], step: [0, 10], parent: B }); [40, 50, 60, 70, 80, 90].forEach((v) => T(150, P.Y(v) + 16, v + "%", "sm q", B, "end")); T(560, 930, "place of the text with the answer", "sm q", B);
const V = [[1, 75.8], [5, 57.2], [10, 53.8], [15, 55.4], [20, 63.2]], ds = V.map(([x, v]) => dot(P.X(x), P.Y(v), 20, RED, B)), pa = ln("M" + V.map(([x, v]) => `${P.X(x).toFixed(1)} ${P.Y(v).toFixed(1)}`).join("L"), RED, 12, B), lb = [[1, 75.8, "76%", 60], [10, 53.8, "54%", 0], [20, 63.2, "63%", -20]].map(([x, v, s, dx]) => T(P.X(x) + dx, P.Y(v) - 42, s, "lg red", B)), no = ln(`M170 ${P.Y(56.1).toFixed(1)}H990`, INK, 6, B, { "stroke-dasharray": "18 16" });
const C = G(), cb = put(bot(C), 560, 850, 1), cd = Array.from({ length: 11 }, (_, i) => put(doc(76, 104, C, CREAM, 4), 150 + i * 82, 190)), cl = cd.map((_, i) => ln(`M${150 + i * 82} 255L560 700`, GOLD, 10, C)); C.appendChild(cb);
const D = G(), hay = Array.from({ length: 60 }, (_, i) => { const [x, y] = cell(i, 12, 150, 180, 75, 90); return put(doc(56, 72, D, CREAM, 3), x, y); }), ne = put(doc(66, 84, D, GOLD, 3), 150 + 7 * 75, 180 + 2 * 90), nk = tick(150 + 7 * 75, 175 + 180, D, GREEN, 1.1), dc = G(D); ln("M120 660H1000", INK, 5, dc); const dq = ln("M130 700C400 710 700 780 980 930", RED, 14, dc); T(130, 1000, "short pile", "sm q", dc, "start"); T(990, 1000, "long pile", "sm q", dc, "end"); T(560, 640, "", "", dc);
const E = G(), e1 = G(E), epp = Array.from({ length: 6 }, (_, i) => put(doc(110, 146, e1, CREAM, 4), 180 + i * 150, 210)), ex = [0, 1, 3, 5].map((i) => cross(180 + i * 150, 210, e1, RED, 1.3)), e2 = G(E); box(110, 370, 900, 250, SOFT, e2, { rx: 22 }); ln("M160 420H900M160 470H840M160 520H900", GREY, 14, e2); const e2q = put(tile(500, 90, "my question", BLUE, e2, "on"), 700, 620), e3 = G(E); bubble(110, 760, 900, 130, e3, "l"); T(560, 843, "“Bring shoes with soft soles.” (page 7)", "sm bare", e3);
const Q = G(); const qg = [0, 1, 2, 3, 4].map((i) => put(doc(420, 150, Q, CREAM, 4), 430, 180 + i * 170)), qs = [0, 2, 4].map((i) => { const g = G(Q); put(tag("rule", i === 2 ? INK : RED, g, "on", 100), 860, 180 + i * 170); i === 2 ? cross(1000, 180 + i * 170, g, RED, 1.2) : tick(1000, 180 + i * 170, g, GREEN, 1.3); return g; }), qh = T(860, 540, "?", "xl red", Q);
lesson((t) => {
  op(A, show(0.1, "study-0.3")); const w = Math.floor(t * 2) * 7 % 20, [wx, wy] = cell(w, 5, 190, 190, 185, 210); put(mark, wx, wy); op(mark, go("open:one-0.2")); pg.forEach((g, i) => op(g, clamp(t * 14 - i)));
  op(B, show("study-0.1", "why-0.3")); const kx = track(1, ["study:moved-0.2", 1.6, 20], ["first-0.4", 0.5, 1], ["mid-0.3", 0.7, 10], ["last-0.3", 0.7, 20]); put(key, 121 + (kx - 1) * 46.2, 200 + 5 * Math.sin(t * 3)); [0, 2, 4].forEach((i, j) => { const k = go(["first:seventy-0.3", "mid:fifty-0.3", "last:sixty-0.3"][j]); op(ds[i], k); op(lb[j], k); }); [1, 3].forEach((i) => op(ds[i], go("shape-0.2"))); set(pa, { "stroke-dasharray": "1400", "stroke-dashoffset": 1400 * (1 - go("shape:curve-0.2", 1.2)) }); op(no, go("shape:even-0.3"));
  op(C, show("why-0.1", "newer-0.3")); const n = mix(3, 11, line("why:more-0.2", 1.6)); cl.forEach((e, i) => { const on = clamp(n - Math.abs(i - 5) * 2 + 0.5); e.setAttribute("stroke-width", (34 / n).toFixed(1)); op(e, on); op(cd[i], Math.max(0.15, on)); }); cb.look(Math.sin(t * 2), -0.9, t);
  op(D, show("newer-0.1", "do-0.3")); op(nk, go("newer:finding-0.1")); op(dc, go("newer:tests-0.2")); set(dq, { "stroke-dasharray": "900", "stroke-dashoffset": 900 * (1 - go("newer:worse-0.6", 1.2)) });
  op(E, show("do-0.1", "quiz-0.4")); op(e1, 1); ex.forEach((e) => op(e, go("do:only-0.1"))); op(e2, go("do:put-0.2")); op(e2q, go("do:question-0.1")); op(e3, go("do:exact-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); op(qh, (1 - go("answer")) * go("quiz:where-0.2")); [0, 2, 1].forEach((i, j) => op(qs[i], go(["answer:start-0.2", "answer:end-0.2", "answer:not-0.2"][j])));
  if (t > at("end-0.3")) { op(B, go("end-0.2")); }
});""")

# ---------------------------------------------------------------- M3
page("M3-why-it-forgets", "Why it forgets, and memory features", "clear-0.3",
 d(330,"say","chatting does not change the model","clear:does-0.3","but-0.3") + d(560,"say red","new chat, empty desk","clear:new-0.3","but-0.3") + d(330,"say","the app keeps a notebook","note:notebook-0.3","so-0.3") + d(330,"say","the memory belongs to the app","so","where-0.3")
 + d(330,"say","Look in the settings","where:look-0.3","care-0.3") + d(480,"mid q","seen 22 December 2026","where","care-0.3") + d(330,"say","check your notes","care","quiz-0.4"),
 [(400,"say","Which one stays out?")], [(640,"say red","the password","answer")],
 "The model forgets. The app takes notes.", "M4 The cache that saves time", KIT2 + r"""
const chat = (p, x, y, w, s, c, cls = "on") => { const g = G(p); box(x, y, w, 100, c, g, { rx: 30 }); T(x + 36, y + 67, s, cls, g, "start"); return g; }, day = (p, x, s) => { const g = G(p); T(x, 110, s, "lg", g); sheet(x - 220, 150, 440, 700, g); return g; };
const A = G(), a1 = day(A, 325, "Monday"), a2 = day(A, 800, "Tuesday"); const am = put(cat(a1), 325, 700, 0.01), ac = [[a1, 125, 200, 380, "My dog is Momo.", BLUE, "sm on"], [a1, 125, 330, 300, "Hello, Momo!", SOFT, "sm bare"], [a2, 600, 200, 390, "My dog’s name?", BLUE, "sm on"], [a2, 600, 330, 330, "I do not know.", SOFT, "sm bare"]].map(([p, x, y, w, s, c, k]) => chat(p, x, y, w, s, c, k));
const dog = (p) => { const g = G(p); add("path", { d: "M-80 -40Q-120 -70 -110 20Q-104 60 -70 40ZM80 -40Q120 -70 110 20Q104 60 70 40Z", fill: "#805600" }, g); add("ellipse", { cx: 0, cy: 0, rx: 82, ry: 88, fill: "#d9a066" }, g); dot(-30, -15, 11, INK, g); dot(30, -15, 11, INK, g); add("ellipse", { cx: 0, cy: 28, rx: 20, ry: 14, fill: INK }, g); ln("M0 40V54Q-16 70 -30 58M0 54Q16 70 30 58", INK, 7, g); return g; }; op(am, 0); const dg = put(dog(a1), 325, 640, 1.2), dq = T(800, 670, "?", "xl red", a2);
const B = G(), bb = put(bot(B), 300, 380, 1.6), bn = Array.from({ length: 12 }, (_, i) => { const [x, y] = cell(i, 4, 138, 640, 110, 62); return T(x, y, ["0.31", "−1.2", "0.08", "2.4", "−0.7", "1.1", "0.52", "−0.3", "0.9", "−2.1", "0.17", "0.6"][i], "sm q", B); }), bl = put(padlock(B), 300, 890, 0.9), bd = G(B); box(600, 720, 410, 34, "#805600", bd, { rx: 8 }); box(640, 754, 28, 170, "#805600", bd); box(942, 754, 28, 170, "#805600", bd); const bp = [0, 1, 2].map((i) => put(doc(130, 170, B, ["#cfe0ea", CREAM, "#cfe0ea"][i]), 690 + i * 115, 620, 1, [-7, 3, 8][i])), be = T(805, 640, "empty", "lg q", B);
const NB = (p) => { const g = G(p); box(-220, -290, 440, 580, "#805600", g, { rx: 24 }); box(-190, -265, 395, 530, "#f4e3b8", g, { rx: 12 }); ln("M-215 -210H-183M-215 -130H-183M-215 -50H-183M-215 30H-183M-215 110H-183M-215 190H-183", INK, 11, g); T(20, -190, "notebook", "bare", g); return g; }, NL = ["Has a dog", "called Momo.", "Likes short", "answers."];
const C = G(), cc = [chat(C, 110, 190, 390, "My dog is Momo.", BLUE, "sm on"), chat(C, 110, 320, 320, "Hello, Momo!", SOFT, "sm bare")], cn = put(NB(C), 790, 470), ct = para(630, 370, NL, "bare", C, "start", 80), cq = put(G(C), 0, 0); box(-11, -150, 22, 150, GOLD, cq); add("path", { d: "M-11 0H11L0 32Z", fill: INK }, cq); const cwho = put(tag("the app", INK, C, "on", 90), 290, 640), cb = T(560, 540, "", "", C);
const D = G(); box(110, 760, 900, 40, "#805600", D, { rx: 8 }); box(160, 800, 32, 170, "#805600", D); box(928, 800, 32, 170, "#805600", D); const db = put(bot(D), 330, 470, 1.5), dn = G(D); sheet(-190, -110, 380, 220, dn, "#f4e3b8"); T(0, -20, "Has a dog", "bare", dn); T(0, 55, "called Momo.", "bare", dn); const dh = G(D); bubble(450, 130, 560, 140, dh, "l"); T(730, 222, "How is Momo today?", "bare", dh);
const E = G(), en = put(NB(E), 380, 480), et = para(220, 380, NL, "bare", E, "start", 80), ea = [["read", BLUE], ["change", "#805600"], ["delete", RED]].map(([s, c], i) => put(tile(280, 130, s, c, E, "lg on"), 840, 290 + i * 190)), es = ln("M215 520H480M215 600H400", RED, 12, E);
const F = G(); box(230, 90, 660, 880, INK, F, { rx: 50 }); box(254, 150, 612, 760, CREAM, F, { rx: 18 }); T(560, 235, "Settings", "lg bare", F); const fr = ["ChatGPT", "Claude", "Gemini"].map((s, i) => { const g = G(F), y = 330 + i * 130; ln(`M290 ${y + 50}H830`, SOFT, 4, g); T(300, y + 18, s, "bare", g, "start"); return g; }), fm = G(F); T(300, 760, "Memory", "bare", fm, "start"); const fb = box(660, 700, 160, 84, GREEN, fm, { rx: 42 }), fk = dot(778, 742, 33, CREAM, fm), fl = T(300, 840, "view what is saved ›", "sm bare q", fm, "start");
const H = G(), hn = put(NB(H), 360, 480), ht = para(200, 380, ["Lives in Lahore.", "(moved in 2025)"], "sm bare", H, "start", 80), ho = put(tag("old?", RED, H, "on", 90), 470, 610, 1, -8), hc = G(H); sheet(660, 200, 350, 300, hc); T(835, 290, "chat", "bare", hc); ln("M710 350H960M710 410H880", GREY, 14, hc); const hx = cross(835, 350, H, RED, 3.4), hs = T(835, 600, "chat deleted", "sm", H), hs2 = T(835, 670, "note still there", "sm red", H);
const Q = G(), qt = [["short answers", BLUE], ["no nuts", GREEN], ["my bank password", RED]].map(([s, c], i) => put(tile(620, 170, s, c, Q, "lg on"), 560, 250 + i * 230)), ql = put(padlock(Q), 960, 700, 1.1);
const Z = G(), zb = put(bot(Z), 270, 500, 1.4), zn = put(NB(Z), 790, 480), zt = para(630, 380, NL, "bare", Z, "start", 80);
lesson((t) => {
  op(A, show(0.1, "clear-0.3")); ac.forEach((g, i) => op(g, go(["open:monday-0.2", "open:momo-0.2", "open:new-0.3", "open:no-0.2"][i]))); op(dg, go("open:dog-0.2")); put(dg, 325, 640 + 6 * Math.sin(t * 4), 1.2); op(a2, 0.25 + 0.75 * go("open:tuesday-0.2")); op(dq, go("open:idea-0.2"));
  op(B, Math.max(show("clear-0.1", "note-0.3"))); op(bl, go("clear:fixed-0.3")); const cl = go("clear:new-0.3", 0.7); bp.forEach((g, i) => { put(g, 690 + i * 115 + 300 * cl, 620 - 200 * cl, 1, [-7, 3, 8][i] + 40 * cl); op(g, 1 - cl); }); op(be, cl); bb.look(0.7, 0.5, t);
  op(C, show("note-0.1", "load-0.3")); cc.forEach((g, i) => op(g, 1)); typed(ct, NL, 5 * line("note:has-0.2", 2)); op(ct[2], 0); op(ct[3], 0); put(cq, 700 + 70 * Math.sin(t * 5) , 480, 1, 28); 
  op(D, show("load-0.1", "so-0.3")); const s = go("load:puts-0.2", 0.8); put(dn, 780, mix(430, 645, s), 1, -3); op(dn, s); db.look(0.8, 0.6 - 1.2 * go("load:seems-0.3"), t); op(dh, go("load:seems-0.3"));
  op(E, show("so-0.1", "where-0.3")); ea.forEach((g, i) => op(g, go(["so:read-0.2", "so:changed-0.2", "so:deleted-0.2"][i]) * 0.85 + 0.15)); op(es, go("so:deleted"));
  op(F, show("where-0.1", "care-0.3")); fr.forEach((g, i) => op(g, go(["where:chatgpt-0.2", "where:claude-0.2", "where:gemini-0.2"][i]) * 0.8 + 0.2)); op(fm, 0.3 + 0.7 * go("where:look-0.2")); const off = go("where:switch-0.1", 0.4); fb.setAttribute("fill", off > 0.5 ? GREY : GREEN); set(fk, { cx: mix(778, 702, off) });
  op(H, show("care-0.1", "quiz-0.4")); op(ho, go("care:old-0.2")); op(hx, go("care:deleting-0.1")); op(hs, go("care:deleting-0.1")); op(hs2, go("care:note-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); qt.forEach((g, i) => op(g, (0.2 + 0.8 * go(["quiz:short-0.3", "quiz:nuts-0.4", "quiz:bank-0.3"][i])) * (i < 2 ? 1 - 0.65 * go("answer") : 1))); op(ql, go("answer"));
  op(Z, go("end-0.2")); op(zn, go("end:app-0.3")); zt.forEach((e) => op(e, go("end:app-0.3"))); zb.look(0.4 * Math.sin(t), -0.8, t);
});""")

# ---------------------------------------------------------------- M4
page("M4-the-cache", "The cache that saves time", "again-0.3",
 d(330,"say","every token,<br>every time","again:every-0.3","keep-0.3") + d(560,"eq red","14,950","count:fifteen-0.4","keep-0.3") + d(680,"mid q","tokens to process,<br>for 100 new ones","count:fifteen-0.4","keep-0.3") + d(330,"say","keep the results","keep:trick-0.3","test-0.3") + d(450,"say red","KV cache","name:store-0.2","test-0.3")
 + d(300,"mid q","GPT-2, one core,<br>100 new tokens","test","room-0.3") + d(330,"say","the store takes room","room","prompt-0.3") + d(330,"say","prompt caching","prompt:this-0.3","quiz-0.4") + d(450,"mid q","seen 22 December 2026","price","quiz-0.4"),
 [(400,"say","50 questions, one book."), (490,"say","What comes first?")], [(640,"eq red","the book","answer")],
 "Do the work once. Keep it. Look it up.", "N1 Mixture of experts", KIT2 + r"""
const A = G(), ab = G(A); add("path", { d: "M560 300C460 230 280 230 150 280V800C280 750 460 750 560 820C660 750 840 750 970 800V280C840 230 660 230 560 300Z", fill: CREAM, stroke: INK, "stroke-width": 9, "stroke-linejoin": "round" }, ab); ln("M560 300V820", INK, 7, ab); const al = Array.from({ length: 14 }, (_, i) => { const L2 = i < 7, y = 350 + (i % 7) * 58; return ln(L2 ? `M210 ${y}H500` : `M620 ${y}H910`, GREY, 14, ab); }), rd = ln("", RED, 14, A), aw = T(560, 950, "", "lg", A);
const B = G(), W8 = ["The", "cat", "sat", "on", "the", "mat", "and"], bt = W8.map((s, i) => put(tile(116, 90, s, i > 3 ? BLUE : INK, B, "on"), 153 + i * 136, 250)), br = [4, 5, 6].map((n, r) => { const g = G(B), y = 420 + r * 170; T(110, y - 10, `for “${W8[n]}”`, "sm q", g, "start"); g.c = Array.from({ length: n }, (_, i) => box(110 + i * 90, y + 15, 76, 76, RED, g, { rx: 10 })); return g; });
const C = G(), N = 20, CS = 40, tri = Array.from({ length: N * N }, (_, i) => { const r = Math.floor(i / N), c = i % N; return c <= r ? box(140 + c * CS, 120 + r * CS, 34, 34, RED, C, { rx: 5 }) : null; }); T(560, 1000, "each row: the work for one more token", "sm q", C);
const D = G(), dt = ["The", "cat", "sat", "on"].map((s, i) => { const g = G(D), x = 210 + i * 235; put(tile(180, 100, s, INK, g, "lg on"), x, 180); g.k = put(tile(180, 90, "key", BLUE, g), x, 380); g.v = put(tile(180, 90, "value", GREEN, g), x, 490); add("path", { fill: GOLD, d: arrow(x, 240, x, 320, 16) }, g); return g; }), ds = G(D); box(95, 310, 930, 250, NIL, ds, { rx: 26, stroke: INK, "stroke-width": 9, "stroke-dasharray": "26 18" }); T(560, 630, "the store", "lg", ds); const dn = G(D); put(tile(190, 110, "the", RED, dn, "lg on"), 560, 850); const da = [0, 1, 2, 3].map((i) => ln(`M560 790L${210 + i * 235} 570`, GOLD, 9, dn));
const TA = @TA@, TB = @TB@, E = G(), er = [["without the cache", TA, INK], ["with the cache", TB, RED]].map(([s, v, c], i) => { const g = G(E), y = 230 + i * 330; T(110, y, s, "lg" + (i ? " red" : ""), g, "start"); g.b = hbar(110, y + 40, 110, c, g); g.n = T(0, 0, "", "lg", g, "start"); g.v = v; g.y = y; return g; });
const F = G(); box(180, 150, 760, 700, CREAM, F, { rx: 26, stroke: INK, "stroke-width": 9 }); const fk = Array.from({ length: 120 }, (_, i) => { const [x, y] = cell(i, 12, 215, 790, 60, 0); return box(x, 785 - Math.floor(i / 12) * 66, 46, 46, i % 2 ? GREEN : BLUE, F, { rx: 6 }); }); T(560, 930, "memory of the chip", "", F);
const H = G(), hb = [0, 1, 2].map((r) => { const g = G(H), y = 230 + r * 230; g.l = put(tile(560, 150, "same long text", r ? PALE : INK, g, r ? "lg bare" : "lg on"), 390, y); put(tile(270, 150, "question " + (r + 1), BLUE, g, "on"), 830, y); g.t = T(390, y + 118, r ? "from the cache" : "worked out once", r ? "sm red" : "sm q", g); return g; });
const I = G(), pr = ["full price", "from the cache"].map((s, i) => { const g = G(I); T(110, 220 + i * 360, s, "lg" + (i ? " red" : ""), g, "start"); return g; }), pc = Array.from({ length: 10 }, (_, i) => put(coin(pr[0], 42), 155 + i * 94, 320)), p1 = put(coin(pr[1], 42), 155, 680), pt = T(240, 700, "a tenth, or less", "lg", pr[1], "start");
const Q = G(), q1 = G(Q), q2 = G(Q); [[q1, 270], [q2, 640]].forEach(([g, y], k) => { put(tile(560, 170, k ? "question" : "the book", k ? BLUE : INK, g, "lg on"), k ? 730 : 390, y); }); const o1 = put(tile(250, 170, "question", BLUE, q1, "on"), 830, 270), o2 = put(tile(250, 170, "the book", INK, q2, "on"), 290, 640); q2.lastChild; const qk = tick(560, 430, Q, GREEN, 2), qx = cross(560, 800, Q, RED, 1.7);
lesson((t) => {
  op(A, show(0.1, "again-0.3")); const k = (t * 1.1) % 1, n = Math.min(13, Math.floor(k * 14)), y = 350 + (n % 7) * 58; rd.setAttribute("d", n < 7 ? `M210 ${y}H500` : `M620 ${y}H910`); set(aw, { text: ["Once", "Once upon", "Once upon a", "Once upon a time"][Math.min(3, Math.floor(t * 0.55))] + " …" });
  op(B, show("again-0.1", "count-0.3")); bt.forEach((g, i) => op(g, i < 4 ? 1 : go(`again:every+${((i - 4) * 1 + 0.3).toFixed(1)}`))); br.forEach((g, r) => { op(g, go(`again:every+${(r * 1).toFixed(1)}`)); g.c.forEach((e, i) => op(e, clamp((t - at("again:every") - r) * 9 - i))); });
  op(C, show("count-0.1", "keep-0.3")); const rn = line("count:reads-0.2", 4) * N; tri.forEach((e, i) => e && op(e, clamp(rn - Math.floor(i / N)))); const kp = go("keep-0.1");
  op(D, show("keep-0.1", "test-0.3")); dt.forEach((g, i) => { op(g, 1); op(g.k, go(`keep:key+${(i * 0.1 - 0.3).toFixed(1)}`.replace("+-", "-"))); op(g.v, go(`keep:value+${(i * 0.1 - 0.3).toFixed(1)}`.replace("+-", "-"))); }); op(ds, go("name-0.1")); op(dn, go("name:new-0.3")); da.forEach((e, i) => op(e, go("name:looks-0.2") * (0.5 + 0.5 * Math.sin(t * 5 + i))));
  op(E, show("test-0.1", "room-0.3")); er.forEach((g, i) => { const k2 = line(["test:@MA@-0.4", "test:@MB@-0.4"][i], 1.2), w = 660 * g.v / TA * k2; g.b.to(w); set(g.n, { x: 140 + w, y: g.y + 112, text: (g.v * k2).toFixed(g.v < 10 ? 1 : 0) + " s", o: k2 > 0 ? 1 : 0 }); });
  op(F, show("room-0.1", "prompt-0.3")); fk.forEach((e, i) => op(e, clamp((t - at("room")) * 17 - i)));
  op(H, show("prompt-0.1", "price-0.3")); hb.forEach((g, i) => { op(g, i ? go(`prompt:begin+${(i * 0.5 - 0.4).toFixed(1)}`) : 1); op(g.t, go("prompt:keep-0.2")); });
  op(I, show("price-0.1", "quiz-0.4")); pc.forEach((g, i) => { op(g, clamp((t - at("price") - 0.2) * 5 - i)); put(g, 155 + i * 94, 320 + 6 * Math.sin(t * 3 + i)); }); op(pr[1], go("price:already-0.2")); op(pt, go("price:tenth-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); const an = go("answer"); op(q2, 1 - 0.5 * an); op(qk, an); op(qx, an);
  if (t > at("end-0.3")) { op(D, go("end-0.2")); dt.forEach((g) => { op(g.k, 1); op(g.v, 1); }); op(ds, 1); op(dn, 1); }
});""".replace("@TA@", str(TA)).replace("@TB@", str(TB)).replace("@MA@", WA).replace("@MB@", WB))
