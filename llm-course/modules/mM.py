"""Module M, Memory: words and pictures of its four lessons."""
from kit2 import *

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
 refs=["Our own test: GPT-2 Large, 100 new tokens after a text of 100, with and without the cache: https://huggingface.co/openai-community/gpt2-large", "Anthropic, prompt caching, seen 22 December 2026: https://platform.claude.com/docs/en/build-with-claude/prompt-caching",
       "Google, Gemini API pricing, seen 22 December 2026: https://ai.google.dev/gemini-api/docs/pricing", OA, DS],
 tags=["KV cache", "prompt caching", "LLM inference", "AI cost"],
 lines=[
 ("open", "Imagine reading a book aloud. But before each new word, you must read the whole book again, from page one.", .9, "From page one?"),
 ("again", "A simple language model would work just like that. For every new token, it looks at all the tokens before it.", 1),
 ("count", "Say it reads a hundred tokens and writes a hundred more. Then it would process almost fifteen thousand tokens. For an answer of a hundred.", 1.1, "So much work"),
 ("keep", "But the old tokens have not changed. So their results have not changed. The trick is to keep them. For each token, the model saves two small lists, called the key and the value.", 1.2, "Keep the results"),
 ("name", "This store is the K V cache. Now each new token is processed only once, and it looks up the rest.", 1, "The KV cache"),
 ("test", "@T@", 1.2, "Our test"),
 ("room", "There is a price. The store takes memory, and it grows with every token. That is one reason why very long texts are expensive.", 1.1),
 ("prompt", "The same idea works between questions. If many questions begin with the same long text, the service can keep that work. This is prompt caching.", 1.1, "Prompt caching"),
 ("price", "In December twenty twenty six, Anthropic, Google, OpenAI and DeepSeek all charge much less for text that is already in the cache. Often a tenth, or even less.", 1.1),
 ("quiz", "Your turn. You ask fifty questions about one long book. What comes first in each message, the book or the question?", 4.5, "Your turn"),
 ("answer", "The book. The start stays the same, so the work can be kept.", 1),
 ("end", "Do the work once. Keep it. Look it up.", 1)])
