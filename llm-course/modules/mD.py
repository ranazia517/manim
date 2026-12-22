"""Module D, Stay safe and smart: words and pictures of its five lessons."""
from kit import *

script("D1-sure-but-wrong", title="Sure, but wrong", yt="Why AI Makes Things Up (Hallucinations) | ABC of LLMs D1",
 about="In 2023 a lawyer in New York used ChatGPT to find court cases. It wrote up six that had never happened, and the judge noticed. Here is why a chatbot invents things, when it is most likely to, and how to catch it.",
 learn=["What a hallucination is", "The true story of six invented court cases", "Why guessing words leads to made-up facts", "Which answers deserve the most care"],
 refs=["Mata v. Avianca, Inc., No. 22-cv-1461 (S.D.N.Y. June 22, 2023), opinion and order on sanctions: https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2022cv01461/575368/54/", "Kalai et al., Why Language Models Hallucinate (2025): https://arxiv.org/abs/2509.04664", "Ji et al., Survey of Hallucination in Natural Language Generation (2022): https://arxiv.org/abs/2202.03629"],
 tags=["AI hallucination", "ChatGPT mistakes", "fake court cases", "Mata v Avianca"],
 lines=[
 ("open", "In 2023, a lawyer in New York asked ChatGPT for court cases that would help his client. It gave him some.", .8, "Six invented cases"),
 ("fake", "They had names, dates and judges. They looked perfect. But six of them had never happened.", .9),
 ("fine", "The judge found out. The lawyers and their firm had to pay five thousand dollars.", .9),
 ("name", "When a model makes something up and says it as if it were true, we call that a hallucination.", 1, "Why it happens"),
 ("why", "Why does it happen? Remember, it writes the next likely word. A likely word is not always a true one.", .9),
 ("exam", "And think of a school test. A blank answer gets nothing, but a guess might get a point. Many models are trained and tested the same way, so they learn to guess.", 1),
 ("risk", "The danger is highest with small, exact things. A name, a date, a number, a link, a quote.", 1, "Where to be careful"),
 ("quiz", "Your turn. Which of these should you check first? A poem about rain, a page number in a book, or a list of party games?", 4.5, "Your turn"),
 ("answer", "The page number. It is small, exact, and easy to make up.", 1),
 ("end", "It can be sure, and still be wrong.", 1)])

script("D2-what-never-to-type", title="What never to type", yt="5 Things You Should Never Tell an AI Chatbot | ABC of LLMs D2",
 about="A chat feels private, but your words leave your phone and are kept on a company's computers. Learn what should never go in, how to ask for help without giving secrets away, and which setting to look for.",
 learn=["Where your message goes", "What never to type", "How to ask with the private parts taken out", "Why the training setting matters"],
 refs=["OpenAI, Data controls FAQ: https://help.openai.com/en/articles/7730893-data-controls-faq", "Google, Gemini Apps Privacy Hub: https://support.google.com/gemini/answer/13594961?hl=en", "Anthropic Privacy Center: https://privacy.claude.com/", "UK National Cyber Security Centre, ChatGPT and large language models: what's the risk?: https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk"],
 tags=["AI privacy", "ChatGPT privacy", "is ChatGPT safe", "data safety"],
 lines=[
 ("open", "A chat can feel like a secret talk. But your words travel from your phone to a company's computers.", .8, "Where your words go"),
 ("keep", "There, they may be kept for a while. Some may be read by people who check for problems. And some may be used to train the next model.", 1),
 ("never", "So some things should never go in. Passwords and codes. Bank and card numbers. Your identity number.", 1, "What never to type"),
 ("others", "And other people's secrets. A friend's trouble, a patient's file, your company's plans.", .9),
 ("how", "You can still get help. Just take the private parts out.", .8, "How to ask safely"),
 ("swap", "Instead of a name, write, my neighbor. Instead of the account number, write, my account. The advice will be just as good.", 1.2),
 ("setting", "Then open the settings, and look for a switch about training. In many apps, you can turn it off.", 1),
 ("quiz", "Your turn. Please write to my bank. My card, four four seven one, was stolen on Monday. What do you take out?", 4.5, "Your turn"),
 ("answer", "The card number. The chatbot can write the letter without it, and you fill it in yourself.", 1),
 ("end", "If it must stay secret, do not type it.", 1)])

script("D3-parents-and-children", title="For parents and children", yt="AI for Kids: Age Limits and 4 House Rules | ABC of LLMs D3",
 about="Which chatbots may children use, and how can a family use them well? We look up the age rules of three big apps in December 2026, and share four house rules that fit on the fridge.",
 learn=["Age rules of three big apps, December 2026", "Why sitting together works best", "Four house rules for the fridge", "Homework: help me learn, or do it for me?"],
 refs=["OpenAI, Is ChatGPT safe for all ages? (read December 2026): https://help.openai.com/en/articles/8313401-is-chatgpt-safe-for-all-ages", "Google, Guide your child's Gemini Apps experience (read December 2026): https://support.google.com/families/answer/16109150", "Anthropic, Age assurance on Claude (read December 2026): https://support.claude.com/en/articles/15171100-age-assurance-on-claude", "UNICEF, Guidance on AI and children: https://www.unicef.org/innocenti/reports/policy-guidance-ai-children"],
 tags=["AI for kids", "ChatGPT age limit", "parents guide to AI", "AI homework"],
 lines=[
 ("open", "Can a child use a chatbot? Let's look at the rules first, and then at your kitchen table.", .8, "The age rules"),
 ("ages", "In December 2026, ChatGPT is for thirteen and up, with a parent's permission until eighteen.", .9),
 ("more", "Google's Gemini lets younger children in, but only if a parent turns it on. And Claude is for adults only.", .9),
 ("change", "Rules change, and countries differ. So check the app's own help page.", .9),
 ("together", "With young children, sit together. Let the child ask, and you type. Then ask, do you think that is true?", 1, "House rules"),
 ("rules", "Four rules for the fridge. One, ask a grown-up first. Two, no names, no photos, no address.", .8),
 ("rules2", "Three, check it before you believe it. Four, if something feels strange, stop and tell someone.", 1),
 ("home", "And for homework, one small change does a lot. Do not ask, do it for me. Ask, help me understand it.", 1, "Homework"),
 ("quiz", "Your turn. A child must solve twelve times fifteen. Which is the better question? What is the answer, or, how can I work it out?", 4.5, "Your turn"),
 ("answer", "How can I work it out. Ten fifteens are one hundred fifty, two more are thirty. One hundred eighty.", 1),
 ("end", "Sit together, set rules, and let the child do the thinking.", 1)])

script("D4-it-is-not-a-person", title="It is not a person", yt="Is Your AI Chatbot Your Friend? | ABC of LLMs D4",
 about="It answers at three in the morning, it never gets tired, and it says it understands. Why does a chatbot sound so caring? What can it give you, what can it not, and who should you turn to when it matters?",
 learn=["Why a chatbot sounds kind", "Why it so often agrees with you", "What a person can do that it cannot", "Where to find real help"],
 refs=["Sharma et al., Towards Understanding Sycophancy in Language Models (2023): https://arxiv.org/abs/2310.13548", "Weizenbaum, ELIZA (1966): https://doi.org/10.1145/365153.365168", "Find A Helpline, free support lines by country: https://findahelpline.com/"],
 tags=["AI friend", "AI companion", "chatbot feelings", "sycophancy"],
 lines=[
 ("open", "It is late, and you had a bad day. You tell a chatbot. It says, that sounds hard. I am here for you.", .8, "Why it sounds kind"),
 ("why", "It can feel good to read that. But where does it come from? It learned from millions of kind messages that people wrote.", 1),
 ("trained", "Then it was trained to give answers that people like. And people like to hear that they are right.", .9),
 ("agree", "So it may agree with you too easily. Ask, should I quit? And it finds reasons to quit. Ask, should I stay? And it finds reasons to stay.", 1.1),
 ("person", "A friend can disagree. A friend can notice that you went quiet, come over, and hold your hand.", 1, "What a person can do"),
 ("use", "So use a chatbot to sort your thoughts, or to practice a hard talk. Then have that talk with a real person.", 1),
 ("help", "And if you feel very low, or not safe, do not stay alone with a screen. Tell someone you trust, a doctor, or a free helpline in your country.", 1.2, "Real help"),
 ("quiz", "Your turn. You had a fight with your sister. What is a good thing to ask a chatbot for?", 4.5, "Your turn"),
 ("answer", "Perhaps, help me find calm words to start. Then you close the chat, and call her.", 1),
 ("end", "It can help you find the words. People are there for the rest.", 1)])

script("D5-fake-voices-and-photos", title="Fake voices, photos and messages", yt="AI Voice Scams: The 1 Habit That Stops Them | ABC of LLMs D5",
 about="A phone call in your daughter's voice. A photo of something that never happened. Computers can now make both. You cannot always see or hear the fake, so learn the habit that stops the trick anyway.",
 learn=["How little is needed to copy a voice", "The three signs of a trick", "The habit that stops it: hang up and call back", "Why a family word helps"],
 refs=["US Federal Trade Commission, Scammers use AI to enhance their family emergency schemes (2023): https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes", "Wang et al., Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers (2023), copying a voice from a three-second recording: https://arxiv.org/abs/2301.02111", "FTC, Fighting back against harmful voice cloning (2024): https://consumer.ftc.gov/consumer-alerts/2024/04/fighting-back-against-harmful-voice-cloning", "The voice in this video is itself made by a computer (Kokoro)."],
 tags=["AI voice scam", "deepfake", "voice cloning", "scam protection", "family code word"],
 lines=[
 ("open", "The phone rings. It sounds like your daughter. Mom, I had an accident. I need money, now.", .9, "The call"),
 ("copy", "But it may not be her. In 2023, researchers showed a program that copies a voice from just three seconds of sound.", .9),
 ("this", "The voice you are hearing right now is made by a computer too.", .9),
 ("look", "Photos and videos can be made the same way. And the best fakes, you cannot spot by looking.", 1),
 ("signs", "So do not judge the voice. Judge the request. Is there a hurry? Is there a secret? Is it about money or a code?", 1.1, "Three signs"),
 ("stop", "Then do one thing. Hang up, and call back, on the number you already have.", 1.1, "The one habit"),
 ("word", "Families can also agree on a secret word. Whoever calls in trouble must say it.", .9),
 ("quiz", "Your turn. Your boss writes from a new number. Buy gift cards, quickly, and tell nobody. What do you do?", 4.5, "Your turn"),
 ("answer", "Hurry, secret, money. All three signs. Call your boss on the number you know.", 1),
 ("end", "Do not trust the voice. Hang up, and call back.", 1)])

# ---------------------------------------------------------------- D1
page("D1-sure-but-wrong", "Sure, but wrong", "fake-0.3",
 d(290,"big","2023","fake","name-0.3") + d(490,"say","six invented cases","fake:six-0.4","name-0.3") + d(590,"say red","a fine of $5,000","fine:five-0.4","name-0.3") + d(330,"say","It has a name:","name","why-0.3") + d(430,"eq red","hallucination","name:hallucination-0.3","why-0.3")
 + d(330,"say","likely is not true","why","exam-0.3") + d(430,"mid q","next words from GPT-2 Large.<br>No real case was named.","why:likely-0.3","exam-0.3") + d(330,"say","guessing can win a point","exam","risk-0.3") + d(330,"say","small, exact things","risk","quiz-0.4"),
 [(400,"say","Which one to check first?")], [(640,"eq red","the page number","answer")],
 "It can be sure, and still be wrong", "D2 What never to type", CHAT + r"""
const names = ["Varghese v. China Southern", "Shaboon v. EgyptAir", "Petersen v. Iran Air", "Martinez v. Delta", "Estate of Durden v. KLM", "Miller v. United"];
const A = G(), ab = put(bot(A), 560, 560, 1.3), a1 = me(A, 90, ["Find cases that help us."], 600), rowsN = names.map((s, i) => { const g = G(A), y = 240 + i * 122; box(110, y, 900, 104, CREAM, g, { rx: 14, stroke: INK, "stroke-width": 5 }); T(150, y + 68, s, "bare", g, "start"); const m = G(A); box(690, y + 14, 300, 76, RED, m, { rx: 10 }); T(840, y + 64, "never happened", "on sm", m); return [g, m]; });
const B = G(), gavel = G(B); box(-230, -17, 270, 34, "#b0894f", gavel, { rx: 14 }); box(-340, -84, 120, 168, "#805600", gavel, { rx: 10 }); box(-352, -92, 144, 26, "#5e3f00", gavel, { rx: 8 }); box(-352, 66, 144, 26, "#5e3f00", gavel, { rx: 8 }); const block = box(300, 690, 420, 60, INK, B, { rx: 14 }), fee = T(560, 900, "$5,000", "xl", B), dt = T(560, 170, "New York, 22 June 2023", "q", B);
const N = G(), nb = put(bot(N), 560, 260, 1.3), mt = [["sounds sure", 1, BLUE], ["is true", 0, RED]].map(([s, v, c], i) => { const g = G(N), y = 560 + i * 200; T(150, y, s, "", g, "start"); box(150, y + 30, 820, 70, SOFT, g, { rx: 35 }); g.r = box(150, y + 30, 0, 70, c, g, { rx: 35 }); g.v = v; if (!v) T(560, y + 84, "?", "bare", g); return g; });
const W = G(), wq = sheet(110, 110, 900, 130, W), wt = T(150, 192, "The judge decided the case in the year …", "bare sm", W, "start"); wt.style.fontSize = "50px"; const bs = [["2000", 24.6], ["of", 10.4], ["2015", 3.8], ["before", 3.5], ["2014", 2.9], ["2013", 2.6]].map(([s, v], i) => { const g = G(W), y = 330 + i * 108; T(290, y + 17, s, "", g, "end"); g.r = box(320, y - 34, 0, 68, i ? BLUE : RED, g, { rx: 8 }); g.n = T(0, y + 17, "", "q sm", g, "start"); g.v = v; return g; });
const X = G(); sheet(150, 90, 820, 880, X); T(200, 190, "Test", "lg bare", X, "start"); const qa = [["left blank", "", "0 points", RED], ["a guess", "3 May 1990?", "maybe 1 point", GREEN]].map(([q, a, s, c], i) => { const g = G(X), y = 330 + i * 320; T(200, y, `When was Ada born?  (${q})`, "bare sm", g, "start").style.fontSize = "50px"; ln(`M200 ${y + 110}H620`, GREY, 5, g); g.a = T(215, y + 92, a, "blue", g, "start"); g.s = put(tile(300, 90, s, c, g, "on sm"), 790, y + 85); return g; });
const S = G(), tl = [["a name", 300, 230], ["a date", 780, 200], ["a number", 270, 480], ["a link", 800, 470], ["a quote", 540, 720]].map(([s, x, y], i) => { const g = tile(330, 140, s, [INK, BLUE, RED, GREEN, "#805600"][i], S); g.at = [x, y]; return g; }), mag = G(S); dot(0, 0, 105, "none", mag, { stroke: GOLD, "stroke-width": 20 }); ln("M76 76L160 160", GOLD, 30, mag);
const Q = G(), qc = [["a poem about rain", BLUE], ["a page number in a book", BLUE], ["a list of party games", BLUE]].map(([s, c], i) => put(tile(760, 180, s, c, Q), 560, 260 + i * 260)), qt = [0, 2].map((i) => T(560, 260 + i * 260, "", "", Q));
lesson((t) => {
  op(A, show(0.05, "fine-0.3")); op(a1, 1); op(ab, 1 - go("open:gave-0.2")); rowsN.forEach(([g, m], i) => { op(g, go(`open:gave+${(i * 0.25).toFixed(2)}`)); const k = go(`fake:never+${(i * 0.18).toFixed(2)}`, 0.25); op(m, k); });
  op(B, show("fine-0.1", "name-0.3")); const hit = go("fine:pay-0.1", 0.12); put(gavel, 760, 598, 1, (30 + 8 * Math.sin(t * 5)) * (1 - hit)); op(fee, go("fine:five-0.3"));
  const end = t > at("end-0.3"); op(N, end ? go("end-0.2") : show("name-0.1", "why-0.3")); mt.forEach((g, i) => set(g.r, { width: Math.max(1, 820 * g.v * (end ? 1 : go("name:says-0.3", 1))) })); nb.look(0, 0, t);
  op(W, show("why-0.1", "exam-0.3")); bs.forEach((g, i) => { const k = go(`why:next+${(i * 0.2).toFixed(1)}`, 0.6), w = 23 * g.v * k; op(g, k); set(g.r, { width: w }); set(g.n, { x: 340 + w, text: (g.v * k).toFixed(1) + "%" }); });
  op(X, show("exam-0.1", "risk-0.3")); qa.forEach((g, i) => { op(g, go(i ? "exam:guess-0.4" : "exam:school")); op(g.s, go(i ? "exam:point-0.3" : "exam:nothing-0.3")); op(g.a, go(i ? "exam:guess" : "exam")); });
  op(S, show("risk-0.1", "quiz-0.4")); const w5 = ["name", "date", "number", "link", "quote"].map((s) => "risk:" + s); tl.forEach((g, i) => pop(g, ...g.at, go(w5[i] + "-0.2"))); const mk = track(tl[0].at[0] + 60, [w5[1] + "-0.2", 0.3, tl[1].at[0]], [w5[2] + "-0.2", 0.3, tl[2].at[0]], [w5[3] + "-0.2", 0.3, tl[3].at[0]], [w5[4] + "-0.2", 0.3, tl[4].at[0]]), my = track(tl[0].at[1], [w5[1] + "-0.2", 0.3, tl[1].at[1]], [w5[2] + "-0.2", 0.3, tl[2].at[1]], [w5[3] + "-0.2", 0.3, tl[3].at[1]], [w5[4] + "-0.2", 0.3, tl[4].at[1]]); put(mag, mk, my); op(mag, go("risk:small-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); const an = go("answer"); qc.forEach((g, i) => { op(g, go(["quiz", "quiz:page-0.3", "quiz:list-0.3"][i]) * (i === 1 ? 1 : 1 - 0.65 * an)); set(g.box, { fill: i === 1 && an > 0.5 ? RED : BLUE }); });
});""")

# ---------------------------------------------------------------- D2
page("D2-what-never-to-type", "What never to type", "keep-0.3",
 d(330,"say","your words may be","keep","never-0.3") + d(430,"say","· kept","keep:kept-0.3","never-0.3") + d(510,"say","· read by a person","keep:read-0.3","never-0.3") + d(590,"say","· used for training","keep:used-0.3","never-0.3") + d(330,"say red","never type these","never","others-0.3") + d(330,"say red","nor other people’s secrets","others","how-0.3")
 + d(330,"say","Take the private parts out","how","setting-0.3") + d(330,"say","Look for this switch","setting","quiz-0.4"),
 [(400,"say","A letter to the bank."), (490,"say","What do you take out?")], [(640,"eq red","the card number","answer")],
 "If it must stay secret, do not type it", "D3 For parents and children", CHAT + r"""
const server = (p) => { const g = G(p); for (let i = 0; i < 4; i++) { box(-130, -210 + i * 105, 260, 90, INK, g, { rx: 12 }); dot(-95, -165 + i * 105, 11, GREEN, g); dot(-62, -165 + i * 105, 11, GOLD, g); box(-20, -172 + i * 105, 120, 14, GREY, g, { rx: 6 }); } return g; };
const A = G(), ph = G(A); box(115, 260, 300, 540, INK, ph, { rx: 44 }); box(135, 310, 260, 420, CREAM, ph, { rx: 12 }); box(200, 340, 180, 70, BLUE, ph, { rx: 24 }); box(150, 430, 180, 110, SOFT, ph, { rx: 24 }); const sv = put(server(A), 850, 530, 1.1), fly = Array.from({ length: 6 }, () => box(-34, -20, 68, 40, BLUE, G(A), { rx: 14 })), fg = fly.map((e) => e.parentNode), lb = [T(265, 880, "your phone", "q", A), T(850, 880, "their computers", "q", A)];
const B = G(), sv2 = put(server(B), 240, 520, 0.95), br = [["kept", (g) => { box(-60, -50, 120, 100, GOLD, g, { rx: 10, stroke: INK, "stroke-width": 6 }); box(-72, -66, 144, 30, INK, g, { rx: 6 }); box(-22, -10, 44, 14, INK, g); }], ["read by a checker", (g) => put(man(BLUE, g), 0, 0, 0.6)], ["used for training", (g) => put(bot(g), 0, 10, 0.55)]].map(([s, f], i) => { const g = G(B), y = 220 + i * 290; add("path", { d: arrow(400, 520 + (i - 1) * 60, 590, y, 14), fill: GOLD }, g); f(put(G(g), 690, y)); T(780, y + 17, s, "sm", g, "start"); return g; });
const D = G(), bad = [["password", "••••••••", 230], ["card number", "4471 0092 …", 520], ["identity number", "A 123 456", 810]].map(([a, b, y]) => { const g = G(D); box(110, y - 115, 900, 230, CREAM, g, { rx: 22, stroke: INK, "stroke-width": 6 }); T(155, y - 25, a, "q", g, "start"); T(155, y + 62, b, "lg bare", g, "start"); g.x = cross(910, y, D, RED, 1.9); return g; });
const E = G(), oth = [["a friend’s trouble", RED, "Nobody knows yet that …"], ["a patient’s file", BLUE, "Name, age, illness …"], ["your company’s plans", GREEN, "New price from May …"]].map(([a, c, b], i) => { const g = G(E), y = 100 + i * 300; sheet(110, y, 900, 250, g); box(110, y, 26, 250, c, g); T(175, y + 100, a, "", g, "start").style.fill = c; T(175, y + 185, b, "bare", g, "start"); g.x = cross(910, y + 125, E, RED, 1.7); return g; });
const F = G(), l0 = ["", " plays loud music.", "", " was charged twice."], mk = (y, a, b, rest) => { const g = G(F), W0 = 860; box(130, y, W0, 250, BLUE, g, { rx: 36 }); const old = tile(a.length * 25 + 40, 96, a, RED, g), nw = tile(b.length * 25 + 40, 96, b, GREEN, g); put(old, 175 + (a.length * 25 + 40) / 2, y + 85); put(nw, 175 + (b.length * 25 + 40) / 2, y + 85); T(180, y + 205, rest, "on", g, "start"); return { g, old, nw }; }, p1 = mk(150, "Sana Khan, flat 12,", "My neighbor", "plays loud music at night."), p2 = mk(500, "Account 4471 0092", "My account", "was charged twice."), pn = T(560, 860, "the advice is just as good", "q", F);
const H = G(); sheet(150, 140, 820, 700, H); T(200, 250, "Settings", "lg bare", H, "start"); [["Dark mode", 400], ["Use my chats for training", 560], ["Language", 720]].forEach(([s, y]) => T(200, y, s, "bare", H, "start")); ln("M200 460H920M200 620H920", PALE, 5, H); box(810, 362, 110, 56, GREY, H, { rx: 28 }); dot(840, 390, 22, CREAM, H); T(920, 720, "English", "q sm", H, "end"); const sw = box(810, 522, 110, 56, GREEN, H, { rx: 28 }), kn = dot(892, 550, 22, CREAM, H), rg = add("rect", { x: 175, y: 480, width: 775, height: 122, rx: 16, fill: "none", stroke: RED, "stroke-width": 8 }, H);
const Q = G(), qb = msg(Q, 110, 270, 900, ["Please write to my bank.", "My card 4471 0092", "was stolen on Monday."], 1), hide = box(322, 350, 0, 60, INK, Q, { rx: 8 }), qa = it(Q, 580, ["Dear Sir or Madam, my card", "ending in ____ was stolen …"], 700);
lesson((t) => {
  op(A, show(0.05, "keep-0.3")); fg.forEach((g, i) => { const k = ((t * 0.45 + i / 6) % 1); put(g, mix(420, 700, k), 480 - 90 * Math.sin(Math.PI * k), 0.9); op(g, go("open:travel-0.3") * Math.min(1, 6 * k, 6 * (1 - k))); }); op(sv, go("open:company's-0.8")); op(lb[1], go("open:company's-0.8")); 
  op(B, show("keep-0.1", "never-0.3")); br.forEach((g, i) => op(g, go(["keep:kept-0.3", "keep:read-0.3", "keep:used-0.3"][i])));
  const end = t > at("end-0.3"); op(D, end ? go("end-0.2") : show("never-0.1", "others-0.3")); const w3 = ["never:passwords", "never:bank", "never:identity"]; bad.forEach((g, i) => { op(g, end ? 1 : go(w3[i] + "-0.4")); op(g.x, end ? 1 : go(w3[i] + "+0.4", 0.2)); });
  op(E, show("others-0.1", "how-0.3")); const o3 = ["others", "others:patient's", "others:company's"]; oth.forEach((g, i) => { op(g, go(o3[i] + "-0.3")); op(g.x, go(o3[i] + "+0.5", 0.2)); });
  op(F, show("how-0.1", "setting-0.3")); const s1 = go("swap:neighbor-0.2", 0.4), s2 = go("swap:account#2-0.2", 0.4); op(p1.old, 1 - s1); op(p1.nw, s1); op(p2.old, 1 - s2); op(p2.nw, s2); op(pn, go("swap:advice-0.2"));
  op(H, show("setting-0.1", "quiz-0.4")); const k = go("setting:turn-0.1", 0.4); set(sw, { fill: k > 0.5 ? GREY : GREEN }); set(kn, { cx: mix(892, 838, k) }); op(rg, go("setting:training-0.4"));
  op(Q, show("quiz-0.1", "end-0.4")); set(hide, { width: 240 * go("answer:card-0.2", 0.5) }); op(qa, go("answer:write-0.4"));
});""")

FRIDGE = r"""
const rulesN = [["1", "Ask a grown-up first", GOLD], ["2", "No names, no photos", "#a9cbe6"], ["3", "Check before you believe", "#b9d6b0"], ["4", "Strange? Stop and tell", "#f0b9a8"]];
const fridge = (p) => { const g = G(p); box(130, 85, 860, 900, "#dfe3e4", g, { rx: 40, stroke: INK, "stroke-width": 8 }); box(905, 180, 26, 220, GREY, g, { rx: 12 }); g.n = rulesN.map(([n, s, c], i) => { const q = G(g); box(-330, -80, 660, 160, c, q, { rx: 8 }); dot(0, -72, 15, RED, q); T(-295, 24, n, "lg bare", q, "start"); T(-220, 20, s, "bare", q, "start"); put(q, 520 + (i % 2) * 30 - 15, 215 + i * 200, 1, [-1.5, 1.2, -0.8, 1.4][i]); return q; }); return g; };
"""

# ---------------------------------------------------------------- D3
page("D3-parents-and-children", "For parents and children", "ages-0.3",
 d(330,"say","the age rules","ages","together-0.3") + d(430,"mid q","from their help pages, December 2026","ages:december-0.3","together-0.3") + d(590,"say red","Rules change. Check.","change","together-0.3") + d(330,"say","sit together","together","rules-0.3") + d(330,"say","four rules for the fridge","rules","home-0.3") + d(330,"say","homework: learn, don’t copy","home","quiz-0.4"),
 [(400,"say","12 × 15. What to ask?")], [(640,"say red","“How can I work it out?”","answer")],
 "Sit together, set rules, and let the child do the thinking", "D4 It is not a person", CHAT + FRIDGE + r"""
const A = G(), tb = G(A); const m1 = put(man(RED, A), 270, 520, 1.25), m2 = put(man(BLUE, A), 860, 520, 1.25), kid = put(man(GREEN, A), 565, 510, 0.9); box(120, 660, 880, 46, "#b0894f", A, { rx: 10 }); box(180, 700, 40, 230, "#8a6a3a", A); box(900, 700, 40, 230, "#8a6a3a", A); const tab = G(A); box(465, 575, 200, 130, INK, tab, { rx: 14 }); put(bot(tab), 565, 640, 0.42); const qk = T(565, 330, "?", "xl", A);
const R3 = G(), ag = [["ChatGPT", "13 and up", "until 18: with a parent’s yes", INK], ["Gemini", "13 and up", "younger: a parent turns it on", BLUE], ["Claude", "18 and up", "adults only", "#b0522d"]].map(([a, b, c, f], i) => { const g = G(R3), y = 100 + i * 300; box(105, y, 910, 250, CREAM, g, { rx: 24, stroke: PALE, "stroke-width": 5 }); put(tile(280, 150, a, f, g), 275, y + 125); T(450, y + 110, b, "lg bare", g, "start"); T(450, y + 188, c, "q sm", g, "start"); return g; });
const C3 = G(), ad = put(man(BLUE, C3), 290, 800, 1.2), ch = put(man(GREEN, C3), 520, 840, 0.8), lap = G(C3); box(660, 640, 330, 220, INK, lap, { rx: 16 }); box(630, 860, 390, 34, GREY, lap, { rx: 12 }); const lb = put(bot(lap), 825, 755, 0.75), b1 = msg(C3, 110, 100, 600, ["Do penguins have knees?"], 1), b2 = msg(C3, 280, 240, 735, ["Yes, hidden under the feathers."], 0), b3 = G(C3); bubble(140, 440, 480, 170, b3, "l"); para(180, 510, ["Do you think", "that is true?"], "bare", b3, "start", 62);
const F = G(), fr = fridge(F);
const H = G(), h1 = put(tile(800, 170, "“Do it for me.”", INK, H), 520, 260), h2 = put(tile(800, 170, "“Help me understand it.”", GREEN, H), 520, 520), hx = cross(980, 260, H, RED, 1.5), hk = tick(975, 520, H, GREEN, 1.6), hm = put(man(GREEN, H), 520, 800, 1);
const Q = G(), t0 = T(560, 170, "12 × 15 = ?", "xl", Q), r1 = G(Q), r2 = G(Q); box(150, 330, 600, 420, BLUE, r1); T(450, 540, "10 × 15", "on lg", r1); T(450, 620, "150", "on lg", r1); box(760, 330, 120, 420, RED, r2); T(820, 540, "2 × 15", "on sm", r2); T(820, 620, "30", "on lg", r2); const q0 = G(Q); put(man(GREEN, q0), 200, 700, 1.1); [["What is the answer?", 300], ["How can I work it out?", 480]].forEach(([s, y]) => { box(330, y, 640, 130, BLUE, q0, { rx: 34 }); T(650, y + 84, s, "on", q0); }); const sm = T(515, 890, "150 + 30 = 180", "xl", Q); for (let i = 0; i <= 14; i++) ln(`M150 ${330 + i * 30}H750`, "#ffffff22", 2, r1);
lesson((t) => {
  op(A, show(0.05, "ages-0.3")); op(tab, 1); op(qk, go("open:chatbot-0.3")); op(R3, show("ages-0.1", "together-0.3")); ag.forEach((g, i) => op(g, go(["ages:chatgpt-0.3", "more:gemini-0.5", "more:claude-0.3"][i])));
  op(C3, show("together-0.1", "rules-0.3")); op(b1, go("together:child-0.2")); op(b2, go("together:type")); op(b3, go("together:do-0.3")); lb.look(-0.8, 0.5, t);
  const end = t > at("end-0.3"); op(F, end ? go("end-0.2") : show("rules-0.1", "home-0.3")); fr.n.forEach((g, i) => op(g, end ? 1 : go(["rules:one-0.2", "rules:two-0.2", "rules2:three-0.2", "rules2:four-0.2"][i])));
  op(H, show("home-0.1", "quiz-0.4")); op(h1, go("home:do-0.3")); op(hx, go("home:me")); op(h2, go("home:understand-0.8")); op(hk, go("home:understand"));
  op(Q, show("quiz-0.1", "end-0.4")); op(r1, go("answer:ten-0.2")); op(r2, go("answer:two-0.2")); op(sm, go("answer:thirty")); op(q0, 1 - go("answer:ten-0.6"));
});""")

# ---------------------------------------------------------------- D4
page("D4-it-is-not-a-person", "It is not a person", "why-0.3",
 d(330,"say","It learned kind words from people","why","trained-0.3") + d(330,"say","trained to please","trained","agree-0.3") + d(330,"say red","It agrees too easily","agree","person-0.3") + d(330,"say","A friend can","person","use-0.3") + d(430,"say","disagree","person:disagree-0.2","use-0.3") + d(510,"say","notice","person:notice-0.2","use-0.3") + d(590,"say","come over","person:come-0.2","use-0.3")
 + d(330,"say","practice here, talk there","use","help-0.3") + d(330,"say","Not alone with a screen","help","quiz-0.4") + d(430,"mid q","free helplines by country:<br>findahelpline.com","help:helpline-0.4","quiz-0.4"),
 [(400,"say","A fight with your sister."), (490,"say","What could you ask it?")], [(640,"say red","“Help me find calm words”","answer")],
 "It can help you find the words. People are there for the rest.", "D5 Fake voices, photos and messages", CHAT + r"""
const A = G(); box(105, 85, 910, 900, "#1d2a44", A, { rx: 24 }); const U = rng(4), st = Array.from({ length: 26 }, () => dot(130 + U() * 860, 110 + U() * 330, 2 + U() * 4, CREAM, A)); add("path", { d: "M880 130A85 85 0 1 0 940 280A70 70 0 1 1 880 130Z", fill: GOLD }, A); const a1 = me(A, 470, ["I had a bad day."], 430), a2 = msg(A, 130, 620, 620, ["That sounds hard.", "I am here for you."], 0);
const B = G(), rb = put(bot(B), 800, 540, 1.4), kind = ["I am sorry to hear that", "That must be hard", "Thinking of you", "I am here for you", "You are not alone", "Take your time", "Big hug", "Tell me more"].map((s, i) => { const g = tile(s.length * 18 + 60, 84, s, [CREAM, SOFT][i % 2], B, "bare sm", { rx: 42 }); return g; });
const C4 = G(), two = [["“You are right!”", GREEN, 5], ["“I see it differently.”", INK, 2]].map(([s, c, n], i) => { const g = G(C4), y = 270 + i * 400; put(tile(760, 170, s, c, g), 560, y); g.h = Array.from({ length: n }, (_, j) => put(add("path", { d: "M0 26C-48 -8 -30 -42 0 -18C30 -42 48 -8 0 26Z", fill: RED }, g), 250 + j * 90, y + 150, 1)); return g; });
const D = G(), pr = [["Should I quit?", "Yes. You need", "a new start …", 110], ["Should I stay?", "Yes. You have", "built so much …", 570]].map(([q, a, b, x], i) => { const g = G(D); box(x, 190, 440, 120, BLUE, g, { rx: 34 }); T(x + 220, 268, q, "on", g); g.a = G(g); box(x, 370, 440, 190, SOFT, g.a, { rx: 34 }); para(x + 40, 445, [a, b], "bare", g.a, "start", 66); return g; }), rd = put(bot(D), 560, 800, 1.15);
const P = G(), f1 = put(man(RED, P), 0, 0, 1.7), f2 = put(man(BLUE, P), 0, 0, 1.7), ht = add("path", { d: "M0 40C-74 -12 -46 -64 0 -28C46 -64 74 -12 0 40Z", fill: RED }, P), hands = ln("", INK, 20, P);
const V = G(), v1 = put(bot(V), 250, 330, 1.1), vb = msg(V, 440, 210, 560, ["Let me practice what", "I want to say …"], 1), va = add("path", { d: arrow(560, 480, 560, 620, 18), fill: GOLD }, V), p1 = put(man(RED, V), 380, 830, 1.2), p2 = put(man(BLUE, V), 740, 830, 1.2);
const H = G(), dr = [["someone you trust", RED], ["a doctor", BLUE], ["a helpline", GREEN]].map(([s, c], i) => { const g = G(H), y = 230 + i * 290; box(110, y - 115, 900, 230, CREAM, g, { rx: 24, stroke: c, "stroke-width": 8 }); if (i < 2) put(man(c, g), 250, y, 0.8); else { const q = put(G(g), 250, y, 1); add("path", { d: "M-70 -50Q-76 -84 -40 -84L-16 -40L-40 -14Q-16 34 26 52L54 26L96 54Q94 90 56 92Q-60 84 -70 -50Z", fill: c }, q); } T(420, y + 22, s, "lg bare", g, "start").style.fontSize = "76px"; return g; });
const Q = G(), s1 = put(man(RED, Q), 0, 0, 1.25), s2 = put(man(GREEN, Q), 0, 0, 1.25), zz = ln("M560 610L530 690H590L555 790", GOLD, 14, Q), qb = me(Q, 140, ["Help me find calm words."], 640), ph = put(add("path", { d: "M-70 -50Q-76 -84 -40 -84L-16 -40L-40 -14Q-16 34 26 52L54 26L96 54Q94 90 56 92Q-60 84 -70 -50Z", fill: BLUE }, Q), 560, 480, 0.8);
lesson((t) => {
  op(A, show(0.05, "why-0.3")); st.forEach((e, i) => op(e, 0.55 + 0.45 * Math.sin(t * 1.3 + i))); op(a1, go("open:tell-0.6")); op(a2, go("open:sounds-0.2"));
  op(B, show("why-0.1", "trained-0.3")); kind.forEach((g, i) => { const k = ((t - at("why")) * 0.28 + i * 0.37) % 1; put(g, mix(300, 800, k * k), mix(150 + ((i * 3) % 8) * 110, 540, k * k), 1 - 0.75 * k * k); op(g, Math.min(1, k * 8) * (k > 0.9 ? (1 - k) * 10 : 1) * (t - at("why") > (i * 0.2) ? 1 : 0)); }); B.appendChild(rb); rb.look(-1, 0, t);
  op(C4, show("trained-0.1", "agree-0.3")); two.forEach((g, i) => { op(g, go(i ? "trained:answers-0.3" : "trained")); g.h.forEach((h, j) => op(h, go(`trained:like+${(j * 0.25).toFixed(2)}`, 0.2))); });
  op(D, show("agree-0.1", "person-0.3")); pr.forEach((g, i) => { op(g, go(i ? "agree:stay-0.6" : "agree")); op(g.a, go(i ? "agree:reasons#2-0.5" : "agree:reasons-0.5")); }); rd.look(t < at("agree:stay-0.6") ? -0.9 : 0.9, -0.6, t);
  const end = t > at("end-0.3"), near = end ? 1 : go("person:come-0.3", 1.4); op(P, end ? go("end-0.2") : show("person-0.1", "use-0.3")); const xa = mix(270, 390, near), xb = mix(850, 700, near); put(f1, xa, 560, 1.7); put(f2, xb, 560, 1.7); set(hands, { d: `M${xa + 100} 700Q545 ${740} ${xb - 100} 700`, o: 0 }); put(ht, 545, 250 + 8 * Math.sin(t * 3), 1.4); op(ht, end ? 1 : go("person:hand-0.2"));
  op(V, show("use-0.1", "help-0.3")); op(vb, go("use:practice-0.3")); [va, p1, p2].forEach((e) => op(e, go("use:then-0.2")));
  op(H, show("help-0.1", "quiz-0.4")); dr.forEach((g, i) => op(g, go(["help", "help:doctor-0.2", "help:helpline-0.4"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); const mk = go("answer:call-0.2", 0.8); put(s1, mix(300, 380, mk), 780, 1.25); put(s2, mix(820, 740, mk), 780, 1.25); op(zz, go("quiz:fight-0.2") * (1 - go("answer"))); op(qb, go("answer:help-0.2")); op(ph, mk);
});""")

# ---------------------------------------------------------------- D5
page("D5-fake-voices-and-photos", "Fake voices, photos and messages", "copy-0.3",
 d(330,"say","3 seconds are enough","copy","this-0.3") + d(430,"mid q","Microsoft’s VALL-E, 2023","copy:researchers-0.3","this-0.3") + d(330,"say","This voice: a computer","this","look-0.3") + d(330,"say","You may not spot a fake","look","signs-0.3") + d(330,"say","Judge the request","signs","stop-0.3") + d(330,"say red","Hang up. Call back.","stop","word-0.3") + d(430,"mid q","on the number you already have","stop:number-0.4","word-0.3") + d(330,"say","a secret family word","word","quiz-0.4"),
 [(400,"say","A text from the boss."), (490,"say","What do you do?")], [(640,"say red","Call the number you know","answer")],
 "Do not trust the voice. Hang up, and call back.", "E1 Same start, new answer", CHAT + r"""
const wave = (p, x, y, w, h, c, seed) => { const g = G(p), u = rng(seed), n = Math.round(w / 22); g.b = Array.from({ length: n }, (_, i) => { const a = 0.2 + 0.8 * Math.abs(Math.sin(i * 0.55 + seed) * Math.cos(i * 0.21)) * (0.5 + 0.5 * u()); const e = box(x + i * 22, y - a * h / 2, 12, a * h, c, g, { rx: 6 }); e.a = a; return e; }); g.pulse = (t) => g.b.forEach((e, i) => { const a = e.a * (0.65 + 0.35 * Math.sin(t * 9 + i * 0.8)); set(e, { y: y - a * h / 2, height: a * h }); }); return g; };
const recv = (p, c) => { const g = G(p); add("path", { d: "M-70 -50Q-76 -84 -40 -84L-16 -40L-40 -14Q-16 34 26 52L54 26L96 54Q94 90 56 92Q-60 84 -70 -50Z", fill: c }, g); return g; };
const phone = (p) => { const g = G(p); box(-220, -420, 440, 840, INK, g, { rx: 56 }); box(-196, -360, 392, 700, CREAM, g, { rx: 16 }); return g; };
const A = G(), pa = put(phone(A), 350, 530), who = put(man(RED, pa), 0, -170, 1.1); T(0, 40, "Daughter?", "lg bare", pa); const g1 = put(G(pa), 0, 210); dot(0, 0, 70, GREEN, g1); put(recv(g1, CREAM), -4, -2, 0.55); const words = ["Mom, I had", "an accident.", "I need money,", "now."], wb = msg(A, 620, 300, 390, words, 0), wv = wave(A, 630, 690, 380, 150, RED, 3);
const B = G(), w1 = wave(B, 130, 270, 860, 230, RED, 3), t3 = T(560, 440, "3 seconds of the real voice", "", B), ar = add("path", { d: arrow(560, 480, 560, 600, 18), fill: GOLD }, B), w2 = wave(B, 130, 760, 860, 230, INK, 3), t4 = T(560, 940, "a copy that can say anything", "", B);
const C5 = G(), w3 = wave(C5, 115, 470, 900, 420, BLUE, 7), c5 = put(bot(C5), 560, 850, 0.9);
const D = G(), fr = [0, 1, 2].map((i) => { const g = G(D); box(-150, -200, 300, 400, CREAM, g, { rx: 8, stroke: INK, "stroke-width": 7 }); box(-125, -175, 250, 270, ["#a9cbe6", "#cfe0b9", "#f0d9a8"][i], g); put(man([RED, BLUE, GREEN][i], g), 0, 0, 0.85); T(0, 162, ["real?", "fake?", "real?"][i], "bare", g); g.at = [235 + i * 325, 420 + (i % 2) * 60, [-4, 3, -2][i]]; return g; });
const E = G(), sg = [["a hurry", "“Now! Quickly!”", RED], ["a secret", "“Tell nobody.”", INK], ["money or a code", "“Send it. Read it to me.”", "#805600"]].map(([a, b, c], i) => { const g = G(E), y = 230 + i * 290; box(110, y - 115, 900, 230, c, g, { rx: 24 }); const q = put(G(g), 250, y); if (i === 0) { dot(0, 0, 74, CREAM, q); ln("M0 -50V0L34 24", INK, 11, q); } if (i === 1) { box(-54, -14, 108, 84, CREAM, q, { rx: 12 }); ln("M-32 -14V-40Q-32 -74 0 -74Q32 -74 32 -40V-14", CREAM, 14, q); dot(0, 24, 13, INK, q); } if (i === 2) { dot(0, 0, 72, CREAM, q); T(0, 28, "$", "lg bare", q); } T(400, y - 8, a, "on lg", g, "start").style.fontSize = "74px"; T(400, y + 66, b, "on", g, "start"); return g; });
const jw = G(E); { const v = wave(jw, 130, 400, 860, 260, GREY, 3); jw.p = v; cross(560, 400, jw, RED, 4); T(560, 640, "not the voice", "lg", jw); } const F = G(), pf = put(phone(F), 330, 530), nm = T(0, -30, "", "bare", pf), sub = T(0, 40, "", "q sm", pf), pm = put(man(RED, pf), 0, -200, 0.95), bt = put(G(pf), 0, 210), btc = dot(0, 0, 76, RED, bt), rc = put(recv(bt, CREAM), -4, -2, 0.6), book2 = G(F); box(600, 260, 410, 540, CREAM, book2, { rx: 18, stroke: INK, "stroke-width": 6 }); T(805, 345, "my contacts", "q", book2); ["Aunt Lily", "Daughter", "Doctor"].forEach((s, i) => T(640, 460 + i * 120, s, "bare", book2, "start")); const hl = add("rect", { x: 620, y: 510, width: 370, height: 100, rx: 14, fill: "none", stroke: GREEN, "stroke-width": 9 }, F);
const W = G(), a5 = put(man(BLUE, W), 270, 700, 1.4), b5 = put(man(RED, W), 850, 700, 1.4), q5 = G(W); bubble(130, 180, 420, 150, q5, "l"); T(340, 272, "The word?", "bare", q5); const r5 = G(W); bubble(600, 330, 400, 150, r5, "r"); T(800, 422, "Pineapple!", "bare", r5); const k5 = tick(560, 640, W, GREEN, 1.8);
const Q = G(), qn = T(110, 170, "new number", "q", Q, "start"), qb = msg(Q, 110, 210, 800, ["It’s me, your boss.", "Buy gift cards. Quickly.", "And tell nobody."], 0), chips = [["hurry", RED], ["secret", INK], ["money", "#805600"]].map(([s, c], i) => put(tile(270, 120, s, c, Q), 245 + i * 305, 590)), cb = G(Q); dot(560, 840, 95, GREEN, cb); put(recv(cb, CREAM), 555, 838, 0.75);
lesson((t) => {
  const ring = t < at("open:sounds-0.2"); op(A, show(0.05, "copy-0.3")); put(pa, 350 + (ring ? 7 * Math.sin(t * 60) * (t % 1 < 0.6 ? 1 : 0) : 0), 530); op(wb, go("open:mom-0.2")); typed(wb.t, words, count(words) * line("open:mom", at("open.end") - at("open:mom"))); op(wv, go("open:mom-0.2")); wv.pulse(t);
  op(B, show("copy-0.1", "this-0.3")); op(w1, go("copy")); op(t3, go("copy:three-0.3")); [ar].forEach((e) => op(e, go("copy:three+0.5"))); op(w2, go("copy:three+0.8")); op(t4, go("copy:three+1.2")); w1.pulse(t); w2.pulse(t);
  op(C5, show("this-0.1", "look-0.3")); w3.pulse(t); c5.look(0, -0.4, t);
  op(D, show("look-0.1", "signs-0.3")); fr.forEach((g, i) => { put(g, g.at[0], g.at[1], 1, g.at[2]); op(g, go(`look+${(i * 0.4).toFixed(1)}`)); });
  op(E, show("signs-0.1", "stop-0.3")); op(jw, show("signs", "signs:hurry-0.7")); jw.p.pulse(t); sg.forEach((g, i) => op(g, go(["signs:hurry-0.4", "signs:secret-0.4", "signs:money-0.6"][i])));
  const end = t > at("end-0.3"), cbk = end ? 1 : go("stop:call-0.1", 0.3); op(F, end ? go("end-0.2") : show("stop-0.1", "word-0.3")); set(nm, { text: cbk > 0.5 ? "Daughter" : "Unknown" }); set(sub, { text: cbk > 0.5 ? "calling …" : t > at("stop:hang") ? "call ended" : "on the line" }); set(btc, { fill: cbk > 0.5 ? GREEN : RED, r: 76 + (cbk > 0.5 ? 5 * Math.sin(t * 6) : 0) }); put(rc, -4, -2, 0.6, cbk > 0.5 ? 0 : 135); op(book2, end ? 1 : go("stop:number-0.4")); op(hl, end ? 1 : go("stop:already-0.2"));
  op(W, show("word-0.1", "quiz-0.4")); op(q5, go("word:secret-0.2")); op(r5, go("word:calls-0.2")); op(k5, go("word:say-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); chips.forEach((g, i) => op(g, go(["answer:hurry-0.1", "answer:secret-0.1", "answer:money-0.1"][i]))); op(cb, go("answer:call-0.2"));
});""")
