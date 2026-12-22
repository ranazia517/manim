"""Module C, Your first conversations: words and pictures of its five lessons."""
from kit import *

script("C1-your-first-prompt", title="Your first prompt", yt="How to Write Your First AI Prompt (No Tricks Needed) | ABC of LLMs C1",
 about="A prompt is just the message you send. You do not need code words. You need to say what you want, what you have, and what the limits are. We turn a two-word question into one that gets dinner on the table.",
 learn=["What a prompt is", "Why a vague question gets a vague answer", "Three things to say: what you want, what you have, your limits", "Why everyday words are enough"],
 refs=["OpenAI, Prompt engineering guide: https://platform.openai.com/docs/guides/prompt-engineering", "Anthropic, Prompt engineering overview: https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview", "Google, Gemini prompting strategies: https://ai.google.dev/gemini-api/docs/prompting-strategies", "The answers shown in this lesson are examples written for the video."],
 tags=["how to use ChatGPT", "first prompt", "prompt for beginners", "AI for beginners"],
 lines=[
 ("open", "Open any chatbot, and you see an empty box. The message you write there is called a prompt.", .8, "The empty box"),
 ("vague", "Let's try one. Dinner ideas. You send it, and back comes a list that could be for anybody.", .9),
 ("why", "That is no surprise. The model cannot see your kitchen. It only knows the words you give it.", .9, "What to say"),
 ("want", "So tell it three things. First, what you want. A dinner for four people.", .7),
 ("have", "Second, what you have. Eggs, rice and tomatoes.", .7),
 ("limit", "Third, your limits. Twenty minutes, and no oven.", .8),
 ("good", "Now the answer fits. Fried rice with egg and tomato, ready in twenty minutes.", 1),
 ("plain", "You need no code words. Write the way you would ask a helpful neighbor. Small spelling mistakes are fine too.", .9, "Everyday words"),
 ("quiz", "Your turn. Someone writes, Help me with a birthday. What would you add?", 4.5, "Your turn"),
 ("answer", "Maybe this. A party for a seven year old, ten children, indoors, on a small budget.", 1),
 ("end", "Say what you want, what you have, and your limits.", 1)])

script("C2-say-who-it-is-for", title="Say who it is for", yt="One Question, Three Very Different AI Answers | ABC of LLMs C2",
 about="The same question can have many good answers. A child, a student and a busy friend each need a different one. Learn the four small words that change everything: goal, audience, length and tone.",
 learn=["Why one question has many good answers", "How naming the reader changes the words", "How to set the length and the tone", "A sentence you can reuse"],
 refs=["OpenAI, Prompt engineering guide: https://platform.openai.com/docs/guides/prompt-engineering", "NASA Space Place, Why is the sky blue?: https://spaceplace.nasa.gov/blue-sky/en/", "The answers shown in this lesson are examples written for the video."],
 tags=["prompting", "audience", "tone", "AI writing", "how to prompt"],
 lines=[
 ("open", "Why is the sky blue? One question. But who is asking?", .8, "Who is asking?"),
 ("child", "For a child of five, you might say, sunlight has all the colors, and the air throws the blue around the most.", .8),
 ("student", "For a student before an exam, you would add scattering, and wavelength.", .8),
 ("friend", "And a busy friend wants just one line. Air scatters blue light more than red.", .9),
 ("same", "All three are right. The model can write any of them. It just needs to know who will read it.", .9, "Four things to say"),
 ("four", "So say four things. The goal, the reader, the length, and the tone.", 1),
 ("use", "Here is one. Write a thank-you note, to my old teacher, in four sentences, warm but not silly.", 1.2),
 ("change", "Now change one word. Make it funny, and you get a new note. Everything else stays.", .9),
 ("quiz", "Your turn. Write that I am sick today. Which of the four matters most here?", 4.5, "Your turn"),
 ("answer", "The reader. A note to your boss and a note to your best friend sound very different.", 1),
 ("end", "Tell it who will read it.", 1)])

script("C3-ask-again", title="Ask again", yt="Stop Rewriting Your Prompt. Just Ask Again. | ABC of LLMs C3",
 about="The first answer is a first draft. You can say what is wrong, ask for less, ask for more, and shape it step by step. And you will learn the moment when it is better to start a new chat.",
 learn=["Why the first answer is only a draft", "How to correct a chatbot in a few words", "Why very long chats can go wrong", "When to start a new chat"],
 refs=["Laban et al., LLMs Get Lost In Multi-Turn Conversation (2025): https://arxiv.org/abs/2505.06120", "Liu et al., Lost in the Middle: How Language Models Use Long Contexts (2023): https://arxiv.org/abs/2307.03172", "The answers shown in this lesson are examples written for the video."],
 tags=["follow-up questions", "chat with AI", "new chat", "how to use AI"],
 lines=[
 ("open", "You asked, and the answer is almost right. Do not start over. Just reply.", .8, "The first draft"),
 ("plan", "Say you asked for a day out with your grandmother. Back comes a museum, a tower and a long walk.", .9),
 ("less", "You write, less walking please. The long walk becomes a boat ride.", .9, "Shape it"),
 ("more", "You write, add a place for lunch. Now there is a table by the river.", .9),
 ("wrong", "And if something is wrong, say so. The museum is closed on Mondays. It should fix the plan.", .9),
 ("how", "Each message builds on the ones before, because the whole chat is read again every time.", .9),
 ("long", "That is also the catch. In a very long chat, old wishes and old mistakes stay in the pile, and they can confuse the model.", 1, "When to start fresh"),
 ("fresh", "So for a new topic, open a new chat. Bring only what matters.", .9),
 ("quiz", "Your turn. You have planned the day out. Now you need a letter for a job. Same chat, or a new one?", 4.5, "Your turn"),
 ("answer", "A new one. The job letter does not need the boat ride.", 1),
 ("end", "The first answer is a draft. Reply, fix, and start fresh.", 1)])

script("C4-speak-show-and-share", title="Speak, show and share", yt="Talk to AI, Show It a Photo, Give It a File | ABC of LLMs C4",
 about="You do not have to type. Many chatbots can listen, look at a photo and read a file. See what that is good for, from a plant with sick leaves to a letter of thirty pages, and what to cover up before you share.",
 learn=["How to talk instead of type", "What a photo can do that words cannot", "How to ask about a long file", "What to check, and what to cover first"],
 refs=["OpenAI Help Center, ChatGPT voice and image features: https://help.openai.com/", "Google, Gemini Apps Help: https://support.google.com/gemini/", "Anthropic, Claude Help Center: https://support.claude.com/", "The answers shown in this lesson are examples written for the video. What each app can do changes often, so check its help pages."],
 tags=["ChatGPT voice", "AI photo", "upload PDF to AI", "multimodal AI"],
 lines=[
 ("open", "Typing is not the only way in. Many chatbots can also listen, look and read.", .8, "Three more ways in"),
 ("speak", "Press the microphone, and just talk. That helps small children, tired eyes, and hands that are busy cooking.", .9),
 ("show", "Or take a photo. Here is my plant. What are these brown spots? That is hard to put into words, and easy to show.", 1),
 ("menu", "The same trick reads a menu in another language, or a strange button on a washing machine.", .9),
 ("file", "And you can share a file. Thirty pages, and you ask, what do I have to do, and by when?", .9, "Share a file"),
 ("three", "Out come three lines, and the page where each one stands. Now you can look for yourself.", 1),
 ("care", "Two warnings. It can misread a blurry photo. And it sees everything you share, so cover names and numbers first.", 1, "Two warnings"),
 ("quiz", "Your turn. Your heater shows a blinking code that you do not know. What is the fastest way to ask?", 4.5, "Your turn"),
 ("answer", "Take a photo of the display, and ask what the code means. Then check it in the manual.", 1),
 ("end", "Speak it, show it, or share it. Then check it.", 1)])

script("C5-check-the-answer", title="Check the answer", yt="3 Quick Ways to Check an AI Answer | ABC of LLMs C5",
 about="A chatbot sounds just as sure when it is wrong. You do not need to check everything, but you do need to know how. Here are three quick tests, and one rule for the things that really matter.",
 learn=["Why a confident voice proves nothing", "Test 1: open the source", "Test 2: look in a second place", "Test 3: try it yourself", "When to ask a person instead"],
 refs=["Stanford History Education Group, Civic Online Reasoning, on reading sideways: https://cor.inquirygroup.org/", "Wineburg and McGrew, Lateral Reading (2019): https://doi.org/10.1177/016146811912101102", "The answers shown in this lesson are examples written for the video."],
 tags=["fact checking", "AI mistakes", "is ChatGPT right", "verify AI answers"],
 lines=[
 ("open", "One of these two answers is wrong. Can you hear which one?", .8, "Which one is wrong?"),
 ("same", "The heart of an adult beats about seventy times a minute. Or, about twenty times a minute. Both sound just as sure.", 1.2),
 ("so", "It is the second one that is wrong. The voice does not tell you. So here are three quick tests.", .9),
 ("source", "One. Ask, where is this from? Then open the page, and see if it really says that.", .9, "Three quick tests"),
 ("second", "Two. Look in a second place. A school book, an official page, someone who knows.", .9),
 ("self", "Three. Try it yourself. Put two fingers on your wrist, and count for thirty seconds. Then double it.", 1.2),
 ("small", "You do not have to check a joke, or a story. Check what you will act on.", .9, "What to check"),
 ("big", "And for your health, your money, or the law, ask a person who is trained for it.", 1),
 ("quiz", "Your turn. The chatbot says your train leaves at nine forty. How do you check?", 4.5, "Your turn"),
 ("answer", "Open the railway's own page. It is the second place, and it is up to date.", 1),
 ("end", "Open the source. Look twice. Try it yourself.", 1)])

THREE = r"""
// The three things to say, as cards with a small picture each.
const cards3 = (p, rows) => rows.map(([a, b, c], i) => { const g = G(p), y = 110 + i * 300; box(105, y, 910, 250, CREAM, g, { rx: 24, stroke: c, "stroke-width": 7 }); T(420, y + 100, a, "", g, "start").style.fill = c; T(420, y + 180, b, "bare", g, "start"); g.pic = put(G(g), 255, y + 125); return g; });
const clock = (p, r = 85) => { const g = G(p); dot(0, 0, r, CREAM, g, { stroke: INK, "stroke-width": 9 }); add("path", { d: `M0 0V${-r + 14}A${r - 14} ${r - 14} 0 0 1 ${((r - 14) * Math.sin(2.094)).toFixed(1)} ${(-(r - 14) * Math.cos(2.094)).toFixed(1)}Z`, fill: GOLD }, g); ln(`M0 0V${-r + 22}`, INK, 8, g); return g; };
const eggs = (p) => { const g = G(p); add("ellipse", { cx: -75, cy: 10, rx: 34, ry: 44, fill: "#f0dcc0", stroke: INK, "stroke-width": 5 }, g); add("path", { d: "M-32 10H52Q46 62 10 62Q-26 62 -32 10Z", fill: BLUE }, g); add("path", { d: "M-30 8Q10 -40 50 8Z", fill: CREAM, stroke: INK, "stroke-width": 4 }, g); dot(98, 18, 40, RED, g); add("path", { d: "M78 -18L98 -8L118 -18L104 -30H92Z", fill: GREEN }, g); return g; };
"""

# ---------------------------------------------------------------- C1
page("C1-your-first-prompt", "Your first prompt", "vague-0.3",
 d(330,"say","too vague","vague","why-0.3") + d(430,"mid q","an answer for anybody","vague:back","why-0.3") + d(330,"say","It only knows<br>your words","why","want-0.3")
 + d(330,"say","1. what you want","want","good-0.3") + d(430,"say","2. what you have","have","good-0.3") + d(530,"say","3. your limits","limit","good-0.3") + d(330,"say red","Now it fits","good","plain-0.3") + d(330,"say","everyday words","plain","quiz-0.4") + d(430,"mid q","small mistakes are fine","plain:small","quiz-0.4"),
 [(400,"say","“Help with a birthday.”"), (490,"say","What would you add?")], [(640,"say red","who, how many, where, how much money","answer")],
 "Say what you want, what you have, and your limits", "C2 Say who it is for", CHAT + THREE + r"""
const A = G(); sheet(110, 95, 900, 880, A); box(110, 95, 900, 80, INK, A, { rx: 14 }); const inb = box(150, 820, 820, 110, CREAM, A, { rx: 50, stroke: INK, "stroke-width": 6 }), cur = box(205, 846, 6, 58, INK, A), lab = T(560, 700, "your prompt goes here", "red", A), dn = add("path", { d: arrow(560, 722, 560, 806, 15), fill: RED }, A);
const B = G(), b1 = me(B, 120, ["Dinner ideas"], 340), list = ["Pizza", "Lentil soup", "Steak", "Fish curry", "Salad", "Pasta"], b2 = it(B, 290, list, 420), who = [0, 1, 2, 3].map((i) => { const m = put(man([RED, BLUE, GREEN, INK][i], B), 660 + (i % 2) * 210, 470 + Math.floor(i / 2) * 260, 0.85); return m; });
const D = G(), kit = G(D); box(105, 230, 420, 560, CREAM, kit, { rx: 20, stroke: INK, "stroke-width": 6 }); T(315, 200, "your kitchen", "q", kit); ln("M125 505H505M125 760H505", "#b0894f", 14, kit); put(eggs(kit), 315, 440, 1.25); box(180, 610, 110, 140, GREY, kit, { rx: 12 }); box(330, 640, 130, 110, GOLD, kit, { rx: 12 }); const wall = box(585, 150, 36, 760, INK, D), rb = put(bot(D), 850, 520, 1.25), wd = tile(320, 110, "Dinner ideas", BLUE, D);
const E = G(), cs = cards3(E, [["What you want", "dinner for four", RED], ["What you have", "eggs, rice, tomatoes", BLUE], ["Your limits", "20 minutes, no oven", GREEN]]); [0, 1, 2, 3].forEach((i) => put(man([RED, BLUE, GREEN, INK][i], cs[0].pic), -84 + i * 56, 0, 0.42)); put(eggs(cs[1].pic), -5, -5, 1); clock(cs[2].pic);
const F = G(), f1 = me(F, 90, ["Dinner for four, please.", "I have eggs, rice, tomatoes.", "20 minutes, no oven."], 660), ans = ["Fried rice with egg and tomato", "1. Boil the rice: 12 minutes", "2. Fry the tomatoes: 4 minutes", "3. Add egg and rice: 4 minutes"], f2 = it(F, 370, ans, 760), plate = put(G(F), 560, 850); add("ellipse", { cx: 0, cy: 40, rx: 230, ry: 60, fill: CREAM, stroke: INK, "stroke-width": 7 }, plate); add("path", { d: "M-150 40Q-120 -60 0 -62Q120 -60 150 40Z", fill: "#f0dcc0" }, plate); [[-70, 0], [-10, -30], [50, 5], [90, 20], [-110, 25]].forEach(([x, y], i) => dot(x, y, 14, i % 2 ? GOLD : RED, plate)); const steam = [-60, 0, 60].map(() => ln("", GREY, 7, plate));
const H = G(), h1 = me(H, 330, ["wat can i cook wiht eggs, plz"], 700), h2 = it(H, 520, ["Try an omelette. Here is how …"], 740), ok = tick(230, 400, H, GREEN, 1.4), nb = put(man(BLUE, H), 890, 820, 1), rb2 = put(bot(H), 230, 820, 0.9);
const Q = G(), q1 = me(Q, 130, ["Help me with a birthday."], 620), adds = [["7 years old", RED], ["10 children", BLUE], ["indoors", GREEN], ["small budget", INK]].map(([s, c]) => tile(380, 130, s, c, Q)), cake = put(G(Q), 560, 420); box(-150, -10, 300, 120, "#f0dcc0", cake, { rx: 16, stroke: INK, "stroke-width": 6 }); box(-150, -10, 300, 40, RED, cake, { rx: 16 }); const fl = [-90, -30, 30, 90].map((x) => { box(x - 7, -70, 14, 60, BLUE, cake); return add("ellipse", { cx: x, cy: -88, rx: 10, ry: 18, fill: GOLD }, cake); });
lesson((t) => {
  op(A, show(0.05, "vague-0.3")); op(cur, t % 1 < 0.55 ? 1 : 0); [lab, dn].forEach((e) => op(e, go("open:message-0.3"))); set(inb, { stroke: t > at("open:message-0.3") ? RED : INK });
  op(B, show("vague-0.1", "why-0.3")); op(b1, go("vague:dinner-0.3", 0.3)); op(b2, go("vague:back-0.3", 0.3)); typed(b2.t, list, count(list) * line("vague:back", 2)); who.forEach((g, i) => op(g, go(`vague+${(0.3 + i * 0.2).toFixed(1)}`)));
  op(D, show("why-0.1", "want-0.3")); const k = go("why:only-0.4", 1.4); put(wd, mix(315, 850, k), 870, 1); op(wd, go("why:only-0.6", 0.3)); rb.look(-1, 0.2 + 0.8 * k, t); set(wall, { height: 640 });
  const end = t > at("end-0.3"); op(E, end ? go("end-0.2") : show("want-0.1", "good-0.3")); cs.forEach((g, i) => op(g, end ? 1 : go(["want", "have:have-0.3", "limit:limits-0.3"][i])));
  op(F, show("good-0.1", "plain-0.3")); op(f2, go("good:fits-0.3", 0.3)); typed(f2.t, ans, count(ans) * line("good:fits", 3)); op(plate, go("good:fried")); steam.forEach((e, i) => { let s = ""; for (let j = 0; j <= 12; j++) s += `${j ? "L" : "M"}${(-60 + i * 60 + 9 * Math.sin(j * 0.9 + t * 4 + i)).toFixed(1)} ${-75 - j * 5}`; set(e, { d: s }); });
  op(H, show("plain-0.1", "quiz-0.4")); op(ok, go("plain:fine-0.3")); op(h2, go("plain:helpful")); rb2.look(0.6, -0.6, t);
  op(Q, show("quiz-0.1", "end-0.4")); fl.forEach((e, i) => set(e, { ry: 18 + 3 * Math.sin(t * 9 + i * 2) })); adds.forEach((g, i) => pop(g, 350 + (i % 2) * 420, 650 + Math.floor(i / 2) * 165, go(["answer:seven-0.2", "answer:ten-0.2", "answer:indoors-0.2", "answer:small-0.2"][i])));
});""")

FOUR = r"""
const four = (p, y0, vals) => ["goal", "reader", "length", "tone"].map((s, i) => { const g = G(p), x = 110 + (i % 2) * 460, y = y0 + Math.floor(i / 2) * 215, c = [RED, BLUE, GREEN, "#805600"][i]; g.box = box(x, y, 440, 195, CREAM, g, { rx: 20, stroke: c, "stroke-width": 7 }); T(x + 30, y + 72, s, "", g, "start").style.fill = c; g.v = T(x + 30, y + 148, vals[i], "bare", g, "start"); return g; });
"""

# ---------------------------------------------------------------- C2
page("C2-say-who-it-is-for", "Say who it is for", "child-0.3",
 d(330,"say","for a child","child","student-0.3") + d(330,"say","for an exam","student","friend-0.3") + d(330,"say","for a busy friend","friend","same-0.3") + d(330,"say","all three are right","same","four-0.3") + d(430,"mid q","Who will read it?","same:needs-0.4","four-0.3")
 + d(330,"say","say four things","four","change-0.3") + d(330,"say","change one word","change","quiz-0.4") + d(430,"mid q","the rest stays","change:everything-0.2","quiz-0.4"),
 [(400,"say","“Write that I am sick.”"), (490,"say","Which of the four?")], [(640,"eq red","the reader","answer")],
 "Tell it who will read it", "C3 Ask again", CHAT + FOUR + r"""
const A = G(), sky = box(105, 95, 910, 520, "#a9cbe6", A, { rx: 24 }), sun = dot(840, 250, 75, GOLD, A), rays = G(A), cl = [0, 1].map(() => { const g = G(A); dot(-60, 0, 46, CREAM, g); dot(0, -24, 62, CREAM, g); dot(66, 0, 48, CREAM, g); box(-66, 0, 136, 47, CREAM, g, { rx: 20 }); return g; }), ask = tile(520, 130, "Why is the sky blue?", INK, A), trio = [[RED, 0.65], [BLUE, 0.85], [GREEN, 1]].map(([c, s], i) => { const g = put(man(c, A), 290 + i * 270, 860 + (1 - s) * 90, s); return g; }); for (let i = 0; i < 12; i++) add("path", { d: `M0 -92V-122`, stroke: GOLD, "stroke-width": 11, "stroke-linecap": "round", transform: `rotate(${i * 30})` }, rays);
const B = G(), rows = [[RED, 0.62, ["Sunlight has all the colors.", "Air throws the blue around", "the most."]], [BLUE, 0.8, ["Rayleigh scattering: short", "wavelengths scatter the most,", "so blue comes from all sides."]], [GREEN, 0.95, ["Air scatters blue light", "more than red."]]].map(([c, s, l], i) => { const g = G(B), y = 90 + i * 305; put(man(c, g), 185, y + 130 + (1 - s) * 60, s); const h = l.length * 62 + 44; box(300, y + (230 - h) / 2, 650, h, SOFT, g, { rx: 30 }); g.t = para(330, y + (230 - h) / 2 + 66, l, "bare sm", g, "start", 62); g.l = l; g.ok = tick(985, y + 115, B, GREEN, 0.9); return g; });
const vals = ["a thank-you note", "my old teacher", "four sentences", "warm, not silly"], C2 = G(), fs = four(C2, 90, vals), note = sheet(110, 545, 900, 420, C2), warm = ["Dear Ms. Noor, thank you for your patience.", "You never laughed at my questions.", "I still use what you taught me.", "I hope you are well."], fun = ["Dear Ms. Noor, I can finally do fractions.", "Now I cut every pizza fairly.", "My brother is not happy about it.", "Thank you for that."], nt = para(160, 640, warm, "bare sm", C2, "start", 88);
const Q = G(), q1 = me(Q, 110, ["Write that I am sick today."], 640), L2 = [["to my boss", INK, ["Dear Ms. Reed,", "I am unwell and", "cannot come in", "today."]], ["to my best friend", GREEN, ["Ugh. Sick.", "No football", "today. Save me", "some cake!"]]].map(([h, c, l], i) => { const g = G(Q), x = 110 + i * 460; box(x, 330, 440, 560, CREAM, g, { rx: 20, stroke: c, "stroke-width": 7 }); box(x, 330, 440, 110, c, g, { rx: 20 }); T(x + 220, 402, h, "on", g); g.t = para(x + 45, 530, l, "bare", g, "start", 80); g.l = l; return g; });
lesson((t) => {
  op(A, show(0.05, "child-0.3")); cl.forEach((g, i) => put(g, 250 + i * 330 + 10 * t, 210 + i * 130, 1 - 0.25 * i)); put(rays, 840, 250, 1, t * 8); pop(ask, 440, 520, go("open", 0.3)); trio.forEach((g, i) => op(g, go(`open:who+${(i * 0.25).toFixed(2)}`)));
  op(B, show("child-0.1", "four-0.3")); rows.forEach((g, i) => { op(g, go(["child", "student", "friend"][i])); typed(g.t, g.l, count(g.l) * line(["child:sunlight-0.2", "student:scattering-0.8", "friend:air-0.2"][i], 2.6)); op(g.ok, go(`same+${(i * 0.25).toFixed(2)}`)); });
  const end = t > at("end-0.3"), ch = end ? 0 : go("change:funny-0.2", 0.3), w = go("use:sentences-0.2", 2.2); op(C2, end ? go("end-0.2") : show("four-0.1", "quiz-0.4")); fs.forEach((g, i) => { op(g, end ? 1 : go("four:" + ["goal", "reader", "length", "tone"][i] + "-0.2")); op(g.v, end ? 1 : go("use:" + ["thank-you", "teacher", "four", "warm"][i] + "-0.2")); }); set(fs[1].box, { fill: end ? "#f3dfa8" : CREAM }); set(fs[3].box, { fill: ch > 0.5 ? "#f3dfa8" : CREAM }); set(fs[3].v, { text: ch > 0.5 ? "funny" : vals[3] });
  op(note, end ? 1 : go("use")); const f = ch > 0; typed(nt, f ? fun : warm, end ? 99 : f ? count(fun) * line("change:funny", 2) : count(warm) * w); 
  op(Q, show("quiz-0.1", "end-0.4")); L2.forEach((g, i) => { op(g, go(i ? "answer:friend-1.2" : "answer:boss-0.8")); typed(g.t, g.l, count(g.l) * line(i ? "answer:friend-0.8" : "answer:boss-0.4", 1.4)); });
});""")

# ---------------------------------------------------------------- C3
page("C3-ask-again", "Ask again", "plan-0.3",
 d(330,"say","the first draft","plan","less-0.3") + d(330,"say","ask for less","less","more-0.3") + d(330,"say","ask for more","more","wrong-0.3") + d(330,"say red","say what is wrong","wrong","how-0.3") + d(330,"say","It reads the whole chat, every time","how","long-0.3")
 + d(330,"say","old mistakes stay in the pile","long","fresh-0.3") + d(330,"say","new topic, new chat","fresh","quiz-0.4"),
 [(400,"say","Next, a job letter."), (490,"say","Same, or a new chat?")], [(640,"eq red","a new one","answer")],
 "The first answer is a draft. Reply, fix, and start fresh.", "C4 Speak, show and share", CHAT + r"""
// The day out: four places, each with its own small picture.
const icon = { museum: (g) => { add("path", { d: "M-70 -30L0 -72L70 -30Z", fill: INK }, g); for (const x of [-48, -16, 16, 48]) box(x - 8, -22, 16, 66, INK, g); box(-70, 48, 140, 16, INK, g); }, tower: (g) => { box(-26, -62, 52, 126, RED, g); add("path", { d: "M-38 -58L0 -92L38 -58Z", fill: INK }, g); box(-10, -30, 20, 30, CREAM, g); box(-10, 22, 20, 42, INK, g); }, walk: (g) => { ln("M-72 50Q-20 40 -30 0Q-40 -40 20 -40Q70 -40 72 -66", GOLD, 13, g, { "stroke-dasharray": "24 18" }); }, boat: (g) => { add("path", { d: "M-70 14H70L46 54H-46Z", fill: BLUE }, g); add("path", { d: "M-4 4V-74L-56 4ZM6 4V-60L48 4Z", fill: CREAM, stroke: INK, "stroke-width": 5 }, g); }, lunch: (g) => { dot(0, 0, 56, CREAM, g, { stroke: INK, "stroke-width": 7 }); dot(0, 0, 32, GOLD, g); }, market: (g) => { add("path", { d: "M-70 -20L-54 -62H54L70 -20Z", fill: RED }, g); box(-58, -20, 116, 80, "#b0894f", g); for (const x of [-34, 0, 34]) dot(x, 6, 15, [GREEN, GOLD, BLUE][(x + 34) / 34], g); } };
const A = G(), sh = sheet(110, 330, 900, 640, A), tag = T(960, 395, "draft 1", "q sm", A, "end"), stop = [["museum", "Museum", 0], ["market", "Old market", 0], ["tower", "Tower", 1], ["walk", "Long walk", 2], ["boat", "Boat ride", 2], ["lunch", "Lunch by the river", 3]].map(([k, s, r]) => { const g = G(A); g.r = r; icon[k](put(G(g), 215, 0, 0.75)); T(325, 18, s, "bare", g, "start"); return g; });
const bub = [["Plan a day out with my grandmother."], ["Less walking, please."], ["Add a place for lunch."], ["The museum is closed on Mondays."]].map((l) => me(A, 130, l, l[0].length * 22 + 100)), X1 = cross(900, 0, A, RED, 1);
const B = G(), rd = ["Plan a day out …", "Museum, tower, long walk", "Less walking, please.", "Museum, tower, boat", "Add a place for lunch."].map((s, i) => { const g = G(B), mine = i % 2 === 0, w = 530; box(mine ? 170 : 110, 130 + i * 155, w, 120, mine ? BLUE : SOFT, g, { rx: 30 }); T(mine ? 205 : 140, 205 + i * 155, s, mine ? "on sm" : "bare sm", g, "start"); return g; }), beam = add("rect", { x: 95, width: 620, height: 150, rx: 24, fill: GOLD, "fill-opacity": 0.35, stroke: GOLD, "stroke-width": 7 }, B), rb = put(bot(B), 880, 500, 1.1);
const D = G(), U = rng(5), pile = Array.from({ length: 20 }, (_, i) => { const g = G(D), old = i % 5 === 2; box(-170, -20, 340, 40, old ? RED : i % 2 ? BLUE : SOFT, g, { rx: 24 }); if (old) T(0, 13, i % 10 === 2 ? "long walk" : "old mistake", "on sm", g); g.at = [290 + (i % 2) * 90, 955 - i * 44, (U() - 0.5) * 3]; return g; }), rb3 = put(bot(D), 840, 640, 1.1), qs = [[720, 400], [850, 340], [970, 420]].map(([x, y]) => T(x, y, "?", "lg", D));
const E = G(), nw = G(E); sheet(560, 180, 450, 640, nw); box(560, 180, 450, 80, INK, nw, { rx: 14 }); T(785, 234, "new chat", "on", nw); const n1 = G(E); box(610, 310, 360, 170, BLUE, n1, { rx: 30 }); para(645, 378, ["Help me write", "a job letter."], "on", n1, "start", 62); const od = G(E); sheet(110, 180, 400, 640, od); box(110, 180, 400, 80, GREY, od, { rx: 14 }); T(310, 234, "old chat", "bare", od); for (let i = 0; i < 9; i++) box(i % 2 ? 140 : 210, 285 + i * 58, 270, 44, [BLUE, SOFT, RED][(i * 4) % 3], od, { rx: 18 }); const okk = tick(785, 900, E, GREEN, 1.7);
lesson((t) => {
  const end = t > at("end-0.3"), st = end ? 9 : t < at("less") ? 0 : t < at("more") ? 1 : t < at("wrong") ? 2 : 3; op(A, end ? go("end-0.2") : show(0.05, "how-0.3")); op(sh, end ? 1 : go("open:almost-0.4")); op(tag, op(sh, end ? 1 : go("open:almost-0.4")) && 1); set(tag, { text: "draft " + (end ? 4 : t > at("wrong:fix-0.2") ? 4 : t > at("more:table") ? 3 : t > at("less:becomes") ? 2 : 1), o: end ? 1 : go("open:almost-0.4") });
  bub.forEach((g, i) => op(g, end ? (i === 3 ? 1 : 0) : i === 0 ? show(0.4, "less-0.1") : show(["", "less:less-0.3", "more:add-0.3", "wrong:museum-0.4"][i], ["", "more-0.1", "wrong-0.1", "how-0.3"][i])));
  const sw = end ? 1 : go("less:becomes-0.1", 0.6), ad = end ? 1 : go("more:table-0.3"), fx = end ? 1 : go("wrong:fix-0.2", 0.6), base = [go("open:almost"), 0, go("open:almost+0.3"), go("open:almost+0.6"), 0, 0].map((v) => (end ? 1 : v)); const v = [base[0] * (1 - fx), fx, base[2], base[3] * (1 - sw), sw, ad]; stop.forEach((g, i) => { op(g, v[i]); put(g, 0, 470 + g.r * 142); }); set(X1, { d: `M878 448L922 492M922 448L878 492`, o: end ? 0 : show("wrong:closed", "wrong:fix-0.2") });
  op(B, show("how-0.1", "long-0.3")); const u = ((t - at("how:before")) / 1.5) % 1; set(beam, { y: 115 + 620 * clamp(u * 1.15), o: t > at("how:before") ? 1 : 0 }); rb.look(-1, -0.8 + 1.6 * clamp(u), t);
  op(D, show("long-0.1", "fresh-0.3")); pile.forEach((g, i) => { const k = clamp((t - at("long") - i * 0.18) / 0.25); put(g, g.at[0], g.at[1] - 60 * (1 - k), 1, g.at[2]); op(g, k); }); qs.forEach((e, i) => op(e, go(`long:confuse+${i * 0.2}`))); rb3.look(-1, 0, t);
  const qz = t > at("quiz-0.2"); op(E, qz ? show("quiz-0.1", "end-0.4") : show("fresh-0.1", "quiz-0.4")); op(od, qz ? 1 - 0.7 * go("answer") : 1 - 0.6 * go("fresh:open")); op(nw, qz ? 1 : go("fresh:open-0.2")); op(n1, qz ? go("answer:letter-0.4") : go("fresh:bring")); op(okk, qz ? go("answer:one-0.2") : 0);
});""")

SENSE = r"""
const mic = (p) => { const g = G(p); box(-34, -100, 68, 130, RED, g, { rx: 34 }); ln("M-62 -20Q-62 58 0 58Q62 58 62 -20M0 58V96M-40 96H40", INK, 12, g); return g; };
const cam = (p) => { const g = G(p); box(-100, -60, 200, 140, BLUE, g, { rx: 22 }); box(-40, -86, 80, 40, BLUE, g, { rx: 10 }); dot(0, 12, 46, CREAM, g); dot(0, 12, 28, INK, g); dot(70, -34, 9, GOLD, g); return g; };
const doc = (p) => { const g = G(p); add("path", { d: "M-72 -100H32L72 -58V100H-72Z", fill: CREAM, stroke: INK, "stroke-width": 8, "stroke-linejoin": "round" }, g); for (let i = 0; i < 5; i++) box(-46, -50 + i * 28, i === 4 ? 50 : 92, 9, GREY, g); return g; };
const leafy = (p) => { const g = G(p); box(-60, 60, 120, 90, "#b0522d", g, { rx: 8 }); box(-74, 46, 148, 28, "#b0522d", g, { rx: 6 }); for (const [a, s] of [[-58, 1], [-22, 1.15], [18, 1.2], [55, 1]]) { const l = add("g", { transform: `translate(0 50) rotate(${a}) scale(${s})` }, g); add("path", { d: "M0 0Q-46 -70 0 -150Q46 -70 0 0Z", fill: GREEN }, l); ln("M0 -6V-130", "#2d5a38", 5, l); if (a !== 18) { dot(-8, -80, 10, "#6b4423", l); dot(10, -52, 7, "#6b4423", l); dot(6, -108, 6, "#6b4423", l); } } return g; };
"""

# ---------------------------------------------------------------- C4
page("C4-speak-show-and-share", "Speak, show and share", "speak-0.3",
 d(330,"say","1. speak","speak","show-0.3") + d(330,"say","2. show","show","file-0.3") + d(430,"mid q","hard to say, easy to show","show:hard-0.2","menu-0.3") + d(430,"mid q","read signs and buttons","menu","file-0.3") + d(330,"say","3. share a file","file","care-0.3") + d(430,"mid q","ask for the page numbers","three:page-0.4","care-0.3")
 + d(330,"say red","It can misread","care","quiz-0.4") + d(430,"say red","It sees everything","care:sees-0.4","quiz-0.4"),
 [(400,"say","A heater blinks a code."), (490,"say","Fastest way to ask?")], [(640,"eq red","a photo","answer")],
 "Speak it, show it, or share it. Then check it.", "C5 Check the answer", CHAT + SENSE + r"""
const A = G(), ic = [[mic, "listen"], [cam, "look"], [doc, "read"]].map(([f, s], i) => { const g = G(A); f(g); T(0, 190, s, "", g); g.x = 250 + i * 310; return g; }), rb = put(bot(A), 560, 760, 1.3);
const B = G(), m2 = put(mic(B), 560, 330, 1.7), wv = [0, 1, 2].map(() => [ln("", GOLD, 12, B), ln("", GOLD, 12, B)]), us = [["small children", RED, 0.6], ["tired eyes", BLUE, 0.9], ["busy hands", GREEN, 0.9]].map(([s, c, z], i) => { const g = G(B); put(man(c, g), 230 + i * 330, 760 + (1 - z) * 60, z); T(230 + i * 330, 930, s, "sm", g); return g; });
const D = G(), ph = G(D); box(110, 110, 420, 780, INK, ph, { rx: 50 }); box(135, 170, 370, 640, "#dfe9d8", ph, { rx: 14 }); dot(320, 850, 26, CREAM, ph); const pl = put(leafy(D), 320, 530, 1.5), fr = ln("M170 270V210H230M410 210H470V270M470 710V770H410M230 770H170V710", CREAM, 9, D), fl = box(135, 170, 370, 640, "#ffffff", D, { rx: 14 }), a1 = msg(D, 570, 210, 430, ["What are these", "brown spots?"], 1), a2 = msg(D, 570, 450, 430, ["Maybe too much", "water. Is the soil", "wet right now?"], 0);
const E = G(), mn = G(E); sheet(110, 110, 560, 800, mn); T(390, 205, "Menù", "lg bare", mn); const mr = [["Zuppa del giorno", "soup of the day"], ["Pollo arrosto", "roast chicken"], ["Gelato", "ice cream"]].map(([a, b], i) => { T(150, 330 + i * 190, a, "bare", mn, "start"); const g = G(E); box(150, 355 + i * 190, 470, 74, BLUE, g, { rx: 16 }); T(172, 405 + i * 190, b, "on sm", g, "start"); return g; }), ws = G(E); box(720, 300, 300, 400, CREAM, ws, { rx: 20, stroke: INK, "stroke-width": 7 }); dot(870, 540, 110, SOFT, ws, { stroke: INK, "stroke-width": 9 }); const drum = put(G(ws), 870, 540); dot(0, 0, 78, "#a9cbe6", drum); dot(-24, 26, 26, RED, drum); dot(30, 10, 22, GOLD, drum); dot(760, 350, 18, GREY, ws); const bt = dot(840, 350, 24, RED, ws), bq = T(870, 260, "this button?", "sm red", ws);
const F = G(), pgs = Array.from({ length: 12 }, (_, i) => { const g = G(F); sheet(-120, -160, 240, 320, g); for (let j = 0; j < 7; j++) box(-90, -115 + j * 36, j === 6 ? 90 : 180, 10, PALE, g); return g; }), n30 = T(270, 610, "30 pages", "", F), f1 = msg(F, 480, 190, 530, ["What do I have to do,", "and by when?"], 1), ln3 = [["Sign the form", "page 4"], ["Pay the fee", "page 11"], ["Send both by 15 March", "page 27"]].map(([a, b], i) => { const g = G(F), y = 725 + i * 100; T(110, y, `${i + 1}. ${a}`, "", g, "start"); put(tile(200, 76, b, RED, g, "on sm"), 900, y - 17); return g; });
const H = G(), bl = G(H); box(110, 200, 420, 420, "#cfd6d2", bl, { rx: 20 }); const dig = [0, 1, 2, 3].map((i) => { const e = T(320 + (i - 1.5) * 20, 480, "8", "xl bare", bl); e.style.opacity = 0.28; e.setAttribute("data-layout-allow-overlap", ""); e.style.fontSize = "230px"; return e; }), blt = T(320, 710, "8? 3? 6?", "red", H), let2 = G(H); sheet(600, 200, 410, 560, let2); const secret = [["Name:", "Sana Khan"], ["Card:", "4471 0092"], ["Phone:", "555 0142"]].map(([a, b], i) => { T(630, 300 + i * 120, a, "bare sm", let2, "start"); T(785, 300 + i * 120, b, "bare sm", let2, "start"); return box(775, 262 + i * 120, 0, 56, INK, let2, { rx: 6 }); }); for (let i = 0; i < 3; i++) box(630, 620 + i * 40, 340, 12, PALE, let2);
const Q = G(), ht = G(Q); box(180, 130, 520, 740, CREAM, ht, { rx: 34, stroke: INK, "stroke-width": 9 }); box(260, 230, 360, 200, INK, ht, { rx: 16 }); const code = T(440, 370, "E4", "xl on", ht); for (let i = 0; i < 8; i++) box(250 + i * 50, 540, 22, 240, PALE, ht, { rx: 10 }); const vf = ln("M220 260V190H290M590 190H660V260M660 400V470H590M290 470H220V400", RED, 12, Q), c2 = G(Q); cam(c2); const bk = put(book(180, 240, GREEN, Q), 880, 870), bkt = T(880, 760, "manual", "on sm", Q);
lesson((t) => {
  const end = t > at("end-0.3"); op(A, end ? go("end-0.2") : show(0.05, "speak-0.3")); ic.forEach((g, i) => pop(g, g.x, 280, end ? 1 : go("open:" + ["listen", "look", "read"][i] + "-0.3"), 1.15)); rb.look(end ? 0 : t < at("open:look") ? -0.9 : t < at("open:read") ? 0 : 0.9, -0.9, t);
  op(B, show("speak-0.1", "show-0.3")); wv.forEach((w, i) => { const k = (t * 0.9 + i / 3) % 1, r = 150 + 190 * k; w.forEach((e, j) => { const s = j ? 1 : -1; set(e, { d: `M${560 + s * r * 0.8} ${330 - r * 0.45}Q${560 + s * r * 1.12} 330 ${560 + s * r * 0.8} ${330 + r * 0.45}`, o: (1 - k) * go("speak:talk-0.3") }); }); }); us.forEach((g, i) => op(g, go("speak:" + ["children", "eyes", "hands"][i] + "-0.4")));
  op(D, show("show-0.1", "menu-0.3")); op(fl, t > at("show:photo") ? Math.max(0, 1 - (t - at("show:photo")) * 3) : 0); op(a1, go("show:what-0.2")); op(a2, go("show:easy-0.2"));
  op(E, show("menu-0.1", "file-0.3")); mr.forEach((g, i) => op(g, go(`menu:menu+${(i * 0.35).toFixed(2)}`))); op(ws, go("menu:button-0.5")); set(bt, { r: 24 + 4 * Math.sin(t * 6) }); put(drum, 870, 540, 1, t * 60);
  op(F, show("file-0.1", "care-0.3")); pgs.forEach((g, i) => { put(g, 240 + i * 7, 370 - i * 9 + 0, 1); op(g, go(`file+${(i * 0.08).toFixed(2)}`, 0.2)); }); op(n30, go("file:thirty-0.2")); op(f1, go("file:what-0.3")); ln3.forEach((g, i) => op(g, go(`three+${(0.3 + i * 0.6).toFixed(1)}`)));
  op(H, show("care-0.1", "quiz-0.4")); op(blt, go("care:misread")); op(let2, go("care:sees-0.4")); secret.forEach((e, i) => set(e, { width: 220 * go(`care:cover+${(i * 0.35).toFixed(2)}`, 0.4) }));
  op(Q, show("quiz-0.1", "end-0.4")); op(code, t % 1 < 0.6 ? 1 : 0.15); op(vf, go("answer:photo-0.3")); pop(c2, 880, 330, go("answer-0.1"), 1.2); op(bk, go("answer:manual-0.4")); op(bkt, go("answer:manual-0.4"));
});""")

# ---------------------------------------------------------------- C5
page("C5-check-the-answer", "Check the answer", "same-0.3",
 d(330,"say","both sound sure","same:both-0.4","so-0.3") + d(330,"say","sounding sure<br>proves nothing","so","source-0.3") + d(330,"say","1. open the source","source","small-0.3") + d(430,"say","2. look in a second place","second","small-0.3") + d(530,"say","3. try it yourself","self","small-0.3")
 + d(330,"say","Check what you will act on","small","big-0.3") + d(330,"say red","big things:<br>ask a trained person","big","quiz-0.4"),
 [(400,"say","“Your train: 9:40.”"), (490,"say","How do you check?")], [(640,"say red","the railway’s own page","answer")],
 "Open the source. Look twice. Try it yourself.", "D1 Sure, but wrong", CHAT + r"""
const heart = (p) => { const g = G(p); add("path", { d: "M0 70C-130 -20 -80 -110 0 -48C80 -110 130 -20 0 70Z", fill: RED }, g); return g; };
const A = G(), h1 = heart(A), two = [["The heart of an adult beats", "about 70 times a minute."], ["The heart of an adult beats", "about 20 times a minute."]].map((l, i) => msg(A, 110, 380 + i * 270, 740, l, 0)), ok = tick(935, 465, A, GREEN, 1.6), no = cross(935, 735, A, RED, 1.6), qm = [465, 735].map((y) => T(935, y + 25, "?", "lg", A));
const B = G(), s1 = me(B, 110, ["Where is this from?"], 500), s2 = it(B, 260, ["From a health page. Here it is."], 700), pg = G(B); sheet(110, 420, 900, 540, pg); box(110, 420, 900, 74, INK, pg, { rx: 14 }); [0, 1, 2].forEach((i) => dot(155 + i * 38, 457, 11, [RED, GOLD, GREEN][i], pg)); T(160, 580, "Your heart", "lg bare", pg, "start"); const hl = box(150, 640, 0, 78, GOLD, pg, { rx: 8 }); T(165, 695, "60 to 100 beats a minute at rest", "bare", pg, "start"); for (let i = 0; i < 4; i++) box(165, 760 + i * 44, 780 - (i % 2) * 130, 13, PALE, pg);
const D = G(), pl = [["a school book", (g) => put(book(190, 250, GREEN, g), 0, 110)], ["an official page", (g) => { sheet(-130, -120, 260, 230, g); box(-130, -120, 260, 46, INK, g, { rx: 12 }); for (let i = 0; i < 4; i++) box(-100, -44 + i * 36, 200, 12, PALE, g); }], ["a person", (g) => put(man(BLUE, g), 0, 0, 1.05)]].map(([s, f], i) => { const g = G(D); f(g); T(0, 190, s, "sm", g); g.x = [250, 560, 870][i]; return g; });
const E = G(), h2 = heart(E), ck = G(E); dot(0, 0, 170, CREAM, ck, { stroke: INK, "stroke-width": 12 }); for (let i = 0; i < 12; i++) add("path", { d: "M0 -150V-128", stroke: INK, "stroke-width": 8, transform: `rotate(${i * 30})` }, ck); const sect = add("path", { fill: GOLD, "fill-opacity": 0.6 }, ck), hand = ln("M0 0V-125", RED, 9, ck), nb = T(300, 640, "0 beats", "lg", E), ns = T(790, 640, "0 s", "lg", E), eq = T(560, 830, "35 × 2 = 70 a minute", "xl", E); eq.style.fontSize = "92px"; put(ck, 790, 340);
const F = G(), cl = [[["a joke", "a story", "a rhyme"], GREY, "just for fun", 310], [["a dose", "a price", "a date"], RED, "you will act on it", 810]].map(([a, c, h, x], j) => { const g = G(F); T(x, 170, h, "", g); a.forEach((s, i) => put(tile(330, 140, s, j ? c : SOFT, g, j ? "on" : "bare"), x, 320 + i * 190)); return g; }), tk = [0, 1, 2].map((i) => tick(1000, 320 + i * 190, F, GREEN, 0.8));
const H = G(), pr = [["health", "a doctor", RED], ["money", "an adviser", GREEN], ["law", "a lawyer", BLUE]].map(([a, b, c], i) => { const g = G(H), y = 230 + i * 280; put(tile(320, 150, a, c, g), 280, y); add("path", { d: arrow(460, y, 610, y, 16), fill: GOLD }, g); put(man(c, g), 720, y, 0.85); T(820, y + 17, b, "sm", g, "start"); return g; });
const Q = G(), tr = it(Q, 120, ["Your train leaves at 9:40."], 610), bd = G(Q); box(110, 330, 900, 520, INK, bd, { rx: 24 }); T(160, 425, "Departures", "on lg", bd, "start"); const rw = [["9:15", "North Harbour", "2"], ["9:55", "Your train", "3"], ["10:10", "Old Town", "1"]].map(([a, b, c], i) => { const g = G(bd), y = 540 + i * 110; if (i === 1) box(135, y - 62, 850, 92, "#7a5a08", g, { rx: 10 }); T(165, y, a, "on", g, "start"); T(390, y, b, "on", g, "start"); T(950, y, c, "on", g, "end"); return g; }), late = T(560, 940, "9:55 today, not 9:40", "red", Q);
lesson((t) => {
  const beat = (bpm) => { const u = (t * bpm / 60) % 1; return 1 + 0.12 * Math.exp(-u * 6); }; op(A, show(0.05, "source-0.3")); put(h1, 560, 220, 1.3 * beat(70)); two.forEach((g, i) => op(g, i ? go("open:two") : go("open:two"))); const o0 = go("open:which-0.6"); qm.forEach((e) => op(e, o0 * (1 - go("so-0.1")))); op(ok, go("so")); op(no, go("so:wrong-0.5")); 
  op(B, show("source-0.1", "second-0.3")); op(s1, go("source:where-0.4")); op(s2, go("source:where+0.8")); op(pg, go("source:open-0.2")); set(hl, { width: 770 * go("source:really-0.2", 0.8) });
  op(D, show("second-0.1", "self-0.3")); pl.forEach((g, i) => pop(g, g.x, 480, go("second:" + ["school", "official", "someone"][i] + "-0.2"), 1));
  op(E, show("self-0.1", "small-0.3")); const u = line("self:count-0.2", at("self:then") - at("self:count") + 0.2), a = Math.PI * u; put(h2, 300, 340, 1.7 * beat(70 * 6)); put(hand, 0, 0, 1, 180 * u); set(sect, { d: u > 0.01 ? `M0 0V-125A125 125 0 0 1 ${(125 * Math.sin(a)).toFixed(1)} ${(-125 * Math.cos(a)).toFixed(1)}Z` : "M0 0" }); set(nb, { text: Math.round(35 * u) + " beats" }); set(ns, { text: Math.round(30 * u) + " s" }); op(eq, go("self:double-0.2"));
  op(F, show("small-0.1", "big-0.3")); op(cl[0], go("small")); op(cl[1], go("small:check#2-0.4")); tk.forEach((e, i) => op(e, go(`small:act+${(i * 0.2).toFixed(1)}`)));
  op(H, show("big-0.1", "quiz-0.4")); pr.forEach((g, i) => op(g, go("big:" + ["health", "money", "law"][i] + "-0.3")));
  op(Q, show("quiz-0.1", "end-0.4")); op(bd, go("answer:open-0.2")); rw.forEach((g, i) => op(g, go(`answer:open+${(0.2 + i * 0.2).toFixed(1)}`))); op(late, go("answer:up-0.2"));
  if (t > at("end-0.3")) { op(D, go("end-0.2")); }
});""")
