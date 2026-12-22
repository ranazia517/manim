"""Module B, How we got here: words and pictures of its five lessons."""
from kit import *

VAS = "Vaswani et al., Attention Is All You Need (2017): https://arxiv.org/abs/1706.03762"

script("B1-talking-machines", title="Talking machines before AI", yt="ELIZA: The 1966 Chatbot That Fooled People | ABC of LLMs B1",
 about="Computers were chatting with people in 1966. A program called ELIZA seemed to listen with great care, and some people opened their hearts to it. Look inside, and you find only a handful of rules.",
 learn=["Who built ELIZA, and when", "How a rule turns your words into a reply", "Why ELIZA understood nothing", "Why hand-written rules were not enough"],
 refs=["Joseph Weizenbaum, ELIZA, a Computer Program for the Study of Natural Language Communication (1966): https://doi.org/10.1145/365153.365168", "Joseph Weizenbaum, Computer Power and Human Reason (1976), a book on how people reacted to ELIZA"],
 tags=["ELIZA", "first chatbot", "history of AI", "Joseph Weizenbaum"],
 lines=[
 ("open", "Computers were talking long before ChatGPT. In 1966, Joseph Weizenbaum built a program called ELIZA.", .8, "1966"),
 ("chat", "You typed, I need some help. And ELIZA replied, What would it mean to you if you got some help?", 1),
 ("wow", "It felt like someone was listening with great care. Some people opened their hearts to it.", .8),
 ("trick", "But look inside, and you find only rules. Find the words, I need. Keep what comes after them. Put that into a ready-made sentence.", 1, "Look inside"),
 ("apply", "So, I need a holiday, becomes, What would it mean to you if you got a holiday?", 1),
 ("none", "And when no rule matched, it had a few polite lines ready. Such as, please go on.", .9),
 ("rules", "For decades, many talking programs worked this way. People wrote every rule by hand.", .8, "Why rules were not enough"),
 ("limit", "But there are far too many ways to say the same thing. Nobody can write a rule for each one.", 1),
 ("quiz", "Your turn. You type, I need a new bicycle. What does ELIZA say?", 4.5, "Your turn"),
 ("answer", "What would it mean to you if you got a new bicycle? You just ran the program in your head.", 1),
 ("end", "The first chatbots followed rules. They did not learn.", 1)])

script("B2-counting-words", title="Counting words", yt="How Your Phone Guesses the Next Word (N-grams) | ABC of LLMs B2",
 about="The oldest way to guess the next word is to count. We take Alice in Wonderland, count what follows each word, and build the smallest language model there is. Then we let it write, and see why it was not enough.",
 learn=["How counting can predict the next word", "What an n-gram model is", "Real counts from Alice in Wonderland", "Why looking back only a few words fails"],
 refs=["Lewis Carroll, Alice's Adventures in Wonderland, the text we counted: https://www.gutenberg.org/ebooks/11", "Claude Shannon, A Mathematical Theory of Communication (1948), which writes text this way: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x", "Jurafsky and Martin, Speech and Language Processing, chapter on n-gram language models (free): https://web.stanford.edu/~jurafsky/slp3/"],
 tags=["n-gram", "predictive text", "bigram model", "Alice in Wonderland", "language model"],
 lines=[
 ("phone", "Your phone guesses your next word. How can a machine do that? The oldest trick is to count.", .8, "Guess by counting"),
 ("book", "Take one book, Alice in Wonderland. It has about twenty seven thousand words.", .8),
 ("count", "Find every the, and write down the word that comes next. Queen, sixty five times. King, sixty. Gryphon, fifty three.", 1.1, "What comes after the?"),
 ("white", "Now look at the word white. It comes thirty times. And twenty two times, the next word is rabbit.", .9),
 ("guess", "So after white, guess rabbit. This is a tiny language model. It is called an n-gram model.", .9),
 ("chain", "Now let it write a whole line by itself.", 3.6, "Let it write"),
 ("odd", "It sounds a bit like English, but it means nothing.", .7),
 ("why", "It looks back at one word only. It has already forgotten how the sentence began.", .9),
 ("more", "Looking back three or four words helps. But most longer phrases were never written before. Then there is nothing to count.", 1),
 ("quiz", "Your turn. In this book, the word mock comes fifty six times. What follows it?", 4.5, "Your turn"),
 ("answer", "Turtle, every single time. The Mock Turtle is one of the characters.", 1),
 ("end", "Count what came next before, and guess it again.", 1)])

script("B3-learn-from-examples", title="Machines that learn from examples", yt="How Machines Learn From Examples, Explained Visually | ABC of LLMs B3",
 about="Is a comment kind or angry? Instead of writing rules, we show a machine many examples and let it find the pattern. Watch a line move, mistake by mistake, until it works. That is the idea behind every neural network.",
 learn=["Why rules break so easily", "What it means to train on examples", "How mistakes move the machine", "How this leads to neural networks and LLMs"],
 refs=["Frank Rosenblatt, The Perceptron (1958): https://doi.org/10.1037/h0042519", "LeCun, Bengio and Hinton, Deep Learning, Nature (2015): https://doi.org/10.1038/nature14539", "Google, Machine Learning Crash Course (free): https://developers.google.com/machine-learning/crash-course"],
 tags=["machine learning explained", "neural network", "training data", "learning from examples"],
 lines=[
 ("open", "Is this comment kind, or angry? You know at once. How could a computer know?", .9, "Kind or angry?"),
 ("rule", "First idea. Write a rule. If it says good, it is kind. Then someone writes, not good at all.", 1),
 ("flip", "Second idea. Show the machine many comments, each with the right answer. Let it find the pattern.", .9, "Learn from examples"),
 ("plot", "Each dot is one comment. Further right means more warm words. Further up means more harsh words. Blue ones are kind, red ones are angry.", 1),
 ("start", "The machine draws a line to split them. The first line is bad.", .7),
 ("learn", "Every mistake pushes the line a little. Then it tries again, and again. Nobody tells it where the line belongs.", 1.6),
 ("fresh", "Now comes a new comment. It lands on the kind side. So the machine says, kind.", 1),
 ("net", "A neural network does this with a huge number of small parts. It can find patterns far more twisted than a line.", 1, "From a line to an LLM"),
 ("llm", "An LLM is a neural network too. Its examples come from text, and the right answer is always the next word.", 1),
 ("quiz", "Your turn. All its examples were about films. Now it gets a comment about a restaurant. Will it do as well?", 4.5, "Your turn"),
 ("answer", "Maybe not. It only knows what its examples showed it. Something new can trip it up.", 1),
 ("end", "Do not write the rules. Show the examples.", 1)])

script("B4-the-transformer", title="2017: the transformer", yt="The 2017 Idea Behind ChatGPT: The Transformer | ABC of LLMs B4",
 about="In 2017, eight researchers at Google published a paper with a bold name: Attention Is All You Need. Its design, the transformer, lets words look at each other. Nearly every large language model still uses it.",
 learn=["Why older networks forgot the start of a sentence", "What attention does, in one example", "Why transformers train so much faster", "Where the transformer is used today"],
 refs=[VAS, "Levesque, Davis and Morgenstern, The Winograd Schema Challenge, the source of the trophy puzzle (2012): https://cdn.aaai.org/ocs/4492/4492-21843-1-PB.pdf", "Jay Alammar, The Illustrated Transformer: https://jalammar.github.io/illustrated-transformer/"],
 tags=["transformer", "attention is all you need", "how ChatGPT works", "attention mechanism"],
 lines=[
 ("open", "The trophy does not fit in the bag, because it is too big. What is too big?", 1.3, "What is it?"),
 ("you", "The trophy. You looked back through the sentence, and joined it to the right word.", 1),
 ("before", "Older networks read one word after another. By the end of a long text, the beginning had faded.", 1, "Before 2017"),
 ("paper", "In 2017, eight researchers at Google published a paper. Attention is all you need. Their design is called the transformer.", 1, "The transformer"),
 ("look", "In a transformer, words look at each other directly. Each word finds out which others matter to it. So it can look straight at trophy.", 1.2),
 ("fast", "And there is a second gift. Words need not wait in line. Many small calculators can work at the same time, so training is much faster.", 1.2),
 ("use", "It was built to translate. Soon it was writing stories and code. Nearly every large language model today is built on it.", 1, "Where it is today"),
 ("quiz", "Your turn. Change one word. The trophy does not fit in the bag, because it is too small. What is too small?", 4.5, "Your turn"),
 ("answer", "The bag. One small change, and it now points to another word.", 1),
 ("end", "The big idea of 2017: let the words look at each other.", 1)])

script("B5-gpt-1-to-today", title="From GPT-1 to today", yt="From GPT-1 to Today: How AI Grew So Fast | ABC of LLMs B5",
 about="In June 2018, GPT-1 was a small dot. Two years later, GPT-3 was about 1,500 times bigger. See the sizes side by side, the day ChatGPT opened the door to everyone, and what has changed since.",
 learn=["How fast the GPT models grew, drawn to scale", "What was new about ChatGPT", "What models learned to do after 2022", "Why size is no longer the whole story"],
 refs=["OpenAI, Improving Language Understanding by Generative Pre-Training, GPT-1 (2018): https://openai.com/index/language-unsupervised/", GPT2 if "GPT2" in globals() else "Radford et al., Language Models are Unsupervised Multitask Learners, GPT-2 (2019): https://openai.com/index/better-language-models/", "Brown et al., Language Models are Few-Shot Learners, GPT-3 (2020): https://arxiv.org/abs/2005.14165", "OpenAI, Introducing ChatGPT (30 November 2022): https://openai.com/index/chatgpt/", "OpenAI, GPT-4 Technical Report, which reads pictures and gives no size (2023): https://arxiv.org/abs/2303.08774", "OpenAI, Learning to Reason with LLMs (2024): https://openai.com/index/learning-to-reason-with-llms/"],
 tags=["history of ChatGPT", "GPT-1", "GPT-3", "timeline of AI"],
 lines=[
 ("one", "June 2018. OpenAI makes GPT-1. It holds 117 million numbers. Let us draw it as a small dot.", 1, "Small beginnings"),
 ("two", "2019. GPT-2 has one and a half billion.", 1),
 ("three", "2020. GPT-3 has 175 billion. Show it a few examples, and it can do tasks that it was not trained for.", 1.3),
 ("chat", "Then, at the end of November 2022, comes ChatGPT. A model trained to be helpful, in a simple chat window. Now anyone can use one.", 1, "ChatGPT opens the door"),
 ("race", "Others join in. Claude, Gemini, Llama, DeepSeek, Qwen, and many more.", 1),
 ("new", "And the models learn new things. To look at pictures. To work through a hard problem in steps. To use tools and finish longer jobs.", 1, "New abilities"),
 ("size", "Are they still growing? Many companies no longer say how big their models are. And better training can matter as much as size.", 1),
 ("quiz", "Your turn. How many times bigger was GPT-3 than GPT-1? Ten, one hundred, or more than a thousand?", 4.5, "Your turn"),
 ("answer", "More than a thousand. About fifteen hundred times bigger, in only two years.", 1),
 ("end", "First they grew. Then they became helpful. Now they use tools.", 1)])
