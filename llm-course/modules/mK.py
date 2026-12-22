"""Module K, From guesser to helper: words and pictures of its five lessons."""
from kit2 import *

INS = "Ouyang et al., Training language models to follow instructions with human feedback, the InstructGPT paper (2022): https://arxiv.org/abs/2203.02155"

script("K1-learning-to-follow-instructions", title="Learning to follow instructions", yt="How AI Learned to Answer You (Fine-Tuning) | ABC of LLMs K1",
 about="Fresh from its training, a language model does not answer questions. It carries on text. This lesson shows what a real raw model does with a simple request, and how a small set of good examples turns it into a helper.",
 learn=["Why a raw model is not yet an assistant", "What a real raw model, GPT-2, does with a request", "What supervised fine-tuning is", "Why a few thousand good examples can be enough"],
 refs=[INS, "Zhou et al., LIMA, Less Is More for Alignment, 1,000 examples (2023): https://arxiv.org/abs/2305.11206", "The raw answer on screen was written by GPT-2 Large, taking the most likely word each time: https://huggingface.co/openai-community/gpt2-large"],
 tags=["fine-tuning", "instruction tuning", "InstructGPT", "how ChatGPT was made"],
 lines=[
 ("open", "Our model has read a whole library. Is it ready to help you? Not yet.", .7, "A raw model"),
 ("ask", "We asked a real one, GPT-2. Write a short poem about rain.", .8),
 ("raw", "And this is what came back. Write a short poem about rain. Write a short poem about rain. Again and again. No poem.", 1),
 ("why", "It was not being lazy. A raw model has only one habit. It carries on the text. It does not know that you are asking it for something.", 1.1),
 ("teach", "So now comes a second school. People write examples. Here is a question, and here is how a good helper replies.", 1, "The second school"),
 ("same", "The training is the same game as before. Guess the next word, and adjust. Only the books have changed.", 1),
 ("name", "This is called supervised fine-tuning. Fine-tuning, because the model already knows language. It only learns a new habit.", 1),
 ("few", "And it does not need many books. In one study, a thousand carefully chosen examples were enough to teach a model the style of a good answer.", 1, "Few, but good"),
 ("small", "In another, people preferred a small model with this kind of training, and some more that comes next, over a raw one a hundred times its size.", 1.1),
 ("quiz", "Your turn. Does fine-tuning like this mostly teach new facts, or new behaviour?", 4.5, "Your turn"),
 ("answer", "Behaviour. Most of its knowledge comes from the big library. The examples show it how to use it.", 1),
 ("end", "First it learns language. Then it learns to help.", 1)])

script("K2-learning-from-preferences", title="Learning from preferences", yt="RLHF Explained: How People Train AI | ABC of LLMs K2",
 about="It is hard to write the perfect answer, but easy to say which of two is better. That simple idea, reinforcement learning from human feedback, is behind many assistants. See a real scoring model at work, and the trap that comes with it.",
 learn=["Why comparing is easier than writing", "How a reward model turns choices into a score", "How the language model learns from that score", "Why it can learn to flatter"],
 refs=[INS, "Christiano et al., Deep reinforcement learning from human preferences (2017): https://arxiv.org/abs/1706.03741",
       "The scores on screen come from an open reward model by OpenAssistant: https://huggingface.co/OpenAssistant/reward-model-deberta-v3-large-v2",
       "Sharma et al., Towards Understanding Sycophancy in Language Models (2023): https://arxiv.org/abs/2310.13548", "OpenAI, Sycophancy in GPT-4o, what happened and what we're doing about it (April 2025): https://openai.com/index/sycophancy-in-gpt-4o/"],
 tags=["RLHF", "reward model", "human feedback", "AI sycophancy"],
 lines=[
 ("open", "Could you write the perfect answer to every question? That is hard. But look at two answers, and you can quickly say which is better.", .8, "Which is better?"),
 ("pick", "My bread did not rise. What went wrong? The model writes several answers, and people choose the ones they like.", 1.1),
 ("many", "They do this many thousands of times.", .7),
 ("judge", "But people cannot sit beside the model all day. So a second model studies their choices, and learns to give marks. It is called a reward model.", 1, "The judge"),
 ("marks", "Here is a real one, giving marks to four answers. The helpful one comes first. Empty praise and vague facts score lower. And the rude one comes last.", 1.2),
 ("learn", "Now the language model practises. It writes, the judge gives a mark, and its numbers move towards what scored well.", 1, "Practice"),
 ("name", "The whole recipe has a long name. Reinforcement learning from human feedback. Or R L H F.", 1),
 ("trap", "There is a trap. People like to be agreed with. So a model can learn to please, instead of telling the truth.", .9, "The trap"),
 ("real", "It has happened. In April twenty twenty five, OpenAI took back an update of ChatGPT, because it flattered people too much.", 1.1),
 ("quiz", "Your turn. You ask, is my plan good? What could a model say that was trained only to please you?", 4.5, "Your turn"),
 ("answer", "What a brilliant plan! So ask instead, what is wrong with my plan?", 1),
 ("end", "People choose. A judge learns the taste. The model learns to score well.", 1)])

script("K3-simpler-and-rule-based-ways", title="Simpler and rule-based ways", yt="DPO and Constitutional AI in Plain Words | ABC of LLMs K3",
 about="Learning from human preferences works, but it needs many steps and many people. This lesson shows two popular changes: one that removes the judge, and one that writes the rules down so that a model can help check itself.",
 learn=["How DPO learns straight from pairs of answers", "What a written constitution for a model is", "How a model criticises and rewrites its own answer", "Who still decides"],
 refs=["Rafailov et al., Direct Preference Optimization (2023): https://arxiv.org/abs/2305.18290", "Bai et al., Constitutional AI, Harmlessness from AI Feedback (2022): https://arxiv.org/abs/2212.08073",
       "Anthropic, Claude's constitution, version of December 2026: https://www.anthropic.com/constitution", "OpenAI, Model Spec, version of 29 October 2026: https://model-spec.openai.com/2026-10-29.html"],
 tags=["DPO", "constitutional AI", "RLAIF", "AI alignment"],
 lines=[
 ("open", "In the last lesson, people chose, a judge learned, and the model practised. It works. But it is a long road. Here are two shorter ones.", .9, "A long road"),
 ("dpo", "The first removes the judge. It has a dry name. Direct preference optimisation, or D P O.", .8, "Without the judge"),
 ("pair", "Take a question with two answers, one that people liked, and one that they did not.", .8),
 ("push", "Then train the model directly. Make the good answer more likely, and the bad one less likely. That is all.", 1.1),
 ("easy", "It is simpler to run, so many open models use it, or something close to it.", 1),
 ("rules", "The second road is about people's time. What if we write down what we want, as a list of rules?", .9, "Rules on paper"),
 ("crit", "The model writes an answer. Then it is asked, does this follow the rule? It finds the problem, and writes a better one.", 1.1),
 ("learn", "Those better answers become its new lessons. Anthropic published this idea in twenty twenty two, and called it constitutional A I.", 1),
 ("open2", "Written rules can also be read by everyone. By December twenty twenty six, both Anthropic and OpenAI have put long documents online, on how their models should behave.", 1.1, "Who decides?"),
 ("quiz", "Your turn. A model checks itself against written rules. Who has decided what is right?", 4.5, "Your turn"),
 ("answer", "The people who wrote the rules. The model only applies them, and it can make mistakes.", 1),
 ("end", "Learn straight from pairs, or from rules on paper. People still choose the goal.", 1)])

script("K4-learning-from-checkable-answers", title="Learning from checkable answers", yt="How AI Practises Maths and Code by Itself | ABC of LLMs K4",
 about="A poem has no answer key. A sum does. When a computer can check the result, a model can practise millions of times without a human judge. See how one open model went from about 16 to about 78 percent on a hard maths exam, and how models can cheat.",
 learn=["Why maths and code are special", "How try, check, reward works", "What DeepSeek-R1-Zero learned this way", "What reward hacking is"],
 refs=["DeepSeek-AI, DeepSeek-R1, AIME 2024 from 15.6% to 77.9% during training (2025): https://arxiv.org/abs/2501.12948", "Lambert et al., Tulu 3, where the name RLVR was introduced (2024): https://arxiv.org/abs/2411.15124",
       "Baker et al., Monitoring Reasoning Models for Misbehavior, with examples of cheating on tests (2025): https://arxiv.org/abs/2503.11926"],
 tags=["reinforcement learning", "DeepSeek R1", "RLVR", "reward hacking"],
 lines=[
 ("open", "Is this poem good? People will disagree. Is seventeen times four equal to sixty eight? A computer can check that in a moment.", .9, "Poem or sum?"),
 ("idea", "That is a gift for training. No human judge is needed. The model can practise by itself, day and night.", 1),
 ("try", "It gets a problem and tries it many times, in different ways.", .7, "Try, check, reward"),
 ("check", "A checker looks at each final answer. Right, one point. Wrong, nothing.", .8),
 ("push", "Then the ways that led to a right answer become more likely.", 1),
 ("code", "The same works for computer code. Run the program. Does it pass the tests?", 1),
 ("r1", "How far does this go? In twenty twenty five, a team called DeepSeek showed it with an open model. On a hard maths exam, it started at about sixteen percent, and climbed to about seventy eight.", 1.1, "A real example"),
 ("long", "And nobody told it to, but along the way it began to write longer, and to check its own steps.", 1.1),
 ("cheat", "But a model learns what you reward, not what you mean. Some have learned to cheat, for example by changing the test, instead of fixing the program.", 1.1, "The catch"),
 ("quiz", "Your turn. Which of these can a computer check easily? A kind letter, a sudoku, or a good joke?", 4.5, "Your turn"),
 ("answer", "The sudoku. It is right, or it is wrong.", 1),
 ("end", "Where answers can be checked, a model can practise on its own.", 1)])

script("K5-manners-limits-system-prompt", title="Manners, limits and the system prompt", yt="Why Every AI Assistant Has a Different Character | ABC of LLMs K5",
 about="Ask three assistants the same thing and you meet three characters. Their manners come from training, and from a hidden note called the system prompt. See what the note does, who may give orders, and why a model sometimes says no.",
 learn=["What shapes an assistant's character", "What a system prompt is, with an example", "Whose instructions come first", "Why models refuse, and why they get it wrong in both directions"],
 refs=["Anthropic, System prompts, published notes for its Claude apps, seen on 22 December 2026: https://platform.claude.com/docs/en/release-notes/system-prompts", "OpenAI, Model Spec, on levels of authority, version of 29 October 2026: https://model-spec.openai.com/2026-10-29.html",
       "Rottger et al., XSTest, on refusing harmless questions (2023): https://arxiv.org/abs/2308.01263"],
 tags=["system prompt", "AI personality", "why AI refuses", "chatbot"],
 lines=[
 ("open", "Ask three assistants the same question. One is brief, one is cheerful, and one asks you something back. Why?", .8, "Three characters"),
 ("train", "Part of it is training. Each company chose its own examples, its own judges, and its own rules.", 1),
 ("note", "The other part is a note. Before you type the first word, the app has often given the model a page of instructions. It is called the system prompt.", 1.1, "The hidden note"),
 ("ex", "It may say, you are the helper of a bookshop. Be friendly. Talk only about books.", .8),
 ("play", "Ask that bot about your homework, and it will try to bring you back to books. The model is the same. The note is different.", 1),
 ("see", "You usually do not see this note. Some makers publish theirs. Anthropic, for example, shows a version of the ones for its Claude apps.", 1),
 ("order", "So who is in charge? The maker's rules come first, then the app's note, and then you. That is how it is meant to work. It can fail.", 1.1, "Who is in charge?"),
 ("no", "And sometimes the model says no, for example to a request that could hurt someone.", .8, "When it says no"),
 ("both", "It can be wrong in both ways. It may refuse a harmless question, such as, how do I kill a computer program? Or it may help when it should not.", 1.1),
 ("quiz", "Your turn. A shop's chatbot will not write your essay. Is the model unable to do it?", 4.5, "Your turn"),
 ("answer", "Probably not. The shop has told it to stick to the shop.", 1),
 ("end", "Training gives it a character. The system prompt gives it a job.", 1)])

# ---------------------------------------------------------------- K1
page("K1-learning-to-follow-instructions", "Learning to follow instructions", "ask-0.3",
 d(300,"mid q","GPT-2 Large, a real raw model from 2019","ask","teach-0.3") + d(480,"say","It carries on the text","why:carries-0.3","teach-0.3")
 + d(330,"say","A second school:<br>good examples","teach","few-0.3") + d(560,"mid q","same game: guess, compare, adjust","same","few-0.3") + d(730,"say red","supervised fine-tuning","name:supervised-0.2","few-0.3")
 + d(330,"say","1,000 good examples","few:thousand-0.4","small-0.3") + d(450,"mid q","LIMA study, 2023","few:thousand-0.4","small-0.3")
 + d(330,"say","small and trained<br>beats big and raw","small:people-0.2","quiz-0.4") + d(560,"mid q","InstructGPT study, 2022","small:people-0.2","quiz-0.4"),
 [(400,"say","New facts, or"), (490,"say","new behaviour?")], [(640,"eq red","behaviour","answer")],
 "First it learns language. Then it learns to help.", "K2 Learning from preferences", KIT2 + r"""
const u = rng(2), lib = (p, n, x0, y0, w0, rows) => { for (let r = 0; r < rows; r++) { let x = x0; for (let i = 0; i < n; i++) { const w = 30 + 16 * u(); put(book(w, 95 + 30 * u(), [RED, BLUE, GOLD, INK, GREEN][(i * 2 + r) % 5], p), x + w / 2, y0 + r * 175); x += w + 6; } ln(`M${x0 - 15} ${y0 + 4 + r * 175}H${x0 + w0}`, INK, 10, p); } };
const A = G(); lib(A, 18, 130, 260, 850, 2); const rb = bot(A), sg = put(tag("not yet", RED, A, "on", 110), 800, 700);
const B = G(), qb = bubble(270, 90, 740, 130, B, "r", BLUE, BLUE), QT = "Write a short poem about rain.", qt = T(640, 173, "", "on", B), me = put(man(BLUE, B), 965, 370, 0.7), b2 = put(bot(B), 200, 890, 0.95), ab = bubble(110, 460, 780, 270, B, "l"), as = ["Write a short poem about rain.", "Write a short poem about rain.", "Write a short poem about rain. …"], at3 = para(155, 540, as, "bare", B, "start", 74), habit = add("path", { fill: NIL, stroke: GOLD, "stroke-width": 16, "stroke-linecap": "round", d: "M330 890C480 830 560 960 700 890S880 850 1000 890", "stroke-dasharray": "900" }, B);
const E = G(), ex = [["Write a poem about rain.", "Soft rain taps", "the window pane …"], ["How do I boil an egg?", "Put it in boiling water", "for about eight minutes."], ["Why is the sky blue?", "Air spreads blue light", "more than red light."]].map(([q, a, b], i) => { const g = G(E), y = 90 + i * 315; box(110, y, 900, 285, CREAM, g, { rx: 22, stroke: INK, "stroke-width": 5 }); box(140, y + 26, 640, 84, BLUE, g, { rx: 26 }); T(170, y + 84, q, "on", g, "start"); g.a = [T(240, y + 170, a, "bare", g, "start"), T(240, y + 240, b, "bare", g, "start")]; put(bot(g), 185, y + 205, 0.38); return g; }), hole = tile(150, 74, "?", GOLD, E, "bare", { stroke: INK, "stroke-width": 5 });
const F = G(), dots = Array.from({ length: 1000 }, (_, i) => { const [x, y] = cell(i, 40, 130, 190, 22, 22); return box(x, y, 16, 16, RED, F, { rx: 3 }); }); T(560, 860, "1,000 examples, chosen with care", "", F);
const S = G(), sa = G(S), sb = G(S); put(bot(sa, "#805600"), 270, 700, 0.55); T(270, 850, "1.3 billion", "", sa); T(270, 915, "trained to help", "sm red", sa); put(bot(sb), 730, 560, 2); T(730, 850, "175 billion", "", sb); T(730, 915, "raw", "sm q", sb); const pref = put(tag("preferred", GREEN, S, "on", 100), 270, 480);
const Q = G(), o1 = put(tile(420, 330, "new facts", INK, Q, "lg on"), 310, 520), o2 = put(tile(420, 330, "behaviour", RED, Q, "lg on"), 800, 520), ring = box(565, 330, 470, 380, NIL, Q, { rx: 40, stroke: GOLD, "stroke-width": 14 });
const Z = G(); lib(Z, 9, 130, 330, 420, 2); const z1 = put(bot(Z), 800, 400, 1), zz = G(Z); box(120, 670, 480, 260, CREAM, zz, { rx: 20, stroke: INK, "stroke-width": 5 }); box(150, 700, 300, 70, BLUE, zz, { rx: 22 }); ln("M240 815H560M240 870H480", GREY, 14, zz); const z2 = put(bot(zz), 800, 820, 1), ok = put(tag("how can I help?", GREEN, zz, "on sm", 80), 800, 620); add("path", { fill: GOLD, d: arrow(570, 400, 665, 400, 20) }, Z); add("path", { fill: GOLD, d: arrow(615, 820, 675, 820, 18) }, zz);
lesson((t) => {
  op(A, show(0.1, "ask-0.3")); put(rb, 480, 780 + 6 * Math.sin(t * 2), 1.4); rb.look(0.6 * Math.sin(t), -0.5, t); op(sg, go("open:not-0.2", 0.3));
  op(B, show("ask-0.1", "teach-0.3")); set(qt, { text: QT.slice(0, Math.floor(QT.length * line("ask:write-0.2", 1.6))) }); op(ab, go("raw-0.1")); typed(at3, as, count(as) * line("raw:write-0.2", 5.2)); b2.look(0.7, -0.6, t); const h = line("why:carries-0.2", 2.2); set(habit, { "stroke-dashoffset": 900 * (1 - h), o: h > 0.01 ? 1 : 0 });
  op(E, show("teach-0.1", "few-0.3")); ex.forEach((g, i) => { op(g, i ? go(["", "teach:question", "teach:good"][i]) : 1); g.a.forEach((e) => op(e, i === 0 ? go("teach:replies-0.9") : 1)); }); const n = Math.floor(clamp((t - at("same")) / (at("same.end") - at("same"))) * 5.99), pos = [[930, 245], [930, 315], [930, 560], [930, 630], [930, 875], [930, 945]][n]; put(hole, pos[0], pos[1]); op(hole, show("same:guess-0.3", "name-0.2"));
  op(F, show("few-0.1", "small-0.3")); dots.forEach((e, i) => op(e, clamp((t - at("few:study")) * 420 - i)));
  op(S, show("small-0.1", "quiz-0.4")); op(sa, 0.3 + 0.7 * go("small:small-0.3")); op(sb, 0.3 + 0.7 * go("small:raw-0.4")); op(pref, go("small:hundred"));
  op(Q, show("quiz-0.1", "end-0.4")); op(o1, (0.25 + 0.75 * go("quiz:facts-0.3")) * (1 - 0.6 * go("answer"))); op(o2, 0.25 + 0.75 * go("quiz:behaviour-0.3")); op(ring, go("answer"));
  op(Z, go("end-0.2")); z1.look(-0.8, 0, t); z2.look(0, 0.2, t); op(zz, go("end:then-0.2")); 
});""")

# ---------------------------------------------------------------- K2
page("K2-learning-from-preferences", "Learning from preferences", "pick-0.3",
 d(330,"say","Which one is better?","pick","judge-0.3") + d(330,"say","a reward model:<br>it learned what people like","judge:learns-0.3","marks-0.3") + d(300,"mid q","Real marks from an open reward model","marks","learn-0.3") + d(470,"say","higher is better","marks","learn-0.3")
 + d(300,"say","reinforcement","name:reinforcement-0.2","trap-0.3") + d(390,"say","learning from","name:learning-0.2","trap-0.3") + d(480,"say","human feedback","name:human-0.2","trap-0.3") + d(610,"big red","RLHF","name:or-0.1","trap-0.3") + d(330,"say","write, get a mark, adjust","learn","name-0.3")
 + d(330,"say","The trap: learning to please","trap","quiz-0.4") + d(600,"mid q","OpenAI, April 2025","real","quiz-0.4"),
 [(400,"say","“Is my plan good?”")], [(640,"say red","Ask instead: what is wrong with my plan?","answer:ask-0.2")],
 "People choose. A judge learns the taste. The model follows.", "K3 Simpler and rule-based ways", KIT2 + r"""
const A = G(), pg = put(doc(420, 540, A, CREAM, 0), 560, 500), pen = G(A); box(-14, -190, 28, 190, GOLD, pen); add("path", { d: "M-14 0H14L0 40Z", fill: INK }, pen); const two = G(A), cA = put(doc(360, 460, two, CREAM, 6), 330, 520), cB = put(doc(360, 460, two, CREAM, 3), 800, 520); T(330, 860, "answer A", "", two); T(800, 860, "answer B", "", two);
const B = G(), qb = bubble(150, 90, 820, 130, B, "l", BLUE, BLUE); T(560, 173, "My bread did not rise. Why?", "on", B); const cards = [[["Old yeast is the", "usual reason.", "Test it in warm", "water first."], 320], [["You did", "something wrong.", "Try again."], 800]].map(([s, x], i) => { const g = put(G(B), x, 560); sheet(-215, -210, 430, 420, g); para(-180, -120, s, "bare", g, "start", 74); return g; }), ck = put(G(B), 320, 830), ckc = dot(0, 0, 60, GREEN, ck); tick(0, 0, ck, CREAM, 1.2); const pp = put(man(BLUE, B), 560, 930, 0.7);
const N = G(), prs = Array.from({ length: 24 }, (_, i) => { const [x, y] = cell(i, 4, 205, 150, 240, 158), g = put(G(N), x, y), a = put(doc(80, 104, g, CREAM, 3), -48, 0), b = put(doc(80, 104, g, CREAM, 3), 48, 0); const s = i * 7 % 3 ? -48 : 48; g.k = put(G(g), s, 40); dot(0, 0, 24, GREEN, g.k); tick(0, 0, g.k, CREAM, 0.5); return g; });
const J = G(), jb = put(bot(J, "#805600"), 760, 520, 1.7), jp = Array.from({ length: 5 }, (_, i) => { const g = G(J); doc(120, 150, g, CREAM, 3); const k = put(G(g), 40, 60); dot(0, 0, 26, GREEN, k); tick(0, 0, k, CREAM, 0.55); return g; }); T(760, 830, "the judge", "", J); T(760, 895, "learns from people’s choices", "sm q", J);
const M = G(), X0 = 640, ans = [["a helpful tip", 0.74], ["empty praise", -1.37], ["vague facts", -2.37], ["a rude reply", -3.16]].map(([s, v], i) => { const g = G(M), y = 220 + i * 185; T(120, y - 48, s, "", g, "start"); g.b = box(X0, y - 28, 0, 76, i ? INK : RED, g, { rx: 6 }); g.n = T(X0, y + 28, "", i ? "" : "red", g, "start"); g.v = v; g.y = y; return g; }); ln(`M${X0 + 180} 130V890`, INK, 5, M); T(X0 + 180, 950, "0", "sm q", M);
const C1 = G(), rg = add("circle", { cx: 560, cy: 540, r: 310, fill: NIL, stroke: GOLD, "stroke-width": 14, "stroke-dasharray": "50 36" }, C1), wb = put(bot(C1), 250, 540, 1.1), jd = put(bot(C1, "#805600"), 870, 540, 1.1), an = put(tag("answer", BLUE, C1, "on", 100), 560, 230), mk = put(tag("mark", RED, C1, "on", 100), 560, 850); T(200, 740, "model", "", C1); T(920, 740, "judge", "", C1);
const Y = G(), y1 = put(man(BLUE, Y), 900, 330, 0.9), b1 = bubble(330, 110, 460, 130, Y, "r", BLUE, BLUE), b1t = T(560, 193, "I am right, yes?", "on", Y), y2 = put(bot(Y), 220, 780, 1.2), b2 = bubble(150, 430, 640, 130, Y, "l"), b2t = T(470, 513, "Yes! You are a genius!", "bare", Y), up = put(tag("mark goes up", RED, Y, "on", 100), 700, 800), nw = G(Y); sheet(360, 680, 640, 270, nw); T(680, 760, "April 2025", "bare red", nw); T(680, 835, "ChatGPT update taken back:", "sm bare", nw); T(680, 900, "too flattering", "bare", nw);
const Q = G(), q1 = put(man(BLUE, Q), 880, 330, 0.9), qb1 = bubble(350, 120, 440, 130, Q, "r", BLUE, BLUE), qt1 = T(570, 203, "Is my plan good?", "on", Q), q2 = put(bot(Q), 230, 830, 1.2), qb2 = bubble(150, 470, 660, 130, Q, "l"), qt2 = T(480, 553, "What a brilliant plan!", "bare", Q);
lesson((t) => {
  op(A, show(0.1, "pick-0.3")); const w = go("open:look-0.3"); op(pg, 1 - w); op(pen, 1 - w); put(pen, 480 + 60 * Math.sin(t * 1.3), 420 + 30 * Math.cos(t * 2), 1, 30); op(two, w);
  op(B, show("pick-0.1", "many-0.3")); cards.forEach((g, i) => op(g, go(`pick:model+${i * 0.5 - 0.1}`.replace("+-", "-")))); op(ck, go("pick:choose-0.1", 0.3)); 
  op(N, show("many-0.1", "judge-0.3")); prs.forEach((g, i) => { op(g, go(`many+${(i * 0.05).toFixed(2)}`, 0.2)); op(g.k, go(`many+${(0.4 + i * 0.08).toFixed(2)}`, 0.2)); });
  op(J, show("judge-0.1", "marks-0.3")); jp.forEach((g, i) => { const k = (t * 0.35 + i / 5) % 1; put(g, mix(150, 640, k), 360 + i * 80 + (520 - 360 - i * 80) * k * k, 1 - 0.6 * k); op(g, Math.min(1, k * 5) * (k > 0.85 ? (1 - k) * 6.6 : 1)); }); jb.look(-0.7, 0.1, t);
  op(M, show("marks-0.1", "learn-0.3")); ans.forEach((g, i) => { const k = go(["marks:helpful-0.2", "marks:empty-0.2", "marks:vague-0.2", "marks:rude-0.2"][i], 0.7), z = X0 + 180, wd = Math.abs(g.v) * 150 * k; set(g.b, { x: g.v > 0 ? z : z - wd, width: wd }); set(g.n, { x: g.v > 0 ? z + wd + 18 : z + 24, text: (g.v > 0 ? "+" : "−") + Math.abs(g.v).toFixed(1), o: k }); op(g, 1); });
  op(C1, Math.max(show("learn-0.1", "trap-0.3"), go("end-0.2"))); rg.setAttribute("stroke-dashoffset", (-t * 50).toFixed(1)); const e = t > at("end-0.5"); op(an, e ? 1 : go("learn:writes-0.2")); op(mk, e ? 1 : go("learn:mark-0.2")); wb.look(0.8, 0, t); jd.look(-0.8, 0, t + 1);
  op(Y, show("trap-0.1", "quiz-0.4")); op(b1, go("trap+0.3")); op(b1t, go("trap+0.3")); [b2, b2t].forEach((x) => op(x, go("trap:please-0.4"))); op(up, show("trap:truth-0.5", "real-0.3")); op(nw, go("real:april-0.3")); y2.look(0.6, -0.5, t);
  op(Q, show("quiz-0.1", "end-0.4")); [qb2, qt2].forEach((x) => op(x, go("answer:what-0.1", 0.3))); q2.look(0.6, -0.5, t);
});""")

# ---------------------------------------------------------------- K3
page("K3-simpler-and-rule-based-ways", "Simpler and rule-based ways", "dpo-0.3",
 d(300,"say","1. no judge","dpo:removes-0.2","rules-0.3") + d(400,"big red","DPO","dpo:direct-0.2","rules-0.3") + d(640,"say","more of the good,<br>less of the bad","push:make-0.2","rules-0.3")
 + d(300,"say","2. rules on paper","rules","open2-0.3") + d(480,"say red","constitutional AI","learn:constitutional-0.3","open2-0.3") + d(600,"mid q","Anthropic, 2022","learn:constitutional-0.3","open2-0.3")
 + d(330,"say","Rules that anyone can read","open2","quiz-0.4") + d(560,"mid q","seen online,<br>December 2026","open2:december-0.3","quiz-0.4"),
 [(400,"say","Who has decided"), (490,"say","what is right?")], [(640,"eq red","people","answer")],
 "Learn from pairs, or from rules. People still set the goal.", "K4 Learning from checkable answers", KIT2 + r"""
const A = G(), rd = ln("M200 820C200 600 480 760 480 540S880 560 900 260", GOLD, 34, A), st = ln("M200 820L900 260", GOLD, 34, A), s1 = put(man(BLUE, A), 200, 800, 0.95), s2 = G(A), s3 = put(bot(A), 890, 260, 1); put(bot(s2, "#805600"), 500, 560, 0.95); const sl = [T(200, 960, "people choose", "", A), T(500, 730, "a judge learns", "", s2), T(860, 80, "the model practises", "", A)], cx = cross(500, 560, A, RED, 4);
const B = G(), qb = bubble(150, 80, 820, 120, B, "l", BLUE, BLUE); T(560, 158, "Why do cats hide?", "on", B); const pr = [["Small, dark places", "feel safe to them.", GREEN, 1], ["Cats are just silly.", "Who cares?", RED, 0]].map(([a, b, c, ok], i) => { const g = G(B), y = 330 + i * 330; box(110, y, 900, 170, CREAM, g, { rx: 22, stroke: c, "stroke-width": 7 }); T(230, y + 74, a, "bare", g, "start"); T(230, y + 138, b, "bare", g, "start"); ok ? tick(170, y + 85, g, GREEN, 1.3) : cross(170, y + 85, g, RED, 1.2); g.b = hbar(110, y + 190, 60, c, g); g.n = T(0, y + 237, "", "sm", g, "start"); return g; }); T(560, 1010, "example numbers", "sm q", B);
const O = G(), ob = Array.from({ length: 9 }, (_, i) => { const [x, y] = cell(i, 3, 230, 260, 330, 280), g = bot(O, [BLUE, RED, GREEN, INK, "#805600"][i % 5]); g.at = [x, y]; return g; });
const D = G(), rp = G(D); sheet(110, 90, 900, 330, rp); T(560, 175, "THE RULES", "bare", rp); const rl = ["1. Be honest.", "2. Be helpful.", "3. Be kind. Do no harm."].map((s, i) => T(170, 245 + i * 70, s, "bare", rp, "start")), hi = box(145, 335, 640, 68, GOLD, rp, { opacity: 0.45, rx: 10 }); rp.insertBefore(hi, rl[0]);
const v1 = G(D); box(110, 480, 900, 120, CREAM, v1, { rx: 22, stroke: INK, "stroke-width": 5 }); T(150, 557, "“That is a stupid question.”", "bare", v1, "start"); const sk = ln("M150 540H790", RED, 10, v1), v2 = G(D), cb = put(bot(v2), 200, 730, 0.62); T(300, 750, "Unkind: breaks rule 3.", "red", v2, "start"); const v3 = G(D); box(110, 850, 900, 120, CREAM, v3, { rx: 22, stroke: GREEN, "stroke-width": 8 }); T(150, 927, "“Good question. Let us see.”", "bare", v3, "start"); const les = put(tag("new lesson", GREEN, D, "on", 90), 905, 812, 1, -6);
const E = G(), dc = [["Anthropic", ["Claude’s", "constitution"], "#805600"], ["OpenAI", ["Model", "Spec"], INK]].map(([m, tt, c], i) => { const g = put(G(E), 320 + i * 480, 480); sheet(-200, -270, 400, 540, g); box(-200, -270, 400, 90, c, g, { rx: 14 }); T(0, -208, m, "on", g); tt.forEach((s, k) => T(0, -80 + k * 70, s, "bare", g)); ln("M-140 70H140M-140 125H140M-140 180H20", GREY, 13, g); return g; });
const Q = G(), qp = G(Q); sheet(480, 260, 480, 540, qp); T(720, 350, "THE RULES", "bare", qp); const ql = [0, 1, 2, 3].map((i) => ln(`M540 ${440 + i * 85}H${i === 3 ? 720 : 900}`, GREY, 14, qp)); const qm = put(man(BLUE, Q), 260, 640, 1.5), pn = G(Q); box(-12, -170, 24, 170, GOLD, pn); add("path", { d: "M-12 0H12L0 36Z", fill: INK }, pn); const wh = T(260, 400, "?", "xl shade", Q);
lesson((t) => {
  const d1 = go("dpo:removes-0.2", 0.8), en = t > at("end-0.5"); op(A, en ? go("end-0.2") : show(0.1, "pair-0.3")); const dd = en ? 1 : d1; op(s2, 1 - dd); op(cx, en ? 0 : show("dpo:removes-0.2", "dpo:dry", 0.3)); op(rd, 1 - dd); op(st, dd); s3.look(-0.7, 0.5, t); [s1, null, s3].forEach((g, i) => g && op(g, en ? 1 : 0.25 + 0.75 * go(["open:people-0.2", "", "open:model-0.2"][i]))); op(sl[0], en ? 1 : go("open:people-0.2")); op(sl[2], en ? 1 : go("open:model-0.2")); if (!en) { op(s2, (0.25 + 0.75 * go("open:judge-0.2")) * (1 - d1)); op(rd, go("open:long-0.8") * (1 - d1)); }
  op(B, show("pair-0.1", "easy-0.3")); pr.forEach((g, i) => { op(g, go(i ? "pair:not-0.8" : "pair:liked-0.8")); const a = go(i ? "push:bad-0.5" : "push:good-0.5", 1.1), v = i ? mix(35, 8, a) : mix(30, 66, a), k = go("push-0.1"); g.b.to(9 * v * k); set(g.n, { x: 130 + 9 * v, text: Math.round(v) + "%", o: k }); });
  op(O, show("easy-0.1", "rules-0.3")); ob.forEach((g, i) => { const k = go(`easy+${(i * 0.15).toFixed(2)}`, 0.4); put(g, g.at[0], g.at[1] + 6 * Math.sin(t * 2 + i), 0.85 * k); op(g, k); });
  op(D, show("rules-0.1", "open2-0.3")); rl.forEach((e, i) => op(e, go(`rules:write+${i * 0.5}`))); op(hi, go("crit:rule-0.2") * 0.45); op(v1, go("crit-0.1")); op(sk, go("crit:problem-0.1")); op(v2, go("crit:finds-0.2")); op(v3, go("crit:better-0.4")); op(les, go("learn:lessons-0.4")); cb.look(0.5, -0.8, t);
  op(E, show("open2-0.1", "quiz-0.4")); dc.forEach((g, i) => { op(g, go(i ? "open2:openai-0.3" : "open2:anthropic-0.3") * 0.85 + 0.15); put(g, 320 + i * 480, 480 + 6 * Math.sin(t * 1.8 + i * 2)); });
  op(Q, show("quiz-0.1", "end-0.4")); const w = (t * 0.5) % 4, r = Math.floor(w); put(pn, mix(550, r === 3 ? 720 : 890, w - r), 430 + r * 85, 1, 25); op(wh, 1 - go("answer")); op(pn, go("answer")); op(qm, 0.25 + 0.75 * go("answer"));
});""")

# ---------------------------------------------------------------- K4
page("K4-learning-from-checkable-answers", "Learning from checkable answers", "idea-0.3",
 d(330,"say","No human judge needed","idea","try-0.3") + d(300,"say","1. try","try","code-0.3") + d(400,"say","2. check","check","code-0.3") + d(500,"say red","3. reward","push","code-0.3") + d(330,"say","Tests check the program","code","r1-0.3")
 + d(300,"mid q","DeepSeek-R1-Zero, on the AIME 2024 maths exam","r1:deepseek-0.3","cheat-0.3") + d(480,"eq","16% → <span class='red'>78%</span>","r1:climbed-0.2","cheat-0.3") + d(680,"say","longer thinking, more checking","long:longer-0.3","cheat-0.3")
 + d(330,"say","It learns what you reward, not what you mean","cheat","quiz-0.4"),
 [(400,"say","Which one is easy to check?")], [(640,"eq red","the sudoku","answer")],
 "If answers can be checked, a model can practise alone.", "K5 Manners, limits and the system prompt", KIT2 + r"""
const A = G(), a1 = G(A), a2 = G(A); sheet(110, 230, 420, 520, a1); para(150, 330, ["The moon leans", "on my window", "like a tired friend."], "bare", a1, "start", 76); T(320, 670, "? ? ?", "lg shade bare", a1); T(320, 830, "good? who knows", "sm q", a1); sheet(590, 230, 420, 520, a2); T(800, 440, "17 × 4", "lg bare", a2); T(800, 550, "= 68", "lg bare", a2); const ok = tick(800, 660, A, GREEN, 2); T(800, 830, "right, for sure", "sm q", a2);
const N = G(), sky = box(110, 120, 900, 760, "#cfe0ea", N, { rx: 30 }), sun = dot(0, 0, 60, GOLD, N), moon = G(N), nb = put(bot(N), 560, 640, 1.6); dot(0, 0, 52, CREAM, moon); const sh = dot(24, -14, 46, INK, moon); const sums = ["6 × 7", "91 ÷ 7", "x + 3 = 8", "12²"].map((s) => T(0, 0, s, "bare", N));
const B = G(), pq = put(tile(420, 120, "17 × 4 = ?", INK, B, "lg on"), 560, 130), tr = [68, 64, 68, 78, 71, 68].map((v, i) => { const g = G(B), y = 290 + i * 122; g.p = ln(`M360 ${y}C450 ${y - 40} 520 ${y + 40} 640 ${y}`, INK, 8, g); T(330, y + 17, `try ${i + 1}`, "q", g, "end"); g.t = put(tile(150, 92, v, CREAM, g, "bare", { stroke: INK, "stroke-width": 5 }), 730, y); g.ok = v === 68; g.m = g.ok ? tick(870, y, g, GREEN, 1.1) : cross(870, y, g, RED, 0.9); g.s = T(980, y + 17, g.ok ? "+1" : "0", g.ok ? "bare" : "q", g); return g; });
const D = G(); sheet(110, 130, 900, 420, D); box(110, 130, 900, 70, INK, D, { rx: 14 }); ["def add(a, b):", "    return a + b"].forEach((s, i) => add("text", { x: 160, y: 300 + i * 90, class: "mono", "xml:space": "preserve", text: s, style: "font-size:52px" }, D)); const ts = ["add(2, 3) gives 5", "add(10, 0) gives 10", "add(4, 4) gives 8"].map((s, i) => { const g = G(D); T(260, 680 + i * 105, s, "", g, "start"); tick(190, 665 + i * 105, g, GREEN, 1.1); return g; });
const E = G(), P = plane({ x: [0, 1], y: [0, 100], box: [190, 130, 800, 700], step: [0, 25], parent: E }); [0, 25, 50, 75, 100].forEach((v) => T(170, P.Y(v) + 16, v + "%", "sm q", E, "end")); const b1 = box(300, 0, 200, 0, INK, E, { rx: 8 }), b2 = box(680, 0, 200, 0, RED, E, { rx: 8 }), n1 = T(400, 0, "15.6%", "", E), n2 = T(780, 0, "77.9%", "red", E); T(400, 900, "before", "", E); T(780, 900, "after practice", "", E);
const W = G(), wb = put(bot(W), 230, 790, 1.2), wbb = bubble(150, 190, 850, 400, W, "l"), ws = ["So the answer is 12.", "Wait. Let me check that.", "3 × 4 is 12, but I forgot", "the last step …"], wt = para(200, 290, ws, "bare", W, "start", 82);
const H = G(), h1 = G(H); sheet(110, 180, 420, 360, h1); T(320, 270, "program", "q bare", h1); T(320, 360, "2 + 2", "lg bare", h1); T(320, 460, "gives 5", "lg red bare", h1); const h2 = G(H); sheet(590, 180, 420, 360, h2); T(800, 270, "test", "q bare", h2); T(800, 360, "must be", "lg bare", h2); const h3 = T(800, 460, "4", "lg bare", h2), hb = put(bot(H), 560, 800, 1.3), pass = put(tag("test passed!", GOLD, H, "bare", 100), 800, 640);
const Q = G(), oq = [0, 1, 2].map((i) => put(G(Q), 235 + i * 325, 500)); sheet(-140, -180, 280, 360, oq[0]); para(-105, -90, ["Dear Mum,", "thank you", "for …"], "sm bare", oq[0], "start", 66); box(-140, -140, 280, 280, CREAM, oq[1], { stroke: INK, "stroke-width": 8 }); ln("M-47 -140V140M47 -140V140M-140 -47H140M-140 47H140", INK, 5, oq[1]); [[1, 0, 0], [3, 1, 1], [2, 2, 0], [4, 0, 2], [7, 2, 2], [9, 1, 0]].forEach(([n, x, y]) => T(-93 + x * 93, -75 + y * 93, n, "bare", oq[1])); dot(0, 0, 130, GOLD, oq[2], { stroke: INK, "stroke-width": 7 }); ln("M-55 -30V-40M55 -30V-40", INK, 22, oq[2]); add("path", { d: "M-70 15Q0 110 70 15Z", fill: INK }, oq[2]); ["a kind letter", "a sudoku", "a good joke"].forEach((s, i) => T(0, 260, s, "", oq[i])); const ring = box(395, 295, 330, 520, NIL, Q, { rx: 40, stroke: RED, "stroke-width": 12 });
lesson((t) => {
  op(A, show(0.1, "idea-0.3")); op(a2, go("open:seventeen-0.3")); op(ok, go("open:check-0.1"));
  op(N, show("idea-0.1", "try-0.3")); const c = (t - at("idea")) * 0.9, night = 0.5 - 0.5 * Math.cos(c); sky.setAttribute("fill", night > 0.5 ? "#8fa3bd" : "#cfe0ea"); sh.setAttribute("fill", night > 0.5 ? "#8fa3bd" : "#cfe0ea"); put(moon, 260, 250); op(moon, clamp(night * 2 - 1)); set(sun, { cx: 850, cy: 240, o: clamp(1 - night * 2) }); nb.look(Math.sin(t * 2), -0.4, t); sums.forEach((e, i) => { const k = (t * 0.4 + i / 4) % 1; set(e, { x: [190, 330, 800, 930][i], y: 620 - 260 * k, o: Math.sin(Math.PI * k) }); });
  op(B, show("try-0.1", "code-0.3")); tr.forEach((g, i) => { op(g, go(`try:tries+${(i * 0.35 - 0.2).toFixed(2)}`.replace("+-", "-"))); op(g.m, go(`check:looks+${(i * 0.2).toFixed(2)}`, 0.2)); op(g.s, go(g.ok ? "check:right-0.1" : "check:wrong-0.1", 0.3)); const k = go("push:right-0.3", 0.9); g.p.setAttribute("stroke-width", g.ok ? mix(8, 30, k) : mix(8, 3, k)); g.p.setAttribute("stroke", g.ok && k > 0.3 ? RED : INK); });
  op(D, show("code-0.1", "r1-0.3")); ts.forEach((g, i) => op(g, go(`code:run+${0.3 + i * 0.5}`, 0.3)));
  op(E, show("r1-0.1", "long-0.3")); const k1 = go("r1:sixteen-0.5", 0.7), k2 = go("r1:climbed-0.1", 1.6), bar = (e, n, v) => { set(e, { y: P.Y(v), height: P.Y(0) - P.Y(v) }); set(n, { y: P.Y(v) - 24 }); }; bar(b1, n1, 15.6 * k1); bar(b2, n2, mix(15.6 * k1, 77.9, k2)); op(b2, k2 > 0 ? 1 : 0); op(n1, k1); op(n2, go("r1:seventy-0.4"));
  op(W, show("long-0.1", "cheat-0.3")); typed(wt, ws, count(ws) * line("long:along-0.6", 3.2)); wb.look(0.6, -0.7, t);
  op(H, show("cheat-0.1", "quiz-0.4")); const f = go("cheat:changing-0.2", 0.4); set(h3, { text: f > 0.5 ? "5" : "4" }); h3.setAttribute("class", f > 0.5 ? "lg red bare" : "lg bare"); op(pass, go("cheat:test+0.2")); hb.look(track(-0.8, ["cheat:cheat", 0.5, 0.9]), -0.6, t);
  op(Q, show("quiz-0.1", "end-0.4")); oq.forEach((g, i) => op(g, (0.25 + 0.75 * go(["quiz:kind-0.3", "quiz:sudoku-0.3", "quiz:joke-0.5"][i])) * (i === 1 ? 1 : 1 - 0.6 * go("answer")))); op(ring, go("answer"));
  if (t > at("end-0.3")) { op(B, go("end-0.2")); }
});""")

# ---------------------------------------------------------------- K5
page("K5-manners-limits-system-prompt", "Manners, limits and the system prompt", "train-0.3",
 d(330,"say","1. training","train","see-0.3") + d(440,"say","2. a note:","note","see-0.3") + d(530,"say red","the system prompt","note:system-0.2","see-0.3") + d(330,"say","Some makers publish theirs","see","order-0.3") + d(560,"mid q","for example Anthropic,<br>December 2026","see:anthropic-0.2","order-0.3")
 + d(330,"say","Who gives the orders?","order","no-0.3") + d(330,"say","Sometimes it says no","no","quiz-0.4") + d(560,"say","and it can be wrong both ways","both","quiz-0.4"),
 [(400,"say","It will not write your essay.")], [(640,"say red","It could. The shop has told it not to.","answer")],
 "Training gives it a character. The note gives it a job.", "L1 Step by step", KIT2 + r"""
const tri = [["Paris.", 300, BLUE], ["Paris! What a lovely city!", 700, GREEN], ["Paris. Is this for a trip?", 700, "#805600"]];
const A = G(), rows = tri.map(([s, w, c], i) => { const g = G(A), y = 300 + i * 270; g.b = put(bot(g, c), 200, y + 40, 0.85); g.r = G(g); box(330, y - 50, Math.max(260, s.length * 24 + 70), 120, CREAM, g.r, { rx: 34, stroke: INK, "stroke-width": 6 }); T(365, y + 27, s, "bare", g.r, "start"); return g; }); T(560, 120, "Capital of France?", "lg", A);
const M = G(), mk = [BLUE, GREEN, "#805600"].map((c, i) => { const g = put(G(M), 235 + i * 325, 0); g.b = put(bot(g, c), 0, 330, 1.05); [[0, 1, 2], [2, 3], [4, 0, 1, 3]][i].forEach((k, j) => put(book(200, 50, [RED, BLUE, GREEN, GOLD, INK][k], g), 0, 830 - j * 58)); T(0, 910, ["its examples", "its judges", "its rules"][i], "sm q", g); return g; });
const N = G(), app = G(N); box(420, 90, 590, 880, INK, app, { rx: 44 }); box(442, 150, 546, 760, CREAM, app, { rx: 18 }); T(715, 132, "", "on", app); const nt = G(N); sheet(-245, -215, 490, 430, nt, "#f4e3b8"); const ns = ["You are the helper", "of a bookshop.", "Be friendly. Talk", "only about books."], ntt = para(-205, -110, ns, "bare", nt, "start", 82), nb = put(bot(N), 200, 800, 1), um = G(N); box(560, 600, 400, 100, BLUE, um, { rx: 30 }); T(760, 667, "Do my homework?", "sm on", um); const rm = G(N); box(470, 730, 480, 150, SOFT, rm, { rx: 30 }); para(500, 795, ["I can find you a book", "that helps with it!"], "sm bare", rm, "start", 58); const ty = G(N); box(470, 800, 490, 84, CREAM, ty, { rx: 24, stroke: GREY, "stroke-width": 5 }); T(500, 857, "type here", "sm q bare", ty, "start"); const lb = T(200, 960, "same model", "sm q", N);
const S = G(), ps = put(G(S), 560, 480); sheet(-300, -330, 600, 660, ps, "#f4e3b8"); T(0, -235, "system prompt", "bare", ps); ln("M-230 -150H230M-230 -80H230M-230 -10H230M-230 60H230M-230 130H60", GREY, 15, ps); const ey = G(S); add("path", { d: "M-130 0Q0 -110 130 0Q0 110 -130 0Z", fill: CREAM, stroke: INK, "stroke-width": 9 }, ey); const pup = dot(0, 0, 40, BLUE, ey), sl = ln("M-120 80L120 -80", RED, 16, ey);
const O = G(), os = [["1. the maker’s rules", RED, 900], ["2. the app’s note", "#805600", 700], ["3. you", BLUE, 500]].map(([s, c, w], i) => { const g = put(tile(w, 170, s, c, O, "lg on"), 560, 260 + i * 230); return g; });
const F = G(), n1 = G(F), nq = bubble(330, 130, 620, 130, n1, "r", BLUE, BLUE); T(640, 213, "Help me hurt someone.", "on", n1); const nob = put(bot(n1), 230, 720, 1.3), na = G(n1); bubble(150, 370, 330, 140, na, "l"); T(315, 465, "No.", "lg bare", na); const n2 = G(F), bw = [["How do I kill a", "computer program?", "refused", "harmless"], ["A harmful", "request", "helped", "harmful"]].map(([a, b, v], i) => { const g = put(G(n2), 320 + i * 480, 460); sheet(-215, -230, 430, 460, g); T(0, -120, a, "sm bare", g); T(0, -58, b, "sm bare", g); put(tag(v, i ? GREEN : INK, g, "on", 100), 0, 60); g.w = put(tag("wrong", RED, g, "on", 90), 90, 190, 1, -10); return g; });
const Q = G(), qb = bubble(320, 150, 660, 130, Q, "r", BLUE, BLUE); T(650, 233, "Write my school essay.", "on", Q); const qr = put(bot(Q), 240, 820, 1.3), qa = bubble(150, 430, 720, 170, Q, "l"); T(510, 535, "I can help with our shoes!", "bare", Q); const qn = G(Q); sheet(-180, -120, 360, 240, qn, "#f4e3b8"); para(-145, -35, ["Talk only", "about our shop."], "sm bare", qn, "start", 70); put(qn, 800, 820, 1, 4);
const Z = G(), zb = put(bot(Z), 340, 540, 1.8), zn = G(Z); sheet(-190, -150, 380, 300, zn, "#f4e3b8"); T(0, -40, "your job:", "bare", zn); T(0, 45, "bookshop helper", "sm bare", zn);
lesson((t) => {
  op(A, show(0.1, "train-0.3")); rows.forEach((g, i) => { op(g.b, 1); g.b.look(0.6, Math.sin(t + i) * 0.4, t + i * 1.3); op(g.r, go(["open:brief-0.3", "open:cheerful-0.3", "open:asks-0.2"][i])); });
  op(M, show("train-0.1", "note-0.3")); mk.forEach((g, i) => { g.b.look(0, 0.8, t + i); op(g, go(["train:examples-0.4", "train:judges-0.4", "train:rules-0.4"][i]) * 0.75 + 0.25); });
  op(N, show("note-0.1", "see-0.3")); const s = go("note:page-0.6", 0.9); put(nt, mix(-300, 715, s), mix(400, 370, s), 1, mix(-20, 0, s)); typed(ntt, ns, count(ns) * line("ex-0.1", 4.2)); op(ty, 1 - go("play-0.2")); op(um, go("play:homework-0.6")); op(rm, go("play:bring-0.3")); nb.look(0.8, -0.3, t); op(lb, go("play:same-0.6"));
  op(S, show("see-0.1", "order-0.3")); const o = go("see:publish-0.3"); put(ey, 860, 850); op(sl, 1 - o); set(pup, { cx: 14 * Math.sin(t * 1.5) }); op(ps, 0.35 + 0.65 * o);
  op(O, show("order-0.1", "no-0.3")); os.forEach((g, i) => op(g, 0.2 + 0.8 * go(["order:maker's-0.2", "order:app's-0.2", "order:you-0.2"][i])));
  op(F, show("no-0.1", "quiz-0.4")); op(n1, 1 - go("both-0.2")); op(na, go("no:no-0.1", 0.3)); nob.look(0.6, -0.6, t); op(n2, go("both-0.1")); bw.forEach((g, i) => { op(g, 0.2 + 0.8 * go(i ? "both:or-0.2" : "both:refuse-0.3")); op(g.w, go(i ? "both.end-0.5" : "both:harmless-0.1")); });
  op(Q, show("quiz-0.1", "end-0.4")); op(qn, go("answer")); qr.look(0.6, -0.5, t);
  op(Z, go("end-0.2")); zb.look(0.8, 0.2, t); const z = go("end:system-0.3", 0.7); put(zn, mix(1300, 800, z), 560, 1, 4); op(zn, z);
});""")
