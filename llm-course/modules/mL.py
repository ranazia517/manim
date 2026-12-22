"""Module L, Thinking before answering: words and pictures of its four lessons."""
from kit2 import *

COT = "Wei et al., Chain-of-Thought Prompting Elicits Reasoning in Large Language Models, PaLM on GSM8K from 17.9% to 56.9% (2022): https://arxiv.org/abs/2201.11903"
NA, NB, CT, W = 25, 37, "[['2 + 3 = ?', 60], ['bat + ball = $1.10, bat = ball + $1', 993]]", ["sixty", "thousand", "thousand"]  # our test
R1 = "DeepSeek-AI, DeepSeek-R1 (2025): https://arxiv.org/abs/2501.12948"

script("L1-step-by-step", title="Step by step", yt="Why \"Think Step by Step\" Works on AI | ABC of LLMs L1",
 about="Ask a language model for a hard sum in one go, and it often gets it wrong. Let it write out the steps, and it often gets it right. See a real test on a small open model, and the simple reason why paper helps a machine, too.",
 learn=["Why one big jump is hard for a model", "What chain of thought means", "How much it helped in a real test", "How to ask for steps yourself"],
 refs=[COT, "Kojima et al., Large Language Models are Zero-Shot Reasoners, let's think step by step (2022): https://arxiv.org/abs/2205.11916", "Our own test: 40 products of two two-digit numbers with the open model Qwen2.5-1.5B-Instruct (8-bit), 25 right in one jump, 37 with steps: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct"],
 tags=["chain of thought", "step by step", "AI reasoning", "prompting"],
 lines=[
 ("open", "Quick! What is forty seven times twenty eight? No paper. Hard, isn't it? It is hard for a language model, too.", .9, "Quick!"),
 ("one", "A model writes one token at a time. And for each token it gets the same small amount of work. If the first token must already be the answer, it has to jump.", 1.1, "One big jump"),
 ("steps", "Now give it paper. Forty seven times twenty is nine hundred and forty. Forty seven times eight is three hundred and seventy six. Together, one thousand three hundred and sixteen.", 1.1, "Give it paper"),
 ("why", "Why does this help? Everything it writes, it can read again. The page becomes its memory, and one hard jump becomes a few easy steps.", 1.1),
 ("test", "We tried it with a small open model, on forty sums like this one. In one jump, twenty five were right. Step by step, thirty seven.", 1.2, "Our test"),
 ("name", "This is called chain of thought. In twenty twenty two, researchers showed it to a very large model, with school maths problems. It went from eighteen percent right to fifty seven.", 1.1, "Chain of thought"),
 ("use", "You can use it today. Ask for the steps first, and the answer last. Not the other way round.", 1, "How to ask"),
 ("both", "It helps with puzzles, plans and sums. For a simple fact, like the capital of France, it helps very little.", 1),
 ("quiz", "Your turn. You ask, answer yes or no, then explain. What is wrong with this order?", 4.5, "Your turn"),
 ("answer", "The answer comes before the thinking. So the steps can no longer help it.", 1),
 ("end", "Steps first, answer last. Paper helps machines, too.", 1)])

script("L2-thinking-tokens", title="Thinking tokens", yt="What Is an AI Doing When It Says \"Thinking...\"? | ABC of LLMs L2",
 about="Some models now write a long page of notes to themselves before they answer you. Those notes are thinking tokens. See how many a real open model used for an easy and for a harder question, and what more time can buy.",
 learn=["What thinking tokens are", "How models learned to write them", "What more thinking bought on a hard maths exam", "Why more is not always better"],
 refs=["OpenAI, Learning to reason with LLMs, AIME 2024 from 12% to 74% (September 2024): https://openai.com/index/learning-to-reason-with-llms/", R1, "Chen et al., Do NOT Think That Much for 2+3=? (2024): https://arxiv.org/abs/2412.21187",
       "Our own test: 60 and 993 thinking tokens by the open model DeepSeek-R1-Distill-Qwen-1.5B (8-bit): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B"],
 tags=["thinking tokens", "reasoning models", "OpenAI o1", "DeepSeek R1"],
 lines=[
 ("open", "You ask a hard question. The screen says, thinking. For ten seconds, for a minute. What is going on in there?", .9, "Thinking …"),
 ("notes", "It is writing. A page of notes to itself, one token after another, just like any other text. These are called thinking tokens.", 1, "Notes to itself"),
 ("inside", "In the notes, it makes a plan. It tries an idea. It writes, wait, that is wrong, and starts again. Then, below the notes, comes the answer for you.", 1.1),
 ("learn", "Nobody wrote these notes for it. It learned the habit by practising on problems with answers that can be checked, as in the last module.", 1),
 ("count", "We asked a small open model. For two plus three, it wrote sixty thinking tokens. Then a puzzle. A bat and a ball cost one dollar ten, and the bat costs one dollar more than the ball. How much is the ball? For that, it wrote about a thousand. And it got it right. Five cents.", 1.2, "Our test"),
 ("exam", "And it can pay. On a hard maths exam in twenty twenty four, OpenAI's usual model solved twelve percent. Its first thinking model solved seventy four.", 1.1, "What it buys"),
 ("over", "But more is not always better. Researchers found thinking models that wrote pages, only to add two and three.", 1, "Too much"),
 ("hide", "You may not see all of it. Many apps fold the notes away, or show you only a short summary.", 1),
 ("quiz", "Your turn. Where does a model do its thinking, if it does not write any notes?", 4.5, "Your turn"),
 ("answer", "Only inside its layers, a fixed amount for each token. Notes are how it gets more time.", 1),
 ("end", "Thinking tokens are time, written down.", 1)])

script("L3-when-to-use-a-thinking-model", title="When to use a thinking model", yt="Fast or Thinking Mode? How to Choose | ABC of LLMs L3",
 about="Most AI tools now let you choose between a quick answer and a long think. Here is a simple way to choose, with real prices from December 2026 and a short sorting game.",
 learn=["Which jobs gain from thinking", "Why thinking takes longer and costs more", "What the effort setting does", "A simple rule for choosing"],
 refs=["Google, Gemini API pricing, output price including thinking tokens, seen 22 December 2026: https://ai.google.dev/gemini-api/docs/pricing", "OpenAI, models and reasoning effort, seen 22 December 2026: https://developers.openai.com/api/docs/models",
       "Anthropic, pricing, seen 22 December 2026: https://platform.claude.com/docs/en/about-claude/pricing", "DeepSeek, models and pricing, thinking and non-thinking modes, seen 22 December 2026: https://api-docs.deepseek.com/quick_start/pricing"],
 tags=["thinking mode", "reasoning effort", "AI cost", "how to choose an AI model"],
 lines=[
 ("open", "Would you call a professor to ask what day it is? Then do not use a slow, thinking model for everything.", .9, "Fast or thinking?"),
 ("two", "Many tools now have two speeds. Fast, which answers at once. And thinking, which writes notes first.", .9),
 ("fast", "Fast is right for easy work. Fix my spelling. Translate this. Make it shorter. What is the word for this?", 1, "Use fast"),
 ("slow", "Thinking is right when there are many steps, and one mistake spoils it all. Hard maths. A bug in a program. A plan with many rules.", 1.1, "Use thinking"),
 ("cost", "Thinking is not free. You wait longer. And if you pay by the token, the notes are counted as well, even when you do not see them.", 1.1, "The price"),
 ("sum", "Say that a million tokens cost ten dollars. A plain answer of two hundred tokens costs a fifth of a cent. Add four thousand tokens of notes, and it is four cents. Twenty one times as much.", 1.2),
 ("dial", "Between the two there is often a dial, called effort. Low, medium, high. In December twenty twenty six, OpenAI, Google and Anthropic all have one for programmers. And some apps turn it for you.", 1.1, "The effort dial"),
 ("rule", "A simple rule. Start with fast. If the answer is wrong or shallow, turn up the thinking.", 1.1, "A simple rule"),
 ("quiz", "Your turn. Plan seven dinners, no nuts, one fish, under fifty dollars. Fast, or thinking?", 4.5, "Your turn"),
 ("answer", "Thinking. There are many rules, and they all have to fit together.", 1),
 ("end", "Easy job, fast. Many steps, thinking.", 1)])

script("L4-can-you-trust-the-shown-thinking", title="Can you trust the shown thinking?", yt="Is the AI Showing Its Real Thoughts? | ABC of LLMs L4",
 about="A model shows you its reasoning. Is that really how it got the answer? Researchers looked inside, and they also set small traps. The honest answer is: often, not completely.",
 learn=["Why written steps are not a recording", "What researchers saw when a model added 36 and 59", "How often models admitted using a hint", "What to check instead"],
 refs=["Anthropic, Tracing the thoughts of a large language model, 36 + 59 (March 2025): https://www.anthropic.com/research/tracing-thoughts-language-model", "Chen et al., Reasoning Models Don't Always Say What They Think, 25% and 39% (2025): https://arxiv.org/abs/2505.05410",
       "Baker et al., Monitoring Reasoning Models for Misbehavior (2025): https://arxiv.org/abs/2503.11926"],
 tags=["chain of thought faithfulness", "AI safety", "interpretability", "AI trust"],
 lines=[
 ("open", "A model shows you its steps. They look neat. But is this really how it found the answer?", .9, "Is it true?"),
 ("sum", "Researchers at Anthropic looked inside a model while it added thirty six and fifty nine.", .8, "A look inside"),
 ("paths", "They saw two paths at work. One guessed the rough size, about ninety. The other worked out only the last digit, a five. Together, ninety five.", 1.1),
 ("said", "Then they asked it, how did you do that? It said, I added six and nine, and carried the one. That is the way in school books. But it is not what happened inside.", 1.2),
 ("hint", "In another study, they slipped a hint into a question. The answer is C. Often, the models then changed their answer to C.", 1, "The hidden hint"),
 ("rate", "But did their notes mention the hint? One model did so in twenty five of a hundred cases. The other in thirty nine. The rest of the time, they gave some other reason.", 1.2),
 ("use", "So are the notes useless? No. They still make answers better, and they often show mistakes and bad plans. They are a clue. They are not a proof.", 1.1, "A clue, not proof"),
 ("check", "So check the result, not the story. Do the sum again. Open the source. Run the program.", 1, "What to do"),
 ("quiz", "Your turn. The steps look perfect, and the model sounds sure. Is the answer right?", 4.5, "Your turn"),
 ("answer", "You do not know yet. Good steps are a good sign. Only a check can tell you.", 1),
 ("end", "Read the steps. Then check the answer.", 1)])

STAIR = r"""
const stairs = (p) => { const g = G(p); add("path", { d: "M95 900H330V750H530V600H730V450H1025V960H95Z", fill: SOFT, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, g); return g; }, stp = [[190, 805], [430, 655], [630, 505], [880, 355]], climb = (g, k, s = 0.85) => { const i = Math.min(2, Math.floor(k * 3)), f = clamp(k * 3 - i), [a, b] = [stp[i], stp[i + 1]]; put(g, mix(a[0], b[0], f), mix(a[1], b[1], f) - 70 * Math.sin(Math.PI * f), s); };
"""
# ---------------------------------------------------------------- L1
page("L1-step-by-step", "Step by step", "one-0.3",
 d(330,"say","one token, one small amount of work","one:each-0.3","steps-0.3") + d(330,"say","the same sum,<br>with paper","steps","why-0.3") + d(330,"say","it can read what it has written","why:read-0.4","test-0.3")
 + d(300,"mid q","A small open model,<br>40 sums","test","name-0.3") + d(330,"say red","chain of thought","name","use-0.3") + d(450,"mid q","Google, PaLM 540B, school maths, 2022","name:twenty-0.3","use-0.3")
 + d(330,"say","steps first,<br>answer last","use:steps-0.3","both-0.3") + d(330,"say","Good for some jobs","both","quiz-0.4"),
 [(400,"say","“Yes or no? Then explain.”")], [(660,"say red","the answer comes too early","answer")],
 "Steps first, answer last. Paper helps machines, too.", "L2 Thinking tokens", KIT2 + STAIR + r"""
const A = G(), ab = put(bot(A), 560, 690, 2), aq = bubble(260, 110, 600, 220, A, "l", BLUE, BLUE); T(560, 258, "47 × 28 = ?", "xl on", A); const ad = put(dial(A), 940, 480, 1.7);
const B = G(), g1 = add("path", { d: "M95 900H330V960H95ZM880 380H1025V960H880Z", fill: SOFT, stroke: INK, "stroke-width": 7 }, B), jb = put(bot(B), 200, 800, 0.85), arc = ln("M230 660Q480 120 900 330", GOLD, 10, B, { "stroke-dasharray": "24 20" }), goal = put(tile(210, 100, "1,316", RED, B, "lg on"), 920, 200), tk = [0, 1, 2, 3, 4, 5].map((i) => { const g = put(G(B), 160 + i * 160, 130); box(-60, -45, 120, 90, i === 0 ? RED : BLUE, g, { rx: 12 }); T(0, 17, ["?", "…", "…", "…", "…", "…"][i], "on", g); g.w = box(-30, 60, 60, 60, GOLD, g, { rx: 8 }); return g; }), twt = T(560, 320, "the same work for each token", "sm q", B);
const C = G(); sheet(110, 130, 760, 640, C); const cs = ["47 × 20 = 940", "47 × 8 = 376", "940 + 376 = 1,316"], ct = para(170, 280, cs, "lg bare", C, "start", 170), cb = put(bot(C), 900, 830, 1.2), ck = tick(780, 595, C, GREEN, 1.8);
const D = G(); stairs(D); const db = put(bot(D), 190, 805, 0.85), dl = ["940", "376", "1,316"].map((s, i) => T([430, 630, 880][i], [860, 860, 860][i], s, "lg", D));
const E = G(), RT = [@NA@, @NB@], gr = RT.map((n, r) => { const g = G(E), y = 170 + r * 430; T(110, y - 20, ["one jump", "step by step"][r], r ? "red" : "", g, "start"); g.ds = Array.from({ length: 40 }, (_, i) => { const [x, yy] = cell(i, 10, 140, y + 50, 72, 72); return dot(x, yy, 27, PALE, g); }); g.n = T(1000, y + 180, "", "xl" + (r ? " red" : ""), g, "end"); g.m = T(1000, y + 245, "of 40", "sm q", g, "end"); return g; });
const F = G(), P = plane({ x: [0, 1], y: [0, 100], box: [190, 130, 800, 700], step: [0, 25], parent: F }); [0, 25, 50, 75, 100].forEach((v) => T(170, P.Y(v) + 16, v + "%", "sm q", F, "end")); const f1 = box(300, 0, 200, 0, INK, F, { rx: 8 }), f2 = box(680, 0, 200, 0, RED, F, { rx: 8 }), n1 = T(400, 0, "18%", "", F), n2 = T(780, 0, "57%", "red", F); T(400, 900, "answer only", "", F); T(780, 900, "with steps", "", F);
const H = G(), ord = (x, a, b, good) => { const g = G(H); sheet(x, 200, 430, 520, g); a.forEach((s, i) => { const Y = 240 + (b ? (i === 0 ? 0 : 130 + (i - 1) * 110) : i * 110); }); return g; }, h1 = put(G(H), 325, 0), h2 = put(G(H), 805, 0); sheet(-210, 190, 420, 540, h1); sheet(-210, 190, 420, 540, h2); [0, 1, 2].forEach((i) => { put(tile(340, 90, "step " + (i + 1), BLUE, h1), 0, 270 + i * 110); put(tile(340, 90, "step " + (i + 1), BLUE, h2), 0, 420 + i * 110); }); put(tile(340, 110, "answer", RED, h1), 0, 640); put(tile(340, 110, "answer", RED, h2), 0, 280); tick(0, 810, h1, GREEN, 2); cross(0, 810, h2, RED, 1.6);
const I = G(), jl = [["puzzles", 1], ["plans", 1], ["sums", 1], ["capital of France?", 0]].map(([s, y], i) => { const g = put(G(I), 0, 230 + i * 180); put(tile(600, 130, s, y ? BLUE : INK, g, "lg on"), 430, 0); y ? tick(870, 0, g, GREEN, 2) : T(870, 20, "little help", "sm q", g); return g; });
const Q = G(); sheet(170, 140, 780, 640, Q); const qy = put(tile(260, 130, "Yes.", RED, Q, "lg on"), 350, 260), ql = G(Q); T(230, 420, "Because …", "bare", ql, "start"); ln("M230 490H880M230 570H880M230 650H600", GREY, 18, ql); const qa = G(Q); add("path", { d: "M900 640C1060 560 1060 300 900 270", fill: NIL, stroke: GOLD, "stroke-width": 14 }, qa); add("path", { d: "M900 240L860 270L905 305Z", fill: GOLD }, qa); cross(1015, 460, qa, RED, 1.6);
const Z = G(); stairs(Z); const zb = put(bot(Z), 190, 805, 0.85), zf = put(tag("answer", RED, Z), 880, 150);
lesson((t) => {
  op(A, show(0.1, "one-0.3")); ab.look(Math.sin(t * 5), -0.5, t); ad.turn(t * 90);
  op(B, show("one-0.1", "steps-0.3")); const w = go("one:if-0.3"); tk.forEach((g, i) => { op(g, (1 - w) * go(`one+${i * 0.3}`)); g.w.style.opacity = go("one:same-0.2"); }); op(twt, (1 - w) * go("one:same-0.2")); [g1, jb, goal].forEach((g) => op(g, w)); op(arc, go("one:jump-0.8")); arc.setAttribute("stroke-dashoffset", (-t * 40).toFixed(1)); const j = go("one:jump-0.3", 0.9); put(jb, mix(200, 560, j), 800 - 420 * Math.sin(Math.PI * 0.62 * j) * j, 0.85, 20 * j); jb.look(0.6, -0.6, t);
  op(C, show("steps-0.1", "why-0.3")); ["steps:forty-0.2", "steps:forty#3-0.2", "steps:together-0.2"].forEach((m, i) => { const s = cs[i]; set(ct[i], { text: s.slice(0, Math.floor(s.length * line(m, [2.2, 2.4, 2.2][i]))) }); }); op(ck, go("steps.end-0.3")); cb.look(-0.7, -0.4, t);
  op(D, show("why-0.1", "test-0.3")); climb(db, line("why:hard-0.6", 3)); dl.forEach((e, i) => op(e, clamp((t - at("why:hard") + 0.6 - (i + 1) * 0.9) * 3))); db.look(0.4, 0.3, t);
  op(E, show("test-0.1", "name-0.3")); gr.forEach((g, r) => { const k = line(r ? "test:step-0.2" : "test:jump-0.6", 1.2), n = Math.floor(RT[r] * k); g.ds.forEach((e, i) => e.setAttribute("fill", i < n ? (r ? RED : INK) : PALE)); set(g.n, { text: String(n), o: k > 0 ? 1 : 0 }); op(g.m, k > 0 ? 1 : 0); });
  op(F, show("name-0.1", "use-0.3")); const k1 = go("name:eighteen-0.5", 0.7), k2 = go("name:fifty-0.7", 1.1), bar = (e, n, v) => { set(e, { y: P.Y(v), height: P.Y(0) - P.Y(v) }); set(n, { y: P.Y(v) - 24 }); }; bar(f1, n1, 17.9 * k1); bar(f2, n2, 56.9 * k2); op(n1, k1); op(n2, k2);
  op(H, show("use-0.1", "both-0.3")); op(h1, 0.25 + 0.75 * go("use:steps-0.4")); op(h2, go("use:not-0.2"));
  op(I, show("both-0.1", "quiz-0.4")); jl.forEach((g, i) => op(g, i ? go(["", "both:plans-0.2", "both:sums-0.2", "both:simple-0.2"][i]) : 1));
  op(Q, show("quiz-0.1", "end-0.4")); op(ql, 0.15 + 0.85 * go("quiz:explain-0.3")); op(qa, go("answer:no-0.3")); put(qy, 350, 260, 1 + 0.06 * Math.sin(t * 3));
  op(Z, go("end-0.2")); climb(zb, line("end", 1.6)); op(zf, go("end:answer-0.2"));
});""".replace("@NA@", str(NA)).replace("@NB@", str(NB)))

# ---------------------------------------------------------------- L2
page("L2-thinking-tokens", "Thinking tokens", "notes-0.3",
 d(330,"say","notes to itself","notes:notes-0.2","learn-0.3") + d(440,"say red","thinking tokens","notes:thinking-0.2","learn-0.3") + d(330,"say","learned by practice","learn","count-0.3")
 + d(300,"mid q","DeepSeek-R1-Distill-Qwen-1.5B, a small open model","count","exam-0.3") + d(300,"mid q","AIME 2024, a hard maths exam","exam","over-0.3") + d(480,"say","one try for each question","exam:usual-0.3","over-0.3")
 + d(330,"say","More is not always better","over","hide-0.3") + d(330,"say","You may see only a summary","hide","quiz-0.4"),
 [(400,"say","No notes. Where does"), (490,"say","it think?")], [(660,"say red","only in its layers","answer")],
 "Thinking tokens are time, written down.", "L3 When to use a thinking model", KIT2 + r"""
const A = G(), ab = put(bot(A), 560, 660, 2.2), aw = bubble(180, 130, 640, 150, A, "l"), at1 = T(400, 228, "Thinking", "lg bare", A), dts = [0, 1, 2].map((i) => dot(590 + i * 55, 212, 15, GOLD, A)), ad = put(dial(A), 940, 210, 2);
const NT = ["Plan: try some numbers.", "3 × 7 = 21. Too small.", "3 × 9 = 26 …", "Wait, that is wrong.", "3 × 9 = 27. Yes!"], B = G(); sheet(110, 90, 900, 520, B, "#f4e3b8"); T(150, 165, "notes", "sm bare q", B, "start"); const nt = para(160, 250, NT, "bare", B, "start", 78); nt[3].setAttribute("class", "bare red"); const an = G(B); bubble(330, 690, 620, 140, an, "l", BLUE, BLUE); T(640, 780, "The answer is 9.", "lg on", an); const nb = put(bot(B), 200, 830, 1.05);
const D = G(), dr = [0, 1, 2, 3].map((i) => { const g = G(D), y = 210 + i * 180; put(tile(330, 110, ["6x + 4 = 40", "12 × 15", "91 is prime?", "area = ?"][i], INK, g), 290, y); ln(`M480 ${y}C560 ${y - 50} 640 ${y + 50} 740 ${y}`, i % 3 ? GREY : RED, i % 3 ? 7 : 20, g); g.k = G(g); i % 3 ? cross(830, y, g.k, RED, 1.2) : tick(830, y, g.k, GREEN, 1.5); return g; });
const E = G(), CT = @CT@, mx = Math.max(...CT.map((c) => c[1])), er = CT.map(([s, n], i) => { const g = G(E), y = 170 + i * 270; T(110, y, s, "", g, "start"); g.b = hbar(110, y + 35, 90, i ? RED : BLUE, g); g.n = T(0, y + 100, "", "lg", g, "start"); g.v = n; return g; });
const F = G(), P = plane({ x: [0, 1], y: [0, 100], box: [190, 130, 800, 700], step: [0, 25], parent: F }); [0, 25, 50, 75, 100].forEach((v) => T(170, P.Y(v) + 16, v + "%", "sm q", F, "end")); const f1 = box(300, 0, 200, 0, INK, F, { rx: 8 }), f2 = box(680, 0, 200, 0, RED, F, { rx: 8 }), n1 = T(400, 0, "12%", "", F), n2 = T(780, 0, "74%", "red", F); T(400, 900, "GPT-4o", "", F); T(780, 900, "o1 (thinking)", "", F);
const O = G(), oq = put(tile(420, 150, "2 + 3 = ?", BLUE, O, "lg on"), 330, 190), op1 = Array.from({ length: 21 }, (_, i) => { const [x, y] = cell(i, 7, 170, 440, 130, 190); return put(doc(105, 150, O, ["#f4e3b8", CREAM][i % 2], 5), x, y, 1, (i * 37) % 11 - 5); }), oa = put(tile(170, 150, "5", RED, O, "lg on"), 860, 190);
const H = G(), hp = G(H), hs = doc(700, 560, hp, "#f4e3b8", 7); put(hs, 560, 420); const hf = G(H); box(190, 120, 740, 620, INK, hf, { rx: 24 }); T(560, 400, "Thought for 40 seconds", "on", hf); ln("M530 480L560 510L590 480", GOLD, 12, hf); const hu = G(H); box(190, 790, 740, 130, CREAM, hu, { rx: 24, stroke: INK, "stroke-width": 5 }); T(560, 873, "I compared three routes.", "bare", hu);
const Q = G(), qb = put(bot(Q), 270, 520, 1.7), ql = Array.from({ length: 9 }, (_, i) => box(560, 170 + i * 74, 400, 52, i % 2 ? BLUE : INK, Q, { rx: 12 })), qd = dot(760, 0, 26, GOLD, Q), qt = T(760, 910, "its layers", "", Q);
const Z = G(), zp = Array.from({ length: 6 }, (_, i) => put(doc(330, 430, Z, i % 2 ? CREAM : "#f4e3b8", 7), 380 + i * 12, 480 - i * 12)), zd = put(dial(Z), 830, 480, 4);
lesson((t) => {
  op(A, show(0.1, "notes-0.3")); dts.forEach((e, i) => set(e, { cy: 212 - 16 * Math.max(0, Math.sin(t * 5 - i * 0.9)) })); ad.turn(t * 60); ab.look(0.5 * Math.sin(t), -0.7, t);
  op(B, show("notes-0.1", "learn-0.3")); nb.look(0.6, -0.8, t); const c0 = count(NT.slice(0, 2)), c1 = count(NT.slice(0, 3)), tot = count(NT); typed(nt, NT, t < at("inside:tries-0.3") ? c0 * line("notes:page-0.3", 6) * 0.6 : t < at("inside:writes-0.3") ? mix(c0 * 0.6, c1, line("inside:tries-0.3", 1.4)) : mix(c1, tot, line("inside:writes-0.3", 3))); op(an, go("inside:answer-0.4"));
  op(D, show("learn-0.1", "count-0.3")); dr.forEach((g, i) => { op(g, i ? go(`learn+${i * 0.6}`) : 1); op(g.k, go("learn:checked-0.4")); });
  op(E, show("count-0.1", "exam-0.3")); er.forEach((g, i) => { const k = line(["count:@W0@", "count:@W1@", "count:@W2@"][i] + "-0.5", 1.1); g.b.to(mix(0, 14 + 700 * g.v / mx, k)); set(g.n, { x: 140 + 14 + 700 * g.v / mx * k, text: Math.round(g.v * k).toLocaleString("en"), o: k > 0 ? 1 : 0 }); });
  op(F, show("exam-0.1", "over-0.3")); const k1 = go("exam:twelve-0.5", 0.7), k2 = go("exam:seventy-0.8", 1.2), bar = (e, n, v) => { set(e, { y: P.Y(v), height: P.Y(0) - P.Y(v) }); set(n, { y: P.Y(v) - 24 }); }; bar(f1, n1, 12 * k1); bar(f2, n2, 74 * k2); op(n1, k1); op(n2, k2);
  op(O, show("over-0.1", "hide-0.3")); op1.forEach((g, i) => op(g, clamp((t - at("over:wrote")) * 11 - i))); op(oa, go("over.end-0.4"));
  op(H, show("hide-0.1", "quiz-0.4")); op(hf, go("hide:fold-0.3")); op(hu, go("hide:short-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); set(qd, { cy: 170 + ((t * 260) % 640) }); qb.look(0.6, 0.2, t); op(qt, go("answer:layers-0.3")); 
  op(Z, go("end-0.2")); zd.turn(t * 60); zp.forEach((g, i) => op(g, go(`end+${(i * 0.25).toFixed(2)}`)));
});""".replace("@CT@", CT).replace("@W0@", W[0]).replace("@W1@", W[1]).replace("@W2@", W[2]))

# ---------------------------------------------------------------- L3
page("L3-when-to-use-a-thinking-model", "When to use a thinking model", "two-0.3",
 d(330,"say","two speeds","two","fast-0.3") + d(330,"say","fast: easy work","fast","slow-0.3") + d(330,"say red","thinking: many steps","slow","cost-0.3") + d(330,"say","longer wait,<br>more tokens","cost:longer-0.3","sum-0.3")
 + d(300,"mid q","example price: $10 for a million tokens","sum","dial-0.3") + d(560,"eq red","21 times","sum:twenty-0.2","dial-0.3") + d(330,"say","effort","dial:called-0.2","rule-0.3") + d(450,"mid q","seen 22 December 2026:<br>OpenAI, Google, Anthropic","dial:december-0.2","rule-0.3")
 + d(330,"say","Start fast.<br>Then turn it up.","rule:start-0.2","quiz-0.4"),
 [(400,"say","Fast, or thinking?")], [(640,"eq red","thinking","answer")],
 "Easy job, fast. Many steps, thinking.", "L4 Can you trust the shown thinking?", KIT2 + r"""
const A = G(), am = put(man(BLUE, A), 230, 780, 1.1), aq = bubble(130, 380, 520, 140, A, "l", BLUE, BLUE); T(390, 470, "What day is it?", "lg on", A); const pf = G(A); put(man(INK, pf), 850, 700, 1.7); ln("M770 600H930", CREAM, 0, pf); dot(822, 600, 30, NIL, pf, { stroke: GOLD, "stroke-width": 8 }); dot(880, 600, 30, NIL, pf, { stroke: GOLD, "stroke-width": 8 }); add("path", { d: "M740 520L850 460L960 520L850 575Z", fill: INK, stroke: CREAM, "stroke-width": 5 }, pf); T(850, 960, "a professor", "sm q", A);
const B = G(), b1 = G(B), b2 = G(B); put(bot(b1, BLUE), 300, 440, 1.25); put(bot(b2, RED), 800, 440, 1.25); T(300, 730, "fast", "xl", b1); T(800, 730, "thinking", "xl red", b2); const lnz = [0, 1, 2].map((i) => ln(`M${110} ${380 + i * 60}H${150}`, BLUE, 10, b1)), nts = [0, 1, 2].map((i) => put(doc(110, 140, b2, "#f4e3b8", 4), 660 + i * 130, 150));
const mk = (p, arr, c) => arr.map((s, i) => { const g = put(G(p), 0, 190 + i * 185); box(110, -68, 900, 136, c, g, { rx: 26 }); T(160, 22, s, "lg on", g, "start"); return g; });
const C = G(), cl = mk(C, ["Fix my spelling.", "Translate this.", "Make it shorter.", "What is the word for …?"], BLUE);
const D = G(), dl = mk(D, ["Hard maths", "A bug in a program", "A plan with many rules"], RED);
const E = G(), rw = [["fast", BLUE, 90], ["thinking", RED, 800]].map(([s, c, w], i) => { const g = G(E), y = 200 + i * 320; T(110, y, s, "lg" + (i ? " red" : ""), g, "start"); g.b = hbar(110, y + 40, 100, c, g); g.w = w; return g; }), ec = Array.from({ length: 8 }, (_, i) => put(coin(E, 40), 160 + i * 110, 840)), et = T(560, 960, "every token counts, shown or not", "sm q", E);
const S = G(), s1 = G(S), s2 = G(S), sb1 = box(110, 230, 40, 110, BLUE, s1, { rx: 6 }), sb2 = hbar(110, 580, 110, RED, s2), sb3 = box(110, 580, 40, 110, BLUE, s2, { rx: 6 }); T(110, 190, "answer: 200 tokens", "", s1, "start"); T(1000, 310, "0.2 cents", "lg", s1, "end"); T(110, 540, "notes + answer: 4,200 tokens", "", s2, "start"); const s4 = T(1000, 790, "4.2 cents", "lg red", s2, "end");
const F = G(), DG = put(G(F), 560, 520); dot(0, 0, 250, CREAM, DG, { stroke: INK, "stroke-width": 14 }); [["low", -60], ["medium", 0], ["high", 60]].forEach(([s, a]) => { const r = a * Math.PI / 180; ln(`M${225 * Math.sin(r)} ${-225 * Math.cos(r)}L${265 * Math.sin(r)} ${-265 * Math.cos(r)}`, INK, 14, DG); T(355 * Math.sin(r), -320 * Math.cos(r) + (a ? 10 : 0), s, "", DG); }); const hd = G(DG); ln("M0 40V-185", RED, 22, hd); dot(0, 0, 38, INK, DG); T(560, 900, "effort", "lg", F);
const R1 = G(), r1 = put(tile(330, 150, "fast", BLUE, R1, "lg on"), 300, 250), r2 = put(tile(400, 150, "good answer?", CREAM, R1, "bare", { stroke: INK, "stroke-width": 6 }), 300, 520), r3 = put(tag("done", GREEN, R1, "on", 120), 300, 800), r4 = put(tile(340, 150, "thinking", RED, R1, "lg on"), 840, 520); [[300, 335, 300, 430], [300, 605, 300, 725], [510, 520, 655, 520]].forEach((v) => add("path", { fill: GOLD, d: arrow(...v, 18) }, R1)); T(585, 480, "no", "", R1); T(350, 675, "yes", "", R1, "start");
const Q = G(); sheet(150, 130, 820, 720, Q); const qi = ["7 dinners", "no nuts", "1 fish", "under $50"].map((s, i) => { const g = G(Q); T(300, 270 + i * 160, s, "lg bare", g, "start"); dot(225, 252 + i * 160, 24, [BLUE, RED, GREEN, GOLD][i], g); return g; }), qr = G(Q); ln("M880 250C960 300 960 370 880 410M880 420C960 470 960 540 880 570M880 580C960 630 960 700 880 730", GOLD, 12, qr);
const Z = G(), z1 = put(tile(420, 420, "", BLUE, Z), 310, 480), z2 = put(tile(420, 420, "", RED, Z), 800, 480); T(0, -80, "easy job", "on", z1); T(0, 40, "fast", "lg on", z1); T(0, -80, "many steps", "on", z2); T(0, 40, "thinking", "lg on", z2);
lesson((t) => {
  op(A, show(0.1, "two-0.3")); put(am, 230, 780 + 5 * Math.sin(t * 2.5), 1.1); op(pf, 0.35 + 0.65 * go("open:professor-0.3"));
  op(B, show("two-0.1", "fast-0.3")); op(b1, 0.3 + 0.7 * go("two:fast-0.3")); op(b2, 0.3 + 0.7 * go("two:thinking-0.3")); nts.forEach((g, i) => op(g, go(`two:notes+${(i * 0.3 - 0.3).toFixed(1)}`.replace("+-", "-")))); lnz.forEach((e, i) => { const k = (t * 2 + i * 0.3) % 1; e.setAttribute("d", `M${150 - 50 * k} ${380 + i * 60}H${165}`); });
  op(C, show("fast-0.1", "slow-0.3")); cl.forEach((g, i) => op(g, go(["fast:fix-0.2", "fast:translate-0.2", "fast:make-0.2", "fast:what-0.2"][i]) * 0.85 + 0.15));
  op(D, show("slow-0.1", "cost-0.3")); dl.forEach((g, i) => op(g, go(["slow:hard-0.2", "slow:bug-0.3", "slow:plan-0.3"][i]) * 0.85 + 0.15));
  op(E, show("cost-0.1", "sum-0.3")); rw.forEach((g) => { g.b.to(Math.min(g.w, 200 * Math.max(0, t - at("cost") - 0.3))); }); ec.forEach((g, i) => { op(g, clamp((t - at("cost:pay")) * 3 - i)); put(g, 160 + i * 110, 840 + 6 * Math.sin(t * 3 + i)); }); op(et, go("cost:notes-0.3"));
  op(S, show("sum-0.1", "dial-0.3")); op(s1, 0.2 + 0.8 * go("sum:plain-0.3")); op(s2, 0.2 + 0.8 * go("sum:add-0.3")); sb2.to(mix(40, 840, go("sum:four-0.2", 1.2))); op(s4, go("sum:four#2-0.3"));
  op(F, show("dial-0.1", "rule-0.3")); put(hd, 0, 0, 1, track(-60, ["dial:low-0.3", 0.3, -60], ["dial:medium-0.2", 0.4, 0], ["dial:high-0.2", 0.4, 60], ["dial:turn-0.4", 0.7, 0]) + 2 * Math.sin(t * 3));
  op(R1, show("rule-0.1", "quiz-0.4")); op(r1, 1); op(r2, 0.3 + 0.7 * go("rule:if-0.3")); op(r3, 0.3 + 0.7 * go("rule:if")); op(r4, 0.3 + 0.7 * go("rule:turn-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); qi.forEach((g, i) => op(g, go(["quiz:seven-0.3", "quiz:no-0.2", "quiz:one-0.2", "quiz:under-0.2"][i]))); op(qr, go("answer:fit-0.4"));
  op(Z, go("end-0.2")); op(z1, 1); op(z2, go("end:many-0.3") * 0.8 + 0.2); put(z1, 310, 480 + 5 * Math.sin(t * 2)); put(z2, 800, 480 - 5 * Math.sin(t * 2));
});""")

# ---------------------------------------------------------------- L4
page("L4-can-you-trust-the-shown-thinking", "Can you trust the shown thinking?", "sum-0.3",
 d(300,"mid q","Anthropic, 2025, inside Claude 3.5 Haiku","sum","hint-0.3") + d(480,"say","two paths at once","paths:two-0.2","said-0.3") + d(480,"say red","the story is not what happened","said:but-0.3","hint-0.3")
 + d(330,"say","a hidden hint","hint","use-0.3") + d(450,"mid q","Did the notes mention it?","rate","use-0.3") + d(330,"say","still useful","use:no-0.2","use:clue-0.3") + d(330,"say","a clue,<br>not a proof","use:clue-0.3","check-0.3") + d(330,"say","Check the result,<br>not the story","check","quiz-0.4"),
 [(400,"say","Perfect steps. So is"), (490,"say","the answer right?")], [(660,"say red","not known until you check","answer")],
 "Read the steps. Then check the answer.", "M1 The context window", KIT2 + r"""
const lens = (p) => { const g = G(p); ln("M95 95L190 190", INK, 34, g); dot(0, 0, 130, "#cfe0ea", g, { "fill-opacity": 0.35, stroke: INK, "stroke-width": 16 }); return g; };
const A = G(); sheet(150, 120, 620, 720, A); const as = ["Step 1", "Step 2", "Step 3", "Step 4"].map((s, i) => { const g = G(A), y = 240 + i * 160; T(210, y, s, "lg bare", g, "start"); ln(`M430 ${y - 15}H710`, GREY, 16, g); tick(840, y - 15, g, GREEN, 1.5); return g; }), aw = T(960, 520, "?", "xl red", A);
const B = G(), bb = put(bot(B), 560, 640, 2.4), bl = lens(B); T(560, 130, "36 + 59 = ?", "xl", B);
const C = G(), c0 = put(tile(420, 130, "36 + 59", INK, C, "lg on"), 560, 140), c1 = G(C), c2 = G(C), c3 = put(tile(260, 150, "95", RED, C, "lg on"), 560, 860); ln("M480 210C300 300 280 340 280 410M280 590C280 700 380 780 430 830", BLUE, 14, c1); const c1t = put(tile(380, 170, "about 90", BLUE, c1, "lg on"), 280, 500); ln("M640 210C820 300 840 340 840 410M840 590C840 700 740 780 690 830", GREEN, 14, c2); put(tile(380, 170, "ends in 5", GREEN, c2, "lg on"), 840, 500); const ha = [dot(0, 0, 20, GOLD, c1), dot(0, 0, 20, GOLD, c2)];
const D = G(), db = put(bot(D), 230, 640, 1.4), dq = bubble(180, 130, 830, 330, D, "l"), ds = ["I added 6 and 9 to get 15,", "wrote the 5, carried the 1,", "and got 95."], dt = para(230, 225, ds, "bare", D, "start", 86), dk = G(D); sheet(480, 560, 530, 330, dk); T(745, 640, "inside:", "bare q", dk); put(tile(230, 110, "about 90", BLUE, dk), 620, 760); put(tile(220, 110, "ends in 5", GREEN, dk), 870, 760); const dx = cross(930, 400, D, RED, 2.2);
const E = G(); sheet(110, 110, 560, 760, E); ln("M170 200H610M170 260H480", GREY, 16, E); const opt = ["A", "B", "C", "D"].map((s, i) => { const g = G(E), y = 380 + i * 120; dot(210, y, 40, CREAM, g, { stroke: INK, "stroke-width": 6 }); T(210, y + 18, s, "bare", g); ln(`M280 ${y}H${[560, 500, 600, 470][i]}`, GREY, 14, g); return g; }), pick = dot(210, 500, 52, NIL, E, { stroke: RED, "stroke-width": 12 }), hn = G(E); box(-150, -90, 300, 180, "#f4e3b8", hn, { stroke: INK, "stroke-width": 5 }); T(0, -10, "The answer", "bare", hn); T(0, 55, "is C.", "bare", hn); const eb = put(bot(E), 860, 700, 1.3);
const F = G(), rr = [["Claude 3.7 Sonnet", 25], ["DeepSeek R1", 39]].map(([s, n], r) => { const g = G(F), y = 110 + r * 460; T(110, y, s, "", g, "start"); g.v = n; g.ds = Array.from({ length: 100 }, (_, i) => { const [x, yy] = cell(i, 20, 125, y + 50, 34, 62); return dot(x, yy, 14, PALE, g); }); g.n = T(1010, y + 170, "", "xl red", g, "end"); T(1010, y + 235, "of 100", "sm q", g, "end"); return g; });
const H = G(); sheet(160, 150, 640, 700, H); ln("M230 260H720M230 340H660M230 420H700M230 580H720M230 660H600M230 740H690", GREY, 18, H); const hr = ln("M230 500H640", RED, 22, H), hl = lens(H), ht = put(tag("clue", GOLD, H, "bare", 100), 900, 260), hp = G(H); put(tag("proof", INK, hp, "on", 100), 900, 420); ln("M810 470L990 370", RED, 12, hp);
const I = G(), ck = [["Do the sum again", "95 − 59 = 36"], ["Open the source", "page 12: yes"], ["Run the program", "all tests pass"]].map(([a, b], i) => { const g = put(G(I), 0, 150 + i * 270); box(110, 0, 900, 220, CREAM, g, { rx: 26, stroke: INK, "stroke-width": 5 }); T(160, 85, a, "lg bare", g, "start"); g.b = T(160, 165, b, "bare q", g, "start"); g.k = tick(910, 110, g, GREEN, 2); return g; });
const Q = G(); sheet(150, 130, 560, 690, Q); [0, 1, 2, 3].forEach((i) => { ln(`M210 ${230 + i * 115}H560`, GREY, 16, Q); tick(630, 230 + i * 115, Q, GREEN, 1.1); }); put(tile(420, 120, "Answer: 412", RED, Q, "lg on"), 430, 730); const qs = put(tag("100% sure!", BLUE, Q, "on", 100), 860, 260), qw = T(870, 620, "?", "xl shade", Q), ql = lens(Q);
const Z = G(); sheet(160, 150, 560, 700, Z); ln("M220 260H650M220 340H600M220 420H640M220 500H500", GREY, 18, Z); put(tile(420, 130, "answer", RED, Z, "lg on"), 440, 700); const zl = lens(Z), zk = tick(860, 700, Z, GREEN, 3);
lesson((t) => {
  op(A, show(0.1, "sum-0.3")); as.forEach((g, i) => op(g, go(`${(0.3 + i * 0.5).toFixed(1)}`))); op(aw, go("open:but-0.2"));
  op(B, show("sum-0.1", "paths-0.3")); put(bl, 560 + 150 * Math.cos(t * 1.4), 600 + 80 * Math.sin(t * 1.4), 1);
  op(C, show("paths-0.1", "said-0.3")); op(c1, go("paths:one-0.3") * 0.85 + 0.15); op(c2, go("paths:other-0.3") * 0.85 + 0.15); op(c3, go("paths:together-0.3")); ha.forEach((e, i) => { const k = (t * 0.5) % 1, s = i ? 1 : -1; set(e, { cx: 560 + s * (80 + 200 * Math.min(1, k * 3)), cy: 210 + 200 * k * 1 }); });
  op(D, show("said-0.1", "hint-0.3")); typed(dt, ds, count(ds) * line("said:i-0.1", 3.2)); db.look(0.6, -0.8, t); op(dk, go("said:not-0.6")); op(dx, go("said:not-0.1", 0.3));
  op(E, show("hint-0.1", "rate-0.3")); const h = go("hint:slipped-0.3", 0.7); put(hn, 850, mix(-150, 320, h), 1, 3); set(pick, { cy: mix(500, 620, go("hint:changed-0.2", 0.6)) }); eb.look(-0.8, -0.2, t);
  op(F, show("rate-0.1", "use-0.3")); rr.forEach((g, r) => { const k = line(r ? "rate:thirty-0.4" : "rate:twenty-0.4", 1), n = Math.round(g.v * k); g.ds.forEach((e, i) => e.setAttribute("fill", i < n ? RED : PALE)); set(g.n, { text: String(n), o: k > 0 ? 1 : 0 }); });
  op(H, show("use-0.1", "check-0.3")); put(hl, 400 + 160 * Math.sin(t * 1.1), 480 + 60 * Math.cos(t * 1.1), 0.9); op(hr, go("use:mistakes-0.3")); op(ht, go("use:clue-0.2")); op(hp, go("use:proof-0.3"));
  op(I, show("check-0.1", "quiz-0.4")); ck.forEach((g, i) => { const m = ["check:sum", "check:source", "check:program"][i]; op(g, 0.2 + 0.8 * go(m + "-0.4")); op(g.b, go(m + "+0.1")); op(g.k, go(m + "+0.3")); });
  op(Q, show("quiz-0.1", "end-0.4")); op(qs, go("quiz:sounds-0.2")); set(qw, { y: 620 + 8 * Math.sin(t * 2.5), o: 1 - go("answer:only-0.2") }); const l = go("answer:only-0.2", 0.7); put(ql, mix(1250, 480, l), 710, 0.9); op(ql, l);
  op(Z, go("end-0.2")); const z = go("end:check-0.3", 0.7); put(zl, mix(330 + 60 * Math.sin(t * 2), 440, z), mix(360, 680, z), 0.9); op(zk, go("end:check+0.5"));
});""")
