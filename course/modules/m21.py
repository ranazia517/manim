"""Module 21, Transformers and language models: words and pictures of its fourteen lessons."""
from matrixkit import *

ATT = "Vaswani et al., Attention Is All You Need: https://arxiv.org/abs/1706.03762"
SLP = "Jurafsky and Martin, Speech and Language Processing (free draft): https://web.stanford.edu/~jurafsky/slp3/"
ANN = "Harvard NLP, The Annotated Transformer: https://nlp.seas.harvard.edu/annotated-transformer/"

script("21.1-language-as-probability", title="Language as probability", yt="Language Models Are Just Next-Word Probabilities | ML Math 21.1",
 about="A language model answers one question: what comes next? This lesson counts words in three tiny sentences, turns the counts into probabilities, and meets the two ideas every language model needs: perplexity and tokens.",
 learn=["How counting gives the simplest language model", "Why a sentence is a product of probabilities", "What perplexity means", "Why models read tokens, not words"],
 refs=[SLP + " (chapters 2 and 3)", "Sennrich, Haddow and Birch, Neural Machine Translation of Rare Words with Subword Units: https://arxiv.org/abs/1508.07909", "Andrej Karpathy, Let's build the GPT Tokenizer: https://www.youtube.com/watch?v=zduSFxRajkE"], tags=["language model", "n-gram", "perplexity", "tokenization", "bpe"],
 lines=[
 ("ask","The cat sat on the. What comes next? You have a guess, and so does a language model. It gives every word a probability.",.9,"What comes next?"),
 ("corpus","Let us build the smallest one. It has read only three sentences.",.9,"Counting words"),
 ("count","After the word the, it saw cat twice, and dog once. So cat gets two thirds, and dog gets one third.",1),
 ("pair","This is a bigram model. It looks back at one word, and counts what came next.",.9),
 ("chain","To score a sentence, multiply along the way. The, then cat, two thirds. Then sat, one half. Together, one third.",1.1,"A sentence is a product"),
 ("zero","But the dog ran gets zero, because it never saw dog ran. Counting cannot guess what it has not seen. That is why we use neural networks.",1.1),
 ("perp","How good is a model? Take the probability it gave to each real word. Here, one half, one quarter, and one eighth.",1,"Perplexity"),
 ("mean","On average, that is like choosing between four equal words. We say the perplexity is four. Lower is better.",1.1),
 ("tok","One more thing. A model does not read words. It reads tokens, which are common pieces of words.",.9,"Tokens"),
 ("merge","Start with letters. Glue the pair that comes up most often. And again, and again. Common words become one token, and rare words stay in pieces.",1.2),
 ("quiz","Your turn. A model gives every correct word a chance of one in ten. What is its perplexity?",4,"Your turn"),
 ("answer","Ten. It is as unsure as a choice between ten equal words.",.8),
 ("end","A language model is a machine that gives a probability to what comes next.",1)])

script("21.2-word-embeddings", title="Word embeddings", yt="Word Embeddings: When Meaning Becomes a Direction | ML Math 21.2",
 about="To a computer, cat and dog are just two numbers in a list. An embedding gives each word a place in space, so that words used in the same way end up close together, and some meanings become directions.",
 learn=["Why word numbers carry no meaning", "How words get their place from their neighbours", "How a dot product measures likeness", "What king minus man plus woman shows, and where it fails"],
 refs=["Mikolov et al., Efficient Estimation of Word Representations in Vector Space: https://arxiv.org/abs/1301.3781", "Pennington, Socher and Manning, GloVe: https://aclanthology.org/D14-1162/", SLP + " (embeddings chapter)", "Bolukbasi et al., Man is to Computer Programmer as Woman is to Homemaker?: https://arxiv.org/abs/1607.06520"], tags=["word embeddings", "word2vec", "vectors", "cosine similarity"],
 lines=[
 ("ask","To a computer, cat is word number five, and dog is word number nine. Nothing in these numbers says that they are both pets.",.9,"Numbers without meaning"),
 ("place","So give every word a place in space. A list of numbers it can move around with. That is an embedding.",1,"A place for every word"),
 ("rule","How does a word find its place? By its company. Cat and dog both come after feed the, and before is hungry.",1),
 ("train","So when two words show up near each other, pull them together. If not, push them apart. After billions of words, this is what you get.",1.4),
 ("near","Animals here. Vehicles there. Close means used in the same way.",.9),
 ("angle","We measure it with a dot product. A small angle means very alike. A right angle means nothing in common.",1.1,"How alike?"),
 ("dir","Now something nice. The step from man to woman is almost the same as the step from king to queen.",1.1,"Meaning as a direction"),
 ("sum","So take king, subtract man, and add woman. You land close to queen.",1.2),
 ("care","It does not always work. And it learns our habits, also the bad ones. If a text always says he for a doctor, the space will say it too.",1.1,"What to watch"),
 ("deep","Real embeddings have hundreds of directions. This first table is where every language model begins.",1),
 ("quiz","Your turn. Paris, minus France, plus Japan. Where do you land?",4,"Your turn"),
 ("answer","Near Tokyo. The step is from a country to its capital.",.8),
 ("end","Give every word a place, and meaning becomes geometry.",1)])

script("21.3-attention", title="Attention", yt="Attention, One Dot Product at a Time | ML Math 21.3",
 about="Attention lets a word look at the other words and take what it needs. It is a soft lookup made of dot products, a softmax and a weighted average. This lesson does one lookup by hand with three words.",
 learn=["What queries, keys and values are", "How dot products become attention weights", "Why the result is a weighted average", "How to read the attention formula"],
 refs=[ATT, "3Blue1Brown, Attention in transformers, step by step: https://www.3blue1brown.com/lessons/attention", "Jay Alammar, The Illustrated Transformer: https://jalammar.github.io/illustrated-transformer/"], tags=["attention", "transformer", "query key value", "softmax"],
 lines=[
 ("ask","The animal did not cross the street, because it was tired. What is it? The animal, or the street?",1,"What does it mean?"),
 ("look","To know, the word it must look at the other words. That is attention.",.9),
 ("query","The word it sends out a question. This is its query, a vector.",.9,"Query and key"),
 ("key","Every other word holds up a sign that says what it offers. This is its key.",.9),
 ("dot","Compare them with a dot product. Animal scores two. Street scores zero. Tired scores one.",1.1),
 ("soft","Softmax turns the scores into shares. Sixty seven percent for animal, nine for street, and twenty four for tired.",1.1,"From scores to shares"),
 ("value","Each word also has a value. This is what it hands over.",.9,"The value"),
 ("mix","Take each value by its share, and add them up. The new vector for it is now mostly animal, and a bit tired.",1.2),
 ("table","A normal lookup gives you one entry. This is a soft lookup. You get a little of everything, by how well it fits.",1),
 ("form","For all words at once, it is one line of matrices. Queries times keys, softmax, times values.",1.2,"The formula"),
 ("learn","Nobody writes the queries, keys, and values. Three matrices make them from the word vectors, and the network learns those matrices.",1),
 ("quiz","Your turn. All the scores are equal. What does attention give back?",4,"Your turn"),
 ("answer","The plain average of all the values.",.8),
 ("end","Ask with a query, match with the keys, and take the values.",1)])

script("21.4-why-divide-by-square-root-of-d", title="Why divide by the square root of d", yt="Why Attention Divides by √d | ML Math 21.4",
 about="There is a small square root in the attention formula, and leaving it out can stop a model from learning. This lesson adds up random numbers to see where it comes from, and watches softmax freeze without it.",
 learn=["Why dot products grow with the dimension", "Why the spread grows like a square root", "What large scores do to softmax", "Why dividing by the square root of d fixes it"],
 refs=[ATT + " (section 3.2.1)", ANN, SLP + " (transformer chapter)"], tags=["scaled dot-product attention", "softmax", "variance", "transformer"],
 lines=[
 ("ask","In the attention formula, there is a small square root. Take it out, and a big model may not learn. Why?",.9,"A small square root"),
 ("sum","A dot product is a sum. One term for each dimension. With random vectors, each term is a small step up or down.",1,"A sum of many steps"),
 ("walk","So the score is a random walk. The more steps, the further away you can end.",1.1),
 ("grow","But steps up and steps down partly cancel. With four times as many steps, you only get twice as far. The spread is the square root of d.",1.2,"The spread grows"),
 ("hist","Here are the scores for four dimensions. Now for sixteen. And for sixty four. The spread is two, four, and eight.",1.3),
 ("soft","Give such scores to softmax. Small scores make soft shares. Every word gets something.",1,"What softmax does"),
 ("hard","Make the scores eight times bigger, and one word takes it all.",1),
 ("flat","And then softmax is stuck. Change a score a little, and the shares do not move. No change means no gradient. And no gradient means no learning.",1.2),
 ("fix","So divide by the square root of d. The spread is one again, for any size.",1.2,"The fix"),
 ("quiz","Your turn. The vectors have two hundred and fifty six numbers. What do you divide by?",4,"Your turn"),
 ("answer","By sixteen, because sixteen times sixteen is two hundred and fifty six.",.8),
 ("end","Keep the scores small at the start, so that softmax can still learn.",1)])

script("21.5-multi-head-attention-and-masking", title="Multi-head attention and masking", yt="Multi-Head Attention and the Causal Mask | ML Math 21.5",
 about="One attention can follow one kind of link. Transformers run several side by side, each in its own small space. And when a model writes, it must not see the future, so half of the table is closed. This lesson draws both.",
 learn=["Why several heads are better than one", "How the vector is split between the heads", "What the causal mask closes, and why", "How minus infinity becomes a zero share"],
 refs=[ATT, "Voita et al., Analyzing Multi-Head Self-Attention: https://arxiv.org/abs/1905.09418", ANN], tags=["multi-head attention", "causal mask", "transformer"],
 lines=[
 ("ask","She gave the dog a bone. The word gave has many questions. Who gave? What? And to whom?",1,"One word, many questions"),
 ("one","But one attention gives one set of shares. It has to blur all the answers together.",.9),
 ("heads","So use several, side by side. Each one is called a head. One looks for who. One looks for what. And one for whom.",1.2,"Several heads"),
 ("real","In a real model, nobody tells a head what to do. Some follow grammar. Some just look at the word before. And many are hard to explain.",1.1),
 ("split","It costs no more. A vector of five hundred and twelve numbers is split into eight parts of sixty four. Each head works in its own part.",1.2,"Splitting the vector"),
 ("join","Then put the eight results side by side again, and mix them with one more matrix.",1),
 ("write","Now the second idea. A language model learns to guess the next word. So it must not see it.",1,"No peeking"),
 ("table","Here is the table of attention. Each row is a word that looks. Each column is a word it looks at.",1),
 ("mask","Close everything to the right of the diagonal. Now each word sees only itself, and what came before. This is the causal mask.",1.1,"The causal mask"),
 ("inf","How do you close a cell? Set its score to minus infinity. Softmax then gives it exactly zero, and the rest still adds up to one.",1.1),
 ("quiz","Your turn. A sentence has four tokens. With the mask, how many cells of the table are open?",4,"Your turn"),
 ("answer","Ten. One, plus two, plus three, plus four.",.8),
 ("end","Many heads look for many things, and the mask hides the future.",1)])

script("21.6-position-encodings", title="Position encodings", yt="Position Encodings: From Sine Waves to RoPE | ML Math 21.6",
 about="Attention alone cannot tell dog bites man from man bites dog. This lesson adds position in two ways: with waves of many speeds, like the hands of a clock, and by turning the vectors, which is what RoPE does.",
 learn=["Why attention does not see word order", "How sine and cosine waves mark a position", "How RoPE rotates queries and keys", "Why the score then depends only on the distance"],
 refs=[ATT + " (section 3.5)", "Su et al., RoFormer: Enhanced Transformer with Rotary Position Embedding: https://arxiv.org/abs/2104.09864", "EleutherAI, Rotary Embeddings: A Relative Revolution: https://blog.eleuther.ai/rotary-embeddings/"], tags=["positional encoding", "rope", "rotary embeddings", "transformer"],
 lines=[
 ("ask","Dog bites man. Man bites dog. The same three words, but a very different story.",.9,"Order matters"),
 ("blind","Attention only compares pairs of vectors. Shuffle the words, and every score stays the same. It cannot see the order.",1.1),
 ("num","So we have to tell it where each word is. But just adding one, two, three, up to a thousand would drown the word itself.",1,"Marking a position"),
 ("clock","Think of a clock. The hands turn at different speeds. Together, they give every moment its own picture. And no number gets big.",1.1,"Waves of many speeds"),
 ("wave","The first transformer did just this. Fast waves and slow waves. Read down one column, and you get the mark for that position.",1.2),
 ("rope","Newer models do something neat. They turn the vectors. Position one, turn a little. Position two, turn twice as much. This is called RoPE.",1.2,"RoPE: turn the vectors"),
 ("pair","Look at a query at position one, and a key at position three. The angle between them has grown by two steps.",1),
 ("shift","Now move both ten places further. Both turn by the same amount. The angle between them does not change, so the score does not change.",1.2),
 ("rel","So the score sees only how far apart two words are. That is often what matters in language.",1),
 ("many","A real vector has many pairs of numbers, and each pair turns at its own speed. Fast for near words, and slow for far ones.",1.1),
 ("quiz","Your turn. With RoPE, compare positions three and seven with positions one hundred and three and one hundred and seven. Which pair has the bigger angle from position?",4,"Your turn"),
 ("answer","They are the same. Both are four steps apart.",.8),
 ("end","Attention is blind to order, so put the position into the vectors.",1)])

script("21.7-the-transformer-block", title="The whole transformer block, shape by shape", yt="The Whole Transformer Block, Shape by Shape | ML Math 21.7",
 about="Follow a table of five words through one transformer block and write down its shape at every step. By the end you know what each part does, how many parameters it has, and why the shape never changes.",
 learn=["What goes into a transformer block and what comes out", "What the residual path and the layer norm do", "Why most parameters sit in the feed-forward part", "How a stack of blocks predicts the next token"],
 refs=[ATT, ANN, "Elhage et al., A Mathematical Framework for Transformer Circuits: https://transformer-circuits.pub/2021/framework/index.html"], tags=["transformer", "residual connection", "layer norm", "feed-forward"],
 lines=[
 ("ask","This is one block of a transformer. Big models are the same block, again and again. Let us walk through it, and watch the shapes.",1,"One block"),
 ("input","In come five tokens. Each one is a vector of five hundred and twelve numbers. So the table is five by five hundred and twelve.",1.1,"What comes in"),
 ("att","First, attention. Here the words talk to each other. Out comes a table of the same shape.",1,"Attention"),
 ("add","We do not replace the old table. We add the result to it. So every part only writes a correction.",1.1,"The residual path"),
 ("path","This straight road is the residual path. It lets the gradient run back through many layers.",1),
 ("norm","Before each part, a layer norm brings the numbers back to a normal size.",1),
 ("ff","Then the feed forward part. Now each word is on its own. Stretch it to two thousand and forty eight numbers, bend, and press it back.",1.2,"The feed-forward part"),
 ("add2","Add again. The shape is still five by five hundred and twelve. So the next block fits right on top.",1),
 ("params","Count the parameters. Attention has four matrices, about one million numbers. Feed forward has two bigger ones, about two million.",1.2,"Counting parameters"),
 ("out","After the last block, one more matrix turns each vector into a score for every word in the vocabulary. Softmax, and you have the next word.",1.2,"What comes out"),
 ("quiz","Your turn. Ten tokens go in, with seven hundred and sixty eight numbers each. What shape comes out of the block?",4,"Your turn"),
 ("answer","The same. Ten by seven hundred and sixty eight.",.8),
 ("end","Attention moves information between words. Feed forward works on each word alone.",1)])

NUC = "Holtzman et al., The Curious Case of Neural Text Degeneration: https://arxiv.org/abs/1904.09751"
script("21.8-sampling", title="Sampling", yt="Temperature, Top-k, Top-p: How LLMs Pick a Word | ML Math 21.8",
 about="A model gives probabilities. Something still has to choose the word. This lesson takes one list of five words through greedy choice, temperature, top-k, top-p, beam search and speculative decoding.",
 learn=["Why always taking the top word is dull", "What temperature does to the shares", "How top-k and top-p cut the tail", "What beam search and speculative decoding are for"],
 refs=[NUC, "Leviathan, Kalman and Matias, Fast Inference from Transformers via Speculative Decoding: https://arxiv.org/abs/2211.17192", "Hugging Face, How to generate text: https://huggingface.co/blog/how-to-generate"], tags=["temperature", "top-p", "top-k", "beam search", "speculative decoding"],
 lines=[
 ("ask","The model has done its work. It gives these five words, with these chances. Now somebody has to choose.",.9,"Somebody has to choose"),
 ("greedy","Always take the biggest. That is greedy. It is safe, but it often repeats itself.",1),
 ("dice","Or roll a weighted dice. Now even a strange word comes up now and then.",1),
 ("temp","Temperature changes the dice. Divide every score by it, before the softmax.",.9,"Temperature"),
 ("cold","Below one, the big get bigger. The text is careful.",1),
 ("hot","Above one, the shares even out. The text gets wild.",1.1),
 ("topk","The long tail holds thousands of bad words. Top k keeps only the best few. Here, three.",1.1,"Cutting the tail"),
 ("topp","Top p is smarter. Go down the list until you have ninety percent, and cut there. If the model is sure, that is one or two words. If not, it is many.",1.2),
 ("beam","Sometimes you want the best whole sentence. Beam search keeps a few beginnings alive, and drops the weak ones.",1.2,"Beam search"),
 ("spec","And a trick for speed. A small model writes a quick draft. The big model checks all of it in one go, and keeps the words that pass.",1.1,"Speculative decoding"),
 ("same","Done right, the result has exactly the same chances as the big model alone. It is only faster.",1),
 ("quiz","Your turn. The chances are fifty, thirty, fifteen, and five percent. Top p is ninety percent. How many words stay?",4,"Your turn"),
 ("answer","Three. Fifty and thirty make only eighty, so you need the third.",.8),
 ("end","The model gives the chances. Sampling decides how brave to be.",1)])

script("21.9-scaling-laws", title="Scaling laws", yt="Scaling Laws: Why Bigger Models Get Better | ML Math 21.9",
 about="Make a language model bigger, feed it more text, and its error falls along a surprisingly straight line. This lesson draws the line on the right kind of paper, reads what it promises and what it costs, and splits a budget between model size and data.",
 learn=["Why the loss is a straight line on log paper", "What a power law promises, and what it costs", "How to split a budget between parameters and data", "Why the line flattens, and what it cannot tell you"],
 refs=["Kaplan et al., Scaling Laws for Neural Language Models: https://arxiv.org/abs/2001.08361", "Hoffmann et al., Training Compute-Optimal Large Language Models (Chinchilla): https://arxiv.org/abs/2203.15556", "Schaeffer, Miranda and Koyejo, Are Emergent Abilities of Large Language Models a Mirage?: https://arxiv.org/abs/2304.15004"], tags=["scaling laws", "chinchilla", "power law", "language models"],
 lines=[
 ("ask","You have ten times more money to train a model. How much better will it be? You can answer that before you spend it.",.9,"Guessing before you spend"),
 ("plot","Each dot is a trained model. To the right, more computing. Down, less error. It falls fast at first, and then it creeps.",1.1),
 ("log","Now draw it on log paper, where each step means times ten. The curve turns into a straight line.",1.3,"A straight line"),
 ("power","A straight line on log paper is a power law. Every time you multiply the computing by ten, the error shrinks by the same share.",1.2,"The power law"),
 ("cost","That is good news, and bad news. It keeps getting better. But each step costs ten times more than the last one.",1.1),
 ("floor","And there is a floor. Language has real surprise in it, so no model can reach zero.",1),
 ("split","So how do you spend it? A bigger model, or more text? Computing is about size times data.",1,"Size or data?"),
 ("wrong","Too big, with too little text, and it is underfed. Too small, with a lot of text, and it is full.",1.1),
 ("chin","In twenty twenty two, a team at DeepMind tested this. Their rule of thumb is about twenty tokens for each parameter.",1.1,"The Chinchilla rule"),
 ("seventy","So a model with seventy billion parameters wants about one point four trillion tokens.",1),
 ("care","The rule keeps moving. If many people will use the model, a smaller one with more data can be cheaper in the end. And the line speaks of error, not of what the model can do.",1.1,"What the line does not say"),
 ("quiz","Your turn. A model has ten billion parameters. By this rule, how many tokens should it read?",4,"Your turn"),
 ("answer","About two hundred billion.",.8),
 ("end","Scale gives steady gains, and each one costs more than the last.",1)])

script("21.10-efficient-attention", title="Efficient attention", yt="KV Cache and Efficient Attention Explained | ML Math 21.10",
 about="The attention table grows with the square of the text. This lesson shows where the work goes, how a cache saves most of it when a model writes, and three ways to draw fewer cells.",
 learn=["Why attention costs grow with the square of the length", "What a KV cache stores, and what it saves", "How a sliding window makes attention sparse", "What a low-rank version does to the table"],
 refs=["Pope et al., Efficiently Scaling Transformer Inference: https://arxiv.org/abs/2211.05102", "Beltagy, Peters and Cohan, Longformer: https://arxiv.org/abs/2004.05150", "Wang et al., Linformer: https://arxiv.org/abs/2006.04768", "Dao et al., FlashAttention: https://arxiv.org/abs/2205.14135"], tags=["kv cache", "efficient attention", "sparse attention", "linformer"],
 lines=[
 ("ask","Every word looks at every word. Four words, sixteen cells. Eight words, sixty four cells.",1,"A table that grows"),
 ("big","A book of a hundred thousand words? Ten billion cells. In every head, and in every layer.",1.1),
 ("write","Now watch a model write. For each new word, it needs the keys and the values of all the words before.",1,"The KV cache"),
 ("waste","The simple way computes all of them again, every time. But the old ones have not changed.",1.1),
 ("cache","So keep them. This is the KV cache. Now each new word adds just one key, one value, and one row.",1.3),
 ("mem","The price is memory. The cache grows with every word. In long chats, it can be bigger than the model itself.",1.1),
 ("window","To save more, draw fewer cells. A sliding window looks only at the nearest words. This is sparse attention.",1.2,"Fewer cells"),
 ("layers","Far words are not lost. In the next layer, the news travels one window further.",1.1),
 ("low","Or squeeze the columns. Mix a thousand keys into a few summary keys. The table gets thin. This is the low rank idea.",1.2,"Low rank"),
 ("flash","And sometimes you keep every cell, but handle them in small blocks that fit the fast memory of the chip. The answer is exact, and it comes much sooner.",1.1),
 ("quiz","Your turn. The text gets three times as long. How many times bigger is the full attention table?",4,"Your turn"),
 ("answer","Nine times.",.8),
 ("end","Never compute the same thing twice, and skip the cells you do not need.",1)])

script("21.11-mixture-of-experts", title="Mixture of experts", yt="Mixture of Experts: Big Model, Small Bill | ML Math 21.11",
 about="What if a model could hold eight times the knowledge, but use only a quarter of it for each word? That is a mixture of experts. This lesson follows words through a router, counts the bill, and shows why the router needs watching.",
 learn=["How a router picks experts for each token", "Why total size and active size differ", "How the outputs are combined", "Why the load must be balanced"],
 refs=["Shazeer et al., Outrageously Large Neural Networks: https://arxiv.org/abs/1701.06538", "Fedus, Zoph and Shazeer, Switch Transformers: https://arxiv.org/abs/2101.03961", "Jiang et al., Mixtral of Experts: https://arxiv.org/abs/2401.04088"], tags=["mixture of experts", "moe", "router", "sparse models"],
 lines=[
 ("ask","A bigger model knows more. But every word has to pass through all of it, and you pay for every number. Can we have the size, without the bill?",1,"Size without the bill"),
 ("experts","Take the feed forward part of a block, and make eight copies. Each one learns different things. Call them experts.",1,"Eight experts"),
 ("router","In front sits a router. It is one small matrix. It gives every expert a score for this word.",1,"The router"),
 ("pick","Keep the best two. The other six do nothing at all.",1),
 ("mix","The two answers are added, by their share. Here, seventy percent, and thirty percent.",1.1),
 ("next","The next word goes somewhere else.",1.4),
 ("count","So the model holds eight experts, but each word pays for two. Mixtral has forty seven billion parameters, and uses thirteen billion for each word.",1.1,"The bill"),
 ("names","Do not think of an expert for history, and one for maths. What they learn is often much stranger. Like one for commas.",1.1),
 ("load","There is a danger. A few experts get all the words, and learn even more. The others stay empty.",1.1,"Keeping the balance"),
 ("bal","So training adds a small penalty when the load is not even.",1.1),
 ("mem","And one price stays. All experts must sit in memory, even the ones that sleep.",1),
 ("quiz","Your turn. A layer has sixteen experts, and each word uses two. What share of the experts works on a word?",4,"Your turn"),
 ("answer","One eighth. Two out of sixteen.",.8),
 ("end","Store a lot, and use only what this word needs.",1)])

script("21.12-fine-tuning-with-lora", title="Fine-tuning with LoRA", yt="LoRA: Fine-Tune a Huge Model With Tiny Matrices | ML Math 21.12",
 about="To teach a large model a new skill, you do not have to change all of it. LoRA freezes the big matrix and learns a correction made of one tall and one wide matrix. The low-rank idea from the singular value decomposition returns.",
 learn=["Why full fine-tuning is expensive", "How two thin matrices make a full-size change", "How to count the parameters LoRA trains", "Why the start changes nothing, and how to merge at the end"],
 refs=["Hu et al., LoRA: Low-Rank Adaptation of Large Language Models: https://arxiv.org/abs/2106.09685", "Aghajanyan, Zettlemoyer and Gupta, Intrinsic Dimensionality Explains the Effectiveness of Language Model Fine-Tuning: https://arxiv.org/abs/2012.13255", "Dettmers et al., QLoRA: https://arxiv.org/abs/2305.14314"], tags=["lora", "fine-tuning", "low rank", "svd"],
 lines=[
 ("ask","You have a huge model, and you want it to write like a lawyer. Must you train all of its billions of numbers again?",.9,"A small change"),
 ("full","Take one of its matrices. A thousand by a thousand. That is a million numbers to move, and to store.",1),
 ("delta","But look at the change alone. New matrix, minus old matrix. The skill is small next to all the model knows. So perhaps the change is simple.",1.1,"Look at the change"),
 ("svd","Remember low rank. A simple matrix is one tall matrix, times one wide matrix.",1.1,"Low rank returns"),
 ("build","That is LoRA. Freeze the big one. Beside it, learn a tall B and a wide A. Their product has the full size.",1.3,"How LoRA works"),
 ("count","Now count. With rank eight, that is eight thousand numbers, plus eight thousand numbers. Sixteen thousand, not a million.",1.2),
 ("small","One point six percent.",1),
 ("zero","At the start, B is all zeros. So the change is zero, and the model works just as before. Then it learns, step by step.",1.2),
 ("merge","When you are done, add the product to the big matrix. The model is not any slower.",1.1,"Merge or swap"),
 ("swap","Or keep them apart. One big model, and a small file for each skill. Lawyer, doctor, poet. Swap them as you like.",1.2),
 ("rank","How big should the rank be? Often between four and sixty four is enough. For a skill that is very new, you may need more.",1),
 ("quiz","Your turn. The matrix is one hundred by one hundred, and the rank is two. How many numbers does LoRA train?",4,"Your turn"),
 ("answer","Four hundred. Two hundred in B, and two hundred in A.",.8),
 ("end","Do not move the mountain. Learn a small, simple change.",1)])

script("21.13-quantisation-pruning-distillation", title="Quantisation, pruning and distillation", yt="Shrinking AI Models: Quantisation, Pruning, Distillation | ML Math 21.13",
 about="Three ways to make a trained model small enough for a laptop or a phone: store each number with fewer bits, remove numbers that hardly matter, or train a small model to copy the big one.",
 learn=["How rounding to a few levels saves memory", "How to work out the size of a model from its bits", "What pruning removes", "Why a teacher's doubts help a student"],
 refs=["Gholami et al., A Survey of Quantization Methods for Efficient Neural Network Inference: https://arxiv.org/abs/2103.13630", "Frankle and Carbin, The Lottery Ticket Hypothesis: https://arxiv.org/abs/1803.03635", "Hinton, Vinyals and Dean, Distilling the Knowledge in a Neural Network: https://arxiv.org/abs/1503.02531"], tags=["quantization", "pruning", "knowledge distillation", "model compression"],
 lines=[
 ("ask","Seven billion parameters, with sixteen bits for each. That is fourteen gigabytes. Too big for most phones. How do we make it smaller?",1,"Too big for a phone"),
 ("quant","First, quantisation. Here are the weights of one layer. Most of them are close to zero.",.9,"Fewer bits"),
 ("grid","Allow only sixteen levels, and move every weight to the nearest one. Now four bits are enough.",1.3),
 ("size","Four bits are a quarter of sixteen. So fourteen gigabytes become three and a half.",1.1),
 ("err","Each weight is a little wrong now. But the errors go up and down, and in a long sum they mostly cancel.",1.1),
 ("out","Watch out for a few very big weights. They stretch the levels apart, and all the small ones suffer. Good methods treat them on their own.",1.1),
 ("prune","Second, pruning. Many weights are almost zero, so make them exactly zero. Then train a bit more, to heal.",1.2,"Fewer weights"),
 ("struct","Scattered holes are hard to use on a chip. So people often remove whole rows, or whole heads.",1.1),
 ("dist","Third, distillation. A big model, the teacher, trains a small one, the student.",1,"A smaller student"),
 ("soft","A label only says cat. The teacher says cat, seventy percent, lynx, twenty five, and car, almost none. That tells the student much more.",1.2),
 ("mix","You can do all three together. Each one costs a little quality, so measure what you lose.",1),
 ("quiz","Your turn. A model has eight billion parameters, at eight bits each. How many gigabytes is that?",4,"Your turn"),
 ("answer","Eight. Eight bits are one byte.",.8),
 ("end","Fewer bits, fewer weights, or a smaller student. Keep what matters.",1)])

script("21.14-in-context-learning", title="In-context learning", yt="How Can a Model Learn Without Training? In-Context Learning | ML Math 21.14",
 about="Show a language model three examples in the prompt and it does the fourth, although not one weight has changed. This lesson shows what happens on the inside as far as we know: a copying circuit, a hidden step of gradient descent, and what is still open.",
 learn=["What in-context learning is, and what it is not", "How an induction head copies a pattern", "How attention can imitate a step of gradient descent", "What researchers still do not know"],
 refs=["Brown et al., Language Models are Few-Shot Learners: https://arxiv.org/abs/2005.14165", "Olsson et al., In-context Learning and Induction Heads: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html", "von Oswald et al., Transformers Learn In-Context by Gradient Descent: https://arxiv.org/abs/2212.07677", "Garg et al., What Can Transformers Learn In-Context?: https://arxiv.org/abs/2208.01066"], tags=["in-context learning", "few-shot", "induction heads", "prompting"],
 lines=[
 ("ask","Sea, mer. Sky, ciel. Dog. You see the game, and so does a language model. It says chien.",1,"Learning from a prompt"),
 ("frozen","But nobody trained it on this. Not one weight has changed. It learned from the prompt alone. How can that be?",1.1),
 ("copy","Here is one piece we understand. The text says, red four, blue seven, red. What comes next?",1,"A copying circuit"),
 ("head","One head marks each word with the word before it. A second head asks, where have I seen red before? And what came after it?",1.2),
 ("ind","It finds the old red, looks one step further, and copies the four. This pair is called an induction head.",1.1),
 ("jump","In small models, induction heads appear quite suddenly in training. And at the same moment, the model gets better at using its context.",1.2),
 ("reg","Copying is not all. Give it points on a line, as pairs of numbers, and a new x. It can predict the y.",1.1,"A hidden training step"),
 ("gd","In simple cases, we can show how. One layer of attention can do the same sums as one step of gradient descent on the examples.",1.2),
 ("steps","More layers, more steps. The line turns until it fits. It is a kind of training, inside a single pass.",1.6),
 ("bayes","Another view. The model has seen many kinds of tasks. The examples tell it which one this is.",1),
 ("open","But these are small models and simple tasks. For the big ones, nobody has the full story yet. This is open research.",1.1,"What we do not know"),
 ("quiz","Your turn. You give a model ten examples in the prompt, and then start a new chat. Does it still know them?",4,"Your turn"),
 ("answer","No. The weights never changed, so the examples are gone.",.8),
 ("end","The weights learn how to learn. The prompt says what.",1)])

# ---------------------------------------------------------------- pictures
p21 = talk

# ---------------------------------------------------------------- 21.1
p21("21.1-language-as-probability", small("Language as probability", 122), "ask:guess-0.3",
 d(330,"say","a chance for every next word","ask:guess","corpus-0.3") + d(330,"say","three sentences","corpus","count-0.3") + d(330,"say","count what comes after “the”","count","chain-0.3") + d(620,"say","a bigram model","pair","chain-0.3")
 + d(330,"say","multiply along the way","chain","zero-0.3") + d(540,"eq",f"{RED('⅔')} · {RED('½')} = ⅓","chain:half","zero-0.3") + d(330,"say","never seen, so " + RED("zero"),"zero","perp-0.3")
 + d(330,"say","chance of each real word","perp","tok-0.3") + d(560,"say","perplexity","mean:perplexity","tok-0.3") + d(650,"big","4","mean:four#2","tok-0.3")
 + d(330,"say","tokens: common pieces of words","tok","quiz-0.4") + d(560,"say",RED("glue the most common pair"),"merge:glue","quiz-0.4"),
 [(380,"say","each correct word gets 1/10")], [(660,"big","10","answer")],
 "A language model gives a probability to what comes next", "21.2 Word embeddings", r'''
const A = grp(0.1, "corpus-0.3"); tx(A, 95, 190, "The cat sat on the …", "lg", null, null, "start"); const nw = ["mat", "floor", "sofa", "roof", "moon"], np = [0.42, 0.26, 0.17, 0.1, 0.01], nb = nw.map((w, i) => { tx(A, 280, 385 + i * 125, w, "", null, null, "end"); return add("rect", { x: 310, y: 330 + i * 125, height: 76, rx: 6, fill: i ? BLUE : RED }, A); });
// Three sentences and the tree of what follows what.
const C = grp("corpus-0.1", "perp-0.3"), sen = [["the", "cat", "sat"], ["the", "cat", "ran"], ["the", "dog", "sat"]], cw = sen.map((s, i) => s.map((w, j) => chip(C, 230 + j * 330, 130 + i * 115, 220, w)));
const T = grp("count:cat-0.2", null, C), N = { the: [190, 740], cat: [520, 640], dog: [520, 880], sat: [900, 560], ran: [900, 720], sat2: [900, 880] }, E = [["the", "cat", "⅔", 0], ["the", "dog", "⅓", 0], ["cat", "sat", "½", 1], ["cat", "ran", "½", 1], ["dog", "sat2", "1", 1]];
const el = E.map(([a, b, p, s]) => { const g = grp(s ? "pair" : b === "cat" ? "count:two" : "count:one", null, T), [x1, y1] = N[a], [x2, y2] = N[b], l = add("line", { x1: x1 + 85, y1, x2: x2 - 85, y2, stroke: INK, "stroke-width": 7 }, g); const t = tx(g, (x1 + x2) / 2, (y1 + y2) / 2 + (y2 > y1 ? 62 : -26), p, ""); return { l, t }; });
const nd = Object.entries(N).map(([k, [x, y]]) => [k, chip(T, x, y, 160, k.replace("2", ""), k === "the" ? {} : { i: k === "cat" ? "count:cat" : k === "dog" ? "count:dog" : "pair" })]);
const no = add("g", { "data-in": "zero:dog", "data-out": "perp-0.3" }, C); add("path", { d: "M605 865L815 735", stroke: RED, "stroke-width": 9, "stroke-dasharray": "16 14" }, no); tx(no, 660, 800, "0", "lg red");
// Three chances, then four equal words.
const P = grp("perp-0.1", "tok-0.3"), pb = barrow(P, [250, 560, 870], 200, 900, RED); add("line", { x1: 95, x2: 1025, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, P); ["½", "¼", "⅛"].forEach((s, i) => tx(P, 250 + i * 310, 985, s, "lg", at("perp") + 0.1 + i * 0.4)); const four = grp("mean:four", "tok-0.3", P); add("path", { d: "M95 670H1025", stroke: BLUE, "stroke-width": 8, "stroke-dasharray": "20 14" }, four); tx(four, 1020, 640, "average ¼ = 1 of 4 words", "blue", null, null, "end");
// Letters, and the pairs that are glued one after the other.
const W = ["low", "lower", "slower", "lowest"], M = grp("tok-0.1", "quiz-0.4"), S = 118, LX = (i) => 170 + i * S, LY = (r) => 220 + r * 210; let tk = W.map((w) => w.split("")); const steps = [tk]; for (let k = 0; k < 4; k++) { const c = {}; tk.forEach((t) => t.slice(1).forEach((b, i) => { const p = t[i] + "|" + b; c[p] = (c[p] || 0) + 1; })); const best = Object.entries(c).sort((a, b) => b[1] - a[1])[0][0].split("|"); tk = tk.map((t) => { const o = []; for (let i = 0; i < t.length; i++) if (t[i] === best[0] && t[i + 1] === best[1]) { o.push(t[i] + t[i + 1]); i++; } else o.push(t[i]); return o; }); steps.push(tk); }
const layers = steps.map((st) => { const g = add("g", {}, M); st.forEach((t, r) => { let i = 0; t.forEach((p) => { add("rect", { x: LX(i) - 50, y: LY(r) - 58, width: S * (p.length - 1) + 100, height: 116, rx: 14, fill: p.length > 1 ? RED : "#fbf8f1", "fill-opacity": p.length > 1 ? 0.2 : 1, stroke: p.length > 1 ? RED : INK, "stroke-width": 6 }, g); i += p.length; }); }); return g; }); W.forEach((w, r) => w.split("").forEach((c, i) => tx(M, LX(i), LY(r) + 24, c, "lg bare")));
const Q = grp("quiz-0.2"); range(10).forEach((i) => chip(Q, 190 + (i % 5) * 185, 420 + Math.floor(i / 5) * 170, 150, i ? "" : "✓", { fill: i ? "#fbf8f1" : RED, cls: "on" }));
lesson((t) => {
  nb.forEach((e, i) => e.setAttribute("width", Math.max(6, 1500 * np[i]) * go(at("ask:guess") - 0.5 + i * 0.25, 0.7))); 
  cw.forEach((r, i) => r.forEach((c, j) => { c.g.style.opacity = go(at("corpus") + 0.1 + i * 0.35 + j * 0.1, 0.3); const hot = j === 1 && t > at(i === 2 ? "count:dog" : "count:cat") && t < at("pair"); c.r.setAttribute("stroke", hot ? RED : INK); c.r.setAttribute("stroke-width", hot ? 10 : 5); }));
  const ch = go("chain:multiply") * (1 - go("zero-0.2")); el.forEach((e, i) => { const on = i === 0 || i === 2; e.l.setAttribute("stroke", on && ch > 0.5 ? RED : INK); e.l.setAttribute("stroke-width", on ? 7 + 6 * ch : 7); }); nd.forEach(([k, c]) => { const on = ["the", "cat", "sat"].includes(k); c.r.setAttribute("stroke", on && ch > 0.5 ? RED : INK); });
  pb([0.5, 0.25, 0.125].map((p, i) => 920 * p * go(at("perp") + 0.1 + i * 0.4, 0.6)));
  const ts = [at("merge:glue"), at("merge:again"), at("merge:again#2"), at("merge:common")]; layers.forEach((g, k) => { g.style.opacity = (k ? go(ts[k - 1], 0.4) : 1) * (k < 4 ? 1 - go(ts[k], 0.4) : 1); });
});
''')

# ---------------------------------------------------------------- 21.2
p21("21.2-word-embeddings", "Word embeddings", "ask:nothing-0.3",
 d(330,"say","the numbers mean nothing","ask:nothing","place-0.3") + d(330,"say","an embedding: a place in space","place","rule-0.3") + d(330,"say","words get their place from their company","rule","train-0.3") + d(330,"say",BLUE("together: pull") + "<br>" + RED("not together: push"),"train","near-0.3") + d(330,"say","close = used in the same way","near","angle-0.3")
 + d(330,"say","dot product","angle","dir-0.3") + d(470,"mid","small angle: alike","angle:small","dir-0.3") + d(560,"mid","right angle: nothing in common","angle:right","dir-0.3")
 + d(330,"say",RED("the same step"),"dir","sum-0.3") + d(330,"say","king − man + woman","sum","care-0.3") + d(450,"say","≈ " + RED("queen"),"sum:queen","care-0.3") + d(330,"say","it learns our habits too","care","deep-0.3") + d(330,"say","hundreds of directions","deep","quiz-0.4"),
 [(380,"say","Paris − France + Japan")], [(650,"eq",RED("Tokyo"),"answer")],
 "Give every word a place, and meaning becomes geometry", "21.3 Attention", r'''
const L0 = grp(0.1, "place-0.3"); [["cat", 5], ["car", 6], ["blue", 7], ["run", 8], ["dog", 9]].forEach(([w, n], i) => { const hot = n === 5 || n === 9; tx(L0, 330, 230 + i * 160, n, "lg " + (hot ? "red" : "q")); add("path", { d: arrow(420, 205 + i * 160, 560, 205 + i * 160, 9), fill: hot ? RED : "#9a968c" }, L0); tx(L0, 610, 230 + i * 160, w, "lg", null, null, "start"); });
// Words that find their place.
const words = [["cat", -2.6, 2.1], ["dog", -1.9, 1.3], ["horse", -2.8, 0.9], ["cow", -3.2, 1.7], ["car", 2.2, 0.5], ["bus", 3.0, -0.75], ["truck", 1.8, -0.9], ["bike", 2.8, 1.3], ["apple", -0.7, -2.9], ["bread", 0.7, -2.5], ["soup", -0.5, -1.9]], W = world(4.2), st = [[0.2, 0.9], [1.9, -1.5], [-1.8, -1.1], [1.2, 1.9], [-1.0, 0.4], [-2.0, 1.6], [0.6, -0.8], [-0.7, -2.0], [2.1, 0.5], [-0.6, 1.8], [1.0, -2.0]], wd = words.map(([w], i) => { const g = add("g", {}, W.c), o = dot(g, 0, 0, 13, i < 4 ? RED : i < 8 ? BLUE : GOLD), t = tx(g, 0, 0, w, "sm"); return { o, t }; });
const near = [[-2.55, 1.65, "animals", "red", "near:animals", 160, 160], [2.45, 0.2, "vehicles", "blue", "near:vehicles", 170, 215]].map(([x, y, s, c, i, rx, ry]) => { const g = grp(i, "angle-0.3", W.c); add("ellipse", { cx: W.X(x), cy: W.Y(y), rx, ry, fill: "none", stroke: c === "red" ? RED : BLUE, "stroke-width": 7, "stroke-dasharray": "16 12" }, g); tx(g, W.X(x) + (c === "red" ? 30 : 0), W.Y(y) - ry - 25, s, c); });
const ru = grp("rule-0.1", "train-0.3"); [["feed the", "cat"], ["feed the", "dog"], ["the", "cat", "is hungry"], ["the", "dog", "is hungry"]].forEach((r, i) => { const y = 260 + i * 170, mid = r[1]; tx(ru, 480, y + 17, r[0], "", null, null, "end"); chip(ru, 600, y, 170, mid, { stroke: i % 2 ? BLUE : RED }); if (r[2]) tx(ru, 710, y + 17, r[2], "", null, null, "start"); });
// Angles between words.
const G = grp("angle-0.1", "dir-0.3"), GP = plane({ x: [-1, 5], y: [-1, 5], parent: G }), ga = [[4.2, 1.1, "cat", RED], [3.9, 2.0, "dog", BLUE], [-0.25 * 3.9, 3.9, "car", INK]].map(([x, y, s, c], i) => { const e = add("path", { fill: c }, G), t = tx(G, GP.X(x) + (i === 2 ? 70 : 25), GP.Y(y) + (i === 0 ? 45 : -15), s); return { x, y, e, t }; }), a1 = stroke(G, GOLD, 9), a2 = stroke(G, GOLD, 9);
// Man, woman, king, queen.
const K = grp("dir-0.1", "care-0.3"), KP = plane({ x: [0, 6], y: [0, 6], parent: K }), V = { man: [1.2, 1.2], woman: [2.0, 2.9], king: [3.6, 1.8], queen: [4.5, 3.6] }, kd = Object.entries(V).map(([w, [x, y]]) => { const g = add("g", {}, K); dot(g, KP.X(x), KP.Y(y), 18, INK); tx(g, KP.X(x), KP.Y(y) + (y > 2 ? -40 : 70), w); return g; }), s1 = add("path", { fill: RED }, K), s2 = add("path", { fill: RED }, K), s3 = add("path", { fill: BLUE }, K), land = add("circle", { r: 34, fill: "none", stroke: RED, "stroke-width": 8, "data-in": "sum:land" }, K); set(land, { cx: KP.X(4.4), cy: KP.Y(3.5) });
const pv = (e, a, b, s, o = 1) => set(e, { d: s > 0.02 ? KP.vec(a[0], a[1], lerp(a[0], b[0], s), lerp(a[1], b[1], s), 13) : "", o });
const H = grp("care-0.1", "deep-0.3"); [["he", 250, 330], ["doctor", 420, 400], ["she", 800, 700], ["nurse", 640, 790]].forEach(([s, x, y]) => { dot(H, x, y, 18, INK); tx(H, x, y + (s.length > 4 ? 72 : -38), s, "lg"); }); [[250, 330, 420, 400], [800, 700, 640, 790]].forEach(([a, b, c, e]) => add("line", { x1: a, y1: b, x2: c, y2: e, stroke: RED, "stroke-width": 8, "stroke-dasharray": "14 12", "data-in": "care:doctor" }, H));
const D = grp("deep-0.1", "quiz-0.4"), u = rnd(12); ["cat", "dog", "car", "bus", "king", "queen"].forEach((w, i) => { tx(D, 230, 265 + i * 115, w, "", null, null, "end"); range(18).forEach((j) => { const v = u() * 2 - 1; add("rect", { x: 260 + j * 40, y: 200 + i * 115, width: 36, height: 90, rx: 4, fill: v > 0 ? RED : BLUE, "fill-opacity": (0.1 + 0.8 * Math.abs(v)).toFixed(2) }, D); }); tx(D, 1005, 265 + i * 115, "…"); }); tx(D, 620, 940, "hundreds of numbers a word", "q");
const Q = grp("quiz-0.2"), QP = plane({ x: [0, 6], y: [0, 6], parent: Q }), qv = { France: [1, 1.4], Paris: [1.7, 3.6], Japan: [3.7, 1.9] }; Object.entries(qv).forEach(([w, [x, y]]) => { dot(Q, QP.X(x), QP.Y(y), 18, INK); tx(Q, QP.X(x), QP.Y(y) + (w === "Paris" ? -40 : 72), w); }); add("path", { d: QP.vec(1, 1.4, 1.7, 3.6, 13), fill: RED }, Q); const qa = add("path", { fill: RED }, Q), qt = tx(Q, QP.X(4.4), QP.Y(4.1) - 45, "Tokyo", "lg red", "answer+0.6");
const arcOf = (e, a, b, r, s) => { const p = range(31).map((i) => { const x = a + (b - a) * s * i / 30; return [GP.X(r * Math.cos(x)), GP.Y(r * Math.sin(x))]; }); e.setAttribute("d", s > 0.02 ? poly(p) : ""); };
lesson((t) => {
  W.g.style.opacity = t < at("rule") ? show("place-0.1", "rule-0.3") : show("train-0.1", "angle-0.3"); const s = go("train:pull", 3.2); words.forEach(([, x, y], i) => { const p = W.to([lerp(st[i][0] * 1.35, x, s), lerp(st[i][1] * 1.35, y, s)]); set(wd[i].o, { cx: p[0], cy: p[1] }); set(wd[i].t, { x: p[0], y: p[1] - 26 }); });
  ga.forEach((g, i) => { const o = go(["angle", "angle:small-0.4", "angle:right-0.4"][i]); set(g.e, { d: GP.vec(0, 0, g.x, g.y, 14), o }); g.t.style.opacity = o; }); const th = ga.map((g) => Math.atan2(g.y, g.x)); arcOf(a1, th[0], th[1], 2.2, go("angle:small")); arcOf(a2, th[0], th[2], 1.3, go("angle:right"));
  const so = t > at("sum") - 0.1; pv(s1, V.man, V.woman, go("dir:man", 0.9), so ? 0.35 : 1); pv(s2, V.king, V.queen, go("dir:king", 0.9), so ? 0.0 : 1); pv(s3, V.king, [V.king[0] + 0.8, V.king[1] + 1.7], go("sum:subtract", 1.8)); kd.forEach((g, i) => { g.style.opacity = go("dir:" + ["man", "woman", "king", "queen"][i] + "-0.2", 0.3); });
  const q = go("answer", 0.9); qa.setAttribute("d", q > 0.02 ? QP.vec(3.7, 1.9, 3.7 + 0.7 * q, 1.9 + 2.2 * q, 13) : "");
});
''')

# ---------------------------------------------------------------- 21.3
p21("21.3-attention", "Attention", "ask:what-0.3",
 d(330,"say","what does “it” mean?","ask:what","look-0.3") + d(330,"say","“it” looks at the other words","look","query-0.3") + d(330,"say",OCHRE("query") + ": the question","query","dot-0.3") + d(560,"say",BLUE("key") + ": what a word offers","key","dot-0.3")
 + d(330,"say",OCHRE("query") + " · " + BLUE("key"),"dot","soft-0.3") + d(330,"say","softmax: scores become shares","soft","value-0.3") + d(330,"say",RED("value") + ": what it hands over","value","table-0.3") + d(620,"say","add them by their shares","mix:add","table-0.3")
 + d(330,"say","a soft lookup","table","form-0.3") + d(330,"eq","softmax<span style='font-size:.8em'>(" + frac("<i>QK</i>" + T,"√<i>d</i>") + ")</span><i>V</i>","form","learn-0.3","font-size:78px") + d(330,"say","three learned matrices","learn","quiz-0.4"),
 [(380,"say","all scores equal")], [(650,"say","the average of the values","answer")],
 "Ask with a query, match with the keys, take the values", "21.4 Why divide by the square root of d", r'''
const S = grp(0.1, "query-0.3"), txt = [["The", "animal", "did", "not", "cross"], ["the", "street", "because"], ["it", "was", "tired"]], pos = {}; txt.forEach((l, r) => { let x = 95; l.forEach((w) => { const e = tx(S, x, 270 + r * 230, w, "lg " + (w === "it" ? "red" : ""), null, null, "start"), wd = [...w].reduce((s, c) => s + ("ilt".includes(c) ? 26 : "mw".includes(c) ? 62 : 41), 0); pos[w] = [x + wd / 2, 270 + r * 230]; x += wd + 34; }); });
const la = [["animal", 1], ["street", 0.5], ["tired", 0.6]].map(([w, k]) => add("path", { d: `M${pos.it[0]} ${pos.it[1] - 75}Q${(pos.it[0] + pos[w][0]) / 2 + (w === "tired" ? 0 : -60)} ${(pos.it[1] + pos[w][1]) / 2 - (w === "tired" ? 190 : 60)} ${pos[w][0]} ${pos[w][1] + (w === "tired" ? -75 : 28)}`, fill: "none", stroke: RED, "stroke-width": 9, "stroke-dasharray": "16 12", "data-in": "look:other" }, S));
// Three words, each with a key, a score, a share and a value.
const G = grp("query-0.1", "form-0.3"), X = [250, 560, 870], KY = [[1, 1], [1, -1], [0, 1]], VA = [[2.2, 0.6], [-0.5, 1.6], [0.6, 1.9]], sc = [2, 0, 1], sh = soft(sc), q = [1, 1], U = 95, cy = 330; ["animal", "street", "tired"].forEach((w, i) => chip(G, X[i], 120, 250, w));
X.forEach((x) => add("circle", { cx: x, cy, r: 138, fill: "none", stroke: RULE, "stroke-width": 4 }, G)); const qa = X.map((x) => add("path", { fill: GOLD }, G)), ka = X.map((x, i) => add("path", { fill: BLUE }, G)), st = X.map((x, i) => tx(G, x, 560, sc[i], "lg", "dot:scores" + (i ? "#" + (i + 1) : ""))), bar = barrow(G, X, 170, 720, RED), pt = X.map((x, i) => tx(G, x, 705, "", "", "soft"));
const va = X.map(() => add("path", { fill: RED }, G)), sum = add("path", { fill: INK }, G), stx = tx(G, 0, 0, "it, now", "", "mix:new"), vt = tx(G, 95, 985, "", "sm q"), O = [430, 985], VU = 118;
// The same, as matrices; then where the three matrices come from.
const F = grp("form-0.1", "learn-0.3"); block(F, 95, 300, 100, 330, "#b07a00", "Q"); block(F, 215, 300, 330, 100, BLUE, "Kᵀ"); add("path", { d: arrow(395, 470, 395, 560, 10), fill: INK, "data-in": "form:softmax" }, F); const ft = grp("form:softmax", null, F), fu = rnd(4); range(25).forEach((k) => add("rect", { x: 245 + (k % 5) * 60, y: 590 + Math.floor(k / 5) * 60, width: 56, height: 56, rx: 6, fill: RED, "fill-opacity": (0.1 + 0.8 * fu() ** 2).toFixed(2) }, ft)); tx(ft, 395, 960, "shares", "q"); const fv = grp("form:values", null, F); tx(fv, 600, 760, "×", "lg"); block(fv, 660, 590, 100, 300, RED, "V"); tx(fv, 820, 760, "=", "lg"); block(fv, 880, 590, 100, 300, INK, ""); tx(fv, 930, 960, "new", "q");
const N = grp("learn-0.1", "quiz-0.4"); [["Q", "#b07a00"], ["K", BLUE], ["V", RED]].forEach(([s, c], i) => { const y = 130 + i * 290, g = grp("learn:" + ["queries", "keys", "values"][i], null, N); block(g, 120, y, 130, 230, "#8a8578", "X"); tx(g, 310, y + 135, "×", "lg"); block(g, 370, y + 35, 150, 150, c, "W" + ["q", "k", "v"][i], "on"); tx(g, 590, y + 135, "=", "lg"); block(g, 660, y, 150, 230, c, s); });
const Q = grp("quiz-0.2"), qv = barrow(Q, X, 170, 560, RED); X.forEach((x, i) => tx(Q, x, 640, "⅓", "lg")); 
lesson((t) => {
  const qo = go("query+0.1"), ko = go("key:key"); X.forEach((x, i) => { set(qa[i], { d: arrow(x, cy, x + q[0] * U * 0.9 - (i ? 0 : 9), cy - q[1] * U * 0.9 - (i ? 0 : 9), 12), o: qo }); set(ka[i], { d: arrow(x, cy, x + KY[i][0] * U * 0.9 + (i ? 0 : 9), cy - KY[i][1] * U * 0.9 + (i ? 0 : 9), 12), o: ko }); });
  const hard = go("table:one") * (1 - go("table:soft", 0.8)), s0 = go("soft:shares", 0.9), p = sh.map((v, i) => lerp(v, i ? 0 : 1, hard)); bar(p.map((v) => 130 * v / 0.67 * s0 * (hard > 0 ? 0.67 / Math.max(0.67, hard) : 1))); pt.forEach((e, i) => { set(e, { text: Math.round(p[i] * 100 - (i === 2 && hard === 0 ? 0.1 : 0)) + "%", y: 780 }); });
  const mv = go("mix:share", 1.2), fo = 1 - go("table") * 0; let a = O; X.forEach((x, i) => { const k = lerp(0.62, p[i], mv), full = [VA[i][0] * VU * k, -VA[i][1] * VU * k], home = [x - VA[i][0] * VU * 0.31, 955], s = [lerp(home[0], a[0], mv), lerp(home[1], a[1], mv)]; set(va[i], { d: arrow(s[0], s[1], s[0] + full[0], s[1] + full[1], 12), o: go("value:value") }); a = [a[0] + VA[i][0] * VU * p[i], a[1] - VA[i][1] * VU * p[i]]; });
  set(sum, { d: arrow(O[0], O[1], a[0], a[1], 16), o: go("mix:new") }); set(stx, { x: a[0] + 110, y: a[1] + 15 });
  qv([180, 180, 180]);
});
''')

# ---------------------------------------------------------------- 21.4
p21("21.4-why-divide-by-square-root-of-d", small("Why divide by the square root of <i>d</i>", 118), "sum-0.3",
 d(330,"say","a sum with " + "<i>d</i>" + " terms","sum","walk-0.3") + d(330,"say","the score is a random walk","walk","hist-0.3") + d(560,"say",RED("spread = √<i>d</i>"),"grow:spread","hist-0.3")
 + d(330,"say","<i>d</i> = <span id='dd'></span>","hist","soft-0.3") + d(450,"eq",RED("spread <span id='sd'></span>"),"hist","soft-0.3") + d(330,"say","small scores: soft shares","soft","hard-0.3") + d(330,"say","big scores: one word takes all","hard","fix-0.3") + d(600,"say",RED("no change, no learning"),"flat","fix-0.3")
 + d(330,"eq",frac("<i>q</i> · <i>k</i>","√<i>d</i>"),"fix","quiz-0.4") + d(620,"say",RED("spread 1, for any size"),"fix:spread","quiz-0.4"),
 [(380,"eq","<i>d</i> = 256")], [(660,"big","16","answer")],
 "Keep the scores small, so that softmax can still learn", "21.5 Multi-head attention and masking", r'''
const F = grp(0.1, "sum-0.3"), ff = (x, y, s, c = "xl") => ital(tx(F, x, y, s, c)); tx(F, 210, 575, "softmax", "lg"); tx(F, 395, 590, "(", "xl"); ff(560, 500, "QKᵀ", "lg"); add("line", { x1: 450, x2: 680, y1: 545, y2: 545, stroke: INK, "stroke-width": 6 }, F); const root = grp(null, null, F); tx(root, 545, 645, "√", "lg red"); ital(tx(root, 600, 645, "d", "lg red")); add("circle", { cx: 570, cy: 615, r: 85, fill: "none", stroke: RED, "stroke-width": 8, "data-in": "ask:small" }, F); tx(F, 740, 590, ")", "xl"); ff(840, 575, "V", "lg");
// Many random walks and the square root around them.
const u = rnd(77), n01 = () => Math.sqrt(-2 * Math.log(u())) * Math.cos(2 * Math.PI * u()), D = 64, walks = range(34).map(() => { let s = 0; return [0, ...range(D).map(() => (s += n01() * n01()))]; }), G = grp("sum-0.1", "hist-0.3"), P = plane({ x: [0, D], y: [-20, 20], step: [16, 5], parent: G }), one = walks.findIndex((w) => Math.abs(w[64]) > 9 && Math.abs(w[64]) < 13), wl = walks.map((w, i) => stroke(G, i === one ? RED : "#8a8578", i === one ? 9 : 3)), env = [1, -1].map((s) => stroke(G, RED, 9, { d: P.path((x) => s * Math.sqrt(x), 0, D) })); tx(G, 1015, 990, "number of terms", "sm q", null, null, "end"); tx(G, 110, 125, "score", "sm q", null, null, "start"); const ms = [[16, 4], [64, 8]].map(([x, y], i) => { const g = grp(i ? "grow:four+0.6" : "grow:four", "hist-0.3", G); add("line", { x1: P.X(x) - (i ? 5 : 0), x2: P.X(x) - (i ? 5 : 0), y1: P.Y(-y), y2: P.Y(y), stroke: BLUE, "stroke-width": 10 }, g); tx(g, P.X(x) - (i ? 45 : 0), P.Y(-y) + 62, i ? "8" : "4", "lg blue"); });
// Scores of random pairs of vectors, for three sizes.
const H = grp("hist-0.1", "soft-0.3"), sizes = [4, 16, 64], samp = sizes.map((d) => range(1500).map(() => { let s = 0; for (let k = 0; k < d; k++) s += n01() * n01(); return s; })), HX = (v) => 560 + v * 19, bins = 49, cnt = samp.map((a) => { const c = Array(bins).fill(0); a.forEach((v) => { const b = Math.round(v) + 24; if (b >= 0 && b < bins) c[b]++; }); return c; }), hb = barrow(H, range(bins).map((b) => HX(b - 24)), 17, 850, BLUE); add("line", { x1: 95, x2: 1025, y1: 850, y2: 850, stroke: INK, "stroke-width": 5 }, H); [-20, -10, 0, 10, 20].forEach((v) => tx(H, HX(v), 925, fix(v), "sm q")); const br = add("path", { fill: "none", stroke: RED, "stroke-width": 9 }, H);
// Five words and their shares.
const B = grp("soft-0.1", "fix-0.3"), sc = [0.4, 1.3, -0.5, 0.6, -1], BX = range(5).map((i) => 170 + i * 195), sb = barrow(B, BX, 130, 880, RED), sl = BX.map((x) => tx(B, x, 980, "", "")), ar = add("path", { fill: BLUE }, B); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, B); tx(B, 560, 1040, "scores", "sm q");
// After the division, every size has the same bell.
const N = grp("fix-0.1", "quiz-0.4"), nb = sizes.map((d, i) => ({ s: Math.sqrt(d), p: stroke(N, [BLUE, GOLD, RED][i], 10), t: tx(N, 0, 0, "d = " + d, ["blue", "shade", "red"][i], null, "fix:spread-0.3") })); add("line", { x1: 95, x2: 1025, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, N);
const Q = grp("quiz-0.2"); cells(Q, 240, 230, 40, 16, 16, () => ({ "fill-opacity": 0.55 })); tx(Q, 560, 960, "256 numbers", "q");
lesson((t) => {
  const k = line("sum:term", at("walk.end") - at("sum:term")); wl.forEach((e, i) => { const w = i === one ? k : line("walk", 2.6), n = Math.max(1, Math.round(D * w)); set(e, { d: poly(walks[i].slice(0, n + 1).map((v, x) => [P.X(x), P.Y(v)])), o: i === one ? (t > at("sum:term") ? 1 : 0) : t > at("walk") ? 0.55 : 0 }); }); env.forEach((e) => { e.style.opacity = go("grow:spread"); });
  const a = go("hist:sixteen", 0.8), b = go("hist:sixty", 0.8), h = range(bins).map((j) => 1.35 * lerp(lerp(cnt[0][j], cnt[1][j], a), cnt[2][j], b)); hb(h); const sd = lerp(lerp(2, 4, a), 8, b); br.setAttribute("d", `M${HX(-sd)} 880v-24M${HX(-sd)} 868H${HX(sd)}M${HX(sd)} 880v-24`); $("dd").textContent = b > 0.5 ? 64 : a > 0.5 ? 16 : 4; $("sd").textContent = b > 0.5 ? 8 : a > 0.5 ? 4 : 2;
  const m = track(1, ["hard:eight", 1.6, 8]), w = t > at("flat:little") && t < at("fix") ? 0.35 * Math.sin((t - at("flat:little")) * 4) : 0, s = sc.map((v, i) => v * m + (i === 3 ? w : 0)); sb(soft(s).map((p) => 760 * p)); sl.forEach((e, i) => set(e, { text: fix(s[i], 1), class: i === 3 && t > at("flat:change") ? "blue" : "" }));
  const f = go("fix:divide", 1.6); nb.forEach(({ s, p, t: tt }, i) => { const v = lerp(s, 1, f); const hgt = 560 * (1 / v) ** 0.55; p.setAttribute("d", poly(range(161).map((j) => { const x = -8 + j / 10; return [560 + x * 58, 900 - hgt * Math.exp(-((x / v) ** 2) / 2)]; }))); set(tt, { x: 560 + 58 * v * 0.9 + 100, y: 900 - hgt * 0.72 }); });
});
''')

# ---------------------------------------------------------------- 21.5
p21("21.5-multi-head-attention-and-masking", small("Multi-head attention and masking", 118), "one-0.3",
 d(330,"say","one set of shares blurs the answers","one","heads-0.3") + d(330,"say","several heads","heads","real-0.3") + d(450,"say",RED("one for who") ,"heads:who","real-0.3") + d(540,"say",BLUE("one for what"),"heads:what","real-0.3") + d(630,"say",OCHRE("one for whom"),"heads:whom","real-0.3")
 + d(330,"say","nobody tells a head what to do","real","split-0.3") + d(330,"say","512 = 8 × 64","split","write-0.3") + d(470,"say","each head in its own part","split:head","write-0.3") + d(660,"say","join, then mix","join","write-0.3")
 + d(330,"say","it must not see the next word","write","table-0.3") + d(330,"say","rows look at columns","table","mask-0.3") + d(330,"say","close the future","mask","inf-0.3") + d(330,"say","score −∞ gives share 0","inf","quiz-0.4") + d(560,"say","the rest adds up to 1","inf:rest","quiz-0.4"),
 [(380,"say","4 tokens: how many cells are open?")], [(660,"big","10","answer")],
 "Many heads look for many things, and the mask hides the future", "21.6 Position encodings", r'''
const S = grp(0.1, "real-0.3"), w = ["She", "gave", "the", "dog", "a", "bone"], ww = [125, 145, 110, 125, 70, 145]; let x = 95; const c = w.map((s, i) => { const k = chip(S, x + ww[i] / 2, 640, ww[i], s); x += ww[i] + 42; return k; }); c[1].r.setAttribute("stroke-width", 9);
const lk = [[0, 200, RED, "who", "who"], [5, 430, BLUE, "what", "what"], [3, 230, GOLD, "whom", "whom"]].map(([i, h, col, s, m]) => { const q = arc(S, c[1].x, c[i].x, 585, h * 1.3, "#8a8578", 6), e = arc(S, c[1].x, c[i].x, 585, h * 1.3, col, 12), t = tx(S, (c[1].x + c[i].x) / 2, 585 - h * 0.975 - 25, s, col === RED ? "red" : col === BLUE ? "blue" : "shade"); q.setAttribute("stroke-dasharray", "12 14"); return { q, e, t, m }; });
const b1 = barrow(S, c.map((k) => k.x), 70, 930, "#8a8578"), base = add("line", { x1: 95, x2: 1025, y1: 930, y2: 930, stroke: INK, "stroke-width": 5, "data-in": "one", "data-out": "heads-0.2" }, S);
// Three heads as small tables.
const T = grp("real-0.1", "split-0.3"), u = rnd(5); [["grammar", (i, j) => [[1, 0], [1, 3], [1, 5], [3, 2], [5, 4], [2, 3], [4, 5], [0, 1]].some(([a, b]) => a === i && b === j) ? 0.95 : 0.1, 95, 130, "real:grammar"], ["the word before", (i, j) => (j === i - 1 || (!i && !j) ? 0.95 : 0.1), 605, 130, "real:before"], ["?", () => 0.1 + 0.6 * u(), 350, 580, "real:hard"]].forEach(([s, f, x0, y0, m], k) => { cells(T, x0, y0, 60, 6, 6, (i, j) => ({ fill: [RED, BLUE, GOLD][k], "fill-opacity": f(i, j) })); tx(T, x0 + 180, y0 + 415, s, "", m); });
// A vector in eight parts.
const V = grp("split-0.1", "write-0.3"), cs = range(8).map((i) => blend(RED, BLUE, i / 7)), tops = cs.map((k) => add("rect", { y: 130, height: 90, width: 109, fill: k }, V)), bot = cs.map((k) => add("rect", { height: 60, width: 109, fill: k }, V)), n5 = tx(V, 560, 105, "512 numbers", "q"), hd = range(8).map((i) => { const g = add("g", {}, V); add("path", { d: arrow(149 + i * 117.4, 240, 149 + i * 117.4, 335, 9), fill: INK }, g); cells(g, 107 + i * 117.4, 350, 28, 3, 3, () => ({ fill: cs[i], "fill-opacity": 0.2 + 0.8 * u() })); return g; }), h8 = tx(V, 560, 500, "8 heads, 64 numbers each", "q", "split:head"); const mx1 = grp("join:mix", null, V); add("path", { d: arrow(560, 700, 560, 790, 12), fill: INK }, mx1); tx(mx1, 610, 765, "× W", "", null, null, "start"); add("rect", { x: 95, y: 810, width: 930, height: 90, fill: "#7a4d70" }, mx1); tx(mx1, 560, 975, "512 numbers", "q");
// Guess the next word.
const N = grp("write-0.1", "table-0.3"); ["The", "cat", "sat"].forEach((s, i) => chip(N, 190 + i * 210, 540, 170, s)); add("rect", { x: 755, y: 498, width: 260, height: 84, rx: 12, fill: INK }, N); tx(N, 885, 557, "next word", "sm on"); const eye = arc(N, 610, 885, 480, 190, RED, 9); add("path", { d: "M700 285L800 385M800 285L700 385", stroke: RED, "stroke-width": 14, "stroke-linecap": "round", "data-in": "write:not" }, N);
// The table and its mask.
const M = grp("table-0.1", "quiz-0.4"), W5 = ["The", "cat", "sat", "down", "too"], sh = [[1], [0.4, 0.6], [0.1, 0.6, 0.3], [0.1, 0.3, 0.4, 0.2], [0.1, 0.2, 0.3, 0.2, 0.2]], s5 = 148; W5.forEach((s, i) => { tx(M, 255, 260 + (i + 0.5) * s5 + 17, s, "", "table:row", null, "end"); tx(M, 280 + (i + 0.5) * s5, 230, s, "", "table:column"); }); const ce = cells(M, 280, 260, s5, 5, 5), ct = range(5).map((i) => range(5).map((j) => tx(M, 280 + (j + 0.5) * s5, 260 + (i + 0.5) * s5 + 20, "", "bare")));
const Q = grp("quiz-0.2"), qc = cells(Q, 220, 200, 170, 4, 4), qt = range(4).map((i) => range(i + 1).map((j) => tx(Q, 220 + (j + 0.5) * 170, 200 + (i + 0.5) * 170 + 26, i * (i + 1) / 2 + j + 1, "lg on")));
lesson((t) => {
  lk.forEach((l) => { const o = go("heads:" + l.m); l.e.style.opacity = o; l.q.style.opacity = go("ask:" + (l.m === "whom" ? "whom" : l.m)) * (1 - o); l.t.style.opacity = go("ask:" + l.m); }); b1([0.3, 0.02, 0.02, 0.3, 0.02, 0.3].map((v) => 480 * v * go("one+0.3", 0.9)), 1 - go("heads-0.2"));
  const a = go("split:split", 0.8), j = go("join:side", 1); tops.forEach((e, i) => { set(e, { x: lerp(95 + i * 116.25, 95 + i * 117.4, a), width: lerp(117, 108, a) }); }); hd.forEach((g, i) => { g.style.opacity = go(at("split:head") + i * 0.08); }); bot.forEach((e, i) => set(e, { x: lerp(95 + i * 117.4, 95 + i * 116.25, j), width: lerp(108, 117, j), y: lerp(540, 620, j), o: go(at("split:head") + 0.6 + i * 0.08) }));
  const m = go("mask:close", 1.4), inf = go("inf:infinity"), z = go("inf:zero"); ce.forEach((r, i) => r.forEach((e, k) => { const cl = k > i ? clamp(m * 2 - (4 - k) / 4) : 0; e.setAttribute("fill", cl > 0 ? blend(BLUE, INK, cl) : BLUE); e.setAttribute("fill-opacity", k > i ? 0.35 + 0.65 * cl : z > 0.5 ? 0.15 + 0.85 * sh[i][k] : 0.35); set(ct[i][k], { text: k > i ? (z > 0.5 ? "0" : "−∞") : fix(sh[i][k], sh[i][k] === 1 ? 0 : 1), class: k > i ? "on" : sh[i][k] > 0.5 ? "on" : "bare", o: k > i ? inf * Math.abs(1 - 2 * z) : z }); }));
  qc.forEach((r, i) => r.forEach((e, k) => { const n = i * (i + 1) / 2 + k, o = k <= i ? go(at("answer") + 0.1 + n * 0.16, 0.25) : 0; set(e, { fill: k > i ? blend("#8a8578", INK, go("answer", 0.4)) : blend("#8a8578", RED, o) }); if (k <= i) qt[i][k].style.opacity = o; }));
});
''')

# ---------------------------------------------------------------- 21.6
p21("21.6-position-encodings", "Position encodings", "ask:bites#2-0.2",
 d(330,"say","shuffle the words: the same scores","blind","num-0.3") + d(330,"say","adding the position drowns the word","num","clock-0.3") + d(330,"say","hands of different speeds","clock","wave-0.3") + d(330,"say","one column marks one position","wave","rope-0.3")
 + d(330,"say","RoPE: turn the vector","rope","pair-0.3") + d(330,"say",RED("query at <span id='pq'></span>") + "<br>" + BLUE("key at <span id='pk'></span>"),"pair","many-0.3") + d(580,"say",OCHRE("the angle does not change"),"shift:change","many-0.3") + d(330,"say","each pair turns at its own speed","many","quiz-0.4"),
 [(380,"say","3 and 7, or 103 and 107?")], [(650,"say",RED("the same: 4 steps apart"),"answer")],
 "Attention is blind to order, so turn position into part of the vectors", "21.7 The whole transformer block", r'''
const A = grp(0.1, "blind-0.3"); [["Dog", "bites", "man"], ["Man", "bites", "dog"]].forEach((r, i) => r.forEach((w, j) => { const m = ["dog", "bites", "man"], g = grp("ask:" + w.toLowerCase() + (i ? "#2" : ""), null, A); chip(g, 230 + j * 330, 330 + i * 420, 240, w, { stroke: w.toLowerCase() === "dog" ? RED : w.toLowerCase() === "man" ? BLUE : INK }); })); const X = grp("ask:three", null, A); [[230, 890, RED], [560, 560, "#8a8578"], [890, 230, BLUE]].forEach(([a, b, c]) => add("line", { x1: a, y1: 390, x2: b, y2: 690, stroke: c, "stroke-width": 7, "stroke-dasharray": "14 12" }, X));
// Three words that change places while the scores between them stay.
const B = grp("blind-0.1", "num-0.3"), P0 = [[230, 260], [890, 260], [560, 830]], nm = ["dog", "bites", "man"], pr = [[0, 1, "2.1"], [1, 2, "1.4"], [0, 2, "0.3"]].map(([a, b, s]) => ({ a, b, l: add("line", { stroke: INK, "stroke-width": 7 }, B), r: add("circle", { r: 58, fill: PAPER }, B), t: tx(B, 0, 0, s, "lg red") })), bc = nm.map((w) => chip(B, 0, 0, 220, w));
// A word vector under a position number.
const N = grp("num-0.1", "clock-0.3"), hv = [60, 110, 40, 90, 130, 55, 100, 70], NX = range(8).map((i) => 160 + i * 114), nb = barrow(N, NX, 80, 930, BLUE), np = NX.map((x) => add("rect", { x: x - 40, width: 80, fill: RED, rx: 5 }, N)), nt = tx(N, 560, 0, "", "lg red"); add("line", { x1: 95, x2: 1025, y1: 930, y2: 930, stroke: INK, "stroke-width": 5 }, N); tx(N, 560, 1000, "the word", "blue");
// A clock with hands of three speeds.
const C = grp("clock-0.1", "wave-0.3"); add("circle", { cx: 560, cy: 500, r: 390, fill: "#fbf8f1", stroke: INK, "stroke-width": 8 }, C); range(12).forEach((i) => { const a = i * 30 * R; add("line", { x1: 560 + 345 * Math.sin(a), y1: 500 - 345 * Math.cos(a), x2: 560 + 375 * Math.sin(a), y2: 500 - 375 * Math.cos(a), stroke: INK, "stroke-width": 7 }, C); }); const hs = [[340, RED, 10, 1], [270, BLUE, 16, 1 / 4], [180, GOLD, 24, 1 / 16]].map(([l, c, w, v]) => ({ l, v, e: add("line", { x1: 560, y1: 500, stroke: c, "stroke-width": w, "stroke-linecap": "round" }, C) })); dot(C, 560, 500, 20, INK); const cp = tx(C, 560, 985, "", "q");
// Waves as a table of colours.
const W = grp("wave-0.1", "rope-0.3"), nR = 10, nC = 24, fr = (r) => 1.6 / 1.75 ** r, sv = (r, c) => Math.sin(c * fr(r)); range(nR).forEach((r) => range(nC).forEach((c) => { const v = sv(r, c); add("rect", { x: 95 + c * 38.75 + 1, y: 150 + r * 72 + 1, width: 36.75, height: 70, rx: 4, fill: v > 0 ? RED : BLUE, "fill-opacity": (0.06 + 0.9 * Math.abs(v)).toFixed(2) }, W); })); tx(W, 560, 1000, "position", "q"); tx(W, 95, 120, "fast waves on top, slow waves below", "sm q", null, null, "start"); const co = add("rect", { y: 140, width: 50, height: 740, rx: 8, fill: "none", stroke: INK, "stroke-width": 9 }, W), cn = tx(W, 0, 905, "", "bare");
// Vectors that turn with their position.
const G = grp("rope-0.1", "many-0.3"), gp = (a, l = 400) => [560 + l * Math.cos(a * R), 540 - l * Math.sin(a * R)]; add("circle", { cx: 560, cy: 540, r: 400, fill: "none", stroke: RULE, "stroke-width": 4 }, G); add("path", { d: "M95 540H1025M560 75V1005", stroke: RULE, "stroke-width": 4 }, G); const R1 = grp(null, "pair-0.2", G), rv = [0, 1, 2].map((k) => ({ e: add("path", { fill: k ? RED : "#8a8578" }, R1), t: tx(R1, 0, 0, k ? "position " + k : "start") })), ra = stroke(R1, GOLD, 9);
const R2 = grp("pair-0.1", null, G), qa = add("path", { fill: RED }, R2), ka = add("path", { fill: BLUE }, R2), sec = add("path", { fill: GOLD, "fill-opacity": 0.35, stroke: GOLD, "stroke-width": 7 }, R2), qt = tx(R2, 0, 0, "query", "red"), kt = tx(R2, 0, 0, "key", "blue"), at0 = tx(R2, 0, 0, "", "shade");
const Y = grp("many-0.1", "quiz-0.4"), sp = [40, 15, 5, 1.5], my = sp.map((v, i) => { const x = 320 + (i % 2) * 480, y = 290 + Math.floor(i / 2) * 460; add("circle", { cx: x, cy: y, r: 185, fill: "none", stroke: RULE, "stroke-width": 5 }, Y); tx(Y, x, y + 235, i === 0 ? "fast" : i === 3 ? "slow" : "", "q"); return { x, y, v, a: add("path", { fill: RED }, Y) }; });
const Z = grp("quiz-0.2"); [[3, 7, 330], [103, 107, 700]].forEach(([a, b, y]) => { const S = (v) => 160 + (v - a + 1) * 133; add("line", { x1: 110, x2: 1010, y1: y, y2: y, stroke: INK, "stroke-width": 5 }, Z); range(7).forEach((i) => add("line", { x1: S(a - 1 + i), x2: S(a - 1 + i), y1: y - 14, y2: y + 14, stroke: INK, "stroke-width": 5 }, Z)); [a, b].forEach((v, i) => { dot(Z, S(v), y, 22, i ? BLUE : RED); tx(Z, S(v), y + 85, v, "lg"); }); const g = grp("answer", null, Z); arc(g, S(a), S(b), y - 35, 120, GOLD, 9); tx(g, (S(a) + S(b)) / 2, y - 150, "4 steps", "shade"); });
lesson((t) => {
  const s = go("blind:shuffle", 1.4), pos = [0, 1, 2].map((i) => { const a = P0[i], b = P0[(i + 1) % 3]; return [lerp(a[0], b[0], s), lerp(a[1], b[1], s)]; }); pr.forEach((p) => { const [x1, y1] = pos[p.a], [x2, y2] = pos[p.b], mx = (x1 + x2) / 2, my = (y1 + y2) / 2; set(p.l, { x1, y1, x2, y2 }); set(p.r, { cx: mx, cy: my }); set(p.t, { x: mx, y: my + 25 }); }); bc.forEach((c, i) => c.g.setAttribute("transform", `translate(${pos[i][0]} ${pos[i][1]})`));
  nb(hv); const n = track(0, ["num:one", 0.3, 5], ["num:two", 0.3, 10], ["num:three", 0.3, 15], ["num:thousand", 0.9, 640]); np.forEach((e, i) => set(e, { y: 930 - hv[i] - n, height: Math.max(0, n) })); set(nt, { text: n < 1 ? "" : n > 300 ? "+ 1000" : "+ " + Math.round(n / 5), y: 770 - n });
  const c = Math.max(0, t - at("clock") + 0.3) * 1.6; hs.forEach((h) => { const a = c * h.v * 1.4; set(h.e, { x2: 560 + h.l * Math.sin(a), y2: 500 - h.l * Math.cos(a) }); }); cp.textContent = "position " + Math.floor(c);
  const k = Math.round(track(2, ["wave:read", 0.6, 7], ["wave:column", 0.8, 13], ["wave:mark", 0.8, 19])); set(co, { x: 95 + k * 38.75 - 6 }); set(cn, { x: 95 + k * 38.75 + 19, y: 925, text: k });
  const st = 32, r1 = go("rope:one", 0.8), r2 = go("rope:two", 1.1); rv.forEach((v, i) => { const a = 20 + st * (i === 0 ? 0 : i === 1 ? r1 : r1 + r2), [x, y] = gp(a), o = i === 0 ? 1 : i === 1 ? go("rope:one") : go("rope:two"); set(v.e, { d: arrow(560, 540, x, y, 14), o }); const [lx, ly] = gp(a, 400); set(v.t, { x: lx + (i < 2 ? -20 : 70), y: ly - 30, o: i === 0 ? 1 : i === 1 ? r1 : r2 }); });
  const sh = 10 * go("shift:places", 2.6), pq = 1 + sh, pk = 3 + sh, qd = 0 + 20 * pq, kd = 15 + 20 * pk, [qx, qy] = gp(qd), [kx, ky] = gp(kd); set(qa, { d: arrow(560, 540, qx, qy, 15) }); set(ka, { d: arrow(560, 540, kx, ky, 15) }); const l = (a) => gp(a, 470); set(qt, { x: l(qd)[0], y: l(qd)[1] + 15 }); set(kt, { x: l(kd)[0], y: l(kd)[1] + 15 }); set(sec, { d: poly([[560, 540], ...range(21).map((i) => gp(qd + (kd - qd) * i / 20, 170))], "Z"), o: go("pair:angle") }); $("pq").textContent = Math.round(pq); $("pk").textContent = Math.round(pk);
  my.forEach((m) => { const a = m.v * Math.max(0, t - at("many") + 0.3) * 1.5 + 20; m.a.setAttribute("d", arrow(m.x, m.y, m.x + 180 * Math.cos(a * R), m.y - 180 * Math.sin(a * R), 13)); });
});
''')

# ---------------------------------------------------------------- 21.7
p21("21.7-the-transformer-block", small("The whole transformer block, shape by shape", 104), "input-0.3",
 d(330,"say","5 tokens, 512 numbers each","input","att-0.3") + d(540,"eq","5 × 512","input:table","att-0.3") + d(330,"say",RED("attention: words talk"),"att","add-0.3") + d(330,"say","add, do not replace","add","path-0.3") + d(330,"say","the residual path","path","norm-0.3") + d(330,"say",OCHRE("layer norm: back to a normal size"),"norm","ff-0.3")
 + d(330,"say",BLUE("feed forward: each word alone"),"ff","add2-0.3") + d(540,"say","512 → 2048 → 512","ff:stretch","add2-0.3") + d(330,"eq","still 5 × 512","add2","params-0.3") + d(520,"say","the next block fits on top","add2:next","params-0.3")
 + d(200,"say","count the parameters","params","out-0.3") + d(330,"say",RED("4 × 512 × 512<br>≈ 1 million"),"params:four","out-0.3") + d(560,"say",BLUE("2 × 512 × 2048<br>≈ 2 million"),"params:two","out-0.3") + d(330,"say","a score for every word","out","quiz-0.4") + d(480,"say","softmax: the next word","out:softmax","quiz-0.4"),
 [(380,"eq","10 × 768 goes in")], [(650,"eq",RED("10 × 768"),"answer")],
 "Attention mixes the words, feed forward works on each one", "21.8 Sampling", r'''
// One block, drawn from bottom to top; the parts light up one by one.
const block1 = (g) => { const p = {}, part = (n) => (p[n] = add("g", {}, g)), wire = (n, dd, w = 8, col = INK) => stroke(p[n], col, w, { d: dd }), plus = (n, y) => { dot(p[n], 190, y, 38, "#fbf8f1", { stroke: INK, "stroke-width": 7 }); wire(n, `M170 ${y}H210M190 ${y - 20}V${y + 20}`); }, X5 = range(5).map((i) => 440 + i * 100);
  part("trunk"); wire("trunk", "M190 1005V75", 12); part("norm"); part("att"); part("ff"); part("add"); part("add2");
  wire("att", "M190 895H640V850M640 800V780M640 595V545H232"); wire("ff", "M190 505H640V480M640 430V410M640 215V165H232");
  [800, 430].forEach((y) => { add("rect", { x: 480, y, width: 320, height: 50, rx: 25, fill: GOLD }, p.norm); tx(p.norm, 640, y + 38, "norm", "sm bare"); });
  add("rect", { x: 340, y: 595, width: 600, height: 185, rx: 16, fill: "#fbf8f1", stroke: RED, "stroke-width": 8 }, p.att); X5.forEach((a) => X5.forEach((b) => add("line", { x1: a, y1: 750, x2: b, y2: 625, stroke: RED, "stroke-width": 3, "stroke-opacity": 0.6 }, p.att))); X5.forEach((a) => { dot(p.att, a, 750, 13, RED); dot(p.att, a, 625, 13, RED); });
  add("rect", { x: 340, y: 215, width: 600, height: 195, rx: 16, fill: "#fbf8f1", stroke: BLUE, "stroke-width": 8 }, p.ff); X5.forEach((a) => { add("path", { d: `M${a - 12} 385L${a - 42} 312L${a - 12} 240H${a + 12}L${a + 42} 312L${a + 12} 385Z`, fill: BLUE, "fill-opacity": 0.85 }, p.ff); });
  plus("add", 545); plus("add2", 165); return p; };
const S = grp(null, null), stack = [0, 1, 2].map((i) => { const g = add("g", { transform: `translate(0 ${-930 * i})` }, S); return { g, p: block1(g) }; });
// The table that comes in.
const I = grp("input-0.1", "att-0.3"), u = rnd(8); ["the", "cat", "sat", "on", "it"].forEach((w, r) => { tx(I, 225, 330 + r * 130, w, "", null, null, "end"); range(15).forEach((c) => { const v = u() * 2 - 1; add("rect", { x: 250 + c * 48, y: 262 + r * 130, width: 44, height: 110, rx: 5, fill: v > 0 ? RED : BLUE, "fill-opacity": (0.1 + 0.8 * Math.abs(v)).toFixed(2) }, I); }); tx(I, 1000, 330 + r * 130, "…"); }); tx(I, 610, 215, "512 numbers", "q", "input:vector"); 
// Parameters as areas: 512 is 105 px long.
const A = grp("params-0.1", "out-0.3"), k = 105; range(4).forEach((i) => { const g = grp(at("params") + 0.2 + i * 0.15, null, A); block(g, 330 + i * 125, 170, k, k, RED, ["Q", "K", "V", "O"][i]); }); tx(A, 95, 240, "attention", "red", null, null, "start"); tx(A, 95, 430, "feed forward", "blue", null, null, "start"); range(2).forEach((i) => { const g = grp(at("params:feed") + i * 0.3, null, A); block(g, 330, 480 + i * 130, k * 4, k, BLUE, "512 × 2048"); }); add("path", { d: "M330 780V800H435V780", fill: "none", stroke: INK, "stroke-width": 5 }, A); tx(A, 382, 860, "512", "sm q");
// Scores, and the next word.
const O = grp("out-0.1", "quiz-0.4"), ow = ["mat", "sofa", "floor", "bed", "moon"], os = [3, 2, 1.6, 0.8, -1], op = soft(os), ob = ow.map((w, i) => { tx(O, 260, 375 + i * 135, w, "", null, null, "end"); return { r: add("rect", { x: 290, y: 320 + i * 135, height: 80, rx: 6, fill: i ? BLUE : RED }, O), t: tx(O, 0, 375 + i * 135, "", "", null, null, "start") }; }); tx(O, 95, 200, "the cat sat on the …", "lg", null, null, "start");
const Q = grp("quiz-0.2"); add("rect", { x: 260, y: 390, width: 600, height: 300, rx: 20, fill: "#fbf8f1", stroke: INK, "stroke-width": 8 }, Q); tx(Q, 560, 565, "one block", "lg"); [[985, 880, "10 × 768"], [375, 270, "?"]].forEach(([a, b, s], i) => { add("path", { d: arrow(560, i ? 385 : 810, 560, i ? 250 : 700, 14), fill: INK }, Q); }); tx(Q, 560, 890, "10 × 768", "lg"); const q1 = tx(Q, 560, 205, "?", "lg q", null, "answer"), q2 = tx(Q, 560, 205, "10 × 768", "lg red", "answer+0.2");
lesson((t) => {
  const f = { trunk: "att", att: "att", add: "add", norm: "norm", ff: "ff", add2: "add2" }, first = 1 - go("input-0.3", 0.3), later = go("att-0.1") * (1 - go("params-0.3")); S.style.opacity = t < at("input") ? 0.001 + go(0.1) * first : later;
  Object.entries(stack[0].p).forEach(([n, g]) => { g.style.opacity = t < at("input") ? 1 : 0.18 + 0.82 * go(f[n]); }); const z = go("add2:next", 1.4); S.setAttribute("transform", `translate(${lerp(0, 560 * 0.66, z)} ${lerp(0, 1005 * 0.665, z)}) scale(${lerp(1, 0.335, z)})`); stack.slice(1).forEach((s) => { s.g.style.opacity = z; });
  const pu = 1 + 0.6 * go("path", 0.4) * (1 - go("norm", 0.4)); stack[0].p.trunk.firstChild.setAttribute("stroke-width", 12 * pu); stack[0].p.trunk.firstChild.setAttribute("stroke", pu > 1.1 ? RED : INK);
  const s = go("out:score", 0.8), m = go("out:softmax", 0.8); ob.forEach((b, i) => { const wd = lerp(120 + os[i] * 110, op[i] * 900, m) * s; set(b.r, { width: Math.max(4, wd) }); set(b.t, { x: 310 + Math.max(4, wd), text: m > 0.5 ? Math.round(op[i] * 100) + "%" : fix(os[i], 1), o: s * Math.abs(1 - 2 * m) }); });
});
''')

# ---------------------------------------------------------------- 21.8
p21("21.8-sampling", "Sampling", "greedy-0.3",
 d(330,"say","greedy: take the biggest","greedy","dice-0.3") + d(330,"say","or roll a weighted dice","dice","temp-0.3") + d(330,"eq","softmax" + "<span style='font-size:.8em'>(" + frac("score","<i>T</i>") + ")</span>","temp","topk-0.3","font-size:82px") + d(560,"big","<i>T</i> = <span id='tt'></span>","temp","topk-0.3","font-size:120px")
 + d(330,"say",RED("top k: keep the best 3"),"topk","topp-0.3") + d(330,"say",RED("top p: keep the first 90%"),"topp","beam-0.3") + d(560,"say","<span id='kn'></span> words stay","topp:ninety","beam-0.3") + d(330,"say","beam search: keep the best 2 beginnings","beam","spec-0.3")
 + d(330,"say","small model drafts, big model checks","spec","same-0.3") + d(330,"say","the same chances, only faster","same","quiz-0.4"),
 [(380,"say","top p = 90%: how many words stay?")], [(660,"big","3","answer")],
 "The model gives the chances. Sampling decides how brave to be", "21.9 Scaling laws", r'''
const wd = ["sunny", "nice", "cold", "strange", "purple"], sc = [2.4, 1.8, 1, 0, -1], S = grp(0.1, "beam-0.3"), BX = range(5).map((i) => 180 + i * 190), br = barrow(S, BX, 140, 880, BLUE), pt = BX.map((x) => tx(S, x, 0, "", "")), wt = BX.map((x, i) => tx(S, x, 955, wd[i], "")); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, S); tx(S, 95, 130, "The weather is …", "lg", null, null, "start"); const u = rnd(31), p0 = soft(sc), seq = [0, 1, 0, 0, 3, 1, 0, 2, 0, 1, 0, 4, 0, 1], rects = [...S.querySelectorAll("rect")];
// A tree of beginnings, two of them alive.
const B = grp("beam-0.1", "spec-0.3"), nx = [175, 450, 740, 960], nodes = { s: [0, 540, "it"], a: [1, 260, "is"], b: [1, 540, "was"], c: [1, 820, "may"], a1: [2, 170, "very"], a2: [2, 350, "a"], b1: [2, 540, "so"], b2: [2, 700, "in"], x1: [3, 170, "hot"], x2: [3, 540, "good"] }, ed = [["s", "a", 1, "0.5"], ["s", "b", 1, "0.4"], ["s", "c", 0, "0.1"], ["a", "a1", 0, "0.2"], ["a", "a2", 0, "0.2"], ["b", "b1", 1, "0.9"], ["b", "b2", 0, "0.1"]]; delete nodes.x1; delete nodes.x2; nodes.b1[1] = 560; nodes.b2[1] = 740; nodes.a1[1] = 170; nodes.a2[1] = 350; const path2 = [["s", "a"], ["s", "b"], ["a", "a1"], ["b", "b1"]];
const bl = ed.map(([a, b]) => { const [i, y1] = nodes[a], [j, y2] = nodes[b], g = grp(at("beam") + 0.4 + (j - 1) * 1.6, null, B); return { b, l: add("line", { x1: nx[i] + 75, y1, x2: nx[j] - 85, y2, stroke: INK, "stroke-width": 7 }, g), g }; }), bp = { s: "", a: "0.5", b: "0.4", c: "0.1", a1: "0.15", a2: "0.10", b1: "0.36", b2: "0.04" }, bn = Object.entries(nodes).map(([k, [i, y, w]]) => { const g = grp(i ? at("beam") + 0.5 + (i - 1) * 1.6 : 0, null, B); const c = chip(g, nx[i], y, 160, w); if (bp[k]) i > 1 ? tx(g, nx[i] + 100, y + 15, bp[k], "sm", null, null, "start") : tx(g, nx[i], y - 58, bp[k], "sm"); return { k, g, c }; });
// A draft and its check.
const D = grp("spec-0.1", "same-0.3"), dw = ["sunny", "and", "warm", "purple"]; tx(D, 95, 250, "small model", "blue", null, null, "start"); tx(D, 95, 590, "big model", "red", null, null, "start"); dw.forEach((w, i) => { chip(D, 200 + i * 240, 350, 200, w, { i: at("spec:draft") - 0.6 + i * 0.35, stroke: BLUE }); const g = grp(at("spec:checks") + 0.3, null, D); add("path", { d: arrow(200 + i * 240, 410, 200 + i * 240, 500, 10), fill: INK }, g); chip(D, 200 + i * 240, 690, 200, i < 3 ? w : "today", { i: "spec:pass", stroke: RED }); tx(D, 200 + i * 240, 810, i < 3 ? "✓" : "new", "lg " + (i < 3 ? "" : "red"), "spec:pass"); });
const E = grp("same-0.1", "quiz-0.4"); tx(E, 95, 250, "big model alone", "", null, null, "start"); tx(E, 95, 610, "with a draft", "", null, null, "start"); const eb = range(4).map((i) => add("rect", { x: 98 + i * 232, y: 290, height: 110, rx: 8, fill: RED }, E)), es = range(3).map((i) => add("rect", { x: 98 + i * 40, y: 650, height: 110, width: 34, rx: 8, fill: BLUE }, E)), el = add("rect", { x: 218, y: 650, height: 110, rx: 8, fill: RED }, E); tx(E, 560, 480, "4 words, one by one", "q", "same:chances"); tx(E, 95, 840, "the same 4 words", "q", "same:chances", null, "start"); tx(E, 1025, 980, "time", "sm q", null, null, "end"); add("path", { d: arrow(95, 910, 1025, 910, 8), fill: INK }, E);
const Q = grp("quiz-0.2"), qp = [50, 30, 15, 5], QX = range(4).map((i) => 200 + i * 240), qb = barrow(Q, QX, 170, 860, BLUE), qr = [...Q.querySelectorAll("rect")]; QX.forEach((x, i) => tx(Q, x, 950, qp[i] + "%", "lg")); add("line", { x1: 95, x2: 1025, y1: 860, y2: 860, stroke: INK, "stroke-width": 5 }, Q);
lesson((t) => {
  let T = track(1, ["temp:divide", 0.01, 1], ["cold", 1.4, 0.5], ["hot", 1.8, 2.5], ["topk-0.3", 0.5, 1], ["topp:sure", 0.7, 0.4], ["topp:not", 0.9, 2.2]); const p = soft(sc.map((v) => v / T)); $("tt").textContent = fix(T, 1);
  let kept = 5; if (t > at("topp:until") - 0.2 && t > at("topp")) { let c = 0; kept = p.findIndex((v) => (c += v) >= 0.9) + 1; } else if (t > at("topk:keeps") && t < at("topp-0.3")) kept = 3; $("kn").textContent = ["", "one", "two", "three", "four", "five"][kept];
  const di = t > at("dice:dice") && t < at("temp") ? seq[Math.floor((t - at("dice:dice")) / 0.45) % 14] : -1; br(p.map((v) => 760 * v)); rects.forEach((r, i) => { const hot = (i === 0 && t > at("greedy:biggest") && t < at("dice")) || i === di; r.setAttribute("fill", hot ? RED : i >= kept ? "#c9c2b3" : t > at("topk:keeps") ? RED : BLUE); }); pt.forEach((e, i) => set(e, { text: Math.round(p[i] * 100) + "%", y: 860 - 760 * p[i], o: i >= kept ? 0.35 : 1 })); wt.forEach((e, i) => { e.style.opacity = i >= kept ? 0.35 : 1; });
  const keep1 = go(at("beam:keeps") > at("beam") + 1.5 ? "beam:keeps" : at("beam") + 1.6), drop = go("beam:drops"); const alive = { s: 1, a: 1, b: 1, c: 1 - 0.8 * keep1, a1: 1, a2: 1 - 0.8 * drop, b1: 1, b2: 1 - 0.8 * drop }; bn.forEach((n) => { n.c.g.style.opacity = alive[n.k]; n.c.r.setAttribute("stroke", (n.k === "b1" || n.k === "b" || n.k === "s") && drop > 0.5 ? RED : INK); }); bl.forEach((l) => { l.l.style.opacity = alive[l.b]; l.l.setAttribute("stroke", (l.b === "b" || l.b === "b1") && drop > 0.5 ? RED : INK); });
  const r = line("same", 3.4) * 930; eb.forEach((e, i) => e.setAttribute("width", Math.max(0, Math.min(226, r - i * 232)))); es.forEach((e, i) => { e.style.opacity = r > i * 40 ? 1 : 0; }); el.setAttribute("width", Math.max(0, Math.min(226, r - 120)));
  qb(qp.map((v) => 13 * v)); qr.forEach((e, i) => e.setAttribute("fill", t < at("answer") ? BLUE : i < 3 ? RED : "#c9c2b3"));
});
''')

# ---------------------------------------------------------------- 21.9
p21("21.9-scaling-laws", "Scaling laws", "plot-0.3",
 d(330,"say","each dot is a trained model","plot","log-0.3") + d(330,"say","log paper: each step is ×&nbsp;10","log","power-0.3") + d(330,"eq","error ∝ <i>C</i><sup>−<i>b</i></sup>","power","cost-0.3") + d(480,"say","× 10 computing: the same share less error","power:ten","cost-0.3")
 + d(330,"say","each step costs 10 times more","cost","floor-0.3") + d(330,"say",BLUE("a floor: the surprise in language"),"floor","split-0.3") + d(330,"say","computing ≈ size × data","split","chin-0.3") + d(560,"say",RED("<span id='w1'></span>"),"wrong","chin-0.3")
 + d(330,"say","about 20 tokens for each parameter","chin","care-0.3") + d(590,"say","70 billion × 20<br>= 1.4 trillion","seventy","care-0.3") + d(330,"say","many users? A smaller model with more data","care","quiz-0.4"),
 [(380,"say","10 billion parameters: how many tokens?")], [(660,"eq",RED("200 billion"),"answer")],
 "Scale gives steady gains, and each one costs more than the last", "21.10 Efficient attention", r'''
const A = grp(0.1, "plot-0.3"); [[180, 60, 0], [430, 110, 1]].forEach(([y, s, k]) => { }); add("rect", { x: 200, y: 760, width: 40, height: 40, rx: 5, fill: BLUE }, A); add("rect", { x: 420, y: 400, width: 400, height: 400, rx: 8, fill: BLUE }, A); tx(A, 220, 870, "1", "lg"); tx(A, 620, 870, "10 × the money", "lg"); const an = tx(A, 620, 625, "?", "xl on");
// The same dots on plain paper and on log paper.
const G = grp("plot-0.1", "cost-0.3"), L0 = [95, 1005], n = 13, C = range(n).map((i) => 10 ** (i * 3 / (n - 1))), E = (c) => c ** -0.30103, jit = dice(n, 5).map((d) => 1 + d[0] * 0.025), PX = (c, s) => 95 + 930 * lerp(0.03 + 0.95 * c / 1000, 0.03 + 0.95 * Math.log10(c) / 3, s), PY = (e, s) => 1005 - 930 * lerp(0.95 * e, 0.12 + 0.8 * (1 + Math.log2(e) / 3) , s), ruleG = [0, 1].map(() => add("g", {}, G)); range(5).forEach((i) => { add("path", { d: `M${95 + i * 232.5} 75V1005M95 ${75 + i * 232.5}H1025`, stroke: RULE, "stroke-width": 3 }, ruleG[0]); }); range(4).forEach((i) => { add("path", { d: `M${PX(10 ** i, 1)} 75V1005M95 ${PY(2 ** -i, 1)}H1025`, stroke: RULE, "stroke-width": 4 }, ruleG[1]); if (i < 3) range(8).forEach((j) => add("path", { d: `M${PX((j + 2) * 10 ** i, 1)} 75V1005`, stroke: RULE, "stroke-width": 1.5 }, ruleG[1])); }); add("path", { d: "M95 75V1005H1025", fill: "none", stroke: INK, "stroke-width": 5 }, G); const cu = stroke(G, BLUE, 8), ds = C.map((c) => dot(G, 0, 0, 16, INK)); tx(G, 1010, 985, "computing", "sm q", null, null, "end"); tx(G, 150, 115, "error", "sm q", null, "power:multiply-0.3", "start"); const dx = range(4).map((i) => tx(G, PX(10 ** i, 1) + (i === 3 ? -45 : i ? 0 : 40), 1055, ["1", "10", "100", "1000"][i], "sm q", "log:times"));
const st = grp("power:multiply", null, G), sp = range(3).map((i) => stroke(st, RED, 10, { d: `M${PX(10 ** i, 1)} ${PY(2 ** -i, 1)}H${PX(10 ** (i + 1), 1)}V${PY(2 ** -(i + 1), 1)}` })); range(3).forEach((i) => tx(st, (PX(10 ** i, 1) + PX(10 ** (i + 1), 1)) / 2, PY(2 ** -i, 1) - 22, "× 10", "red"));
const M = grp("cost-0.1", "floor-0.3"); [[1, 8.3], [10, 26.3], [100, 83], [1000, 263]].forEach(([c, s], i) => { const x = [120, 210, 350, 640][i], side = [12, 38, 120, 380][i]; const g = grp(at("cost") + 0.3 + i * 0.9, null, M); add("rect", { x, y: 820 - side, width: side, height: side, rx: 6, fill: RED }, g); tx(g, x + side / 2, 890, ["1", "10", "100", "1000"][i], ""); }); tx(M, 560, 980, "cost, as area", "q");
const F = grp("floor-0.1", "split-0.3"), FY = (e) => 1005 - 800 * e; add("path", { d: "M95 75V1005H1025", fill: "none", stroke: INK, "stroke-width": 5 }, F); add("rect", { x: 98, y: FY(0.28), width: 927, height: 1002 - FY(0.28), fill: BLUE, "fill-opacity": 0.15 }, F); add("path", { d: `M95 ${FY(0.28)}H1025`, stroke: BLUE, "stroke-width": 8, "stroke-dasharray": "20 14" }, F); tx(F, 560, 910, "surprise that stays", "blue", "floor:surprise"); const fl = stroke(F, INK, 11);
// Size times data, with the same area.
const Z = grp("split-0.1", "chin-0.3"); add("path", { d: "M95 75V1005H1025", fill: "none", stroke: INK, "stroke-width": 5 }, Z); const zr = add("rect", { x: 98, fill: RED, "fill-opacity": 0.75 }, Z); tx(Z, 1015, 1050, "size of the model", "sm q", null, null, "end"); tx(Z, 95, 55, "text to read", "sm q", null, null, "start"); const hy = stroke(Z, INK, 5, { "stroke-dasharray": "6 14", d: poly(range(90).map((i) => { const w = 170 + i * 8.5; return [95 + w, 1005 - 150000 / w]; })) });
const H = grp("chin-0.1", "care-0.3"); add("rect", { x: 110, y: 440, width: 200, height: 200, rx: 12, fill: BLUE }, H); const h1 = tx(H, 210, 720, "1 parameter", "", null, "seventy"), h2 = tx(H, 210, 720, "70 billion", "blue", "seventy:billion"), ht = range(20).map((i) => add("rect", { x: 440 + (i % 4) * 145, y: 200 + Math.floor(i / 4) * 130, width: 125, height: 110, rx: 10, fill: RED }, H)); tx(H, 720, 930, "20 tokens", "", "chin:twenty#3", "seventy"); tx(H, 720, 930, "1.4 trillion", "red", "seventy:trillion"); tx(H, 375, 560, "→", "lg");
const K = grp("care-0.1", "quiz-0.4"); [[300, 230, 560, "big model"], [780, 330, 250, "smaller,"]].forEach(([x, a, b, s], i) => { add("rect", { x: x - 130, y: 880 - a, width: 260, height: a, rx: 6, fill: BLUE }, K); tx(K, x, 890 - a / 2, "training", "on"); const g = grp("care:many", null, K); add("rect", { x: x - 130, y: 874 - a - b, width: 260, height: b, rx: 6, fill: RED }, g); tx(g, x, 890 - a - b / 2, "use", "on"); tx(K, x, 950, s, ""); if (i) tx(K, x, 1005, "more data", ""); });
const Q = grp("quiz-0.2"); add("rect", { x: 150, y: 440, width: 180, height: 180, rx: 12, fill: BLUE }, Q); tx(Q, 240, 710, "10 billion", ""); tx(Q, 400, 555, "→", "lg"); add("rect", { x: 480, y: 280, width: 500, height: 500, rx: 14, fill: "none", stroke: RED, "stroke-width": 8, "stroke-dasharray": "20 14" }, Q); const qf = tx(Q, 730, 560, "?", "xl red", null, "answer"), qt = range(20).map((i) => add("rect", { x: 498 + (i % 5) * 94, y: 340 + Math.floor(i / 5) * 98, width: 84, height: 86, rx: 8, fill: RED }, Q));
lesson((t) => {
  const s = go("log:log", 1.8), dr = line("plot:falls", 2); cu.setAttribute("d", poly(range(151).filter((i) => i / 150 <= Math.max(dr, 0.01)).map((i) => { const c = 10 ** (i / 50); return [PX(c, s), PY(E(c), s)]; }))); ds.forEach((e, i) => set(e, { cx: PX(C[i], s), cy: PY(E(C[i]) * jit[i], s), o: go(at("plot") + 0.1 + i * 0.09, 0.3) })); ruleG[0].style.opacity = 1 - s; ruleG[1].style.opacity = s;
  sp.forEach((e, i) => { e.style.opacity = go(at("power:multiply") + i * 0.5); });
  fl.setAttribute("d", poly(range(121).filter((i) => i / 120 <= Math.max(0.01, line("floor", 2.4))).map((i) => [95 + i * 7.7, FY(0.28 + 0.8 / (1 + i / 6))])));
  const w = track(387, ["split:bigger", 0.8, 560], ["split:more#1", 0.8, 260], ["wrong:big", 0.8, 850], ["wrong:small", 1, 175]); set(zr, { width: w, y: 1005 - 150000 / w, height: 150000 / w - 3 }); $("w1").textContent = t < at("wrong:small") - 0.2 ? "too big: underfed" : "too small: full";
  ht.forEach((e, i) => { e.style.opacity = go(at("chin:twenty#3") + i * 0.05, 0.2); }); qt.forEach((e, i) => { e.style.opacity = go(at("answer") + 0.2 + i * 0.04, 0.2); });
});
''')

# ---------------------------------------------------------------- 21.10
p21("21.10-efficient-attention", "Efficient attention", "big-0.3",
 d(330,"say","100,000 words","big","write-0.3") + d(460,"eq",RED("10 billion cells"),"big:ten","write-0.3") + d(330,"say","a new word needs all the old keys and values","write","waste-0.3") + d(330,"say",RED("the simple way: all again, every time"),"waste","cache-0.3")
 + d(330,"say","KV cache: keep them","cache","window-0.3") + d(500,"say","the price is memory","mem","window-0.3") + d(330,"say","sliding window: only near words","window","low-0.3") + d(560,"say","far news travels through the layers","layers","low-0.3")
 + d(330,"say","low rank: a few summary keys","low","flash-0.3") + d(330,"say","all cells, in small blocks","flash","quiz-0.4") + d(500,"say","exact, but faster","flash:exact","quiz-0.4"),
 [(380,"say","3 times longer: how many times more cells?")], [(660,"big","9","answer")],
 "Never compute twice, and skip what you do not need", "21.11 Mixture of experts", r'''
const T = grp(0.1, "write-0.3"), tc = cells(T, 95, 75, 58, 16, 16); const t4 = tx(T, 0, 0, "", "lg", null, "big-0.2", "start");
// Writing one word at a time: grey is computed again, red is new, blue is kept.
const W = grp("write-0.1", "window-0.3"), ws = ["the", "cat", "sat", "on", "a", "red", "mat"], wc = ws.map((w, i) => chip(W, 158 + i * 134, 180, 120, w)), kv = ["key", "value"].map((s, r) => { const y = 330 + r * 130; return ws.map((_, i) => add("rect", { x: 98 + i * 134, y, width: 120, height: 100, rx: 8 }, W)); }), kt = [tx(W, 560, 300, "keys and values", "q")], row = ws.map((_, i) => ws.slice(0, i + 1).map((__, j) => add("rect", { x: 280 + j * 62, y: 610 + i * 56, width: 58, height: 52, rx: 5 }, W))); tx(W, 260, 800, "table", "q", null, null, "end"); const ct = tx(W, 1025, 655, "", "red", null, null, "end");
// A window near the diagonal, then two layers of it.
const N = grp("window-0.1", "layers-0.2"), nc = cells(N, 95, 75, 58, 16, 16); const Y = grp("layers-0.1", "low-0.3"), yv = [860, 540, 220], yx = range(9).map((i) => 120 + i * 110); yv.forEach((y, l) => { if (l) range(9).forEach((i) => range(9).forEach((j) => { if (j <= i && i - j < 3) add("line", { x1: yx[j], y1: yv[l - 1] - 22, x2: yx[i], y2: y + 22, stroke: RULE, "stroke-width": 5 }, Y); })); }); const hot = [[], [[2, 4, 0], [3, 4, 0], [4, 4, 0]], [[4, 6, 1], [5, 6, 1], [6, 6, 1]]], news = [[[0, 2, 0], [2, 4, 1]]][0].map(([a, b, l]) => add("line", { x1: yx[a], y1: yv[l] - 22, x2: yx[b], y2: yv[l + 1] + 22, stroke: RED, "stroke-width": 11 }, Y)); yv.forEach((y, l) => yx.forEach((x, i) => dot(Y, x, y, 24, (l === 0 && i === 0) || (l === 1 && i === 2) || (l === 2 && i === 4) ? RED : BLUE))); ["words", "layer 1", "layer 2"].forEach((s, l) => tx(Y, 1025, yv[l] + 80, s, "sm q", null, null, "end"));
// Many columns squeezed into a few.
const Lo = grp("low-0.1", "flash-0.3"), lc = range(16).map((j) => add("rect", { y: 150, height: 700, rx: 6, fill: BLUE }, Lo)), lt = tx(Lo, 560, 930, "", ""); 
const F = grp("flash-0.1", "quiz-0.4"), fc = cells(F, 95, 75, 58, 16, 16); const fb = add("rect", { width: 232, height: 232, fill: "none", stroke: RED, "stroke-width": 12, rx: 10 }, F);
const Q = grp("quiz-0.2"); const q1 = cells(Q, 110, 125, 290, 3, 3, () => ({ "fill-opacity": 0.85 }));
lesson((t) => {
  const n = t < at("ask:eight") - 0.1 ? 4 : t < at("big") ? 8 : 16, big = go("big", 0.4); tc.forEach((r, i) => r.forEach((e, j) => { const sc = n === 4 ? 1 : 1; const o = i < n && j < n ? (n === 4 ? go(at("ask:every") + (i * 4 + j) * 0.04, 0.2) : go(n === 8 && (i > 3 || j > 3) ? at("ask:eight") + 0.02 * (i + j) : -9, 0.2)) : 0; set(e, { o, fill: n === 16 ? (t > at("big:every") ? RED : BLUE) : BLUE }); })); set(t4, { x: 110, y: 75 + n * 58 + 70, text: n === 4 ? "4 × 4 = 16" : "8 × 8 = 64" });
  // Which word is being written: two slow rounds the simple way, then with the cache.
  const simple = t < at("cache") - 0.1, s = simple ? 3 + Math.min(1, Math.floor(Math.max(0, t - at("waste") + 0.0) / 2.2)) - (t < at("waste") ? 0 : 0) : Math.min(7, 4 + Math.floor(Math.max(0, t - at("cache:each") + 0.4) / 1.3)), red = simple ? (t > at("waste") ? 1 : 0) : 0; const base = simple ? (t < at("waste") ? at("write") : at("waste") + (s - 3) * 2.2) : 0;
  wc.forEach((c, i) => { c.g.style.opacity = i < s ? 1 : 0.0; c.r.setAttribute("stroke", i === s - 1 ? RED : INK); }); kv.forEach((r) => r.forEach((e, i) => { const again = simple && t > at("waste") ? clamp((t - base - i * 0.22) / 0.2) : 1; set(e, { fill: i === s - 1 || (simple && t > at("waste")) ? RED : BLUE, o: i < s ? 0.12 + 0.88 * again : 0 }); })); row.forEach((r, i) => r.forEach((e, j) => set(e, { fill: i === s - 1 ? RED : simple && t > at("waste") ? RED : "#9a968c", o: i < s ? 1 : 0 }))); ct.textContent = t < at("waste") ? "" : simple ? "compute " + s + " keys, " + s + " values" : "compute 1 key, 1 value";
  const w = go("window:window", 1.2); nc.forEach((r, i) => r.forEach((e, j) => set(e, { o: j <= i && i - j < 3 ? 1 : 1 - 0.9 * w })));
  news.forEach((e, i) => { e.style.opacity = go(at("layers:next") + i * 0.9 - 0.5); });
  const q = go("low:mix", 1.6); lc.forEach((e, j) => { const g = Math.floor(j / 4), x0 = 95 + j * 58, x1 = 380 + g * 95 + (j % 4) * 3; set(e, { x: lerp(x0, x1, q), width: lerp(54, 80, q), fill: blend(BLUE, RED, q) }); }); lt.textContent = q < 0.5 ? "one column for each key" : "a few summary keys";
  const k = Math.floor(Math.max(0, t - at("flash:small")) / 0.3), kk = Math.min(16, k); fc.forEach((r, i) => r.forEach((e, j) => { const b = Math.floor(i / 4) * 4 + Math.floor(j / 4); set(e, { "fill-opacity": b < kk ? 1 : 0.25 }); })); const c = Math.min(15, k); set(fb, { x: 95 + (c % 4) * 232, y: 75 + Math.floor(c / 4) * 232, o: t > at("flash:small") - 0.3 ? 1 : 0 });
  q1.forEach((r, i) => r.forEach((e, j) => set(e, { fill: !i && !j ? BLUE : RED, o: !i && !j ? 1 : go(at("answer") + 0.1 * (i * 3 + j), 0.3) })));
});
''')

# ---------------------------------------------------------------- 21.11
p21("21.11-mixture-of-experts", "Mixture of experts", "experts-0.3",
 d(330,"say","8 copies of the feed forward part","experts","router-0.3") + d(330,"say","the router: a score for every expert","router","pick-0.3") + d(330,"say",RED("only the best 2 work"),"pick","count-0.3") + d(480,"say","70% + 30%","mix:seventy","next-0.2") + d(480,"say","another word, other experts","next","count-0.3")
 + d(330,"say","Mixtral 8 × 7B","count:mixtral-0.2","names-0.3") + d(450,"say","holds 47 billion","count:forty","names-0.3") + d(540,"say",RED("uses 13 billion a word"),"count:thirteen","names-0.3") + d(330,"say","8 stored, 2 paid","count","count:mixtral-0.4")
 + d(330,"say","not “the history expert”","names","load-0.3") + d(480,"say",RED("more like “the comma expert”"),"names:commas","load-0.3") + d(330,"say","a few get all the words","load","bal-0.3") + d(330,"say","a penalty keeps the load even","bal","mem-0.3") + d(330,"say","but all must sit in memory","mem","quiz-0.4"),
 [(380,"say","16 experts, 2 used: what share works?")], [(660,"big","⅛","answer")],
 "Store a lot, and use only what this word needs", "21.12 Fine-tuning with LoRA", r'''
const B = grp(0.1, "experts-0.3"), big = add("rect", { fill: BLUE, rx: 14 }, B), bw = ["the", "cat", "sat"].map((w) => chip(B, 0, 540, 130, w));
// A word, the router and eight experts.
const M = grp("experts-0.1", "names-0.2"), EX = range(8).map((i) => 152 + i * 116.5), W = [["comma", [0.4, 2.6, 0.2, 0.7, 1.1, 1.752, 0.3, 0.1]], ["river", [1.9, 0.2, 0.6, 0.1, 0.5, 0.3, 2.7, 0.4]], ["seven", [0.3, 0.5, 0.2, 2.3, 0.1, 0.6, 0.4, 2.0]]], ex = EX.map((x, i) => { const r = add("rect", { x: x - 50, y: 330, width: 100, height: 190, rx: 10, stroke: BLUE, "stroke-width": 6 }, M), n = tx(M, x, 445, i + 1, "lg"); return { r, n }; }), Rg = grp("router-0.1", null, M), rl = EX.map((x) => add("line", { x1: 560, y1: 760, x2: x, y2: 640, stroke: INK }, Rg)), sb = barrow(Rg, EX, 60, 640, GOLD); add("rect", { x: 410, y: 755, width: 300, height: 90, rx: 45, fill: GOLD }, Rg); tx(Rg, 560, 815, "router", "bare"); add("path", { d: "M560 905V850", stroke: INK, "stroke-width": 7 }, Rg); const wd = chip(M, 560, 950, 210, ""); const Og = grp("mix-0.1", null, M), ol = [0, 1].map(() => add("line", { x2: 560, y2: 190, y1: 325, stroke: RED }, Og)), os = [0, 1].map(() => tx(Og, 0, 280, "", "red")); add("circle", { cx: 560, cy: 160, r: 44, fill: "#fbf8f1", stroke: INK, "stroke-width": 7 }, Og); add("path", { d: "M535 160H585M560 135V185", stroke: INK, "stroke-width": 8 }, Og);
const sh = W.map(([, s]) => { const o = s.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]).slice(0, 2), p = soft(o.map((v) => v[0])); return { i: o.map((v) => v[1]), p }; });
// What experts really learn.
const N = grp("names-0.1", "load-0.3"); [["history", 0], ["maths", 0], [",  ;  :", 1], ["the, a, an", 1]].forEach(([s, y], i) => { const x = 320 + (i % 2) * 480, yy = 330 + y * 400, g = grp(y ? "names:commas" : null, null, N); add("rect", { x: x - 190, y: yy - 120, width: 380, height: 240, rx: 14, fill: "#fbf8f1", stroke: y ? RED : "#9a968c", "stroke-width": 8 }, g); tx(g, x, yy + 22, s, "lg" + (y ? " red" : " q")); }); const cross = grp("names:not", null, N); add("path", { d: "M130 330H990", stroke: RED, "stroke-width": 9 }, cross);
// Loads of the experts, and their place in memory.
const Lo = grp("load-0.1", "mem-0.3"), lb = barrow(Lo, EX, 90, 850, RED), l0 = [430, 90, 40, 610, 25, 60, 20, 45], sm = l0.reduce((a, b) => a + b) / 8; add("line", { x1: 95, x2: 1025, y1: 850, y2: 850, stroke: INK, "stroke-width": 5 }, Lo); EX.forEach((x, i) => tx(Lo, x, 920, i + 1, "q")); tx(Lo, 95, 130, "words for each expert", "q", null, null, "start");
const Y = grp("mem-0.1", "quiz-0.4"); add("rect", { x: 100, y: 230, width: 920, height: 620, rx: 20, fill: "none", stroke: INK, "stroke-width": 9 }, Y); tx(Y, 560, 930, "memory", "q"); range(8).forEach((i) => { const x = 235 + (i % 4) * 217, y = 385 + Math.floor(i / 4) * 300, a = i === 1 || i === 5; add("rect", { x: x - 90, y: y - 110, width: 180, height: 220, rx: 12, fill: a ? RED : "#c9c2b3" }, Y); tx(Y, x, y + 22, a ? "" : "z z", "lg", "mem:sleep-0.3"); });
const Q = grp("quiz-0.2"), qr = range(16).map((i) => add("rect", { x: 130 + (i % 4) * 220, y: 120 + Math.floor(i / 4) * 220, width: 195, height: 195, rx: 12, fill: BLUE }, Q));
lesson((t) => {
  const z = go("ask", 2.6); set(big, { x: 560 - lerp(150, 330, z), y: 540 - lerp(130, 400, z), width: lerp(300, 660, z), height: lerp(260, 800, z), "fill-opacity": 0.85 }); bw.forEach((c, i) => { const u = ((t * 0.28 + i / 3) % 1); c.g.setAttribute("transform", `translate(${95 + 65 + u * 800} 0)`); c.g.style.opacity = Math.min(1, u * 8, (1 - u) * 8); });
  const nx = at("next"), k = t < nx ? 0 : t < nx + 1.6 ? 1 : 2, since = t < nx ? 9 : (t - nx) % 1.6, st = k === 2 && t > nx + 3.2 ? 9 : since, on = k === 0 ? go("pick:two") : clamp(st / 0.4), s = W[k][1], h = sh[k]; ex.forEach((e, i) => { e.r.style.opacity = go(i ? at("experts:eight") + i * 0.1 - 0.3 : at("experts") - 0.1); const a = h.i.includes(i); set(e.r, { fill: a && on > 0 ? blend("#fbf8f1", RED, on) : "#fbf8f1", stroke: a && on > 0.5 ? RED : BLUE, "stroke-opacity": a ? 1 : 1 - 0.7 * on }); set(e.n, { class: a && on > 0.5 ? "lg on" : "lg", o: go(i ? at("experts:eight") + i * 0.1 - 0.3 : at("experts") - 0.1) * (a ? 1 : 1 - 0.7 * on) }); rl[i].setAttribute("stroke-width", a ? 5 + 8 * on : 5 - 3 * on); rl[i].setAttribute("stroke", a && on > 0.5 ? RED : INK); }); sb(s.map((v) => 32 * v * (k ? 1 : go("router:score", 0.7)))); wd.t.textContent = W[k][0]; h.i.forEach((i, j) => { set(ol[j], { x1: EX[i], "stroke-width": 26 * h.p[j], o: k ? on : 1 }); set(os[j], { x: EX[i] < 560 ? EX[i] - 40 : Math.min(980, EX[i] + 40), y: 270, text: Math.round(h.p[j] * 100) + "%", o: k ? on : go("mix:share") }); });
  const g = line("load", 3.2), e = go("bal:penalty", 1.8); lb(l0.map((v) => lerp(lerp(sm * 0.5, v, g), sm, e)));
  qr.forEach((r, i) => r.setAttribute("fill", (i === 5 || i === 14) && t > at("answer") ? RED : t > at("answer") ? "#c9c2b3" : BLUE));
});
''')

# ---------------------------------------------------------------- 21.12
p21("21.12-fine-tuning-with-lora", "Fine-tuning with LoRA", "full-0.3",
 d(330,"say","1000 × 1000 = 1 million numbers","full","delta-0.3") + d(330,"say","look at the change alone","delta","svd-0.3") + d(330,"say","low rank: tall times wide","svd","build-0.3") + d(330,"eq",BLUE("<i>W</i>") + " + " + RED("<i>BA</i>"),"build","count-0.3") + d(480,"say",BLUE("<i>W</i> is frozen"),"build:freeze","count-0.3") + d(570,"say",RED("only <i>B</i> and <i>A</i> learn"),"build:learn","count-0.3")
 + d(330,"say","rank 8","count","zero-0.3") + d(430,"say","8,000 + 8,000<br>= " + RED("16,000"),"count:plus","zero-0.3") + d(640,"big",RED("1.6%"),"small","zero-0.3") + d(330,"say","<i>B</i> starts at zero","zero","merge-0.3") + d(450,"say","so nothing breaks at the start","zero:works","merge-0.3")
 + d(330,"say","merge: add it in","merge","swap-0.3") + d(330,"say","or swap small skill files","swap","rank-0.3") + d(330,"say","rank 4 to 64 is often enough","rank","quiz-0.4"),
 [(380,"say","100 × 100, rank 2: how many numbers?")], [(660,"big","400","answer")],
 "Do not move the mountain. Learn a small, simple change", "21.13 Quantisation, pruning, distillation", r'''
const A = grp(0.1, "full-0.3"), u = rnd(3); range(6).forEach((i) => range(6).forEach((j) => add("rect", { x: 110 + j * 153, y: 90 + i * 153, width: 135, height: 135, rx: 10, fill: BLUE, "fill-opacity": (0.35 + 0.6 * u()).toFixed(2) }, A)));
const n = 24, S = 27, heat = (g, x, y, f, a, b) => { const c = range(n).map((i) => range(n).map((j) => { const v = f(i, j); return add("rect", { x: x + j * S, y: y + i * S, width: S + 0.6, height: S + 0.6, fill: v > 0 ? a : b, "fill-opacity": Math.min(1, Math.abs(v)).toFixed(2) }, g); })); add("rect", { x, y, width: n * S, height: n * S, fill: "none", stroke: INK, "stroke-width": 5 }, g); return c; };
const W0 = range(n).map(() => range(n).map(() => u() * 2 - 1)), b1 = range(n).map(() => u() * 2 - 1), a1 = range(n).map(() => u() * 2 - 1), dW = (i, j) => 1.3 * b1[i] * a1[j];
const F = grp("full-0.1", "svd-0.3"), fw = add("g", {}, F); heat(fw, 236, 230, (i, j) => W0[i][j], RED, BLUE); const f1 = tx(F, 560, 200, "1000", "lg"), f2 = tx(F, 200, 575, "1000", "lg", null, null, "end"), fd = grp("delta:change", null, F); heat(fd, 236, 230, dW, RED, BLUE); const fl = tx(F, 560, 960, "", "");
// The change is one tall matrix times one wide matrix.
const D = grp("svd-0.1", "build-0.3"); heat(add("g", {}, D), 95, 330, dW, RED, BLUE); tx(D, 95 + 324, 1040, "", ""); const dg = grp("svd:tall", null, D); tx(dg, 795, 670, "=", "lg"); range(n).forEach((i) => { add("rect", { x: 850, y: 330 + i * S, width: 40, height: S + 0.6, fill: b1[i] > 0 ? RED : BLUE, "fill-opacity": Math.abs(b1[i]).toFixed(2) }, dg); }); add("rect", { x: 850, y: 330, width: 40, height: n * S, fill: "none", stroke: INK, "stroke-width": 5 }, dg); const dh = grp("svd:wide", null, D); range(n).forEach((j) => add("rect", { x: 377 + j * S, y: 230, width: S + 0.6, height: 40, fill: a1[j] > 0 ? RED : BLUE, "fill-opacity": Math.abs(a1[j]).toFixed(2) }, dh)); add("rect", { x: 377, y: 230, width: n * S, height: 40, fill: "none", stroke: INK, "stroke-width": 5 }, dh);
// The big frozen matrix and the two thin ones beside it.
const B = grp("build-0.1", "swap-0.3"), bw = add("rect", { x: 95, y: 370, width: 400, height: 400, rx: 6, fill: BLUE }, B), bl = tx(B, 295, 592, "W", "xl on"); ital(bl); const lock = tx(B, 295, 850, "frozen", "blue", "build:freeze"); const bg = add("g", {}, B), plus = tx(bg, 545, 592, "+", "xl"), rb = add("rect", { x: 600, y: 370, width: 34, height: 400, rx: 4, fill: RED }, bg), ra = add("rect", { x: 654, y: 370, width: 370, height: 34, rx: 4, fill: RED }, bg), t1 = ital(tx(bg, 617, 830, "B", "lg red")), t2 = ital(tx(bg, 840, 350, "A", "lg red")), bp = add("rect", { x: 654, y: 424, width: 370, height: 346, rx: 6, fill: RED, "fill-opacity": 0.18, stroke: RED, "stroke-width": 5, "stroke-dasharray": "14 12" }, bg), pt = tx(bg, 840, 615, "full size", "red", "build:full", "zero-0.2"), n1 = tx(bg, 650, 905, "1000 × 8", "", "count:eight", "zero-0.3"), n2 = tx(bg, 840, 268, "8 × 1000", "", "count:eight#3", "zero-0.3"), z0 = tx(bg, 840, 615, "", "lg red", "zero-0.1", "merge-0.2");
// One model, many small files.
const K = grp("swap-0.1", "rank-0.3"); add("rect", { x: 120, y: 310, width: 460, height: 460, rx: 10, fill: BLUE }, K); tx(K, 350, 562, "one big model", "on"); const files = ["lawyer", "doctor", "poet"].map((s, i) => { const g = add("g", {}, K); add("rect", { x: 745, y: 260 + i * 200, width: 260, height: 150, rx: 12, fill: "#fbf8f1", stroke: RED, "stroke-width": 8 }, g); tx(g, 875, 350 + i * 200, s, "red"); return { g, l: add("line", { x1: 590, y1: 540, x2: 735, y2: 335 + i * 200, stroke: RED, "stroke-width": 11 }, K) }; });
const V = grp("rank-0.1", "quiz-0.4"); add("path", { d: "M95 75V900H1025", fill: "none", stroke: INK, "stroke-width": 5 }, V); const vc = stroke(V, RED, 11); tx(V, 115, 125, "quality", "sm q", null, null, "start"); [1, 4, 16, 64, 256].forEach((r, i) => tx(V, 150 + i * 200, 965, r, "")); tx(V, 1025, 1035, "rank", "sm q", null, null, "end"); add("rect", { x: 350, y: 100, width: 400, height: 797, fill: GOLD, "fill-opacity": 0.2, "data-in": "rank:four" }, V);
const Q = grp("quiz-0.2"); [[250, 300, 24, 500], [350, 300, 500, 24]].forEach(([x, y, w, h], i) => { add("rect", { x, y, width: w, height: h, fill: RED, rx: 4 }, Q); }); add("rect", { x: 350, y: 350, width: 500, height: 450, fill: RED, "fill-opacity": 0.12, stroke: RED, "stroke-width": 5, "stroke-dasharray": "14 12" }, Q); tx(Q, 262, 880, "100 × 2", "lg"); tx(Q, 600, 250, "2 × 100", "lg"); tx(Q, 262, 960, "200", "lg red", "answer"); tx(Q, 600, 160, "200", "lg red", "answer");
lesson((t) => {
  const c = go("delta:change"); fw.style.opacity = 1 - c; fl.textContent = t < at("delta") ? "every number can move" : c < 0.5 ? "" : "new matrix − old matrix";
  const m = go("merge:add", 1.2); bg.setAttribute("transform", `translate(${-520 * m} 0)`); bg.style.opacity = go("build:beside") * (1 - m); bw.setAttribute("fill", blend(BLUE, "#7a4d70", m)); bl.textContent = m > 0.5 ? "W + BA" : "W"; bl.setAttribute("class", m > 0.5 ? "lg on" : "xl on"); lock.textContent = t < at("merge") ? "frozen" : "";
  const z = t < at("zero") - 0.2 ? 1 : t < at("zero:learns") - 0.2 ? 1 - go("zero-0.2") : go("zero:learns", 2.2); rb.setAttribute("fill-opacity", 0.12 + 0.88 * z); bp.setAttribute("fill-opacity", 0.02 + 0.3 * z * (t > at("zero") ? 1 : 0.6)); z0.textContent = z < 0.1 ? "0" : "";
  const k = t < at("swap:doctor") - 0.2 ? 0 : t < at("swap:poet") - 0.2 ? 1 : 2; files.forEach((f, i) => { const o = go("swap:" + ["lawyer", "doctor", "poet"][i], 0.3); f.g.style.opacity = o; f.l.style.opacity = o * (i === k ? 1 : 0); });
  vc.setAttribute("d", poly(range(81).filter((i) => i / 80 <= Math.max(0.01, line("rank", 2.5))).map((i) => [150 + i * 10, 850 - 680 * (1 - Math.exp(-i / 16))])));
});
''')

# ---------------------------------------------------------------- 21.13
p21("21.13-quantisation-pruning-distillation", small("Quantisation, pruning and distillation", 116), "quant-0.3",
 d(330,"say","one layer’s weights","quant","grid-0.3") + d(330,"say",RED("only 16 levels"),"grid","err-0.3") + d(430,"say","16 = 2⁴, so 4 bits","grid:four","err-0.3") + d(560,"say","14 GB → " + RED("3.5 GB"),"size:three","err-0.3") + d(330,"say","small errors mostly cancel","err","out-0.3") + d(330,"say","a big weight stretches the levels","out","prune-0.3")
 + d(330,"say","pruning: almost zero becomes zero","prune","dist-0.3") + d(560,"say","or remove whole rows","struct:whole","dist-0.3") + d(330,"say","a teacher trains a student","dist","mix-0.3") + d(490,"say",RED("soft answers tell more"),"soft:teacher","mix-0.3") + d(330,"say","each step costs a little quality","mix","quiz-0.4"),
 [(380,"say","8 billion parameters at 8&nbsp;bits")], [(650,"eq",RED("8 GB"),"answer")],
 "Fewer bits, fewer weights, or a smaller student. Keep what matters", "21.14 In-context learning", r'''
const A = grp(0.1, "quant-0.3"); add("rect", { x: 660, y: 330, width: 230, height: 430, rx: 34, fill: "#fbf8f1", stroke: INK, "stroke-width": 9 }, A); tx(A, 775, 840, "phone", "q"); const ab = add("rect", { x: 130, y: 280, width: 420, height: 480, rx: 12, fill: BLUE }, A); tx(A, 340, 510, "14 GB", "xl on"); tx(A, 340, 610, "7 billion × 16 bits", "sm on", "ask:sixteen"); tx(A, 340, 840, "the model", "q"); 
// The weights as dots on a line, then moved to the nearest level.
const u = rnd(17), n01 = () => Math.sqrt(-2 * Math.log(u())) * Math.cos(2 * Math.PI * u()), w = range(420).map(() => Math.max(-1, Math.min(1, 0.33 * n01()))), H = grp("quant-0.1", "err-0.3"), HX = (v) => 560 + v * 440, bin = {}, pile = (vs, q) => { const c = {}; return vs.map((v) => { const k = Math.round(v * q); c[k] = (c[k] || 0) + 1; return c[k]; }); }, h0 = pile(w, 24), lv = (v, s = 1) => s * (2 * Math.min(15, Math.max(0, Math.round((v / s + 1) * 7.5))) / 15 - 1), wq = w.map((v) => lv(v)), h1 = pile(wq, 15), hd = w.map(() => dot(H, 0, 0, 7, BLUE)); add("line", { x1: 95, x2: 1025, y1: 850, y2: 850, stroke: INK, "stroke-width": 5 }, H); const lg = range(16).map((i) => add("line", { x1: HX(-1 + 2 * i / 15), x2: HX(-1 + 2 * i / 15), y1: 855, y2: 895, stroke: RED, "stroke-width": 8 }, H)); [-1, 0, 1].forEach((v) => tx(H, HX(v), 965, fix(v), "q"));
// Errors go up and down, and their sum stays small.
const E = grp("err-0.1", "out-0.3"), er = w.slice(0, 40).map((v, i) => wq[i] - v), eb = er.map((e, i) => add("rect", { x: 98 + i * 23.2, width: 18, fill: e > 0 ? RED : BLUE }, E)); add("line", { x1: 95, x2: 1025, y1: 350, y2: 350, stroke: INK, "stroke-width": 4 }, E); tx(E, 95, 130, "one error for each weight", "q", null, null, "start"); add("line", { x1: 95, x2: 1025, y1: 760, y2: 760, stroke: INK, "stroke-width": 4 }, E); const es = stroke(E, INK, 9); tx(E, 95, 590, "their running sum", "q", "err:sum-0.6", null, "start");
// One very big weight pulls the levels apart.
const O = grp("out-0.1", "prune-0.3"), OX = (v) => 560 + v * 440, od = range(60).map((i) => ({ v: w[i] * 0.45, e: dot(O, 0, 0, 11, BLUE) })), big = dot(O, 0, 420, 24, RED), oh = pile(od.map((d) => d.v), 14); add("line", { x1: 95, x2: 1025, y1: 700, y2: 700, stroke: INK, "stroke-width": 5 }, O); const ol = range(16).map(() => add("line", { y1: 705, y2: 755, stroke: RED, "stroke-width": 8 }, O)), ot = tx(O, 560, 840, "", "");
// A matrix that loses its small weights, and then whole rows.
const P = grp("prune-0.1", "dist-0.3"), v2 = rnd(23), pv = range(12).map((i) => range(12).map(() => { const x = v2() * 2 - 1; return Math.sign(x) * Math.abs(x) ** 1.6 * (i % 4 === 2 ? 0.45 : 1); })), pc = range(12).map((i) => range(12).map((j) => add("rect", { x: 97 + j * 77.5, y: 77 + i * 77.5, width: 73, height: 73, rx: 7 }, P)));
const D = grp("dist-0.1", "mix-0.3"); add("rect", { x: 120, y: 110, width: 330, height: 330, rx: 16, fill: BLUE }, D); tx(D, 285, 295, "teacher", "lg on"); const sg = grp("dist:small", null, D); add("rect", { x: 780, y: 210, width: 190, height: 190, rx: 14, fill: RED }, sg); tx(sg, 875, 460, "student", "red"); add("path", { d: arrow(470, 300, 760, 300, 14), fill: INK }, sg); const sf = grp("soft-0.1", null, D); [["label", 330, [1, 0, 0], "soft:label"], ["teacher", 800, [0.7, 0.25, 0.01], "soft:teacher"]].forEach(([s, x, p, m], k) => { const g = grp(m, null, sf), b = barrow(g, [x - 120, x, x + 120], 90, 900, k ? RED : "#8a8578"); b(p.map((q) => 300 * q)); add("line", { x1: x - 180, x2: x + 180, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, g); ["cat", "lynx", "car"].forEach((c, i) => tx(g, x + (i - 1) * 120, 960, c, "sm")); tx(g, x, 1030, s, "q"); if (k) ["70%", "25%", "1%"].forEach((c, i) => tx(g, x + (i - 1) * 120, 880 - 300 * p[i], c, "sm")); });
const M = grp("mix-0.1", "quiz-0.4"), ms = [["start", 14, 1], ["student", 7, 0.96], ["pruned", 5, 0.93], ["4 bits", 1.25, 0.9]]; const mb = barrow(M, range(4).map((i) => 205 + i * 237), 170, 880, BLUE); ms.forEach(([s, g], i) => { tx(M, 205 + i * 237, 955, s, ""); }); tx(M, 95, 130, "size", "blue", null, null, "start"); tx(M, 95, 200, "quality", "red", null, null, "start"); const ml = stroke(M, RED, 10, { d: poly(ms.map(([, , q], i) => [205 + i * 237, 250 + (1 - q) * 900])) }); add("line", { x1: 95, x2: 1025, y1: 880, y2: 880, stroke: INK, "stroke-width": 5 }, M);
const Q = grp("quiz-0.2"); range(8).forEach((i) => add("rect", { x: 110 + i * 113, y: 400, width: 100, height: 100, rx: 8, fill: BLUE }, Q)); tx(Q, 560, 590, "8 bits", "lg"); tx(Q, 560, 720, "= 1 byte", "lg red", "answer:one-0.2");
lesson((t) => {
  const g = go("grid:nearest", 1.5); hd.forEach((e, i) => { const a = go(at("quant") + 0.1 + (i % 60) * 0.012, 0.4); set(e, { cx: HX(lerp(w[i], wq[i], g)), cy: 842 - lerp(h0[i] * 14, h1[i] * 8.8, g), o: a, fill: blend(BLUE, RED, g) }); }); lg.forEach((e, i) => { e.style.opacity = go(at("grid:sixteen") + i * 0.04 - 0.2, 0.3); });
  const el = line("err", 1.6); eb.forEach((e, i) => { const h = Math.abs(er[i]) * 2100 * clamp(el * 40 - i); set(e, { y: er[i] > 0 ? 350 - h : 350, height: h }); }); let s = 0; const pts = [[95, 760]]; er.forEach((e, i) => { s += e; pts.push([98 + (i + 1) * 23.2, 760 - s * 900]); }); es.setAttribute("d", poly(pts.slice(0, 1 + Math.round(40 * line("err:sum", 1.4)))));
  const o = go("out:big", 1), so = lerp(0.5, 1, o); big.setAttribute("cx", OX(lerp(0.4, 0.97, o))); set(big, { cy: 676, o: o }); ol.forEach((e, i) => set(e, { x1: OX(so * (-1 + 2 * i / 15)), x2: OX(so * (-1 + 2 * i / 15)) })); od.forEach((d, i) => set(d.e, { cx: OX(d.v), cy: 685 - oh[i] * 23 })); ot.textContent = o < 0.5 ? "many levels for the small weights" : "few levels left for the small weights";
  const pz = go("prune:zero#2", 1), st = go("struct:rows", 1), un = go("struct-0.1", 0.6); pc.forEach((r, i) => r.forEach((e, j) => { const v = pv[i][j], sm = Math.abs(v) < 0.3, dead = i % 4 === 2; set(e, { fill: v > 0 ? RED : BLUE, "fill-opacity": Math.max(0.05, (0.12 + 0.88 * Math.abs(v))), o: sm ? 1 - pz * (1 - 0.0) + (dead ? 0 : go("struct:rows", 1) * pz) * 0 : dead ? 1 - st : 1 }); }));
  mb(ms.map(([, v], i) => 36 * v * go(at("mix") + i * 0.5)));
});
''')

# ---------------------------------------------------------------- 21.14
p21("21.14-in-context-learning", "In-context learning", "frozen-0.3",
 d(330,"say",BLUE("not one weight has changed"),"frozen","copy-0.3") + d(330,"say","what comes next?","copy","head-0.3") + d(330,"say","head 1: mark the word before","head","ind-0.3") + d(540,"say","head 2: where was red before?","head:second","ind-0.3") + d(330,"say","an induction head","ind","jump-0.3") + d(430,"say",RED("find, step, copy"),"ind:copies","jump-0.3") + d(330,"say","it appears quite suddenly","jump","reg-0.3")
 + d(330,"say","from pairs of numbers to a line","reg","gd-0.3") + d(330,"say","one layer ≈ one step of gradient descent","gd","bayes-0.3") + d(600,"eq",RED("layer <span id='ly'></span>"),"steps","bayes-0.3") + d(330,"say","or: which task is this?","bayes","open-0.3") + d(330,"say","small models only: open research","open","quiz-0.4"),
 [(380,"say","new chat: does it still know your examples?")], [(660,"eq",RED("no"),"answer")],
 "The weights learn how to learn. The prompt says what", "22.1 What it means to generate", r'''
const A = grp(0.1, "copy-0.3"), pr = [["sea", "mer"], ["sky", "ciel"], ["dog", "chien"]]; pr.forEach(([a, b], i) => { const y = 240 + i * 150; tx(A, 300, y, a, "lg", "ask:" + a, null, "end"); add("path", { d: arrow(350, y - 22, 480, y - 22, 10), fill: INK, "data-in": "ask:" + a }, A); tx(A, 530, y, b, "lg" + (i === 2 ? " red" : ""), "ask:" + (i === 2 ? "chien" : b), null, "start"); }); const fz = grp("frozen-0.1", null, A), uu = rnd(9); range(48).forEach((i) => add("rect", { x: 97 + (i % 16) * 58, y: 720 + Math.floor(i / 16) * 58, width: 54, height: 54, rx: 5, fill: BLUE, "fill-opacity": (0.2 + 0.7 * uu()).toFixed(2) }, fz)); tx(fz, 560, 960, "the weights: all the same", "blue");
// red 4 blue 7 red → 4
const C = grp("copy-0.1", "jump-0.3"), cw = ["red", "4", "blue", "7", "red", "4"], cx = range(6).map((i) => 172 + i * 155), cc = cw.map((w, i) => chip(C, cx[i], 560, 135, i === 5 ? "?" : w, i === 5 ? {} : { i: at("copy") + 0.1 + i * 0.3 })), mk = range(4).map((i) => { const g = grp(at("head:before") - 0.2 + i * 0.25, null, C); arc(g, cx[i + 1] - 10, cx[i] + 10, 510, 95, "#9a968c", 6); tx(g, cx[i + 1], 655, "after " + cw[i], "tiny q"); return g; }), look = arc(C, cx[4], cx[0], 500, 330, RED, 11), stp = add("path", { d: arrow(cx[0], 770, cx[1], 770, 13), fill: GOLD }, C), cpy = add("path", { d: `M${cx[1]} 700C${cx[1]} 960 ${cx[5]} 960 ${cx[5]} 700`, fill: "none", stroke: RED, "stroke-width": 11 }, C), n1 = tx(C, (cx[0] + cx[4]) / 2, 235, "seen before", "red"), n2 = tx(C, cx[0] + 60, 840, "one step", "shade"), n3 = tx(C, 720, 955, "copy", "red");
const J = grp("jump-0.1", "reg-0.3"); add("path", { d: "M95 75V1005H1025", fill: "none", stroke: INK, "stroke-width": 5 }, J); tx(J, 1015, 985, "training", "sm q", null, null, "end"); const jl = stroke(J, INK, 10), jh = stroke(J, RED, 10); tx(J, 120, 130, "error", "", null, null, "start"); tx(J, 1000, 260, "induction heads", "red", "jump:suddenly", null, "end");
// Points on a line, and a line that turns until it fits.
const G = grp("reg-0.1", "bayes-0.3"), P = plane({ x: [-3, 3], y: [-3, 3], parent: G }), d0 = [-2.4, -1.7, -1.0, -0.2, 0.6, 1.3], ns = [0.15, -0.2, 0.1, 0.18, -0.12, 0.05], pts = d0.map((x, i) => [x, 0.9 * x + 0.4 + ns[i]]), pd = pts.map(([x, y]) => dot(G, P.X(x), P.Y(y), 17, INK)), ln = stroke(G, BLUE, 11), qx = 2.3, ql = add("line", { x1: P.X(qx), x2: P.X(qx), y1: P.Y(-3), y2: P.Y(3), stroke: GOLD, "stroke-width": 8, "stroke-dasharray": "14 12", "data-in": "reg:new" }, G), qd = dot(G, P.X(qx), 0, 22, RED), er = pts.map(() => add("line", { stroke: RED, "stroke-width": 6 }, G)); tx(G, P.X(qx) - 25, P.Y(-2.7), "new x", "shade", "reg:new", null, "end");
let W = [0, 0]; const it = [W], eta = 0.45; for (let k = 0; k < 6; k++) { const g = pts.reduce((s, [x, y]) => { const e = W[0] * x + W[1] - y; return [s[0] + e * x / 6, s[1] + e / 6]; }, [0, 0]); W = [W[0] - eta * g[0], W[1] - eta * g[1]]; it.push(W); }
const B = grp("bayes-0.1", "open-0.3"), bn = ["English to French", "capital cities", "opposites", "sentiment"], bb = bn.map((s, i) => { tx(B, 95, 190 + i * 215, s, "", null, null, "start"); return add("rect", { x: 95, y: 215 + i * 215, height: 90, rx: 8, fill: i ? BLUE : RED }, B); });
const O = grp("open-0.1", "quiz-0.4"); add("rect", { x: 100, y: 660, width: 170, height: 170, rx: 14, fill: BLUE }, O); tx(O, 185, 895, "small models", "", null, null); add("rect", { x: 420, y: 130, width: 600, height: 700, rx: 20, fill: "none", stroke: INK, "stroke-width": 9, "stroke-dasharray": "24 18" }, O); tx(O, 720, 530, "?", "xl", "open:big"); tx(O, 720, 895, "big models", "");
const Q = grp("quiz-0.2"); add("rect", { x: 110, y: 240, width: 400, height: 560, rx: 20, fill: "#fbf8f1", stroke: INK, "stroke-width": 7 }, Q); range(10).forEach((i) => add("rect", { x: 150, y: 285 + i * 48, width: 220 + (i * 37) % 100, height: 24, rx: 10, fill: RED }, Q)); add("rect", { x: 610, y: 240, width: 400, height: 560, rx: 20, fill: "#fbf8f1", stroke: INK, "stroke-width": 7 }, Q); tx(Q, 310, 880, "10 examples", ""); tx(Q, 810, 880, "new chat", ""); const qe = tx(Q, 810, 550, "?", "xl q", null, "answer"), qz = tx(Q, 810, 540, "empty", "lg red", "answer+0.2");
lesson((t) => {
  const f = go("ind:finds"), s = go("ind:step"), c = go("ind:copies"); look.style.opacity = Math.max(go("head:seen"), f); n1.style.opacity = go("head:seen"); stp.style.opacity = s; n2.style.opacity = s; cpy.style.opacity = c; n3.style.opacity = c; mk.forEach((g, i) => { if (i > 0) g.style.opacity = Number(g.style.opacity) * (1 - 0.75 * f); }); set(cc[5].t, { text: c > 0.5 ? "4" : "?", class: c > 0.5 ? "red" : "q" }); [0, 4].forEach((i) => cc[i].r.setAttribute("stroke", t > at("head:seen") ? RED : INK)); cc[1].r.setAttribute("stroke", s > 0.5 ? GOLD : INK);
  const j = Math.max(0.01, line("jump", 4.2)), sg = (x) => 1 / (1 + Math.exp(-(x - 0.5) * 34)); jl.setAttribute("d", poly(range(161).filter((i) => i / 160 <= j).map((i) => { const x = i / 160; return [95 + 930 * x, 1005 - 60 - 780 * (0.18 + 0.37 * Math.exp(-x * 9) + 0.33 * (1 - sg(x)) + 0.08 * (1 - x))]; }))); jh.setAttribute("d", poly(range(161).filter((i) => i / 160 <= j).map((i) => [95 + 930 * i / 160, 985 - 690 * sg(i / 160)])));
  pd.forEach((e, i) => { e.style.opacity = go(at("reg:points") + i * 0.12, 0.3); }); const k0 = clamp((t - at("gd:step")) / 1), kk = t < at("gd:step") ? 0 : t < at("steps") ? ease1(k0) : 1 + Math.min(5, (t - at("steps")) / 1.1), a = Math.min(5, Math.floor(kk)), fr = kk - a, m = [0, 1].map((q) => lerp(it[a][q], it[a + 1][q], ease1(fr))); const show1 = go("reg:predict"), pre = t < at("gd") - 0.2 ? 1 : 0, ab = pre ? it[6] : m; set(ln, { d: P.path((x) => ab[0] * x + ab[1], -3, 3), o: pre ? show1 : go("gd-0.1") }); set(qd, { cy: P.Y(ab[0] * qx + ab[1]), o: pre ? show1 : go("gd-0.1") }); er.forEach((e, i) => { const [x, y] = pts[i]; set(e, { x1: P.X(x), x2: P.X(x), y1: P.Y(y), y2: P.Y(ab[0] * x + ab[1]), o: pre ? 0 : go("gd-0.1") }); }); $("ly").textContent = Math.min(6, Math.max(1, Math.round(kk)));
  const b = go("bayes:examples", 1.4), p0 = [0.25, 0.25, 0.25, 0.25], p1 = [0.94, 0.03, 0.02, 0.01]; bb.forEach((e, i) => e.setAttribute("width", 920 * lerp(p0[i], p1[i], b)));
});
function ease1(x) { x = clamp(x); return x * x * (3 - 2 * x); }
''')
