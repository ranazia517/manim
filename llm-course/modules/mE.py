"""Module E, Words become numbers: words and pictures of its five lessons."""
from kit import *
from inside import *

TIK = "The pieces on screen come from tiktoken, OpenAI's open tokenizer: https://github.com/openai/tiktoken"

script("E1-tokens", title="Tokens", yt="Why AI Struggles to Count the R's in Strawberry | ABC of LLMs E1",
 about="A language model does not read letters, and it does not quite read words. It reads small pieces called tokens. See a real sentence cut into tokens, see the number each piece gets, and find out why a clever model can stumble over the letters in strawberry.",
 learn=["What a token is", "How long words split into pieces", "Why every token has a number", "Why counting letters is hard for a model", "Why apps count and charge in tokens"],
 refs=[TIK, "Try it yourself, OpenAI's tokenizer page: https://platform.openai.com/tokenizer", "The numbers are from the vocabulary called o200k_base, which OpenAI released in 2024. Other models cut text differently."],
 tags=["what is a token", "AI tokens", "tokenizer", "strawberry problem"],
 lines=[
 ("open", "You see a sentence. The cat sat on the mat. What does the model see?", 1, "What the model sees"),
 ("cut", "First, a small program cuts the text into pieces. Each piece is called a token.", .9),
 ("short", "Short, common words stay whole. Even the full stop is a token of its own.", .9),
 ("long", "Longer or rarer words are cut up. Unbelievable becomes three tokens. Un, bel, ievable.", 1.1, "Long words are cut up"),
 ("num", "Then each token is swapped for its number in a long, fixed list. The word cat is number nine thousand and fifty nine.", 1, "Every piece has a number"),
 ("list", "This list has about two hundred thousand pieces. The model never sees the letters. It only gets the numbers.", 1.1),
 ("berry", "That explains a famous mistake. How many times is the letter R in strawberry? You look at the letters, and count three.", 1, "The strawberry problem"),
 ("three", "But the model gets three numbers. The letters are hidden inside them.", 1),
 ("pay", "Tokens also matter in daily life. Limits are counted in tokens, and companies that sell access to a model usually charge for each token.", 1, "Why it matters to you"),
 ("quiz", "Your turn. Which one makes more tokens? The word cat, or the word unbelievable?", 4, "Your turn"),
 ("answer", "Unbelievable. Cat is one token, and unbelievable is three.", 1),
 ("end", "A model reads tokens. Small pieces of text, each with its own number.", 1)])

script("E2-how-the-pieces-are-chosen", title="How the pieces are chosen", yt="How AI Learns to Cut Up Words (Byte-Pair Encoding) | ABC of LLMs E2",
 about="Nobody sits down to choose the pieces of text that a language model reads. A simple counting game does it, called byte-pair encoding. Play it by hand on five little words and watch the piece rain appear on its own.",
 learn=["Why letters alone, or whole words alone, do not work well", "The rule: join the most common pair, then repeat", "How byte-pair encoding builds common pieces", "Why new words never break the system"],
 refs=["Sennrich, Haddow and Birch, Neural Machine Translation of Rare Words with Subword Units (2015): https://arxiv.org/abs/1508.07909", "Hugging Face, Byte-Pair Encoding tokenization, a free lesson: https://huggingface.co/learn/llm-course/chapter6/5", GPT2],
 tags=["byte pair encoding", "BPE", "tokenization", "subword tokens"],
 lines=[
 ("open", "Who decides where a word is cut? Nobody does. A counting game does it.", .9, "The counting game"),
 ("why", "Single letters would make every text very long. Whole words would need an endless list. So we want something in between.", 1),
 ("start", "Here is a tiny library. It has five words, and this is how often each one appears. We start with single letters.", 1, "Play it by hand"),
 ("pair", "Now count the neighbours. Which two pieces stand side by side most often? I and N. Sixteen times.", 1),
 ("glue", "So we glue them together, everywhere. I N is now one piece.", 1),
 ("again", "Count again. R and A, thirteen times. Glue. Then R A and I N, thirteen times. Glue.", 1.1),
 ("rain", "And look. The piece rain has appeared. Nobody told the computer that it is a word.", 1.2),
 ("more", "We keep going. Train becomes one piece. So does I N G, the ending that many English words share.", 1, "From five words to a real list"),
 ("real", "Real models play the same game on a huge pile of text, tens of thousands of times. This is called byte pair encoding.", 1),
 ("new", "And if a word is brand new? It falls back to smaller pieces, down to single letters if it must. So nothing is unreadable.", 1),
 ("quiz", "Your turn. In the words hat, cat, and mat, which two letters get glued first?", 4, "Your turn"),
 ("answer", "A and T. They stand together three times, more than any other pair.", 1),
 ("end", "Join the most common pair. Then do it again.", 1)])

script("E3-why-urdu-can-cost-more", title="Why Urdu can cost more than English", yt="Why Does AI Cost More in Urdu Than in English? | ABC of LLMs E3",
 about="The same sentence can need many more tokens in Urdu than in English. Here the first article of the Universal Declaration of Human Rights is counted in both languages with three real tokenizers, from 2019 to 2024. The gap is real, and it has become much smaller.",
 learn=["Why some languages need more tokens", "What more tokens mean for price, speed and memory", "Real counts for the same text in five languages", "How newer models have narrowed the gap", "What you can do about it"],
 refs=["Petrov et al., Language Model Tokenizers Introduce Unfairness Between Languages (2023): https://arxiv.org/abs/2305.15425", "Text used: Universal Declaration of Human Rights, Article 1, official translations: https://www.ohchr.org/en/human-rights/universal-declaration", TIK, "Token lists compared: gpt2 (2019), cl100k_base (used by GPT-4, 2023) and o200k_base (used by GPT-4o, 2024). Counted in December 2026."],
 tags=["Urdu AI", "AI in Urdu", "tokens per language", "tokenizer fairness"],
 lines=[
 ("open", "Here is the same sentence twice. I go to school. In English, and in Urdu.", 1, "One sentence, two languages"),
 ("count", "With the token list of GPT-2, from 2019, the English takes four tokens. The Urdu takes twenty two.", 1.2),
 ("why", "Why? The pieces are chosen by counting. And that library was almost all English.", .9, "Where the gap comes from"),
 ("bits", "So English words got their own pieces. Urdu was cut into letters, and even into parts of a letter.", 1.1),
 ("cost", "More tokens mean more cost, more waiting, and less room in the model's memory. For the very same meaning.", 1.1),
 ("test", "Let us test a longer text. The first article of the Declaration of Human Rights. In English, it is thirty three tokens in every list we tried.", 1, "The gap over the years"),
 ("years", "In Urdu, two hundred and ten with GPT-2. One hundred and fifty five with the list of GPT-4. And only forty six with the list of GPT-4o, from 2024.", 1.2),
 ("better", "The newer list has many more pieces for other languages, so the gap is much smaller. But it is not gone.", 1),
 ("others", "Other languages feel it too. With that same list, Hindi needs fifty four tokens, and Arabic forty four.", 1),
 ("do", "So what can you do? Use your own language. If you pay by the token, count first, because models differ.", 1, "What you can do"),
 ("quiz", "Your turn. An app charges by the token. Same letter, once in English, once in Urdu. Which one costs more?", 4.5, "Your turn"),
 ("answer", "Usually the Urdu one. It says the same thing, but it is cut into more pieces.", 1),
 ("end", "Same meaning, more pieces. And the gap is shrinking.", 1)])

script("E4-embeddings", title="Embeddings", yt="How AI Knows Cat Is Close to Dog: Embeddings | ABC of LLMs E4",
 about="A number like 9059 says nothing about cats. So the model gives every token a long list of numbers, like an address on a map of meaning. This map is real. It was drawn from the numbers inside GPT-2, and nobody told it which words belong together.",
 learn=["What an embedding is", "Why similar words end up close together", "A real map of 25 words from GPT-2", "Why the real map has 768 directions, not two", "How closeness is measured"],
 refs=[SMALL, "Mikolov et al., Efficient Estimation of Word Representations in Vector Space, word2vec (2013): https://arxiv.org/abs/1301.3781", BLUE("Transformers, the tech behind LLMs", "gpt"), "The map was flattened from 768 numbers per word to two with t-SNE, which keeps neighbours together. Distances between far groups mean little. Closeness is the cosine, after taking away the average word."],
 tags=["embeddings", "word embeddings", "word vectors", "semantic map"],
 lines=[
 ("open", "The word cat is token nine thousand and fifty nine. But that number tells you nothing about cats.", 1, "A number is not a meaning"),
 ("city", "Think of a city map. An address tells you where a house is, and which houses are its neighbours.", .9, "An address for every word"),
 ("addr", "The model gives every token an address too. Not two numbers, but hundreds of them. This list is called an embedding.", 1.1),
 ("map", "Here is a real map, made from the numbers inside GPT-2. Look who lives together.", 1, "A real map"),
 ("groups", "The animals. The drinks. Things that you ride. The royal family. The days of the week. And the feelings.", 1.2),
 ("nobody", "Nobody sorted these words. The model learned the addresses by guessing the next word, billions of times.", 1),
 ("how", "Why does that work? You feed a cat. You feed a dog. Words that appear in similar places get similar addresses.", 1.1, "Why it works"),
 ("near", "We can measure it. One would mean the same direction, and zero means nothing in common. Cat and dog, zero point four nine. Cat and tea, zero point one five.", 1.1),
 ("flat", "This flat map is a simplification. The real one has seven hundred and sixty eight directions, and nobody can draw that.", 1),
 ("quiz", "Your turn. Where on the map would you put the word taxi?", 4, "Your turn"),
 ("answer", "Near truck, car and bus. Similar words, similar addresses.", 1),
 ("end", "An embedding is a word's address on a map of meaning.", 1)])

script("E5-word-order", title="Word order", yt="Who Bit Whom? How AI Knows Word Order | ABC of LLMs E5",
 about="The dog bit the man. The man bit the dog. Same words, very different day. A transformer sees all words at once, so it has to be told where each one stands. Watch a real model get it right, then lose it when its sense of position is switched off.",
 learn=["Why the same words can mean different things", "Why a transformer needs to be told the order", "How a position is added to every word", "What happens when positions are switched off", "How newer models do it, by turning"],
 refs=[BERT, AIAYN, "Su et al., RoFormer, Enhanced Transformer with Rotary Position Embedding (2021): https://arxiv.org/abs/2104.09864", "In the test, BERT filled the gap in: the dog bit the man, so the ... went to the hospital. For the second run its position numbers were set to zero."],
 tags=["positional encoding", "position embedding", "word order", "RoPE"],
 lines=[
 ("open", "The dog bit the man. The man bit the dog. The same words. But only one of them is front page news.", 1, "Same words, new meaning"),
 ("bag", "A transformer, the kind of network inside today's language models, takes in all the words at the same time. Without help, it is like a bag of words, with no order.", 1),
 ("seat", "The fix is simple. Give every word a seat number. One, two, three, four, five.", .9, "A seat number for every word"),
 ("add", "The seat becomes a list of numbers too, and it is mixed into the word's own numbers. So dog in seat two is not the same as dog in seat five.", 1.1),
 ("test", "Let us test it with BERT, a real model. The dog bit the man, so the blank went to the hospital. Who went?", 1, "A test on a real model"),
 ("right", "The man, it says, with fifty nine percent. Swap the two, and it says the dog, with fifty seven percent.", 1.1),
 ("off", "Now we switch its seat numbers off. Both sentences get exactly the same answer. And it is nonsense. A full stop.", 1.2),
 ("rope", "Many newer models do it another way. They turn each word's numbers by an angle. The further along the word stands, the bigger the turn.", 1, "How newer models do it"),
 ("gap", "That makes it easy to see how far apart two words are.", 1),
 ("quiz", "Your turn. Mina called Ali. Ali called Mina. Can a model without seat numbers tell them apart?", 4, "Your turn"),
 ("answer", "No. To that model, both are the same bag of words.", 1),
 ("end", "Every word carries its meaning, and its place.", 1)])

# ---------------------------------------------------------------- E1
page("E1-tokens", "Tokens", "cut-0.3",
 d(330,"say","The text is cut into","cut","short-0.3") + d(420,"title red","tokens","cut:called-0.2","short-0.3") + d(330,"say","Short, common words stay whole","short","long-0.3")
 + d(330,"say","Longer words are cut up","long","num-0.3") + d(530,"say red","3 tokens","long:three-0.2","num-0.3")
 + d(330,"say","Each token has a number","num","list-0.3") + d(560,"mid","cat = 9059","num:cat-0.2","list-0.3") + d(330,"say","one fixed list","list","berry-0.3") + d(430,"eq red","200,000","list:two-0.2","berry-0.3") + d(540,"say","pieces of text","list:two-0.2","berry-0.3")
 + d(330,"say","A famous mistake","berry","berry:how-0.4") + d(330,"say","How many R’s?","berry:how-0.2","three-0.3") + d(440,"title red","3","berry:three-0.2","three-0.3") + d(330,"say","The model gets only numbers","three","pay-0.3")
 + d(330,"say","Limits are counted in tokens","pay","pay:companies-0.3") + d(330,"say","Companies often charge per token","pay:companies-0.2","quiz-0.4"),
 [(400,"say","cat, or unbelievable?"), (500,"mid q","Which makes more tokens?")], [(660,"eq red","unbelievable: 3","answer")],
 "Small pieces of text, each with its own number", "E2 How the pieces are chosen", KIT + IN + r"""
const WORDS = ["The", "cat", "sat", "on", "the", "mat", "."], IDS = [976, 9059, 10139, 402, 290, 2450, 13];
const A = G(), S = row(WORDS, 560, 300, A, { pad: 62, gap: 8 }), plain = T(560, 320, "The cat sat on the mat.", "lg", A), ids = S.all.map((e, i) => T(e.X, 420, String(IDS[i]), "sm red", A)), b1 = bot(A), qm = T(790, 640, "?", "xl red", A);
const B = G(), big = T(560, 330, "unbelievable", "xl", B), P3 = row(["un", "bel", "ievable"], 560, 600, B, { h: 170, z: 100, pad: 70, gap: 40, fill: [RED, BLUE, INK] }); P3.all.forEach((e) => e.say.setAttribute("style", "font-size:100px")); P3.all.forEach((e) => set(e.say, { y: 32 }));
const D = G(), tab = [["9056", " são"], ["9057", "ANG"], ["9059", " cat"], ["9060", "crypt"], ["9061", "Exp"], ["9062", "Transaction"], ["9063", "oration"], ["9064", " ideal"], ["9065", ".Write"]]; add("rect", { x: 150, y: 120, width: 820, height: 840, rx: 26, fill: CREAM, stroke: INK, "stroke-width": 6 }, D); const cp = add("clipPath", { id: "tabc" }, D); box(153, 123, 814, 834, INK, cp, { rx: 24 }); const tg = G(add("g", { "clip-path": "url(#tabc)" }, D)), hl = box(153, 0, 814, 100, GOLD, tg, { "fill-opacity": 0.55 }); const trs = tab.map(([n, w], i) => { T(420, 200 + i * 106, n, "bare q", tg, "end"); return T(500, 200 + i * 106, w.trim(), "bare", tg, "start"); }); set(hl, { y: 200 + 2 * 106 - 67 });
const E = G(), LET = [..."strawberry"], ls = LET.map((c, i) => { const g = put(G(E), 155 + i * 90, 380); box(-39, -62, 78, 124, CREAM, g, { rx: 12, stroke: INK, "stroke-width": 5 }); g.hi = box(-39, -62, 78, 124, GOLD, g, { rx: 12, stroke: INK, "stroke-width": 5 }); T(0, 26, c, "lg bare", g); return g; }), P4 = row(["st", "raw", "berry"], 560, 380, E, { h: 130, z: 84, pad: 80, gap: 26, fill: [RED, BLUE, INK] }); P4.all.forEach((e) => { e.say.setAttribute("style", "font-size:84px"); set(e.say, { y: 26 }); }); const n4 = P4.all.map((e, i) => { const g = put(G(E), e.X, 560); box(-88, -48, 176, 96, CREAM, g, { rx: 16, stroke: INK, "stroke-width": 5 }); T(0, 17, ["302", "1618", "19772"][i], "bare", g); return g; }), b2 = bot(E); const yn = T(560, 640, "", "lg red", E);
const F = G(), rnd = rng(4), lim = ln("M150 330H560", RED, 8, F, { "stroke-dasharray": "22 16" }); ln("M150 250V900H560V250", INK, 10, F); T(355, 300, "limit", "sm red", F); const fill = Array.from({ length: 40 }, (_, i) => box(172 + (i % 5) * 75, 840 - Math.floor(i / 5) * 62, 64, 50, [INK, BLUE, RED, GREY][Math.floor(rnd() * 4)], F, { rx: 8 })), coins = Array.from({ length: 6 }, (_, i) => { const g = put(G(F), 740, 330 + i * 105); tile(110, 70, "", INK, g); T(120, 17, "→", "", g); dot(215, 0, 36, GOLD, g, { stroke: INK, "stroke-width": 5 }); return g; });
const Q = G(), qa = row(["cat"], 560, 300, Q, { h: 140, z: 84, pad: 90, fill: BLUE }), qb = row(["un", "bel", "ievable"], 560, 640, Q, { h: 140, z: 84, pad: 60, gap: 0, fill: RED }); [...qa.all, ...qb.all].forEach((e) => { e.say.setAttribute("style", "font-size:84px"); set(e.say, { y: 26 }); });
lesson((t) => {
  const last = t > at("end-0.3"), inA = last ? go("end-0.2") : Math.max(show(0.1, "long-0.3"), show("num-0.1", "list-0.3")); op(A, inA); const c = go("cut:pieces-0.4", 0.7); op(plain, last ? 0 : 1 - go("cut:pieces-0.5", 0.3)); S.all.forEach((e) => { op(e, last ? 1 : c); put(e, e.X + (e.X - 560) * -0.08 * (1 - (last ? 1 : c)), e.Y, 1 + (last ? 0 : 0.12 * show(["short:short", "short:common"][0], "short:even-0.2") * (e.w < 150 ? 1 : 0)) * 0.6); }); const fs = show("short:full-0.2", "long-0.4"); if (!last) put(S.all[6], S.all[6].X, 300, 1 + 0.4 * fs);
  ids.forEach((e, i) => op(e, last ? 1 : go(`num:number+${(i * 0.18).toFixed(2)}`, 0.3))); const cz = last ? 0 : show("num:cat", "list-0.3"); put(S.all[1], S.all[1].X, 300, 1 + 0.18 * cz + (last ? 0 : 0)); put(b1, 560, 720 + 5 * Math.sin(t * 2), 1.5); b1.look(0, -0.9, t); op(qm, last ? 0 : show("open:what-0.2", "cut+0.4"));
  op(B, show("long-0.1", "num-0.3")); op(big, go("long-0.1")); P3.all.forEach((e, i) => { const k = go(["long:un", "long:bel", "long:ievable"][i] + "-0.2", 0.4); op(e, k); put(e, e.X, mix(380, 600, k)); });
  op(D, show("list-0.1", "berry-0.3")); put(tg, 0, mix(130, -90, clamp((t - at("list")) / 9))); 
  op(E, show("berry-0.1", "pay-0.3")); const m = go("three-0.1", 0.5); ls.forEach((g, i) => { op(g, (1 - m) * go(at("berry") + i * 0.12, 0.3)); const k = LET[i] === "r" ? go(`berry:letters+${(0.3 + [2, 7, 8].indexOf(i) * 0.45).toFixed(2)}`, 0.25) : 0; op(g.hi, k); }); op(P4, m); n4.forEach((g, i) => op(g, go(`three:three+${(i * 0.25).toFixed(2)}`, 0.3))); P4.all.forEach((e) => op(e, 1 - 0.75 * go("three:hidden-0.2"))); put(b2, 560, 840, 1.15); op(b2, m); b2.look(0, -0.9, t);
  op(F, show("pay-0.1", "quiz-0.4")); const f = clamp((t - at("pay:limits")) / 4.2) * 37; fill.forEach((e, i) => op(e, clamp(f - i))); coins.forEach((g, i) => op(g, go(`pay:charge+${(i * 0.18).toFixed(2)}`, 0.3)));
  op(Q, show("quiz-0.1", "end-0.4"));  const s = go("answer:unbelievable", 0.6); qb.all.forEach((e, i) => put(e, e.X + (i - 1) * 46 * s, e.Y)); 
});""")

# ---------------------------------------------------------------- E2
page("E2-how-the-pieces-are-chosen", "How the pieces are chosen", "why-0.3",
 d(330,"say","Letters? Too long.","why","start-0.3") + d(430,"say","Words? Too many.","why:whole-0.2","start-0.3") + d(530,"say red","Something in between","why:something-0.2","start-0.3")
 + d(330,"say","Start with single letters","start","pair-0.3") + d(330,"say","1. count the pairs","pair","more-0.3") + d(430,"say","2. glue the winner","glue-0.1","more-0.3") + d(530,"say red","3. repeat","again-0.1","more-0.3") + d(680,"mid q","i + n: 16 times","pair:sixteen-0.2","again-0.3") + d(680,"mid q","r + a: 13 times","again:r-0.2","again:then-0.2") + d(680,"mid q","ra + in: 13 times","again:then-0.1","rain-0.3") + d(680,"mid red","rain found itself","rain:rain-0.2","more-0.3")
 + d(330,"say","Keep going","more","real-0.3") + d(330,"say","Real models play the same game","real","real:byte-0.5") + d(330,"title red","BPE","real:byte-0.3","new-0.3") + d(480,"say","byte-pair encoding","real:byte-0.3","new-0.3") + d(330,"say","A new word falls back to smaller pieces","new","quiz-0.4"),
 [(400,"say","hat, cat, mat"), (500,"mid q","Which pair is glued first?")], [(660,"eq red","a + t: 3 times","answer")],
 "Join the most common pair. Then do it again.", "E3 Why Urdu can cost more", KIT + IN + r"""
const LIB = [["rain", 5], ["train", 3], ["brain", 2], ["raining", 2], ["training", 1]];
const A = G(), long = "rain comes and the train is late".split(" "), l1 = G(A), l2 = G(A), l3 = G(A); [..."thetrainisintherain"].forEach((c, i) => { const g = put(G(l1), 128 + i * 48, 260); box(-21, -36, 42, 72, INK, g, { rx: 8 }); T(0, 15, c, "sm on", g); }); T(560, 370, "every letter on its own", "sm q", l1); for (let i = 0; i < 48; i++) box(130 + (i % 12) * 72, 480 + Math.floor(i / 12) * 34, 62, 22, BLUE, l2, { rx: 5, "fill-opacity": (0.9 - 0.18 * Math.floor(i / 12)).toFixed(2) }); T(560, 680, "an endless list of words", "sm q", l2); const mid = row(["the", "train", "is", "in", "the", "rain"], 560, 810, l3, { fill: RED, pad: 36 }); T(560, 920, "pieces", "sm q", l3);
// The five words, letter by letter, and what is glued after each step.
const B = G(), LX = 330, CW = 74, STEP = [["in", "pair"], ["ra", "a"], ["rain", "b"], ["train", "c"], ["ing", "d"]], cnt = LIB.map(([w, c], i) => T(250, 217 + i * 160, `${c} ×`, "q", B, "end"));
const cells = LIB.map(([w, c], r) => [...w].map((ch, i) => { const g = G(B); g.b = box(-33, -52, 66, 104, INK, g, { rx: 12 }); T(0, 24, ch, "lg on", g); g.X = LX + i * CW; g.Y = 200 + r * 160; put(g, g.X, g.Y); return g; }));
const links = []; const spots = (piece) => LIB.flatMap(([w], r) => { const o = []; let i = -1; while ((i = w.indexOf(piece, i + 1)) >= 0) o.push([r, i]); return o; });
const glueing = (piece, when) => spots(piece).forEach(([r, i]) => { const e = box(LX + i * CW - 39, 200 + r * 160 - 58, piece.length * CW + 4, 116, RED, B, { rx: 16 }); B.insertBefore(e, cells[0][0]); links.push([e, when, r, i, piece.length]); });
glueing("in", "glue:together-0.1"); glueing("ra", "again:glue-0.1"); glueing("rain", "again:glue#2-0.1"); glueing("train", "more:train-0.1"); glueing("ing", "more:g-0.4");
const mark = spots("in").map(([r, i]) => add("rect", { x: LX + i * CW - 42, y: 200 + r * 160 - 61, width: 2 * CW + 10, height: 122, rx: 18, fill: "none", stroke: GOLD, "stroke-width": 11 }, B));
const mark2 = spots("ra").map(([r, i]) => add("rect", { x: LX + i * CW - 42, y: 200 + r * 160 - 61, width: 2 * CW + 10, height: 122, rx: 18, fill: "none", stroke: GOLD, "stroke-width": 11 }, B));
const D = G(), rnd = rng(8), pile = Array.from({ length: 70 }, () => { const e = tile(120 + 60 * rnd(), 60, "", [INK, BLUE, GREY, SOFT][Math.floor(rnd() * 4)], D); e.X = 170 + 780 * rnd(); e.Y = 900 - 330 * rnd() * rnd(); e.a = 24 * (rnd() - 0.5); return e; }), ctr = T(560, 320, "", "xl red", D), ctl = T(560, 400, "merges", "q", D);
const N = G(), nw = row(["zorblaining"], 560, 260, N, { h: 130, z: 84, pad: 70 }); nw.all[0].say.setAttribute("style", "font-size:84px"); set(nw.all[0].say, { y: 26 }); const np = row(["z", "or", "bl", "aining"], 560, 620, N, { h: 120, z: 74, pad: 60, fill: [BLUE, RED, INK, RED] }); np.all.forEach((e) => { e.say.setAttribute("style", "font-size:74px"); set(e.say, { y: 22 }); }); T(560, 380, "a word nobody has seen", "sm q", N); T(560, 760, "the pieces that GPT-2 really makes of it", "sm q", N);
const Q = G(), q3 = ["hat", "cat", "mat"].map((w, r) => [...w].map((c, i) => { const g = put(G(Q), 440 + i * 120, 280 + r * 210); g.b = box(-54, -76, 108, 152, INK, g, { rx: 16 }); T(0, 32, c, "xl on", g).setAttribute("style", "font-size:110px"); return g; }));
lesson((t) => {
  const last = t > at("end-0.3");
  op(A, show("why-0.1", "start-0.3")); op(l1, go("why:single-0.2")); op(l2, go("why:whole-0.2")); op(l3, go("why:something-0.2"));
  const o0 = show(0.1, "why-0.4"); op(B, last ? go("end-0.2") : Math.max(o0, show("start-0.1", "real-0.3"))); cnt.forEach((e, i) => op(e, last || o0 > 0 ? 1 : go(`start:how+${(i * 0.2).toFixed(1)}`)));
  cells.forEach((r, i) => r.forEach((g, j) => op(g, last ? 1 : t < at("why-0.4") ? go(0.2 + i * 0.35 + j * 0.05, 0.3) : go(`start:five+${(i * 0.18).toFixed(2)}`, 0.3))));
  links.forEach(([e, w, r, i, n]) => { const k = last ? 1 : go(w, 0.4); op(e, k); set(e, { fill: n === 4 || n === 5 ? RED : n === 3 ? BLUE : RED }); for (let j = i; j < i + n; j++) if (k > 0.5) op(cells[r][j].b, 0); }); cells.forEach((r, i) => r.forEach((g, j) => { const cov = links.some(([, w, a, b, n]) => a === i && j >= b && j < b + n && (last || go(w, 0.4) > 0.5)); op(g.b, cov ? 0 : 1); }));
  mark.forEach((e, i) => op(e, last ? 0 : show(`pair:i+${(i * 0.12).toFixed(2)}`, "glue:one", 0.3))); mark2.forEach((e, i) => op(e, last ? 0 : show(`again:r+${(i * 0.1).toFixed(1)}`, "again:glue+0.3", 0.3)));
  op(D, show("real-0.1", "new-0.3")); pile.forEach((e, i) => { const k = go(0 + at("real") + i * 0.035, 0.5); put(e, e.X, mix(e.Y - 500, e.Y, k), 1, e.a); op(e, k); }); set(ctr, { text: "50,000" }); op(ctr, go("real:tens-0.2")); op(ctl, go("real:tens-0.2"));
  op(N, show("new-0.1", "quiz-0.4")); np.all.forEach((e, i) => { const k = go(`new:smaller+${(i * 0.12).toFixed(2)}`, 0.4); op(e, k); put(e, mix(560, e.X, k), mix(300, 620, k)); });
  op(Q, show("quiz-0.1", "end-0.4")); q3.forEach((r, i) => r.forEach((g, j) => { op(g, go(["quiz:hat", "quiz:cat", "quiz:mat"][i] + "-0.2", 0.3)); const k = go("answer:a", 0.5); set(g.b, { fill: j && k > 0.4 ? RED : INK }); put(g, 440 + j * 120 - (j === 2 ? 14 * k : 0), 280 + i * 210); }));
});""")

# ---------------------------------------------------------------- E3
page("E3-why-urdu-can-cost-more", "Why Urdu can cost more than English", "count-0.3",
 d(330,"mid q","GPT-2’s list, 2019","count","why-0.3") + d(420,"eq blue","English: 4","count:four-0.3","why-0.3") + d(540,"eq red","Urdu: 22","count:twenty-0.3","why-0.3")
 + d(330,"say","Almost all of its library was English","why","bits-0.3") + d(330,"say","Urdu was cut into parts of letters","bits:urdu-0.2","cost-0.3")
 + d(330,"say","More tokens:","cost","test-0.3") + d(430,"say","more cost","cost:cost-0.2","test-0.3") + d(530,"say","more waiting","cost:waiting-0.2","test-0.3") + d(630,"say","less room","cost:less-0.2","test-0.3")
 + d(330,"say","One text, two languages","test","years-0.3") + d(530,"mid q","Declaration of Human Rights, Article 1","test:first-0.2","better-0.3") + d(330,"say red","210, 155, 46","years:two-0.2","better-0.3") + d(330,"say","Much smaller.<br>But not gone.","better","others-0.3") + d(330,"say","GPT-4o’s list, 2024","others","do-0.3") + d(440,"mid q","same text, counted in December 2026","others","do-0.3")
 + d(330,"say","Use your own language","do:use-0.2","quiz-0.4") + d(530,"say","Paying per token? Count first.","do:pay-0.2","quiz-0.4"),
 [(400,"say","Same letter. Which costs more?")], [(620,"eq red","usually Urdu","answer")],
 "Same meaning, more pieces. The gap is shrinking.", "E4 Embeddings", KIT + IN + r"""
const URDU = "میں سکول جاتا ہوں", UP = ["م", "", "", "", "", "", "", "", "", "و", "ل", "", "", "", "", "ا", "", "", "", "و", "", ""];
const A = G(), en = T(560, 230, "I go to school", "lg", A), ur = T(560, 610, URDU, "lg", A), e4 = row(["I", "go", "to", "school"], 560, 350, A, { fill: BLUE }), u22 = UP.map((s, i) => { const r = Math.floor(i / 11), g = put(G(A), 960 - (i % 11) * 80, 735 + r * 116); box(-34, -46, 68, 92, RED, g, { rx: 10 }); if (s) T(0, 14, s, "on", g); else ln("M-14 0H14", CREAM, 6, g, { "stroke-dasharray": "2 12", opacity: 0.9 }); return g; }), nE = T(560, 470, "4 tokens", "blue", A), nU = T(560, 985, "22 tokens, most of them only part of a letter", "sm red", A);
const B = G(), shelf = Array.from({ length: 48 }, (_, i) => { const x = 160 + (i % 12) * 73, y = 330 + Math.floor(i / 12) * 210, g = put(book(58, 165, i === 29 ? RED : BLUE, B), x, y); return g; }); for (let r = 0; r < 4; r++) ln(`M110 ${334 + r * 210}H1010`, INK, 10, B); T(370, 1040, "English", "sm blue", B); T(740, 1040, "other languages", "sm red", B);
const D = G(), rows = [["cost", 0], ["waiting", 1], ["room used", 2]].map(([w, i]) => { const g = G(D), y = 260 + i * 260; T(110, y - 50, w, "", g, "start"); g.a = box(110, y - 20, 0, 56, BLUE, g, { rx: 8 }); g.b = box(110, y + 50, 0, 56, RED, g, { rx: 8 }); T(110, y + 22, "", "sm on", g, "start"); return g; });
const E = G(), YB = 860, sc = 2.9; ln(`M150 ${YB}H1000`, INK, 5, E); const eng = ln(`M150 ${YB - 33 * sc}H1000`, BLUE, 7, E, { "stroke-dasharray": "20 14" }), et = T(160, YB - 33 * sc - 22, "English: 33", "sm blue", E, "start"), yb = [["GPT-2", "2019", 210], ["GPT-4", "2023", 155], ["GPT-4o", "2024", 46]].map(([n, y, v], i) => { const x = 480 + i * 220, g = G(E); g.r = box(x - 70, YB, 140, 0, RED, g, { rx: 8 }); g.n = T(x, 0, "", "red", g); T(x, YB + 66, n, "", g); T(x, YB + 120, y, "sm q", g); g.v = v; return g; });
const Z = G(); sheet(130, 120, 860, 360, Z); para(175, 215, ["All human beings are born", "free and equal in dignity", "and rights …"], "bare", Z, "start", 84); sheet(130, 560, 860, 360, Z); para(945, 660, ["تمام انسان آزاد اور حقوق و عزت کے", "اعتبار سے برابر پیدا ہوئے ہیں۔ …"], "bare", Z, "start", 110).forEach((e) => e.setAttribute("direction", "rtl"));
const F = G(), H = hbars([["English", 33], ["French", 41], ["Arabic", 44], ["Urdu", 46], ["Hindi", 54]], F, { y: 270, dy: 140, h: 86, s: 10.5, first: BLUE, fill: RED, say: (v) => v.toFixed(0) }); T(560, 960, "tokens for the same text", "sm q", F);
const U = G(), bb = bubble(180, 170, 720, 200, U, "l"), bt = T(540, 295, "آپ کیسے ہیں؟", "lg bare", U), pn = put(man(BLUE, U), 230, 560, 1.2), rb = bot(U), cnts = G(U); box(330, 800, 460, 130, CREAM, cnts, { rx: 20, stroke: INK, "stroke-width": 6 }); T(560, 885, "GPT-4o: 4 tokens", "bare", cnts);
const Q = G(), env = (x, c, n, s) => { const g = G(Q); box(x - 200, 250, 400, 260, CREAM, g, { rx: 14, stroke: c, "stroke-width": 9 }); ln(`M${x - 200} 256L${x} 400L${x + 200} 256`, c, 9, g); T(x, 200, s, "", g); g.t = Array.from({ length: n }, (_, i) => box(x - 178 + (i % 8) * 46, 570 + Math.floor(i / 8) * 46, 36, 36, c, g, { rx: 6 })); return g; }, q1 = env(320, BLUE, 33, "English"), q2 = env(790, RED, 46, "Urdu");
lesson((t) => {
  const last = t > at("end-0.3"); op(A, last ? go("end-0.2") : Math.max(show(0.1, "why-0.3"), show("bits-0.1", "cost-0.3"))); op(ur, last ? 1 : go("open:urdu-0.4")); e4.all.forEach((e, i) => op(e, last ? 1 : go(aft("count:four", i * 0.12 - 0.3), 0.3))); op(nE, last ? 1 : go("count:four")); u22.forEach((g, i) => op(g, last ? 1 : go(`count:urdu+${(i * 0.07).toFixed(2)}`, 0.25))); op(nU, last ? 1 : go("count:twenty+0.6"));
  op(B, show("why-0.1", "bits-0.3")); shelf.forEach((g, i) => op(g, go(at("why") + 0.2 + i * 0.05, 0.3)));
  op(D, show("cost-0.1", "test-0.3")); rows.forEach((g, i) => { const k = go(["cost:cost", "cost:waiting", "cost:less"][i] + "-0.2", 0.8); op(g, clamp(k * 3)); set(g.a, { width: 4 * 38 * k }); set(g.b, { width: 22 * 38 * k }); });
  op(Z, show("test-0.1", "test:thirty-0.7")); op(E, show("test:thirty-0.4", "others-0.3")); op(eng, go("test:thirty-0.4")); op(et, go("test:thirty-0.3")); yb.forEach((g, i) => { const k = go(["years:two", "years:one", "years:forty"][i] + "-0.2", 0.8), h = g.v * k * sc; op(g, clamp(k * 3)); set(g.r, { y: YB - h, height: h }); set(g.n, { y: YB - h - 22, text: (g.v * k).toFixed(0) }); });
  op(F, show("others-0.1", "do-0.3")); H.b.forEach((q, i) => { const k = go(["others", "others+0.5", "others:arabic-0.2", "others+1", "others:hindi-0.2"][i], 0.7); H.to(i, q.v * k, k); });
  op(U, show("do-0.1", "quiz-0.4")); op(bb, go("do:use-0.2")); op(bt, go("do:use")); put(rb, 780, 580, 1.2); rb.look(-0.6, -0.8, t); op(cnts, go("do:count-0.3"));
  op(Q, show("quiz-0.1", "end-0.4"));  [q1, q2].forEach((g) => g.t.forEach((e, i) => op(e, go(at("answer") + i * 0.03, 0.2))));
});""")

# ---------------------------------------------------------------- E4
MAP = '[["cat",961,649,0],["dog",853,637,0],["horse",821,561,0],["rabbit",856,485,0],["mouse",890,410,0],["tea",644,561,1],["coffee",639,486,1],["milk",526,583,1],["juice",521,658,1],["water",472,506,1],["car",754,713,2],["bus",751,862,2],["train",764,937,2],["truck",729,787,2],["bicycle",699,636,2],["king",790,198,3],["queen",807,124,3],["prince",761,274,3],["Monday",220,460,4],["Tuesday",196,537,4],["Friday",200,687,4],["Sunday",234,612,4],["happy",367,798,5],["sad",343,872,5],["angry",371,948,5]]'
page("E4-embeddings", "Embeddings", "city-0.3",
 d(330,"say","An address shows who your neighbours are","city","addr-0.3") + d(330,"say","Every token has an address","addr","map-0.3") + d(530,"title red","embedding","addr:called-0.2","map-0.3","font-size: 118px")
 + d(330,"say","A real map, from inside GPT-2","map","groups-0.3") + "".join(d(330,"title",f"<span style='color:{c}'>{w}</span>",f"groups:{i}-0.2",o) for w,c,i,o in [("animals","#c8381a","animals","groups:drinks-0.2"),("drinks","#1f5fa8","drinks","groups:things-0.2"),("rides","#22252b","things","groups:royal-0.2"),("royals","#805600","royal","groups:days-0.2"),("days","#3f7d4e","days","groups:feelings-0.2"),("feelings","#7a3b8f","feelings","nobody-0.3")])
 + d(330,"say","Nobody sorted these words","nobody","how-0.3") + d(330,"say","Similar places,","how","near-0.3") + d(415,"say","similar addresses","how:addresses-0.2","near-0.3") + d(330,"say","How close?","near","flat-0.3") + d(450,"eq red","dog: 0.49","near:dog-0.2","flat-0.3") + d(570,"eq blue","tea: 0.15","near:tea-0.2","flat-0.3") + d(720,"mid q","1 = same direction","near:one-0.2","flat-0.3") + d(330,"say","The real map has","flat","quiz-0.4") + d(430,"title red","768","flat:seven-0.3","quiz-0.4") + d(580,"say","directions, not two","flat:seven-0.3","quiz-0.4"),
 [(400,"say","Where does taxi go?")], [(560,"say red","near truck, car and bus","answer")],
 "A word’s address on a map of meaning", "E5 Word order", KIT + IN + r"""
const COL = [RED, BLUE, INK, "#805600", GREEN, "#7a3b8f"], DATA = """ + MAP + r""";
const M = G(), pts = DATA.map(([w, x, y, c]) => { const g = tile(w.length * 24 + 30, 64, w, COL[c], M, "on sm", { rx: 32 }); set(g.say, { y: 15 }); g.X = x; g.Y = y; g.c = c; return g; }), taxi = tile(130, 72, "taxi", GOLD, M, "bare", { rx: 34, stroke: INK, "stroke-width": 5 });
const A = G(), cw = put(tile(300, 170, "cat", INK, A), 560, 300, 1.2), num = T(560, 570, "9059", "xl red", A), kit = cat(A);
const B = G(), rnd = rng(3); for (let i = 0; i < 5; i++) { ln(`M120 ${200 + i * 180}H1000`, PALE, 26, B); ln(`M${160 + i * 200} 150V970`, PALE, 26, B); } const homes = []; for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) { const g = put(G(B), 260 + c * 200, 300 + r * 180), k = [RED, BLUE, GREY, GREEN][Math.floor(rnd() * 4)]; box(-42, -20, 84, 62, k, g); add("path", { d: "M-56 -18L0 -62L56 -18Z", fill: INK }, g); g.i = r * 4 + c; homes.push(g); } const pin = G(B); add("path", { d: "M0 0C-60 -70 -52 -130 0 -130C52 -130 60 -70 0 0Z", fill: RED }, pin); dot(0, -84, 20, CREAM, pin); const nb = add("circle", { cx: 660, cy: 480, r: 250, fill: GOLD, "fill-opacity": 0.25, stroke: GOLD, "stroke-width": 6 }, B);
const C1 = G(), CAT = [0.01, 0.04, 0.16, -0.22, 0.03, -0.1, -0.34, -0.07, 0.11, -0.09, -0.04, -0.2], ct = put(tile(230, 130, "cat", INK, C1), 300, 540, 1.1), ar = arr(GOLD, C1), st = strip(CAT, 610, 130, 110, 60, C1, { down: true, max: 0.34, gap: 8 }), stn = CAT.map((v, i) => T(745, 176 + i * 68, fix(v, 2), "sm", C1, "start")); T(665, 985, "… 768 numbers in all", "sm q", C1);
const H = G(), hs = [["You feed a", "cat", 220], ["You feed a", "dog", 380]].map(([a, b, y]) => { const g = G(H); T(500, y + 17, a, "", g, "end"); put(tile(170, 96, b, RED, g), 620, y); return g; }), hc = put(cat(H), 380, 760, 1.3), hd = put(dog(H), 740, 760, 1.3);
const N = G(), O = [300, 800], La = 620, dirs = [["cat", 0, INK], ["dog", Math.acos(0.49), RED], ["tea", Math.acos(0.15), BLUE]].map(([w, a, c]) => { const g = G(N), e = arr(c, g, 18); const x = O[0] + La * Math.cos(a), y = O[1] - La * Math.sin(a); g.e = e; g.x = x; g.y = y; g.t = T(x + (a ? 30 : -30), y - (a ? 24 : 40), w, "", g, a ? "start" : "middle"); set(g.t, { style: `fill:${c}` }); return g; });
// The 768 numbers of the word cat in GPT-2, one letter each: M is zero.
const REAL = "NOVAOHAISHKBLORCPINXYNMFKOOPODNNTLQWARNIKHOFMAIKPGYCKRUCXTTOIRHYLMBKTMTMKYCHKYLOFAOYLIAKOULGRIFMHQJGAPAADTXBTQQSEORMSOVRWNKOHATMMNFIOIPJLTPKVMXRFALHCHEWMILHIGRLCKLWUITYKMNJWLLOQUEWDSGFXSLGLJNLOSEWPLNFHUORPPECMFPNSJURLFMVJSYPHLIWSFINAIRJQNNJDEHGOPQIMKXYKRIPPHXTJLNGVPKORJYCEBKEQPIHYOLKDKRHEVRIRJUMQHPJJPIVIFOOQIHRHRWHMDKSTHNNHRCQKLWQENUYNLQOETKSKNHTHJJMMFOPNEJFGOCMYXTIGPHMALWQTIQPHJMGUAGJHYANIPXWPEOVTJHEYTNKEDMPSLNFRURNRKGTOKUTVNAFJQRAETFFBOBNFHJMPKLQVTHHSVNKJGUPRICKCVIEJMJSELMWKNTXGFSFJIDUIMMOBMOCJIOVEQLHINSWJOQLOJPWQXVHMLXULYYFLMAYLJSLBRSSYOMJMVFAPXSFTBEGUYYLOHIKBKDTVFKOGSKKJQELKIOMHQQNMRVLUVVLNHOIRMTJBSMHNVJOHMHOKOKNYMFVNEQGKRVUEKMGFSIPLPDOOLAMMKCKGLGAYFIROJSRBNOTOLSQSMKDQKQFMHVOMOHMPJQVGMAOCHMYINRWYWSNTKRJLAHPGVVNHROIUHULCFUPQCPOCPRBNXMMTSLUNKJCHNBGQVFDTMKI";
const F = G(), cells = Array.from({ length: 768 }, (_, i) => box(108 + (i % 32) * 28.4, 160 + Math.floor(i / 32) * 31, 24, 26, REAL.charCodeAt(i) >= 77 ? RED : BLUE, F, { rx: 4, "fill-opacity": (0.06 + (0.94 * Math.abs(REAL.charCodeAt(i) - 77)) / 12).toFixed(2) }));
lesson((t) => {
  const last = t > at("end-0.3"), qz = show("quiz-0.1", "end-0.4"); op(M, last ? go("end-0.2") : Math.max(show("map-0.1", "how-0.3"), qz)); const gi = ["groups:animals", "groups:drinks", "groups:things", "groups:royal", "groups:days", "groups:feelings"], ing = t > at("groups") && t < at("nobody-0.3");
  pts.forEach((g, i) => { const k = last || qz ? 1 : go(at("map") + 0.3 + i * 0.09, 0.4), hi = ing ? show(gi[g.c] + "-0.2", g.c < 5 ? gi[g.c + 1] + "-0.2" : "nobody-0.3", 0.3) : 0; op(g, k * (ing && t > at("groups:animals-0.2") ? 0.25 + 0.75 * hi : 1)); put(g, g.X, g.Y, (0.4 + 0.6 * k) * (1 + 0.12 * hi)); });
  const k = last ? 1 : go("answer:near-0.1", 0.9); op(taxi, last ? 1 : go("quiz:taxi-0.3")); put(taxi, mix(560, 585, k), mix(330, 745, k), last ? 1 : 1.5 - 0.5 * k);
  op(A, show(0.1, "city-0.3")); op(num, go("open:nine-0.3")); put(kit, 560, 820, 1.2); op(kit, go("open:cats-0.4"));
  op(B, show("city-0.1", "addr-0.3")); const p = go("city:address-0.2", 0.6); put(pin, 660, mix(150, 440, p)); op(pin, p); op(nb, go("city:neighbours-0.3"));
  op(C1, show("addr-0.1", "map-0.3")); ar.to(440, 540, mix(441, 590, go("addr:address", 0.5)), 540); st.f.forEach((e, i) => { const q = go(aft("addr:hundreds", i * 0.08 - 0.6), 0.3); [e, st.c[i], stn[i]].forEach((z) => op(z, q)); });
  op(H, show("how-0.1", "near-0.3")); hs.forEach((g, i) => op(g, go(["how:cat", "how:dog"][i] + "-0.5"))); op(hc, go("how:cat-0.2")); op(hd, go("how:dog-0.2")); const n = go("how:similar", 0.8); put(hc, 380 + 22 * n, 760, 1.3); put(hd, 740 - 22 * n, 760, 1.3);
  op(N, show("near-0.1", "flat-0.3")); dirs.forEach((g, i) => { const q = go(["near:one", "near:dog", "near:tea"][i] + "-0.3", 0.6); g.e.to(O[0], O[1], mix(O[0] + 2, g.x, q), mix(O[1], g.y, q)); op(g.t, q); });
  op(F, show("flat-0.1", "quiz-0.4")); cells.forEach((e, i) => op(e, clamp((t - at("flat") - 0.2 - i * 0.004) / 0.3)));
});""")

# ---------------------------------------------------------------- E5
page("E5-word-order", "Word order", "bag-0.3",
 d(330,"say","All words arrive at the same time","bag","bag:without-0.4") + d(330,"say","A bag of words has no order","bag:without-0.2","seat-0.3") + d(330,"say","Give every word a seat number","seat","add-0.3") + d(330,"say","word + seat","add","test-0.3") + d(440,"mid","both are lists of numbers, mixed together","add:mixed-0.3","test-0.3")
 + d(330,"say","Who went to the hospital?","test","off-0.3") + d(530,"mid q","we asked BERT, a real model","test","rope-0.3") + d(330,"say","Seat numbers off","off","rope-0.3")
 + d(630,"say red","same answer, and nonsense","off:exactly-0.2","rope-0.3") + d(330,"say","Newer way: turn the numbers","rope","quiz-0.4") + d(530,"mid","further along, bigger turn","rope:further-0.2","quiz-0.4") + d(700,"mid red","same distance, same difference","gap","quiz-0.4"),
 [(400,"say","No seat numbers. Can it tell them apart?")], [(660,"eq red","no","answer")],
 "Every word carries its meaning, and its place", "F1 One artificial neuron", KIT + IN + r"""
const S1 = ["The", "dog", "bit", "the", "man"], S2 = ["The", "man", "bit", "the", "dog"], hue = (w) => (w === "dog" ? RED : w === "man" ? BLUE : INK);
const A = G(), r1 = row(S1, 560, 230, A, { fill: S1.map(hue) }), r2 = row(S2, 560, 640, A, { fill: S2.map(hue) }), i1 = G(A), i2 = G(A); put(dog(i1), 440, 400, 0.85); put(man(BLUE, i1), 680, 400, 0.8); const p2 = G(i2); box(240, 730, 640, 270, CREAM, p2, { stroke: INK, "stroke-width": 6 }); T(560, 810, "MAN BITES DOG", "bare", p2); ln("M270 838H850", INK, 5, p2); put(man(BLUE, p2), 410, 920, 0.62); put(dog(p2), 700, 920, 0.62);
const B = G(), bag = G(B); add("path", { d: "M330 470Q250 960 340 970H780Q870 960 790 470Q560 540 330 470Z", fill: GOLD, stroke: INK, "stroke-width": 8 }, bag); const bw = S1.map((w, i) => { const g = tile(150, 90, w, hue(w), B); g.X = 560 + (i - 2) * 180; return g; });
const C1 = G(), rc = row(S1, 560, 430, C1, { h: 110, fill: S1.map(hue) }), seats = rc.all.map((e, i) => { const g = put(G(C1), e.X, 600); dot(0, 0, 52, GOLD, g, { stroke: INK, "stroke-width": 6 }); T(0, 18, String(i + 1), "bare", g); return g; });
const DOG = [0.09, -0.08, 0.03, -0.04, -0.09, 0.09, -0.35, -0.06], P2 = [0.02, -0.05, -0.09, -0.01, -0.01, 0.03, 0.05, 0.18], P5 = [0.01, -0.03, 0.13, -0.01, -0.01, 0.02, 0.01, 0.05];
const D = G(), sums = [[P2, "2"], [P5, "5"]].map(([p, n], k) => { const g = G(D), y = 150 + k * 440, mk = (v, dy, lab, el) => { const q = G(g); if (el) put(tile(150, 72, lab, RED, q), 190, y + dy + 30); else if (lab) { dot(190, y + dy + 30, 40, GOLD, q, { stroke: INK, "stroke-width": 5 }); T(190, y + dy + 48, lab, "bare", q); } strip(v, 330, y + dy, 72, 60, q, { max: 0.2 }); return q; }; g.a = mk(DOG, 0, "dog", 1); g.b = mk(p, 105, n); T(290, y + 90, "+", "", g); g.s = mk(DOG.map((v, i) => v + p[i]), 235, ""); T(190, y + 282, "=", "lg", g.s); return g; });
const E = G(), half = [["The dog bit the man, so", "the ___ went to the hospital.", [["man", 58.6], ["dog", 5.3]]], ["The man bit the dog, so", "the ___ went to the hospital.", [["dog", 56.9], ["man", 6.5]]]].map(([a, b, v], k) => { const g = G(E), y = 130 + k * 470; box(100, y - 60, 930, 420, CREAM, g, { rx: 24, stroke: PALE, "stroke-width": 5 }); T(140, y + 20, a, "bare", g, "start"); T(140, y + 85, b, "bare", g, "start"); g.h = hbars(v, g, { x: 290, y: y + 170, dy: 95, h: 66, s: 8.6 }); g.h.b.forEach((q, i) => set(q.r, { fill: hue(v[i][0]) })); g.h.b.forEach((q) => { q.w.setAttribute("class", "bare"); q.n.setAttribute("class", "bare sm"); }); g.v = v; g.o = hbars([[".", 90.8]], g, { x: 290, y: y + 215, dy: 95, h: 80, s: 6.2, first: GREY }); g.o.b[0].w.setAttribute("class", "bare lg"); g.o.b[0].n.setAttribute("class", "bare sm"); return g; });
const F = G(), rf = row(S1, 560, 260, F, { h: 100, fill: S1.map(hue) }), dial = rf.all.map((e, i) => { const g = put(G(F), 175 + i * 192, 540); dot(0, 0, 84, CREAM, g, { stroke: INK, "stroke-width": 6 }); ln("M0 0V-84", PALE, 5, g); g.h = arr(hue(S1[i]), g, 13); g.a = add("path", { fill: "none", stroke: GOLD, "stroke-width": 9 }, g); return g; }), gp = G(F); ln("M367 690V740H943V690", RED, 8, gp); T(655, 815, "3 seats apart", "red", gp); T(655, 880, "always the same difference in angle", "sm q", gp);
const Q = G(), qa = row(["Mina", "called", "Ali"], 560, 260, Q, { h: 120, fill: [RED, INK, BLUE], gap: 30 }), qb = row(["Ali", "called", "Mina"], 560, 460, Q, { h: 120, fill: [BLUE, INK, RED], gap: 30 }), bg2 = put(G(Q), 336, 590, 0.4); add("path", { d: "M330 470Q250 960 340 970H780Q870 960 790 470Q560 540 330 470Z", fill: GOLD, stroke: INK, "stroke-width": 16, transform: "translate(0 -400)" }, bg2); T(560, 900, "one bag, no order", "sm q", Q);
lesson((t) => {
  op(A, show(0.1, "bag-0.3")); op(i1, go("open:man-0.3")); op(r2, go("open:man#2-0.6")); op(i2, go("open:news-0.8")); 
  op(B, show("bag-0.1", "seat-0.3")); const u = go("bag:without-0.2", 0.4); op(bag, u); bw.forEach((g, i) => { const k = go(`bag:without+${(i * 0.16).toFixed(2)}`, 0.8); const o = [2, 4, 0, 3, 1][i]; put(g, mix(g.X, 430 + (o % 3) * 125, k), mix(260, 690 + (o % 2) * 120, k) - 120 * Math.sin(Math.PI * k) * 0.4, 1 - 0.1 * k, (i * 37 % 50 - 25) * k); });
  const last = t > at("end-0.3"); op(C1, last ? go("end-0.2") : show("seat-0.1", "add-0.3")); seats.forEach((g, i) => { const k = last ? 1 : go(["seat:one", "seat:two", "seat:three", "seat:four", "seat:five"][i] + "-0.1", 0.3); op(g, k); });
  op(D, show("add-0.1", "test-0.3")); sums.forEach((g, i) => { op(g, i ? go("add:dog#2-0.4") : 1); op(g.b, i ? 1 : go("add:seat-0.1")); op(g.s, i ? 1 : go("add:mixed-0.1")); });
  op(E, show("test-0.1", "rope-0.3")); half.forEach((g, i) => { op(g, i ? go("right:swap-0.3") : 1); const off = go("off:switch", 0.5); g.v.forEach(([w, v], j) => { const k = go(i ? (j ? "right:dog+0.5" : "right:dog-0.2") : j ? "right:man+0.5" : "right:man-0.2", 0.7) * (1 - off); g.h.to(j, v * k, k); }); const k2 = go(i ? "off:same" : "off:sentences", 0.6); g.o.to(0, 90.8 * k2, k2); });
  op(F, show("rope-0.1", "quiz-0.4")); dial.forEach((g, i) => { const a = (i * 32 + 12) * go("rope:turn", 1.8), r = (a - 90) * R; g.h.to(0, 0, 72 * Math.cos(r), 72 * Math.sin(r)); set(g.a, { d: a > 1 ? `M0 -50A50 50 0 0 1 ${(50 * Math.cos(r)).toFixed(1)} ${(50 * Math.sin(r)).toFixed(1)}` : "" }); }); op(gp, go("gap-0.1"));
  op(Q, show("quiz-0.1", "end-0.4")); op(qb, go("quiz:ali#2-0.3")); op(bg2, go("answer:bag-0.3")); op(Q.lastChild, go("answer:bag-0.3"));
});""")
