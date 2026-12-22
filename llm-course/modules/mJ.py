"""Module J, Training on a huge library: words and pictures of its five lessons."""
from kit2 import *

LLAMA = "Llama Team, The Llama 3 Herd of Models (2024): https://arxiv.org/abs/2407.21783"
FINE = "Penedo et al., The FineWeb Datasets, 15 trillion tokens from 96 crawls (2024): https://arxiv.org/abs/2406.17557"
PYTHIA = "Biderman et al., Pythia, open models saved at many moments of their training (2023): https://arxiv.org/abs/2304.01373"

script("J1-where-the-text-comes-from", title="Where the text comes from", yt="Where Does AI Get Its Training Text? | ABC of LLMs J1",
 about="Before a language model can write, it reads. This lesson follows the text back to its sources: web pages, books, reference works and code. It also shows why permission is an open question.",
 learn=["What Common Crawl is, and how big one crawl is", "Which other sources go into the mix", "How long you would need to read it all", "Why licences and permission matter"],
 refs=["Common Crawl, December 2026 crawl archive, 2.36 billion pages, checked on 22 December 2026: https://commoncrawl.org/blog", LLAMA, FINE,
       "Kandpal et al., The Common Pile v0.1, 8 TB of public domain and openly licensed text (2025): https://arxiv.org/abs/2506.05209", "RFC 9309, Robots Exclusion Protocol, the robots.txt file: https://www.rfc-editor.org/rfc/rfc9309"],
 tags=["AI training data", "Common Crawl", "where does ChatGPT get its data", "copyright and AI"],
 lines=[
 ("open", "Before a language model can write, it has to read. So where does all that text come from?", .8, "The library"),
 ("web", "Most of it comes from the web. A group called Common Crawl saves copies of public pages, and anyone may download them. One crawl, from December twenty twenty six, holds more than two billion pages.", 1, "The web"),
 ("more", "Then come other shelves. Books. Encyclopedias. Science papers. And computer code.", 1, "Other shelves"),
 ("size", "How much is it? One open model, Llama three, read about fifteen trillion tokens. A token is a word, or a piece of a word.", .9, "How much is that?"),
 ("years", "Read day and night, without sleep, and you would need about eighty five thousand years.", 1.1),
 ("may", "But may a company use every page? That is an open fight. Some publishers sell a licence. Some sites put up a sign that says, robots, stay out. And some authors have gone to court.", 1, "Who said yes?"),
 ("open2", "There is another way. Some teams collect only text that is free to use, such as very old books and openly shared pages.", 1),
 ("hide", "And many companies do not say exactly what their models have read.", 1),
 ("quiz", "Your turn. A page is on the public web. Does that mean anyone may use it for anything?", 4.5, "Your turn"),
 ("answer", "No. Public means that you can see it. The writer may still hold the rights.", 1),
 ("end", "Models learn from the web, books and code. Who agreed is still being argued.", 1)])

script("J2-cleaning-the-library", title="Cleaning the library", yt="How AI Training Data Is Cleaned | ABC of LLMs J2",
 about="The raw web is messy: menus, adverts, spam, and the same page a thousand times. Follow a pile of pages through three sieves and see why a smaller, cleaner library can teach a model more.",
 learn=["Why raw web text is a poor teacher", "How copies are found and removed", "How a small model can grade pages", "What can go wrong when filters choose"],
 refs=["Lee et al., Deduplicating Training Data Makes Language Models Better, one sentence repeated over 60,000 times (2021): https://arxiv.org/abs/2107.06499", FINE,
       "FineWeb-Edu, 1.3 trillion tokens picked by an educational-quality classifier: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu",
       "Dodge et al., Documenting Large Webtext Corpora, how word filters remove some groups' text (2021): https://arxiv.org/abs/2104.08758"],
 tags=["data cleaning", "FineWeb", "deduplication", "training data quality"],
 lines=[
 ("open", "Imagine a library where someone has tipped in every piece of paper in the city. Letters, but also adverts, torn labels, and thousands of copies. That is the raw web.", .9, "A messy pile"),
 ("junk", "So the first sieve takes out the junk. Menus, buttons, and buy now, buy now, buy now.", 1, "Three sieves"),
 ("copy", "The second takes out copies. In one famous collection, a single sentence appeared more than sixty thousand times.", 1),
 ("why", "Copies do harm. A model that sees the same words again and again learns to repeat them, instead of learning the language.", 1),
 ("grade", "The third sieve is a small model, trained to give marks. Would this page help someone learn? High marks stay.", 1),
 ("fine", "In one open project, fifteen trillion tokens went in, and only about one point three trillion passed this last test. A model trained on the small, clean part did better on school-style exams.", 1.1, "Less, but better"),
 ("bias", "But filters make mistakes too. A list of banned words can throw away honest pages about health, or the way some groups of people speak.", 1, "Filters can be unfair"),
 ("quiz", "Your turn. The same recipe is on five hundred websites. How many copies should the model read?", 4.5, "Your turn"),
 ("answer", "One, or just a few. Then there is room for other recipes.", 1),
 ("end", "What you leave out matters as much as what you put in.", 1)])

script("J3-the-training-run", title="The training run", yt="Watch an AI Learn: Inside a Training Run | ABC of LLMs J3",
 about="What happens during training? We asked the same model, at five moments of its training, to finish one sentence. It starts with nonsense and ends at the beach.",
 learn=["The loop: guess, compare, adjust", "What a real model writes before, during and after training", "Why thousands of chips work together for weeks", "Why long runs are saved often"],
 refs=[PYTHIA, "The sentences on screen were written by Pythia 410M at steps 0, 128, 1,000, 4,000 and 143,000: https://huggingface.co/EleutherAI/pythia-410m", LLAMA],
 tags=["how AI is trained", "training run", "GPU", "Pythia model"],
 lines=[
 ("open", "The library is ready. Now the model must learn from it. How does that work?", .7, "Guess, compare, adjust"),
 ("hide", "Take a sentence and hide the next word. The model guesses. Then we show the real word.", .9),
 ("fix", "The guess was wrong, so every number inside the model moves a tiny bit, so that the right word becomes a little more likely.", 1),
 ("again", "Then again, with the next word. And again. Trillions of times.", 1),
 ("watch", "Here is a real model at five moments. We gave it this sentence. The sun was hot, so the children went to the.", .8, "Watch one learn"),
 ("zero", "At the start, it is pure noise. The numbers inside were random.", .9),
 ("early", "A little later, it has found one useful word. The, the, the.", 1),
 ("mid", "Then come real words, but odd ones. The children went to the fire.", 1),
 ("done", "And at the end of its training, they went to the beach.", 1.2),
 ("chips", "Big models need many helpers. Llama three's largest model trained on up to sixteen thousand chips at once, for weeks.", 1, "Thousands of chips"),
 ("break", "With so many parts, something often breaks. In fifty four days, that run stopped more than four hundred times. So it saves its work often, like you do in a game.", 1),
 ("quiz", "Your turn. When a guess is wrong, does the model store the right answer in a list?", 4.5, "Your turn"),
 ("answer", "No. It only nudges its numbers. The learning is spread over all of them.", 1),
 ("end", "Guess, compare, adjust. Then repeat, trillions of times.", 1)])

script("J4-scaling-laws", title="Scaling laws", yt="Why Bigger AI Models Got Better (and the Catch) | ABC of LLMs J4",
 about="Make a model bigger and it guesses better, in a surprisingly regular way. We tested six sizes of one open model family on the same story, so you can see the pattern, and why each step costs more.",
 learn=["What a scaling law is", "How six real models of different sizes compare", "Why size and reading must grow together", "Why each gain costs more than the last"],
 refs=["Kaplan et al., Scaling Laws for Neural Language Models (2020): https://arxiv.org/abs/2001.08361", "Hoffmann et al., Training Compute-Optimal Large Language Models, the Chinchilla paper (2022): https://arxiv.org/abs/2203.15556", PYTHIA,
       "The bars show the typical (geometric mean) chance that Pythia models of 70 million to 2.8 billion parameters gave to the right next token of a short story written for this lesson: https://github.com/EleutherAI/pythia"],
 tags=["scaling laws", "Chinchilla", "parameters", "why bigger models are better"],
 lines=[
 ("open", "Does a bigger model write better? We tested it. Six models from one open family. Same design, same library, only the size is different.", .8, "Six sizes, one test"),
 ("test", "Each one read the same short story, and guessed every next word.", .7),
 ("bars", "The smallest typically gave the right word a four percent chance. The next, six. Then nine, ten, eleven, and thirteen.", 1.1),
 ("law", "Bigger was better, every time. And the steps follow a smooth curve. Researchers call this a scaling law.", 1, "A smooth curve"),
 ("use", "It is useful. You can test small models, draw the curve, and predict how good a big one will be before you pay for it.", 1),
 ("three", "Three things feed the curve. The size of the model. The amount of text. And the computing power.", .9, "Three ingredients"),
 ("chin", "They must grow together. In twenty twenty two, a model called Chinchilla beat one that was four times its size. It had read far more.", 1.1),
 ("catch", "Now the catch. Look at the steps. From the first model to the last, the size grew forty times. The chance grew only about three times.", 1, "The catch"),
 ("limit", "So each gain costs more than the one before. And a better guesser is not always a better helper. How far the curve goes, nobody knows for sure.", 1),
 ("quiz", "Your turn. You make a model ten times bigger, but give it the same small library. What happens?", 4.5, "Your turn"),
 ("answer", "You waste most of the size. It needs more to read as well.", 1),
 ("end", "More size, more text, more computing. Better, but each step costs more.", 1)])

script("J5-the-bill", title="The bill", yt="What Does AI Cost? Money, Power, Water | ABC of LLMs J5",
 about="Training a large model costs money, electricity and water, and then every answer costs a little more. Here are the best public estimates we found in December 2026, with what they do and do not tell us.",
 learn=["What one very large training run is estimated to have cost", "The difference between training a model and using it", "How little one answer uses, and why the total is still large", "Why these numbers are uncertain"],
 refs=["Epoch AI, What did it take to train Grok 4?, estimates (September 2025): https://epoch.ai/data-insights/grok-4-training-resources", "Elsworth et al., Measuring the environmental impact of delivering AI at Google Scale, 0.24 watt-hours and 0.26 millilitres for a median text prompt (August 2025): https://arxiv.org/abs/2508.15734",
       "IEA, Key Questions on Energy and AI, about 485 TWh for all data centres in 2025, about 950 TWh projected for 2030 (2026): https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary",
       "Cottier et al., The rising costs of training frontier AI models, 2.4 times a year (2024): https://arxiv.org/abs/2405.21015", "Our World in Data, How much energy do data centers and artificial intelligence use?, on training and answering: https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use"],
 tags=["cost of AI", "AI electricity use", "AI water use", "data centres"],
 lines=[
 ("open", "Someone has to pay for all this. Let us look at the bill.", .7, "The training bill"),
 ("money", "Take one very large model from twenty twenty five, Grok four. Researchers at Epoch AI estimate that training it cost about four hundred and ninety million dollars. Much of that is for the chips.", 1),
 ("power", "Electricity. About three hundred and ten million kilowatt hours. By their count, that equals all the energy, of every kind, that a town of four thousand Americans uses in a year.", 1),
 ("water", "And water, mostly to keep things cool. About seven hundred and fifty million litres. Three hundred Olympic pools.", 1.1),
 ("guess", "These are careful estimates from outside. Most companies do not publish the real numbers.", 1),
 ("use", "Training happens once. Then comes the second bill, for every answer.", .8, "The bill for every answer"),
 ("one", "Google measured its own Gemini app in twenty twenty five. A typical text question used about as much electricity as nine seconds of television, and five drops of water.", 1.1),
 ("sum", "That is tiny. But billions of tiny things add up. And long tasks, pictures and video can need far more.", 1),
 ("all", "All the world's data centres together, for AI and everything else, used about one and a half percent of the world's electricity. The International Energy Agency expects about three percent in twenty thirty.", 1.1, "The whole world"),
 ("quiz", "Your turn. Which costs more over the years? Training a popular model once, or answering its questions every day?", 4.5, "Your turn"),
 ("answer", "For a popular model, many researchers think it is the answering. Training ends. The questions do not.", 1),
 ("end", "One answer costs very little. All of them together do not.", 1)])

# ---------------------------------------------------------------- J1
page("J1-where-the-text-comes-from", "Where the text comes from", "web-0.3",
 d(300,"mid q","Common Crawl,<br>December 2026","web:common-0.2","more-0.3") + d(470,"big red","2.36","web:holds-0.4","more-0.3") + d(660,"say","billion web pages","web:holds-0.4","more-0.3")
 + d(330,"say","and other shelves","more","size-0.3")
 + d(330,"eq red","15 trillion","size:fifteen-0.3","may-0.3") + d(450,"say","tokens","size:fifteen-0.3","may-0.3") + d(620,"mid q","token = a word, or a piece of a word","size:token#1","years-0.3") + d(620,"eq","85,000 years","years:eighty-0.3","may-0.3") + d(740,"mid q","at 250 words a minute,<br>without a break","years:eighty-0.3","may-0.3")
 + d(330,"say","But who said yes?","may","open2-0.3") + d(330,"say","Text that is free to use","open2","hide-0.3") + d(330,"say","Often, nobody outside knows","hide","quiz-0.4"),
 [(400,"say","It is on the public web."), (490,"say","Free for any use?")], [(640,"eq red","no","answer")],
 "Models learn from the web, books and code", "J2 Cleaning the library", KIT2 + r"""
const u = rng(4), COL = [CREAM, "#f3dcd2", "#d7e3ee", "#f4e3b8"];
const A = G(), fly = Array.from({ length: 16 }, (_, i) => { const g = doc(90, 116, A, COL[i % 4], 4); g.r = [u(), u(), u()]; return g; }), rb = bot(A);
const W = G(), gl = globe(W), pile = Array.from({ length: 24 }, (_, i) => { const g = doc(84, 104, W, COL[i % 4], 4); g.r = u(); return g; }); T(560, 985, "copies of public web pages", "sm q", W);
const S = G(), rows = [["web pages", BLUE], ["books", RED], ["encyclopedias", GREEN], ["science papers", "#805600"], ["computer code", INK]].map(([s, c], i) => { const g = G(S), y = 230 + i * 175; ln(`M110 ${y}H1010`, INK, 10, g); for (let k = 0, x = 125; k < 9; k++) { const w = 30 + 16 * u(); put(book(w, 90 + 34 * u(), c, g), x + w / 2, y - 5); x += w + 6; } T(560, y - 38, s, "bare", g, "start"); return g; });
const Y = G(), num = T(560, 200, "", "lg", Y), rd = put(man(BLUE, Y), 230, 470, 1.35), bk = put(doc(150, 110, Y, CREAM, 3), 350, 560, 1, -8), clock = put(dial(Y, INK, 90), 760, 470), tb = hbar(110, 740, 80, RED, Y), w1 = G(Y); ln("M110 880H157", BLUE, 24, w1); T(110, 960, "since writing began: about 5,000 years", "sm blue", w1, "start"); const timeL = T(110, 715, "time to read it all", "sm red", Y, "start");
const M = G(), who = T(560, 640, "?", "xl shade", M); who.style.fontSize = "420px"; const m1 = G(M), m2 = G(M), m3 = G(M); sheet(-190, -110, 380, 220, m1); T(0, -20, "licence", "bare", m1); T(0, 55, "paid", "red bare", m1); put(coin(m1, 46), 190, 100); box(-12, 90, 24, 150, INK, m2); box(-230, -110, 460, 210, RED, m2, { rx: 20 }); T(0, -15, "robots:", "on", m2); T(0, 60, "stay out", "on", m2); box(-150, 80, 300, 40, INK, m3, { rx: 8 }); const hammer = G(m3); box(-75, -45, 150, 76, "#805600", hammer, { rx: 10 }); ln("M75 -8H230", "#805600", 22, hammer); T(0, 190, "in court", "", m3);
const O = G(), free = ["old books", "shared pages", "public records"].map((s, i) => { const g = G(O); put(book(150, 250, [RED, BLUE, GREEN][i], g), 0, 125); put(tag("free to use", GOLD, g, "bare sm", 80), 0, 0, 1, -12); T(0, 210, s, "sm", g); return put(g, 235 + i * 325, 480); });
const H = G(), hb = put(bot(H), 560, 380, 1.5), bx = G(H); box(330, 600, 460, 330, INK, bx, { rx: 20 }); T(560, 680, "what it read", "on", bx); put(padlock(bx, GOLD), 560, 800, 1); dot(560, 826, 12, INK, bx);
const Q = G(), qp = put(doc(330, 420, Q, CREAM, 6), 560, 480, 1.2), eye = G(Q); add("path", { d: "M-130 0Q0 -110 130 0Q0 110 -130 0Z", fill: CREAM, stroke: INK, "stroke-width": 9 }, eye); dot(0, 0, 40, BLUE, eye); dot(0, 0, 18, INK, eye); put(eye, 300, 830); T(300, 990, "you can see it", "sm", Q); const cr = G(Q); dot(0, 0, 85, RED, cr); T(0, 38, "©", "xl on", cr); put(cr, 820, 830); const crt = T(820, 990, "someone’s work", "sm", Q);
lesson((t) => {
  op(A, show(0.1, "web-0.3")); put(rb, 560, 560, 1.6); rb.look(Math.sin(t * 1.5), 0, t); fly.forEach((g, i) => { const k = ((t * 0.22 + i / 16) % 1), a = i * 2.4, r = 620 * (1 - k); put(g, clamp((560 + r * Math.cos(a) - 140) / 840) * 840 + 140, clamp((560 + r * 0.85 * Math.sin(a) - 120) / 840) * 840 + 120, 1 - 0.7 * k, 40 * (g.r[0] - 0.5)); op(g, Math.min(1, k * 6) * (k > 0.75 ? (1 - k) * 4 : 1)); });
  op(W, show("web-0.1", "more-0.3")); put(gl, 560, 280, 2 + 0.02 * Math.sin(t * 2)); pile.forEach((g, i) => { const k = go(`web:saves+${(i * 0.32).toFixed(2)}`, 0.8), [x, y] = cell(i, 8, 175, 610, 110, 125); put(g, mix(560, x, k), mix(300, y, k), k, (1 - k) * 90 + (g.r - 0.5) * 8); op(g, k); });
  op(S, Math.max(show("more-0.1", "size-0.3"), go("end-0.2"))); rows.forEach((g, i) => op(g, go(["more-0.1", "more:books-0.2", "more:encyclopedias-0.2", "more:science-0.2", "more:computer-0.2"][i])));
  op(Y, show("size-0.1", "may-0.3")); const k = go("size:llama-0.3", 3); rd.parentNode; op(timeL, go("years:sleep-0.4")); set(num, { o: k, text: Math.round(15e12 * k).toLocaleString("en") }); clock.turn(t * 200); const y2 = go("years:eighty-0.4", 1.8); tb.to(900 * y2); op(w1, go("years:need-0.2")); put(bk, 350, 560, 1, -8 + 4 * Math.sin(t * 2));
  op(M, show("may-0.1", "open2-0.3")); [[m1, 290, 230, "may:licence-0.6"], [m2, 800, 470, "may:sign-0.5"], [m3, 340, 740, "may:court-1"]].forEach(([g, x, y, m]) => { const q = go(m); put(g, x, y, 0.7 + 0.3 * q); op(g, q); }); op(who, 1 - go("may:licence-0.8")); set(who, { y: 640 + 14 * Math.sin(t * 2.4) }); free.forEach((g, i) => put(g, 235 + i * 325, 480 + 8 * Math.sin(t * 2 + i))); put(hammer, -20, -10 + 0, 1, -24 * Math.abs(Math.sin(t * 3)));
  op(O, show("open2-0.1", "hide-0.3")); free.forEach((g, i) => g.children[1].style.opacity = go(["open2:free-0.2", "open2:free+0.1", "open2:free+0.4"][i], 0.3)), free.forEach((g, i) => op(g, go(["open2+0.2", "open2+0.5", "open2+0.8"][i])));
  op(H, show("hide-0.1", "quiz-0.4")); hb.look(0.4 * Math.sin(t), 0.5, t); op(bx, go("hide:exactly-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); op(eye, go("quiz:page")); const c = go("answer:rights-0.8"); op(cr, c); op(crt, c);
});""")

# ---------------------------------------------------------------- J2
page("J2-cleaning-the-library", "Cleaning the library", "junk-0.3",
 d(330,"say","1. take out the junk","junk","fine-0.3") + d(530,"say","2. take out copies","copy","fine-0.3") + d(730,"say","3. give marks","grade","fine-0.3")
 + d(330,"say","smaller, cleaner,<br>and better at exams","fine:did-0.3","bias-0.3") + d(620,"mid q","FineWeb and FineWeb-Edu, an open project from 2024","fine","bias-0.3")
 + d(330,"say","Filters make mistakes too","bias","quiz-0.4"),
 [(400,"say","500 websites,"), (490,"say","one recipe"), (640,"mid","How many should it read?")], [(780,"eq red","one, or a few","answer")],
 "What you leave out matters as much as what you put in", "J3 The training run", KIT2 + r"""
const u = rng(9), COL = [CREAM, "#f3dcd2", "#d7e3ee", "#f4e3b8", SOFT];
const A = G(), mess = Array.from({ length: 70 }, (_, i) => { const g = doc(100 + 60 * u(), 110 + 60 * u(), A, COL[i % 5], 3 + (i % 3)); g.r = [u(), u(), u()]; return g; }), ad = ["Buy now", "Sale!", "copy", "copy", "copy", "Menu"].map((s, i) => { const g = tag(s, i < 2 ? RED : i === 5 ? BLUE : INK, A); g.at = [220 + (i % 3) * 330, 470 + Math.floor(i / 3) * 270, (u() - 0.5) * 40]; return g; });
const J = G(); sheet(230, 110, 660, 860, J); const keep = G(J); T(285, 320, "How bees find", "lg bare", keep, "start"); T(285, 410, "their way home", "lg bare", keep, "start"); ln("M285 500H830M285 560H830M285 620H760M285 720H830M285 780H620", GREY, 15, keep); const junk = [["Menu", 330, 175, BLUE], ["Log in", 760, 175, BLUE], ["Buy now", 750, 660, RED], ["Buy now", 750, 790, RED], ["Buy now", 390, 890, RED], ["Accept all", 700, 900, INK]].map(([s, x, y, c]) => { const g = tag(s, c, J); g.at = [x, y]; return g; });
const C1 = G(), same = Array.from({ length: 54 }, (_, i) => doc(84, 104, C1, i ? CREAM : "#f4e3b8", 4)), cn = T(560, 985, "", "", C1);
const Y = G(), yb = put(bot(Y), 250, 780, 1.3), y1 = bubble(180, 180, 800, 330, Y, "l"), ys = ["Visit our shop today.", "Visit our shop today.", "Visit our shop today."], yt = para(235, 275, ys, "bare", Y, "start", 90), yp = [0, 1, 2, 3].map((i) => { const g = doc(110, 140, Y, CREAM, 4); return put(g, 520 + i * 125, 790); });
const E = G(), jd = put(bot(E, "#805600"), 560, 200, 0.95), gr = [["How rain forms", 5, 1], ["Win a prize!!!", 0, 0], ["Fractions, slowly", 4, 1]].map(([s, m, ok], i) => { const g = G(E); sheet(-145, -190, 290, 380, g); para(0, -110, s.split(/ (?=\S+$)/), "sm bare", g, "middle", 54); ln("M-95 0H95M-95 45H95M-95 90H40", GREY, 11, g); g.m = G(g); dot(95, 165, 62, ok ? GREEN : RED, g.m); T(95, 184, m, "on", g.m); g.ok = ok; return g; });
const F = G(), f1 = hbar(130, 250, 180, INK, F), f2 = hbar(130, 620, 180, RED, F), ft = [T(130, 215, "went in", "", F, "start"), T(990, 500, "15 trillion tokens", "", F, "end"), T(130, 585, "passed the last test", "", F, "start"), T(230, 735, "1.3 trillion", "red", F, "start")];
const B = G(), bp = [["Signs of", "breast cancer", 310], ["How my family", "speaks", 800]].map(([a, b, x]) => { const g = put(G(B), x, 480); sheet(-215, -260, 430, 520, g); T(0, -140, a, "bare", g); T(0, -75, b, "bare", g); ln("M-150 0H150M-150 55H150M-150 110H150M-150 165H60", GREY, 13, g); g.s = put(tag("thrown away", RED, g), 0, 130, 1, -14); return g; });
const Q = G(), qs = Array.from({ length: 30 }, (_, i) => { const g = G(Q); doc(120, 130, g, CREAM, 0); add("path", { d: "M-34 20A34 34 0 0 1 34 20Z", fill: "#b0702d" }, g); ln("M-44 30H44", INK, 6, g); return g; });
const Z = G(), zs = [0, 1, 2].map((i) => { const y = 380 + i * 170, w = 420 - i * 90; return ln(`M${560 - w} ${y}H${560 + w}`, [BLUE, GREEN, RED][i], 14, Z, { "stroke-dasharray": `${46 - i * 12} 26` }); }), zp = Array.from({ length: 22 }, (_, i) => { const g = doc(64, 80, Z, COL[i % 5], 3); g.r = u(); return g; }), zb = bot(Z);
lesson((t) => {
  op(A, show(0.1, "junk-0.3")); mess.forEach((g, i) => { const k = clamp(t * 2.6 - i * 0.055), y = 960 - Math.pow(g.r[1], 1.3) * 760; put(g, 180 + g.r[0] * 760, mix(-150, y, 1 - (1 - k) ** 3), 1, (g.r[2] - 0.5) * 130); }); ad.forEach((g, i) => { const k = go(["open:adverts-0.2", "open:adverts+0.2", "open:copies-0.4", "open:copies-0.2", "open:copies", "open:labels"][i], 0.4); put(g, g.at[0], g.at[1], k, g.at[2]); op(g, k); });
  op(J, show("junk-0.1", "copy-0.3")); junk.forEach((g, i) => { const k = go(["junk:menus", "junk:buttons", "junk:buy", "junk:buy#2", "junk:buy#3", "junk.end-0.2"][i], 0.9); put(g, g.at[0] + (g.at[0] > 560 ? 1 : -1) * 260 * k, g.at[1] + 260 * k, 1, 50 * k); op(g, 1 - k); });
  op(C1, show("copy-0.1", "why-0.3")); const c = go("copy.end-0.9", 0.9); same.forEach((g, i) => { const [x, y] = cell(i, 9, 145, 190, 104, 128), a = go(`copy+${(0.2 + i * 0.05).toFixed(2)}`, 0.3); put(g, mix(x, 560, c), mix(y, 500, c), i ? mix(1, 0.6, c) : mix(1, 3.4, c)); op(g, i ? a * (1 - c) : a); }); C1.appendChild(same[0]); set(cn, { text: Math.round(60000 * line("copy:appeared-0.6", 1.8)).toLocaleString("en") + "+ copies of one sentence", o: go("copy:appeared-0.6") });
  op(Y, show("why-0.1", "grade-0.3")); typed(yt, ys, count(ys) * line("why:sees-0.2", 3.4)); yb.look(0.8, 0, t);
  op(E, show("grade-0.1", "fine-0.3")); jd.look(track(-1, ["grade:marks", 0.5, 0], ["grade:page", 0.6, 1]), 0.8, t); gr.forEach((g, i) => { const m = go(`grade:marks+${i * 0.5}`, 0.4), out = g.ok ? 0 : go("grade:high-0.2", 0.9); put(g, 235 + i * 325, 640 + 520 * out, 1, 24 * out); op(g, 1 - out); op(g.m, m); });
  op(F, show("fine-0.1", "bias-0.3")); f1.to(860 * go("fine:fifteen-0.3", 1.2)); op(ft[1], go("fine:fifteen")); const p = go("fine:one#2-0.4", 1); f2.to(74.5 * p); [ft[2], ft[3]].forEach((e) => op(e, p));
  op(B, show("bias-0.1", "quiz-0.4")); bp.forEach((g, i) => { op(g, go(i ? "bias:words-0.3" : "bias+0.2")); op(g.s, go(i ? "bias:speak" : "bias:health", 0.3)); });
  op(Q, show("quiz-0.1", "end-0.4")); const q = go("answer", 0.8); qs.forEach((g, i) => { const [x, y] = cell(i, 6, 185, 200, 150, 165); put(g, i ? x : mix(x, 560, q), i ? y : mix(y, 520, q), i ? 1 : mix(1, 3.2, q)); op(g, i ? (1 - q) : 1); }); Q.appendChild(qs[0]);
  const z = go("end-0.2"); op(Z, z); put(zb, 560, 900, 0.95); zb.look(0, -0.9, t); zp.forEach((g, i) => { const k = (t * 0.28 + i / 22) % 1, stop = i % 3 === 0 ? 0.32 : i % 3 === 1 && i % 2 ? 0.52 : 1, x = 560 + (g.r - 0.5) * mix(720, 60, k); put(g, x, 120 + 700 * Math.min(k, stop), 1 - 0.5 * k, (g.r - 0.5) * 60); op(g, k > stop ? Math.max(0, 1 - (k - stop) * 9) : k > 0.88 ? (1 - k) * 8 : Math.min(1, k * 9)); });
});""")

# ---------------------------------------------------------------- J3
page("J3-the-training-run", "The training run", "hide-0.3",
 d(330,"say","1. guess","hide:guesses-0.2","watch-0.3") + d(430,"say","2. compare","hide:show-0.2","watch-0.3") + d(530,"say red","3. adjust","fix:every-0.2","watch-0.3") + d(680,"mid q","again, trillions of times","again","watch-0.3")
 + d(300,"mid q","A real model, Pythia,<br>saved while it was learning","watch","chips-0.3") + d(480,"say","“The sun was hot, so the children went to the …”","watch:sun-0.3","chips-0.3")
 + d(330,"say","up to 16,000 chips","chips:sixteen-0.4","quiz-0.4") + d(480,"mid q","Llama 3.1, 405 billion numbers, 2024","chips:llama-0.2","quiz-0.4") + d(680,"say red","466 stops in 54 days","break:four#1-0.4","quiz-0.4"),
 [(400,"say","A wrong guess."), (490,"say","Stored in a list?")], [(640,"eq red","no: a nudge","answer")],
 "Guess, compare, adjust. Repeat.", "J4 Scaling laws", KIT2 + r"""
const A = G(), words = ["The", "dog", "chased", "the", "?"], tw = words.map((s, i) => tag(s, i === 4 ? GOLD : INK, A, i === 4 ? "bare" : "on", 100)), nx = [["ball", 0], ["The", 1], ["dog", 1], ["ran", 1]];
let wx = 0; tw.forEach((g, i) => { const w = Math.max(90, words[i].length * 25 + 56) + (i === 4 ? 40 : 0); if (i === 4) set(g.box, { x: -w / 2, width: w }); g.x = wx + w / 2; wx += w + 14; }); const off = 560 - (wx - 14) / 2;
const ch = [["cat", 30, INK], ["car", 25, INK], ["ball", 9, RED]].map(([w, v, c], i) => { const y = 400 + i * 100; T(300, y + 17, w, i === 2 ? "red" : "", A, "end"); const b = hbar(330, y - 34, 68, c, A), n = T(0, y + 17, "", "sm q", A, "start"); return { b, n, v, y }; });
const dl = Array.from({ length: 24 }, (_, i) => { const [x, y] = cell(i, 8, 170, 760, 112, 105), g = dial(A, INK, 38); put(g, x, y); g.s = (i * 137) % 360; g.d = [22, -18, 14, -26, 30, -12][i % 6]; return g; }); const cnt = T(560, 330, "", "sm q", A);
T(560, 1056, "example numbers", "sm q", A);
const U = G(), ub = put(bot(U), 300, 780, 1.6), uq = bubble(150, 170, 830, 330, U, "l"), us = ["The sun was hot,", "so the children", "went to the …"], ut = para(210, 270, us, "lg bare", U, "start", 92);
const P = G(), rowsP = [["at the start", "judicial façLMSouth buiser", 0], ["very early", "the the the the the the", 0], ["early", "world.", 0], ["later", "fire.", 0], ["at the end", "beach.", 1]].map(([a, s, ok], i) => { const g = G(P), y = 120 + i * 185; box(105, y, 915, 160, CREAM, g, { rx: 20, stroke: ok ? RED : PALE, "stroke-width": ok ? 9 : 5 }); T(145, y + 62, a, "sm bare q", g, "start"); T(145, y + 128, "… " + s, "bare" + (ok ? " red" : ""), g, "start"); return g; }), stepT = ["step 0", "step 128", "step 1,000", "step 4,000", "step 143,000"].map((s, i) => T(985, 182 + i * 185, s, "sm bare q", rowsP[i], "end"));
const K = G(), cp = Array.from({ length: 80 }, (_, i) => { const g = chip(K); const [x, y] = cell(i, 10, 150, 150, 91, 92); put(g, x, y, 0.62); g.at = [x, y]; return g; }), bad = [23, 57, 41, 68, 12], save = G(K); box(-300, -58, 600, 116, GREEN, save, { rx: 20 }); T(0, 18, "saved: carry on from here", "on", save); put(save, 560, 940);
const Q = G(), ql = G(Q); sheet(130, 260, 380, 500, ql); T(320, 340, "right answers", "sm bare", ql); ["ball", "park", "seven", "blue"].forEach((s, i) => T(180, 430 + i * 82, `${i + 1}. ${s}`, "bare", ql, "start")); const qx = cross(320, 510, Q, RED, 6), qd = Array.from({ length: 16 }, (_, i) => { const [x, y] = cell(i, 4, 640, 350, 110, 110), g = dial(Q, INK, 42); put(g, x, y); g.s = i * 77; return g; }), ring = box(565, 270, 480, 490, NIL, Q, { rx: 30, stroke: GOLD, "stroke-width": 12 });
const Z = G(), zt = ["guess", "compare", "adjust"].map((s, i) => { const g = tile(300, 130, s, [BLUE, INK, RED][i], Z), a = -Math.PI / 2 + (i * 2 * Math.PI) / 3; put(g, 560 + 280 * Math.cos(a), 580 + 280 * Math.sin(a)); return g; }), zr = add("circle", { cx: 560, cy: 580, r: 280, fill: NIL, stroke: GOLD, "stroke-width": 16, "stroke-dasharray": "60 40" }, Z); Z.insertBefore(zr, Z.firstChild);
lesson((t) => {
  op(A, show(0.1, "watch-0.3")); const L0 = clamp((t - at("again:next")) / (at("again.end") - at("again:next"))), sh = L0;
  tw.forEach((g, i) => put(g, off + g.x, 170)); const real = go("hide:real-0.2", 0.3); set(tw[4].say, { text: real > 0.5 ? "ball" : "?" }); set(tw[4].box, { fill: real > 0.5 ? RED : GOLD }); tw[4].say.setAttribute("class", real > 0.5 ? "on" : "bare");
  const g1 = go("hide:guesses-0.2", 0.7), f = go("fix:right-0.4", 1.2), more = L0; ch.forEach((c, i) => { const v = (i === 2 ? mix(mix(c.v, 14, f), 46, more) : mix(mix(c.v, c.v - 1.5, f), c.v / 3, more)); c.b.to(13 * v * g1); set(c.n, { x: 350 + 13 * v * g1, text: Math.round(v) + "%", o: g1 }); });
  dl.forEach((g, i) => g.turn(g.s + g.d * go("fix:moves-0.4", 1) + g.d * 3 * more)); set(cnt, { text: more > 0 ? Math.round(1e12 * more ** 4).toLocaleString("en") + " guesses" : "", o: go("again:next") });
  op(U, show("watch-0.1", "zero-0.3")); typed(ut, us, count(us) * line("watch:sun-0.3", 2.6)); ub.look(0.4, -0.6, t); op(P, show("zero-0.2", "chips-0.3")); rowsP.forEach((g, i) => op(g, go(["zero", "early", "mid", "mid:children-0.2", "done"][i])));
  op(K, show("chips-0.1", "quiz-0.4")); cp.forEach((g, i) => { const a = go(`chips+${(i * 0.045).toFixed(2)}`, 0.3); let b = 0; bad.forEach((n, j) => { if (n === i) b = show(`break+${(1 + j * 0.9).toFixed(1)}`, `break+${(2.2 + j * 0.9).toFixed(1)}`, 0.15); }); op(g, a); g.core.setAttribute("fill", b > 0.5 ? RED : INK); put(g, g.at[0], g.at[1], 0.62 + 0.2 * b); }); op(save, go("break:saves-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); op(ql, go("quiz:list-0.6") * (1 - 0.6 * go("answer"))); op(qx, go("answer")); qd.forEach((g, i) => { g.turn(g.s + (i % 2 ? 20 : -20) * go("answer:nudges-0.2", 1)); op(g, go("quiz:model-0.3")); }); op(ring, go("answer:nudges-0.2"));
  op(Z, go("end-0.2")); zr.setAttribute("stroke-dashoffset", (-t * 60).toFixed(1)); zt.forEach((g, i) => op(g, go(["end:guess", "end:compare", "end:adjust"][i], 0.3)));
});""")

# ---------------------------------------------------------------- J4
page("J4-scaling-laws", "Scaling laws", "test-0.3",
 d(300,"mid q","Our own test, with the open Pythia models","test","three-0.3") + d(480,"say","chance given to the right word","bars","three-0.3") + d(720,"say red","a scaling law","law:scaling-0.2","three-0.3")
 + d(330,"say","size","three:size-0.2","catch-0.3") + d(430,"say","text","three:text-0.2","catch-0.3") + d(530,"say","computing power","three:computing-0.2","catch-0.3") + d(700,"mid q","Chinchilla and Gopher, DeepMind, 2022","chin:chinchilla-0.2","catch-0.3")
 + d(330,"say","size: 40 times","catch:forty-0.4","quiz-0.4") + d(430,"say red","chance: 3 times","catch:three-0.3","quiz-0.4") + d(600,"say","each gain costs more","limit:costs-0.4","quiz-0.4"),
 [(400,"say","10 times bigger,"), (490,"say","same small library?")], [(640,"eq red","size wasted","answer")],
 "Bigger models guess better, at a rising price", "J5 The bill", KIT2 + r"""
const V = [3.9, 5.8, 8.6, 10.2, 11.4, 13.0], N = ["70M", "160M", "410M", "1B", "1.4B", "2.8B"], M0 = [70, 162, 405, 1012, 1415, 2775];
const A = G(), six = V.map((_, i) => bot(A)), story = put(doc(300, 380, A, CREAM, 7), 560, 300);
const B = G(), xb = (i) => 175 + i * 152, H = 46, B0 = 850; base(95, 1025, B0, B); const br = V.map((v, i) => { const e = box(xb(i) - 55, B0, 110, 0, i === 5 ? RED : BLUE, B), n = T(xb(i), 0, "", "", B), l = T(xb(i), 925, N[i], "sm", B); return { e, n, l }; }); T(560, 1000, "numbers inside the model", "sm q", B);
const S = G(), X = (m) => 130 + (Math.log(m / 50) / Math.log(4000 / 50)) * 860, YY = (v) => 850 - v * 46; base(95, 1025, 850, S); const fit = (m) => { const q = Math.log10(m); return -0.15674 * q * q + 6.54194 * q - 7.71714; }, curve = ln("M" + Array.from({ length: 60 }, (_, i) => { const m = 70 * (2775 / 70) ** (i / 59); return `${X(m).toFixed(1)} ${YY(fit(m)).toFixed(1)}`; }).join("L"), GOLD, 16, S), dots = V.map((v, i) => dot(X(M0[i]), YY(v), 20, i === 5 ? RED : BLUE, S)), ext = ln(`M${X(2775)} ${YY(fit(2775))}L1010 ${YY(fit(4350))}`, GOLD, 12, S, { "stroke-dasharray": "6 24" }), pr = put(tag("predict", RED, S), 860, 150); T(560, 940, "bigger model →", "sm q", S); T(130, 120, "better guesses ↑", "sm q", S, "start");
const I = G(), i1 = put(bot(I), 230, 330, 1), i2 = G(I), i3 = put(chip(I), 890, 330, 1.7); for (let i = 0; i < 4; i++) put(book(200, 44, [RED, BLUE, GREEN, INK][i], i2), 560, 440 - i * 50); [["size", 230], ["text", 560], ["computing", 890]].forEach(([s, x]) => T(x, 550, s, "", I)); const ar = add("path", { fill: GOLD, d: arrow(560, 600, 560, 740, 26) }, I), res = put(tag("better guesses", RED, I, "on", 110), 560, 820);
const C2 = G(), gA = G(C2), gB = G(C2), bg = put(bot(gA), 300, 380, 1.5), sm = put(bot(gB), 810, 440, 0.95); const bks = (x, n, c, p) => { for (let i = 0; i < n; i++) box(x - 95, 800 - i * 34, 190, 28, c, p, { rx: 5 }); }; bks(300, 2, INK, gA); bks(810, 9, RED, gB); T(300, 895, "Gopher", "", gA); T(300, 960, "280 billion numbers", "sm q", gA); T(810, 895, "Chinchilla", "red", gB); T(810, 960, "70 billion numbers", "sm q", gB); const win = put(tag("better", GOLD, gB, "bare"), 810, 250);
const K = G(), k1 = hbar(130, 280, 150, INK, K), k0 = box(130, 280, 21, 150, BLUE, K), k2 = hbar(130, 640, 150, RED, K), k3 = box(130, 640, 21, 150, BLUE, K); T(130, 240, "size of the model", "", K, "start"); T(130, 600, "chance of the right word", "", K, "start"); const kt = [T(985, 500, "× 40", "lg", K, "end"), T(240, 745, "× 3", "lg red", K, "start")];
const Q = G(), qb = put(bot(Q), 560, 400, 2.3); put(book(150, 40, RED, Q), 560, 850); put(book(170, 40, BLUE, Q), 560, 890); T(560, 980, "the same small library", "sm q", Q); const qh = T(560, 170, "still hungry for text", "red", Q);
lesson((t) => {
  op(A, show(0.1, "bars-0.3")); six.forEach((g, i) => { const k = go(`${(0.4 + i * 0.5).toFixed(1)}`, 0.5); put(g, [130, 245, 380, 540, 715, 910][i], 830 - [0, 8, 20, 34, 46, 60][i], [0.35, 0.45, 0.55, 0.65, 0.76, 0.95][i] * (0.6 + 0.4 * k)); op(g, k); g.look(0, t > at("test") ? -0.8 : 0, t + i * 0.7); }); op(story, go("test:short-0.4"));
  op(B, show("bars-0.1", "law:smooth-0.6")); br.forEach((b, i) => { const k = go(["bars:four", "bars:six", "bars:nine", "bars:ten", "bars:eleven", "bars:thirteen"][i] + "-0.4", 0.6), h = V[i] * H * k; set(b.e, { y: B0 - h, height: h }); set(b.n, { y: B0 - h - 22, text: Math.round(V[i]) + "%", o: k }); });
  op(S, Math.max(show("law:smooth-0.3", "three-0.3"), go("end-0.2"))); const cl = t > at("end-0.5") ? 1 : go("law:smooth", 1.6); set(curve, { "stroke-dasharray": "1200", "stroke-dashoffset": 1200 * (1 - cl) }); op(ext, t > at("end-0.5") ? 1 : go("use:predict-0.3")); op(pr, t > at("end-0.5") ? 0 : go("use:predict-0.3"));
  op(I, show("three-0.1", "chin:in-0.3")); op(i1, go("three:size-0.2") * 0.8 + 0.2); op(i2, go("three:text-0.2") * 0.8 + 0.2); op(i3, go("three:computing-0.2") * 0.8 + 0.2); op(ar, go("three:computing+0.6")); op(res, go("three:computing+0.6"));
  op(C2, show("chin:in-0.1", "catch-0.3")); op(gB, go("chin:chinchilla-0.3")); op(gA, 1); op(win, go("chin:beat")); sm.look(0.4, 0.6, t); bg.look(-0.2, 0.6, t); put(win, 810, 250 + 8 * Math.sin(t * 2.6));
  op(K, show("catch-0.1", "quiz-0.4")); const a = go("catch:forty-0.5", 1), b = go("catch:chance-0.1", 1); k1.to(mix(21, 855, a)); k2.to(mix(21, 70, b)); set(kt[0], { o: a, y: 500 + 7 * Math.sin(t * 2.5) }); set(kt[1], { o: b, y: 745 + 7 * Math.sin(t * 2.5 + 1.5) });
  op(Q, show("quiz-0.1", "end-0.4")); put(qb, 560, 480, mix(0.9, 2.1, go("quiz:bigger-0.4", 0.8))); qb.look(0, 0.9, t); op(qh, go("answer:needs-0.3"));
});""")

# ---------------------------------------------------------------- J5
page("J5-the-bill", "The bill", "money-0.3",
 d(290,"mid q","One very large model<br>(Grok 4, 2025)","money","use-0.3") + d(450,"eq red","$490 million","money:four#2-0.4","power-0.3") + d(450,"eq red","310 million","power:three-0.4","water-0.3") + d(570,"say","kilowatt hours","power:kilowatt-0.3","water-0.3") + d(450,"eq red","750 million","water:seven-0.4","guess-0.3") + d(570,"say","litres of water","water:litres-0.3","guess-0.3")
 + d(450,"say","estimates by Epoch AI, September 2025","guess","use-0.3")
 + d(330,"say","The second bill","use","all-0.3") + d(480,"mid q","one text question,<br>Google Gemini, 2025","one","all-0.3") + d(660,"say","0.24 watt hours","one:electricity-0.3","all-0.3") + d(760,"say","0.26 millilitres","one:five#2-0.3","all-0.3")
 + d(330,"say","All data centres, for AI and everything else","all","quiz-0.4") + d(680,"mid q","IEA figures, seen in December 2026","all:one-0.3","quiz-0.4"),
 [(400,"say","Which costs more<br>over the years?")], [(660,"eq red","the answers","answer")],
 "One answer costs very little. All of them together do not.", "K1 Learning to follow instructions", KIT2 + r"""
const u = rng(3), A = G(), rc = G(A), pts = Array.from({ length: 12 }, (_, i) => `L${520 - i * 35.4} ${i % 2 ? 960 : 930}`).join(""); add("path", { d: `M95 110H520V930${pts}L95 930Z`, fill: CREAM, stroke: INK, "stroke-width": 6, "stroke-linejoin": "round" }, rc); T(308, 215, "THE BILL", "lg bare", rc); ln("M135 260H480", INK, 6, rc, { "stroke-dasharray": "14 14" });
const it = [["computing", "$490 million"], ["electricity", "310 million kWh"], ["water", "750 million litres"]].map(([a, b], i) => { const g = G(rc); T(135, 345 + i * 165, a, "sm bare q", g, "start"); T(480, 410 + i * 165, b, "sm bare red", g, "end"); return g; }), est = put(tag("estimate", GOLD, rc, "bare"), 308, 850, 1, -8);
const mon = G(A), cs = Array.from({ length: 49 }, (_, i) => { const g = coin(mon, 30); const [x, y] = cell(i, 7, 610, 800, 66, 0); g.at = [x, 860 - Math.floor(i / 7) * 92]; return g; }), tw = G(A), hs = Array.from({ length: 30 }, (_, i) => { const [x, y] = cell(i, 5, 615, 300, 95, 115); return put(house([RED, BLUE, GREEN, GOLD, GREY][(i * 3) % 5], tw), x, y, 0.8); }), wa = G(A), pl = Array.from({ length: 300 }, (_, i) => { const [x, y] = cell(i, 15, 582, 250, 30, 32); return box(x, y, 24, 24, BLUE, wa, { rx: 4 }); }); T(805, 990, "300 Olympic pools", "sm", wa); T(805, 1000, "a town of 4,000, one year", "sm", tw);
const B = G(), qb = bubble(140, 150, 480, 130, B, "l", BLUE, BLUE); T(380, 233, "one question", "on", B); const tv = G(B); box(-190, -130, 380, 240, INK, tv, { rx: 20 }); box(-165, -108, 330, 196, "#cfe0ea", tv, { rx: 10 }); ln("M-60 150H60M0 110V150", INK, 14, tv); const sec = T(0, 20, "9 s", "lg bare", tv); put(tv, 330, 600); T(330, 840, "of television", "", B); const dr = G(B), dd = [0, 1, 2, 3, 4].map((i) => put(drop(dr), 710 + i * 72, 590, 0.75)); T(855, 840, "5 drops of water", "", dr); const ask = put(bot(B), 560, 660, 1.8);
const S = G(), many = Array.from({ length: 280 }, (_, i) => { const [x, y] = cell(i, 20, 125, 130, 46, 62); return put(drop(S), x, y, 0.36); });
const W = G(), gl = put(globe(W), 560, 430, 1), rg = add("circle", { cx: 560, cy: 430, r: 300, fill: NIL, stroke: PALE, "stroke-width": 70 }, W), arc = add("circle", { cx: 560, cy: 430, r: 300, fill: NIL, stroke: RED, "stroke-width": 70, transform: "rotate(-90 560 430)" }, W), wt = T(560, 860, "", "lg red", W), wy = T(560, 940, "", "", W); put(gl, 560, 430, 1.9);
const Q = G(), q1 = G(Q), q2 = G(Q); put(chip(q1), 290, 440, 2.2); T(290, 700, "training, once", "", q1); const qq = Array.from({ length: 25 }, (_, i) => { const [x, y] = cell(i, 5, 640, 290, 85, 75), g = put(G(q2), x, y); box(-34, -24, 68, 44, BLUE, g, { rx: 14 }); ln("M-14 18L-24 34", BLUE, 10, g); return g; }); T(815, 700, "answers, every day", "", q2); const ring = box(585, 220, 460, 530, NIL, Q, { rx: 30, stroke: GOLD, "stroke-width": 12 });
lesson((t) => {
  const e = t > at("end-0.5"); op(A, e ? go("end-0.2") : show(0.1, "use-0.3")); put(rc, 0, e ? 0 : mix(-900, 0, go(0.1, 1.1))); it.forEach((g, i) => op(g, e ? 1 : go(["money:four#2-0.3", "power:three-0.3", "water:seven-0.3"][i]))); op(est, e ? 1 : go("guess"));
  op(mon, e ? 0 : show("money", "power-0.3")); cs.forEach((g, i) => { const k = go(`money:four+${(i * 0.05).toFixed(2)}`, 0.5); put(g, g.at[0], mix(-60, g.at[1], k)); op(g, k); }); op(tw, show("power:by-0.2", "water-0.3")); hs.forEach((g, i) => op(g, go(`power:by+${(i * 0.04 + 0.2).toFixed(2)}`.replace("+-", "-"), 0.3))); op(wa, e ? 1 : go("water:and", 0.3)); pl.forEach((b, i) => op(b, e ? 1 : clamp((t - at("water:seven")) * 75 - i)));
  op(B, show("use-0.1", "sum-0.3")); op(qb, 1); const tq = go("one:electricity-0.4", 0.6); put(ask, mix(560, 800, tq), mix(660, 260, tq), mix(1.8, 0.8, tq)); ask.look(-0.6, -0.6, t); dd.forEach((g, i) => put(g, 710 + i * 72, 590 + 8 * Math.sin(t * 3 + i), 0.75)); op(tv, tq); set(sec, { text: Math.max(1, Math.min(9, Math.floor(1 + 9 * line("one:nine-0.3", 1.6)))) + " s" }); B.children[3].style.opacity = go("one:television-0.6"); op(dr, go("one:five#2-0.4")); dd.forEach((g, i) => op(g, go(`one:five#2+${i * 0.12}`, 0.25)));
  op(S, show("sum-0.1", "all-0.3")); many.forEach((g, i) => op(g, clamp((t - at("sum")) * 60 - i * (i < 5 ? 0 : 1))));
  op(W, show("all-0.1", "quiz-0.4")); const a = go("all:one-0.3", 0.8), b = go("all:three-0.4", 0.8), c = 2 * Math.PI * 300, p = 1.5 * a + 1.5 * b; set(arc, { "stroke-dasharray": `${(c * p) / 100} ${c}`, o: a }); set(wt, { text: b > 0.5 ? "about 3%" : "about 1.5%", o: a }); set(wy, { text: b > 0.5 ? "expected in 2030" : "of the world’s electricity", o: a });
  op(Q, show("quiz-0.1", "end-0.4")); op(q1, go("quiz:training-0.3")); op(q2, go("quiz:answering-0.3")); qq.forEach((g, i) => op(g, clamp((t - at("quiz:answering")) * 7 - i))); op(ring, go("answer:answering-0.4"));
});""")
