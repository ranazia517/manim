"""Module Y, Tools on the market: words and pictures of its seven lessons.
Every price, name and feature was read on the makers' own pages on 22 December 2026."""
from kit import *

MADE = "This course is made with the help of Claude, one of the tools shown here. All tools are asked the same questions, in alphabetical order."
READ = " (read 22 December 2026)"
CHATGPT = "OpenAI, ChatGPT plans" + READ + ": https://chatgpt.com/pricing/"
CLAUDE = "Anthropic, Claude plans" + READ + ": https://claude.com/pricing"
GOOGLE = "Google, Gemini plans" + READ + ": https://gemini.google/subscriptions/"
GROK = "Grok plans" + READ + ": https://grok.com/pricing"
MS = "Microsoft, Copilot plans for individuals" + READ + ": https://www.microsoft.com/en-us/microsoft-365-copilot/personal"

script("Y1-who-makes-the-models", title="Who makes the models", yt="Who Makes ChatGPT, Claude, Gemini, Grok & DeepSeek? | ABC of LLMs Y1",
 about="A small number of companies make most of the models you hear about. Meet the makers and their models, as of December 2026, and learn the difference between the company that makes an app and the company that makes the model inside it.",
 learn=["The best-known makers and their models, December 2026", "Why most apps rent a model", "Why so few companies build the biggest ones"],
 refs=["OpenAI, models: https://developers.openai.com/api/docs/models", "Anthropic, models overview: https://platform.claude.com/docs/en/models/overview", "Google, Gemini models: https://ai.google.dev/gemini-api/docs/models", "Meta, Muse models: https://developer.meta.com/ai/models/muse-glimmer", "SpaceX, Grok and Cursor: https://grok.com/news/cursor-is-now-grok-build", "DeepSeek API docs: https://api-docs.deepseek.com/quick_start/pricing", "Alibaba, Qwen: https://huggingface.co/Qwen", "Moonshot AI, Kimi: https://huggingface.co/moonshotai", "Mistral AI, Mistral 5: https://mistral.ai/news/mistral-5/", "Epoch AI, How much does it cost to train frontier AI models?: https://epoch.ai/blog/how-much-does-it-cost-to-train-frontier-ai-models", MADE],
 tags=["who made ChatGPT", "AI companies", "OpenAI", "Anthropic", "DeepSeek", "Mistral"],
 lines=[
 ("open", "A small number of companies make most of the models you hear about. Here they are, in December 2026.", .7, "The makers"),
 ("us", "Anthropic makes Claude. Google makes Gemini. OpenAI makes GPT, the model inside ChatGPT.", .8),
 ("more", "Meta makes Muse, and before that it made Llama. And Grok now comes from SpaceX.", .9),
 ("china", "In China, Alibaba makes Qwen, DeepSeek makes a model with its own name, and Moonshot makes Kimi.", .8),
 ("france", "And in France, there is Mistral.", .9),
 ("apps", "But most apps do not make a model. They rent one from a maker, and put their own name on the front.", 1, "Makers and renters"),
 ("why", "Why so few makers? The biggest models need many thousands of special chips, and a very large amount of money.", 1),
 ("quiz", "Your turn. A homework app says, powered by Claude. Who made the model?", 4.5, "Your turn"),
 ("answer", "Anthropic made the model. Another company made the app around it.", 1),
 ("end", "Remember the maker. The version numbers will change.", 1)])
spoken("Y1-who-makes-the-models", Qwen="Quen")

script("Y2-the-big-assistants-compared", title="The big assistants compared", yt="ChatGPT vs Claude vs Copilot vs Gemini vs Grok | ABC of LLMs Y2",
 about="Five well-known assistants, the same four questions for each, December 2026: can you start free, can it search the web, can it make a picture, and where does it live? Then a ten-minute test that tells you which one suits you.",
 learn=["What all five have in common", "Where they really differ", "Why “which is smartest?” is the wrong question", "A fair test you can do yourself"],
 refs=[CHATGPT, CLAUDE, "Anthropic, Can Claude produce images?: https://support.claude.com/en/articles/9002504-can-claude-produce-images", "Microsoft, Copilot features: https://www.microsoft.com/en-us/microsoft-copilot/for-individuals/", GOOGLE, GROK, MADE],
 tags=["ChatGPT vs Claude", "ChatGPT vs Gemini", "best AI assistant", "Copilot", "Grok"],
 lines=[
 ("open", "ChatGPT, Claude, Copilot, Gemini and Grok. Let's ask all five the same questions. This is December 2026.", .8, "Same questions for all"),
 ("free", "Can you start for free? Yes, with all five. But every free plan has a limit.", .9),
 ("web", "Can it search the web? Again, yes, all five.", .8),
 ("pic", "Can it make a picture? Four of them can. Claude draws charts and diagrams, but not photos.", 1),
 ("home", "And where does it live? Copilot sits inside Word and Excel. Gemini sits inside Gmail and Docs. Grok sits next to X. The other two are mainly their own apps.", 1.1),
 ("best", "Which one is the smartest? The lead changes every few months. And a test score is not your work.", .9, "Which is best?"),
 ("try", "So test them yourself. Take three real tasks of your own. Give the same words to two assistants. Then compare.", 1.1),
 ("quiz", "Your turn. You write in Google Docs all day long. Which one would you try first?", 4.5, "Your turn"),
 ("answer", "Gemini, because it is already there. Then test it against one other.", 1),
 ("end", "The best one is the one that does your tasks well.", 1)])

script("Y3-free-or-paid", title="Free or paid?", yt="Should You Pay for ChatGPT, Claude or Gemini? | ABC of LLMs Y3",
 about="The price list of the big assistants in December 2026, from zero to a hundred dollars and more. What each step gives you, what money does not buy, and a simple rule for when to pay.",
 learn=["What the free plans give", "What you get at each price step", "What paying does not buy", "When it is worth paying"],
 refs=[CHATGPT, CLAUDE, GOOGLE, GROK, MS, "US prices per month without tax. Prices in your country may differ.", MADE],
 tags=["ChatGPT Plus worth it", "Claude Pro", "Gemini price", "AI subscription", "free AI"],
 lines=[
 ("open", "Do you have to pay for AI? Here is the price list for December 2026, in US dollars a month.", .8, "The price list"),
 ("free", "All five big assistants have a free plan. You get a limited amount, and sometimes a simpler model.", .9),
 ("small", "For less than ten dollars, you get more of it. One warning. ChatGPT Go may still show you ads.", 1),
 ("mid", "At twenty or thirty dollars, you get stronger models and more tools. That is for everyday work.", 1),
 ("top", "And from one hundred dollars, you mostly get more of everything. That is for people who use it all day.", 1),
 ("not", "But some things you cannot buy. Paying does not make every answer true. And it does not always make your words private.", 1.1, "What money does not buy"),
 ("how", "So start free. If you keep hitting the limit, pay for one month. Then ask, did I really use it?", 1, "When to pay"),
 ("quiz", "Your turn. You ask about five short questions a week. Free, or paid?", 4.5, "Your turn"),
 ("answer", "Free. You will probably never reach the limit.", 1),
 ("end", "Start free. Pay only when the limit stops you.", 1)])

script("Y4-open-model-families", title="Open model families", yt="Open AI Models Explained: Qwen, Gemma, DeepSeek, gpt-oss | ABC of LLMs Y4",
 about="Some models you can download and keep. Meet the best-known open families of December 2026, see how different their sizes are, and learn to read the one page that says what you may do with them: the licence.",
 learn=["The best-known open families, December 2026", "How big they are, and what they need", "Apache, MIT and own licences", "Three questions, in the right order"],
 refs=["Google, Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/", "Qwen4-35B-A3B, Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B", "Meta, Muse Glimmer 1.5, Apache 2.0: https://developer.meta.com/ai/models/muse-glimmer", "OpenAI, gpt-oss, Apache 2.0: https://openai.com/index/introducing-gpt-oss/", "DeepSeek-V4-Pro, MIT: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro", "Kimi K3 licence: https://github.com/MoonshotAI/Kimi-K3/blob/main/LICENSE", "Mistral 5: https://mistral.ai/news/mistral-5/", MADE],
 tags=["open source LLM", "open weights", "Qwen", "Gemma", "DeepSeek", "gpt-oss", "run AI locally"],
 lines=[
 ("open", "Some models you can download, and keep. They are called open models. These are well known families in December 2026.", .8, "The families"),
 ("list", "DeepSeek. Gemma, from Google. gpt-oss, from OpenAI. Kimi. Mistral. Muse Glimmer, from Meta. And Qwen, from Alibaba.", 1),
 ("size", "Their sizes are very different. Gemma twelve B has about twelve billion numbers inside. It can run on a laptop with sixteen gigabytes of memory.", 1, "How big?"),
 ("big", "DeepSeek V4 Pro has one thousand six hundred billion. That needs a large server, full of special chips.", 1.1),
 ("licence", "Next, read the license. Apache and MIT are short and generous. You may use the model, change it, and sell what you build.", 1, "What may I do?"),
 ("own", "Others write their own rules. Kimi K3, for example, asks large companies that sell it as a service to make a separate deal.", 1),
 ("order", "So ask three things, in this order. Does it fit my computer? Do the rules allow my plan? And then, is it good at my task?", 1.1),
 ("quiz", "Your turn. Your laptop has sixteen gigabytes. Which can you try? Gemma twelve B, or DeepSeek V4 Pro?", 4.5, "Your turn"),
 ("answer", "Gemma twelve B. The other one is more than a hundred times bigger.", 1),
 ("end", "First the size, then the license, then the test.", 1)])
spoken("Y4-open-model-families", Qwen="Quen", gpt_oss="GPT O S S")

script("Y5-tools-for-coding", title="Tools for coding", yt="Claude Code vs Codex vs Copilot vs Antigravity vs Grok Build | ABC of LLMs Y5",
 about="You can now build a program by describing it. But a chat, a helper in your editor and an agent work in very different ways. Here are the three kinds, five well-known tools of December 2026, and three rules that keep you safe.",
 learn=["Three kinds of coding tool", "Five well-known tools and how to start with each, December 2026", "Three safety rules", "What to do when it says “done”"],
 refs=["Google Antigravity, pricing" + READ + ": https://antigravity.google/pricing/", CLAUDE, "OpenAI, Codex pricing" + READ + ": https://chatgpt.com/codex/pricing/", "GitHub Copilot, plans" + READ + ": https://github.com/features/copilot/plans", "Cursor is now Grok Build: https://grok.com/news/cursor-is-now-grok-build", MADE],
 tags=["Claude Code", "Codex", "GitHub Copilot", "Antigravity", "Cursor", "Grok Build", "vibe coding"],
 lines=[
 ("open", "Today you can build a program by describing it in words. Three kinds of tools can help, and they are quite different.", .8, "Three kinds"),
 ("chat", "One is the chat you know. You ask, it writes some code, and you copy it over yourself.", .9),
 ("editor", "Two sits inside your code editor. You type, and it suggests what comes next. You press a key to say yes.", 1),
 ("agent", "Three is an agent. You give it a whole job. It reads your files, changes them, runs the tests, and tries again.", 1.1),
 ("names", "Five well known ones, in December 2026. Antigravity from Google. Claude Code. Codex from OpenAI. GitHub Copilot. And Grok Build, which used to be called Cursor.", .9, "Five tools"),
 ("cost", "Four of them let you start for free, with limits. Claude Code comes with a paid plan, from twenty dollars.", 1.1),
 ("rules", "Three rules keep you safe. Save a copy before it starts. Read what it changed. And give it no passwords.", 1.1, "Three rules"),
 ("quiz", "Your turn. The agent says, all done, everything works. What do you do now?", 4.5, "Your turn"),
 ("answer", "Run it yourself, and try to break it.", 1),
 ("end", "It can write the code. You still answer for it.", 1)])

script("Y6-tools-for-research-and-media", title="Tools for research, pictures, voice and video", yt="Best AI Tools for Research, Images, Voice & Video | ABC of LLMs Y6",
 about="A chatbot is not always the best tool. For research, pictures, voice and video there are tools made for the job. Here is what each kind does, as of December 2026, and why you should always keep your own copy.",
 learn=["Research tools that show their sources", "A notebook that answers only from your files", "Tools for pictures, voice and video", "Why to keep your own copy"],
 refs=["Perplexity, plans" + READ + ": https://www.perplexity.ai/hub/pricing", "Google, Gemini Notebook help (formerly NotebookLM): https://support.google.com/notebooklm/answer/16269187?hl=en", "ElevenLabs, text to speech: https://elevenlabs.io/text-to-speech", "Kokoro, the open voice of this course: https://huggingface.co/hexgrad/Kokoro-82M", "Google, Gemini Omni: https://gemini.google/overview/video-generation/", "Runway, Gen-4.5: https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5", "OpenAI, What to know about the Sora discontinuation: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation", MADE],
 tags=["NotebookLM", "Gemini Notebook", "Perplexity", "AI video generator", "ElevenLabs", "AI images"],
 lines=[
 ("open", "A chatbot is not always the best tool. Here are four jobs, and tools that are made for them. December 2026.", .8, "Four jobs"),
 ("web", "For research, pick one that shows its sources. Perplexity searches the web, and puts the links next to the answer.", 1, "Research"),
 ("note", "Gemini Notebook, which used to be called NotebookLM, does it another way. It answers from the files that you give it.", 1),
 ("pic", "For pictures, describe what you want to ChatGPT, Copilot, Gemini or Grok. Then check the small things, like hands and letters.", 1, "Pictures, voice, video"),
 ("voice", "For a voice, ElevenLabs can read your text aloud in many languages. The voice you hear right now is Kokoro. It is free and open.", 1),
 ("video", "And for video, Gemini and Runway can turn a sentence into a short clip, a few seconds long.", 1),
 ("gone", "But tools can disappear. OpenAI closed its video app, Sora, in April 2026. So always keep your own copy of your work.", 1.1, "Keep a copy"),
 ("quiz", "Your turn. You have five PDF files from school. You want answers from those files. Which tool fits?", 4.5, "Your turn"),
 ("answer", "Gemini Notebook. And it shows you the place in the file, so you can check.", 1),
 ("end", "Pick the tool for the job, and keep your own copy.", 1)])

script("Y7-how-to-choose", title="How to choose", yt="Which AI Should You Use? 5 Questions That Decide | ABC of LLMs Y7",
 about="New tools appear every week, but the way to choose stays the same. Five questions, always in the same order: is it secret, must it be right, is it only words, where is your work, and is free enough?",
 learn=["Five questions that work for any tool", "Why the secret comes first", "How to walk through a real example"],
 refs=["UK National Cyber Security Centre, ChatGPT and large language models: what's the risk?: https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk", "NIST, AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework", "Lessons D2 (what never to type), Y4 (open models) and Y6 (tools for each job) of this course.", MADE],
 tags=["which AI to use", "best AI tool", "how to choose AI", "AI decision tree"],
 lines=[
 ("open", "So many tools. How do you choose? Ask five questions, always in the same order.", .8, "Five questions"),
 ("secret", "One. Is it secret? Then use only a tool that your work allows, or an open model on your own computer.", 1),
 ("right", "Two. Must it be exactly right? Then choose a tool that shows its sources, and check them.", 1),
 ("words", "Three. Is it only words? For a picture, a voice, a video or code, take a tool that is made for it.", 1),
 ("place", "Four. Where is your work already? The tool that sits in your email or your documents saves you time.", 1),
 ("free", "Five. Is free enough? Start there.", 1),
 ("try", "Let's try. A poster for the school fair. Is it secret? No. Must it be exact? Only the date. Is it only words? No. So we take a picture tool, on a free plan.", 1.2, "An example"),
 ("quiz", "Your turn. You want help to understand your own blood test. Which question stops you first?", 4.5, "Your turn"),
 ("answer", "Question one. It is private. Take out your name and numbers, and then talk to your doctor.", 1),
 ("end", "Five questions, and the tool almost chooses itself.", 1)])

# ---------------------------------------------------------------- Y1
page("Y1-who-makes-the-models", "Who makes the models", "us-0.3",
 d(330,"say","the maker, and its model","us","china-0.3") + d(430,"mid q","December 2026","us","apps-0.3") + d(330,"say","China and France","china","apps-0.3") + d(330,"say","Most apps rent a model","apps","why-0.3") + d(330,"say","Chips and money","why","quiz-0.4"),
 [(400,"say","“Powered by Claude.”"), (490,"say","Who made the model?")], [(640,"eq red","Anthropic","answer")],
 "Remember the maker. The version numbers will change.", "Y2 The big assistants compared", CARDS + r"""
const pair = (p, y, a, b) => { const g = G(p); chip(g, 105, y, 390, 128, a, INK); g.r = G(g); to(510, 610, y + 64, g.r); chip(g.r, 625, y, 390, 128, b, BLUE); return g; };
const A = G(), r1 = [["Anthropic", "Claude"], ["Google", "Gemini"], ["OpenAI", "GPT"], ["Meta", "Muse"], ["SpaceX", "Grok"]].map(([a, b], i) => pair(A, 120 + i * 172, a, b));
const B = G(), r2 = [["Alibaba", "Qwen"], ["DeepSeek", "DeepSeek"], ["Moonshot", "Kimi"], ["Mistral", "Mistral"]].map(([a, b], i) => pair(B, 190 + i * 172 + (i > 2 ? 90 : 0), a, b)); T(105, 150, "China", "q", B, "start"); const fr = T(105, 766, "France", "q", B, "start");
const D = G(), ph = [0, 1, 2].map((i) => { const g = put(G(D), 250 + i * 310, 640); box(-125, -230, 250, 460, INK, g, { rx: 34 }); box(-108, -196, 216, 390, CREAM, g, { rx: 12 }); T(0, -120, ["Homework", "Travel", "Recipes"][i], "bare sm", g); g.m = put(bot(g, [RED, BLUE, GREEN][i]), 0, 50, 0.62); return g; }), mk = chip(D, 330, 110, 460, 128, "a model maker", INK), ar = [0, 1, 2].map((i) => ln(`M560 250L${250 + i * 310} 395`, GOLD, 10, D));
const E = G(), chips = Array.from({ length: 160 }, (_, i) => { const g = G(E), x = 120 + (i % 16) * 56, y = 130 + Math.floor(i / 16) * 52; box(x, y, 42, 38, INK, g, { rx: 5 }); box(x + 12, y + 10, 18, 18, GOLD, g, { rx: 2 }); return g; }), coins = Array.from({ length: 24 }, (_, i) => { const g = put(G(E), 150 + (i % 8) * 116, 930 - Math.floor(i / 8) * 70); add("ellipse", { cx: 0, cy: 0, rx: 48, ry: 26, fill: GOLD, stroke: INK, "stroke-width": 5 }, g); return g; });
const Q = G(), qp = put(G(Q), 300, 540); box(-170, -300, 340, 620, INK, qp, { rx: 40 }); box(-148, -256, 296, 530, CREAM, qp, { rx: 14 }); T(0, -170, "Homework", "bare", qp); T(0, 225, "powered by Claude", "bare sm", qp).style.fontSize = "36px"; const qb = put(bot(qp, "#b0522d"), 0, 20, 0.85), w1 = chip(Q, 600, 330, 410, 140, "app: ?", INK), w2 = chip(Q, 600, 580, 410, 140, "model: ?", RED);
lesson((t) => {
  const w = ["us", "us:google-0.2", "us:openai-0.2", "more", "more:grok-0.2"], m = ["us:claude-0.2", "us:gemini-0.2", "us:gpt-0.2", "more:muse-0.2", "more:grok"]; const end = t > at("end-0.3");
  op(A, end ? go("end-0.2") : show(0.05, "china-0.3")); r1.forEach((g, i) => { op(g, end ? 1 : go(0.1 + i * 0.25)); op(g.r, end ? 1 : go(m[i])); });
  op(B, show("china-0.1", "apps-0.3")); r2.forEach((g, i) => { op(g, go(["china", "china:deepseek-0.2", "china:moonshot-0.2", "france"][i])); op(g.r, go(["china:quen-0.2", "china:model-0.2", "china:kimi-0.2", "france:mistral-0.2"][i])); }); op(fr, go("france"));
  op(D, show("apps-0.1", "why-0.3")); ph.forEach((g, i) => { op(g, go(`apps+${(i * 0.3).toFixed(1)}`)); op(g.m, go(`apps:rent+${(i * 0.25).toFixed(2)}`)); g.m.look(0, 0, t + i); op(ar[i], go(`apps:rent+${(i * 0.25).toFixed(2)}`)); }); op(mk, go("apps:maker-1"));
  op(E, show("why-0.1", "quiz-0.4")); chips.forEach((g, i) => op(g, go(`why+${(i * 0.022).toFixed(3)}`, 0.2))); coins.forEach((g, i) => op(g, go(`why:very+${(i * 0.05).toFixed(2)}`, 0.2)));
  op(Q, show("quiz-0.1", "end-0.4")); qb.look(0, 0, t); op(w1, go("quiz:who-0.3")); op(w2, go("quiz:who-0.3")); set(w2.t, { text: t > at("answer") ? "Anthropic" : "model: ?" }); set(w1.t, { text: t > at("answer:another-0.1") ? "another company" : "app: ?" });
});""")

# ---------------------------------------------------------------- Y2
page("Y2-the-big-assistants-compared", "The big assistants compared", "free-0.3",
 d(330,"mid q","December 2026","free","best-0.3") + d(410,"say","Free to start?","free","web-0.3") + d(410,"say","Can it search the web?","web","pic-0.3") + d(410,"say","Can it make a picture?","pic","home-0.3") + d(410,"say","Where does it live?","home","best-0.3") + d(330,"say","The lead keeps changing","best","try-0.3") + d(330,"say","Test with your own tasks","try","quiz-0.4"),
 [(400,"say","You live in Google Docs."), (490,"say","Which one first?")], [(640,"eq red","Gemini","answer")],
 "The best one is the one that does your tasks well", "Y3 Free or paid?", CARDS + r"""
const names = ["ChatGPT", "Claude", "Copilot", "Gemini", "Grok"], cols = [INK, "#b0522d", BLUE, GREEN, "#5a4a8a"];
const A = G(), rows = names.map((s, i) => { const g = G(A), y = 110 + i * 176; g.n = chip(g, 105, y, 330, 136, s, cols[i]); g.a = [["yes", "with limits"], ["yes", "web search"], i === 1 ? ["charts only", "no photos"] : ["yes", "with limits"], [["its own app", ""], ["its own app", ""], ["Word, Excel", "and Windows"], ["Gmail, Docs", "and Android"], ["next to X", ""]][i]].map(([u, v], j) => { const h = G(g), no = i === 1 && j === 2; if (j < 3) (no ? cross : tick)(510, y + 68, h, no ? RED : GREEN, 1.1); T(j < 3 ? 590 : 480, y + (v ? 62 : 86), u, "", h, "start"); if (v) T(j < 3 ? 590 : 480, y + 116, v, "q sm", h, "start"); return h; }); return g; });
const B = G(), cup = put(G(B), 0, 0); add("path", { d: "M-50 -60H50V-20Q46 30 0 36Q-46 30 -50 -20ZM-12 34H12V62H40V78H-40V62H-12Z", fill: GOLD }, cup); ln("M-50 -46H-78Q-78 0 -44 4M50 -46H78Q78 0 44 4", GOLD, 10, cup); const pd = [0, 1, 2, 3, 4].map((i) => { const x = 200 + i * 182; box(x - 76, 520, 152, 330, cols[i], B, { rx: 14 }); return T(x, 915, names[i], "sm", B); });
const D = G(), tk = ["my email", "my homework", "my recipe"].map((s, i) => chip(D, 120 + i * 300, 100, 280, 110, s, GOLD, "bare sm")), two = [0, 1].map((i) => { const g = G(D), x = 310 + i * 500; g.b = put(bot(g, [INK, BLUE][i]), x, 440, 1.05); g.s = [0, 1, 2].map((j) => { const h = G(g); sheet(x - 160, 610 + j * 125, 320, 105, h); ln(`M${x - 130} ${645 + j * 125}H${x + 90 - 40 * ((i + j) % 2)}M${x - 130} ${680 + j * 125}H${x + 40 + 40 * ((i + j) % 2)}`, GREY, 8, h); return h; }); return g; }), ar = [0, 1].map((i) => ln(`M560 225L${330 + i * 460} 290`, GOLD, 10, D));
const Q = G(), dc = G(Q); sheet(110, 170, 520, 660, dc); T(155, 260, "My report", "bare", dc, "start"); for (let i = 0; i < 7; i++) ln(`M155 ${330 + i * 62}H${580 - (i * 53) % 170}`, GREY, 9, dc); const qg = put(tile(330, 140, "Gemini", GREEN, Q), 840, 380), qo = put(tile(330, 140, "one other", "#5b6673", Q), 840, 620);
lesson((t) => {
  const end = t > at("end-0.3"), step = ["free", "web", "pic", "home", "best"], ans = ["free:yes-0.2", "web:yes-0.2", null, null];
  op(A, show(0.05, "best-0.3")); rows.forEach((g, i) => { op(g.n, 0.35 + 0.65 * go(["open:chatgpt-0.4", "open:claude-0.2", "open:copilot-0.2", "open:gemini-0.2", "open:grok-0.2"][i])); g.a.forEach((h, j) => { const on = j < 2 ? `${ans[j]}+${(i * 0.15 + 0).toFixed(2)}`.replace("-0.2+", "+") : j === 2 ? (i === 1 ? "pic:claude-0.2" : `pic:four+${(i * 0.12).toFixed(2)}`) : ["home:other-0.2", "home:other", "home:copilot-0.2", "home:gemini-0.2", "home:grok-0.2"][i]; op(h, go(on, 0.3) * (1 - go(step[j + 1] + "-0.3", 0.3))); }); });
  op(B, show("best-0.1", "try-0.3")); const k = t - at("best"), s = [2, 0, 3, 1, 4], q = Math.min(4, Math.max(0, Math.floor(k / 1.1))), f = Math.min(1, Math.max(0, (k - q * 1.1) / 0.4)), xa = 200 + s[Math.max(0, q - 1)] * 182, xb = 200 + s[q] * 182, e = q ? f : 1; put(cup, mix(xa, xb, e), 430 - 110 * Math.sin(Math.PI * e), 1.2);
  op(D, end ? go("end-0.2") : show("try-0.1", "quiz-0.4")); tk.forEach((g, i) => op(g, end ? 1 : go(`try:three+${(i * 0.3).toFixed(1)}`))); two.forEach((g, i) => { op(g, end ? 1 : go("try")); op(ar[i], end ? 1 : go("try:give+0.3")); g.b.look(0, 0, t + i); g.s.forEach((h, j) => op(h, end ? 1 : go(`try:compare-${(0.9 - j * 0.3).toFixed(1)}`))); });
  op(Q, show("quiz-0.1", "end-0.4")); op(dc, go("quiz")); op(qg, go("answer")); op(qo, go("answer:other-0.4"));
});""")

# ---------------------------------------------------------------- Y3
page("Y3-free-or-paid", "Free or paid?", "free-0.3",
 d(330,"mid q","US prices, December 2026","free","not-0.3") + d(410,"say","Free, with limits","free","small-0.3") + d(410,"say","More messages","small","mid-0.3") + d(410,"say","Stronger models, more tools","mid","top-0.3") + d(410,"say","Much more of everything","top","not-0.3") + d(330,"say red","Money does not buy truth","not","how-0.3") + d(330,"say","Let the limit decide","how","quiz-0.4"),
 [(400,"say","Five questions a week."), (490,"say","Free, or paid?")], [(640,"eq red","Free","answer")],
 "Start free. Pay only when the limit stops you.", "Y4 Open model families", CARDS + r"""
const step = [["$0", GREEN, ["ChatGPT  ·  Claude  ·  Copilot", "Gemini  ·  Grok"]], ["under $10", BLUE, ["Google AI Plus  $4.99", "ChatGPT Go  $8  ·  Grok Plus  $8", "Microsoft 365 Personal  $9.99"]], ["$20 to $30", "#805600", ["ChatGPT Plus $20  ·  Claude Pro $20", "Google Pro, Microsoft Premium $19.99", "Grok Premium  $30"]], ["$100 and up", INK, ["ChatGPT Pro  ·  Claude Max", "Google AI Ultra  ·  Grok Super"]]];
const A = G(), rs = step.map(([a, c, l], i) => { const g = G(A), y = 100 + i * 222; chip(g, 100, y, 260, 190, a, c, "on sm"); g.b = box(372, y, 650, 190, CREAM, g, { rx: 16, stroke: c, "stroke-width": 5 }); g.l = G(g); l.forEach((s, j) => { const e = T(396, y + 107 + (j - (l.length - 1) / 2) * 54, s, "bare sm", g.l, "start"); e.style.fontSize = "37px"; }); return g; });
const B = G(), no = [["every answer true", 250], ["your words private", 620]].map(([s, y], i) => { const g = G(B); box(130, y, 860, 210, CREAM, g, { rx: 24, stroke: INK, "stroke-width": 6 }); T(330, y + 126, s, "bare", g, "start"); g.c = cross(230, y + 105, g, RED, 1.8); return g; }), pay = T(560, 180, "Paying does not make", "", B);
const D = G(), bar = Array.from({ length: 7 }, (_, i) => { const g = G(D), x = 150 + i * 124; box(x, 250, 96, 330, SOFT, g, { rx: 10 }); g.f = box(x, 580, 96, 0, BLUE, g, { rx: 10 }); g.h = [0.5, 0.75, 1, 1, 1, 1, 1][i]; T(x + 48, 640, "SMTWTFS"[i], "q sm", g); return g; }), lim = ln("M130 250H1000", RED, 9, D), lt = T(1000, 215, "the limit", "red", D, "end"), one = chip(D, 200, 740, 720, 150, "pay for one month, then look back", GOLD, "bare sm");
const Q = G(), qd = Array.from({ length: 7 }, (_, i) => { const g = G(Q), x = 150 + i * 124; box(x, 330, 96, 330, SOFT, g, { rx: 10 }); T(x + 48, 725, "SMTWTFS"[i], "q sm", g); g.f = box(x, 660 - [40, 0, 40, 40, 0, 40, 40][i], 96, [40, 0, 40, 40, 0, 40, 40][i], BLUE, g, { rx: 10 }); return g; }); ln("M130 330H1000", RED, 9, Q); T(1000, 295, "the limit", "red", Q, "end");
lesson((t) => {
  const end = t > at("end-0.3"), w = ["free", "small", "mid", "top"]; op(A, show(0.05, "not-0.3")); rs.forEach((g, i) => { op(g, go(0.1 + i * 0.3)); op(g.l, go(w[i])); g.b.style.strokeWidth = 5 + 9 * go(w[i]) * (i < 3 ? 1 - go(w[i + 1] + "-0.2") : 1); });
  op(B, show("not-0.1", "how-0.3")); op(pay, go("not")); no.forEach((g, i) => { op(g, go(i ? "not:always-0.4" : "not:paying")); op(g.c, go(i ? "not:private-0.2" : "not:true-0.3")); });
  op(D, end ? go("end-0.2") : show("how-0.1", "quiz-0.4")); bar.forEach((g, i) => { const h = 330 * g.h * (end ? 1 : go(`how+${(0.3 + i * 0.3).toFixed(1)}`)); set(g.f, { y: 580 - h, height: h, fill: g.h === 1 && h > 325 ? RED : BLUE }); }); op(one, end ? 1 : go("how:pay-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); qd.forEach((g, i) => op(g.f, go(`quiz:five+${(i * 0.12).toFixed(2)}`)));
});""")

# ---------------------------------------------------------------- Y4
page("Y4-open-model-families", "Open model families", "list-0.3",
 d(330,"say","Download it, keep it","list","size-0.3") + d(430,"mid q","December 2026","list","size-0.3") + d(330,"say","12 billion numbers","size:twelve#2-0.2","big-0.3") + d(430,"mid q","a laptop with 16 GB","size:laptop-0.3","big-0.3") + d(330,"say red","1,600 billion numbers","big","licence-0.3") + d(430,"mid q","a server full of chips","big:server-0.4","licence-0.3") + d(330,"say","Read the license","licence","order-0.3") + d(330,"say","Three questions","order","quiz-0.4"),
 [(400,"say","A laptop with 16 GB."), (490,"say","Which one fits?")], [(640,"eq red","Gemma 12B","answer")],
 "First the size, then the license, then the test", "Y5 Tools for coding", CARDS + r"""
const fam = [["DeepSeek", "DeepSeek"], ["Gemma", "Google"], ["gpt-oss", "OpenAI"], ["Kimi", "Moonshot"], ["Mistral", "Mistral"], ["Muse Glimmer", "Meta"], ["Qwen", "Alibaba"]], A = G(), fs = fam.map(([a, b], i) => { const g = G(A), y = 95 + i * 129; g.c = chip(g, 110, y, 460, 108, a, BLUE); T(610, y + 72, b, "q", g, "start"); return g; });
const B = G(), S = 900 / Math.sqrt(1600), s1 = S * Math.sqrt(12), sm = box(0, 0, 1, 1, BLUE, B, { rx: 4 }), bg = box(110, 90, 900, 900, RED, B, { rx: 10 }), t1 = T(560, 780, "Gemma 12B", "", B), t2 = T(560, 560, "DeepSeek V4 Pro", "on lg", B), t3 = T(270, 890, "Gemma 12B", "on sm", B, "start");
const D = G(), lic = [["Apache  ·  MIT", GREEN, ["use it", "change it", "sell what you build"]], ["its own rules", "#805600", ["read every line", "Kimi K3: large sellers", "need a separate deal"]]].map(([a, c, l], i) => { const g = G(D), x = 105 + i * 470; sheet(x, 170, 440, 640, g, CREAM, c); chip(g, x + 30, 200, 380, 110, a, c, "on sm"); g.l = l.map((s, j) => { const h = G(g); if (!i) tick(x + 70, 420 + j * 120, h, GREEN, 0.8); T(x + (i ? 40 : 120), 435 + j * 120, s, "bare sm", h, "start").style.fontSize = "38px"; return h; }); return g; });
const E = G(), od = [["1", "Does it fit my computer?", BLUE], ["2", "Do the rules allow it?", "#805600"], ["3", "Is it good at my task?", GREEN]].map(([n, s, c], i) => { const g = G(E), y = 270 + i * 260; dot(200, y, 76, c, g); T(200, y + 28, n, "on lg", g); T(310, y + 18, s, "", g, "start"); return g; });
const Q = G(), lap = G(Q); box(170, 250, 780, 470, INK, lap, { rx: 24 }); box(200, 280, 720, 410, CREAM, lap, { rx: 8 }); box(110, 720, 900, 44, GREY, lap, { rx: 20 }); T(560, 365, "16 GB of memory", "bare sm", lap); const ca = put(tile(560, 100, "Gemma 12B", BLUE, Q), 560, 460), cb = put(tile(560, 100, "DeepSeek V4 Pro", BLUE, Q), 560, 600);
lesson((t) => {
  const end = t > at("end-0.3"), w = ["list", "list:gemma-0.2", "list:gpt-0.2", "list:kimi-0.2", "list:mistral-0.2", "list:muse-0.2", "list:qwen-0.2"].map((s) => s.replace("qwen", "quen"));
  op(A, show(0.05, "size-0.3")); fs.forEach((g, i) => op(g, 0.25 * go(0.1 + i * 0.12) + 0.75 * go(w[i])));
  op(B, show("size-0.1", "licence-0.3")); const k = go("big-0.2", 1.2), a = mix(360, s1, k); set(sm, { x: mix(380, 130, k), y: mix(320, 970 - s1, k), width: a, height: a, fill: k > 0.5 ? CREAM : BLUE }); set(bg, { x: 110, y: 90 }); op(bg, k); B.insertBefore(bg, sm); op(sm, go("size")); op(t1, go("size:gemma-0.2") * (1 - go("big-0.2", 0.2))); op(t2, go("big:pro-0.3")); op(t3, go("big:thousand"));
  op(D, show("licence-0.1", "order-0.3")); lic.forEach((g, i) => { op(g, go(i ? "own" : "licence")); g.l.forEach((h, j) => op(h, go(i ? ["own+0.2", "own:kimi-0.2", "own:separate-0.4"][j] : ["licence:use-0.2", "licence:change-0.2", "licence:sell-0.2"][j]))); });
  op(E, end ? go("end-0.2") : show("order-0.1", "quiz-0.4")); od.forEach((g, i) => op(g, end ? 1 : go(["order", "order:rules-0.4", "order:good-0.4"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); op(ca, go("quiz:gemma-0.2")); op(cb, go("quiz:deepseek-0.2") * (1 - 0.65 * go("answer"))); set(ca.box, { fill: t > at("answer") ? RED : BLUE });
});""")

# ---------------------------------------------------------------- Y5
page("Y5-tools-for-coding", "Tools for coding", "chat-0.3",
 d(330,"say","1  You copy","chat","editor-0.3") + d(330,"say","2  It suggests","editor","agent-0.3") + d(330,"say","3  It does the job","agent","names-0.3") + d(330,"say","Five tools","names","rules-0.3") + d(430,"mid q","December 2026","names","rules-0.3") + d(330,"say","Three safety rules","rules","quiz-0.4"),
 [(400,"say","“All done!”"), (490,"say","What do you do now?")], [(640,"eq red","run it yourself","answer")],
 "It can write the code. You still answer for it.", "Y6 Tools for research, pictures, voice and video", CARDS + r"""
const code3 = ["total = 0", "for p in prices:", "    total += p", "print(total)"], mono = (x, y, s, p, c = INK) => { const e = add("text", { x, y, class: "mono", text: s }, p); e.style.fill = c; e.style.fontSize = "40px"; return e; };
const win = (p, x, y, w, h, s) => { const g = G(p); box(x, y, w, h, CREAM, g, { rx: 16, stroke: INK, "stroke-width": 6 }); add("path", { d: `M${x} ${y + 62}V${y + 16}Q${x} ${y} ${x + 16} ${y}H${x + w - 16}Q${x + w} ${y} ${x + w} ${y + 16}V${y + 62}Z`, fill: INK }, g); T(x + 26, y + 46, s, "on sm", g, "start").style.fontSize = "38px"; return g; };
const O = G(), os = [["1", "chat", BLUE], ["2", "editor", GREEN], ["3", "agent", RED]].map(([n, s, c], i) => { const g = put(G(O), 235 + i * 325, 520); box(-140, -170, 280, 340, c, g, { rx: 26 }); T(0, -20, n, "on xl", g); T(0, 100, s, "on", g); return g; });
const A = G(), a1 = me(A, 90, ["Add up my prices."], 520), w1 = win(A, 110, 250, 620, 320, "the chat"), l1 = code3.map((s, i) => mono(150, 370 + i * 54, s, w1)), w2 = win(A, 400, 660, 610, 320, "your program"), l2 = code3.map((s, i) => mono(440, 780 + i * 54, s, w2)), cp = add("path", { d: arrow(300, 590, 300, 800, 16), fill: GOLD }, A), cpt = T(250, 870, "copy", "q sm", A);
const B = G(), w3 = win(B, 110, 210, 900, 520, "your editor"), l3 = code3.map((s, i) => { const e = mono(160, 360 + i * 84, s, w3, i > 1 ? "#6b7480" : INK); e.style.fontSize = "52px"; return e; }), key = chip(B, 420, 790, 280, 120, "Tab", INK);
const D = G(), db = put(bot(D, RED), 560, 500, 0.95), ring = [["read", 560, 190], ["change", 880, 500], ["test", 560, 850], ["try again", 240, 500]].map(([s, x, y]) => put(tile(s.length > 7 ? 270 : 240, 110, s, INK, D, "on sm"), x, y)), arcs = ["M700 200Q850 240 880 420", "M880 580Q850 780 700 845", "M420 845Q270 780 240 580", "M240 420Q270 240 420 200"].map((s) => ln(s, GOLD, 12, D));
const E = G(), tl = [["Antigravity", "Google", "free start"], ["Claude Code", "Anthropic", "from $20"], ["Codex", "OpenAI", "free start"], ["GitHub Copilot", "Microsoft", "free start"], ["Grok Build", "was Cursor", "free start"]].map(([a, b, c], i) => { const g = G(E), y = 105 + i * 176; chip(g, 105, y, 390, 140, a, BLUE, "on sm"); T(520, y + 86, b, "q sm", g, "start"); g.p = chip(g, 765, y + 20, 250, 100, c, i === 1 ? "#805600" : GREEN, "on sm"); return g; });
const F = G(), ru = [["Save a copy first", BLUE], ["Read what it changed", GREEN], ["Give it no passwords", RED]].map(([s, c], i) => { const g = G(F), y = 270 + i * 260; dot(200, y, 76, c, g); T(200, y + 28, i + 1, "on lg", g); T(310, y + 18, s, "", g, "start"); return g; });
const Q = G(), qb = put(bot(Q, RED), 280, 480, 1.15), qm = msg(Q, 460, 240, 550, ["All done!", "Everything works."], 0), play = G(Q); dot(740, 700, 120, GREEN, play); add("path", { d: "M700 632V768L812 700Z", fill: CREAM }, play); const you = T(740, 890, "you press run", "sm", Q);
lesson((t) => {
  const end = t > at("end-0.3"); op(O, show(0.05, "chat-0.3")); os.forEach((g, i) => op(g, go(0.1 + i * 0.5)));
  op(A, show("chat-0.1", "editor-0.3")); op(w1, go("chat:ask-0.1")); l1.forEach((e, i) => op(e, go(`chat:writes+${(i * 0.18).toFixed(2)}`, 0.2))); op(cp, go("chat:copy-0.3")); op(cpt, go("chat:copy-0.3")); op(w2, go("chat:copy-0.6")); l2.forEach((e) => op(e, go("chat:copy+0.3")));
  op(B, show("editor-0.1", "agent-0.3")); l3.forEach((e, i) => { op(e, i < 2 ? go(`editor:type-${(0.6 - i * 0.5).toFixed(1)}`) : go("editor:suggests-0.1")); if (i > 1) e.style.fill = t > at("editor:press+0.3") ? INK : "#6b7480"; }); op(key, go("editor:press-0.3")); 
  op(D, show("agent-0.1", "names-0.3")); db.look(0, 0, t); const rw = ["agent:reads-0.2", "agent:changes-0.2", "agent:tests-0.4", "agent:tries-0.2"]; ring.forEach((g, i) => { op(g, go(rw[i])); op(arcs[i], go(rw[i] === rw[3] ? "agent:again-0.1" : rw[i + 1])); });
  op(E, show("names-0.1", "rules-0.3")); tl.forEach((g, i) => { op(g, 0.3 * go("names") + 0.7 * go(["names:antigravity-0.4", "names:claude-0.2", "names:codex-0.2", "names:github-0.2", "names:grok-0.2"][i])); op(g.p, go(i === 1 ? "cost:claude-0.2" : `cost+${(i * 0.15).toFixed(2)}`)); });
  op(F, end ? go("end-0.2") : show("rules-0.1", "quiz-0.4")); ru.forEach((g, i) => op(g, end ? 1 : go(["rules", "rules:read-0.2", "rules:give-0.2"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); qb.look(1, -0.4, t); op(qm, go("quiz:all-0.3")); op(play, go("answer")); op(you, go("answer"));
});""")

# ---------------------------------------------------------------- Y6
page("Y6-tools-for-research-and-media", "Research, pictures, voice, video", "web-0.3",
 d(330,"say","Perplexity","web:perplexity-0.3","note-0.3") + d(430,"mid q","the web, with links","web:links-0.4","note-0.3") + d(330,"say","Gemini Notebook","note","pic-0.3") + d(430,"mid q","only your own files","note:files-0.4","pic-0.3") + d(330,"say","ChatGPT, Copilot,<br>Gemini, Grok","pic","voice-0.3") + d(330,"say","ElevenLabs","voice:elevenlabs-0.3","video-0.3") + d(430,"say","Kokoro","voice:kokoro-0.3","video-0.3") + d(330,"say","Gemini, Runway","video","gone-0.3") + d(330,"say red","Sora: closed, April 2026","gone:sora-0.4","quiz-0.4"),
 [(400,"say","Five PDFs from school."), (490,"say","Which tool fits?")], [(640,"eq red","Gemini Notebook","answer")],
 "Pick the tool for the job, and keep your own copy", "Y7 How to choose", CARDS + r"""
const icon = [(g) => { dot(-12, -14, 52, "none", g, { stroke: CREAM, "stroke-width": 16 }); ln("M28 26L70 68", CREAM, 20, g); }, (g) => { box(-74, -56, 148, 112, CREAM, g, { rx: 10 }); add("path", { d: "M-60 44L-18 -14L14 24L34 2L62 44Z", fill: GREEN }, g); dot(34, -26, 14, GOLD, g); }, (g) => { box(-24, -72, 48, 92, CREAM, g, { rx: 24 }); ln("M-50 -10Q-50 46 0 46Q50 46 50 -10M0 46V76", CREAM, 11, g); }, (g) => { box(-74, -54, 148, 108, CREAM, g, { rx: 12 }); add("path", { d: "M-22 -32V32L36 0Z", fill: RED }, g); }];
const O = G(), os = [["research", BLUE], ["pictures", INK], ["voice", "#805600"], ["video", GREEN]].map(([s, c], i) => { const g = put(G(O), 330 + (i % 2) * 460, 330 + Math.floor(i / 2) * 430); box(-200, -190, 400, 380, c, g, { rx: 28 }); icon[i](put(G(g), 0, -40, 1.1)); T(0, 142, s, "on", g); return g; });
const A = G(), qa = me(A, 100, ["How tall is K2?"], 460), an = G(A); sheet(110, 290, 900, 250, an); T(155, 385, "K2 is 8,611 metres tall,", "bare", an, "start"); T(155, 465, "the second highest on Earth.", "bare", an, "start"); const lk = [1, 2, 3].map((n, i) => { const g = G(A); box(110 + i * 306, 640, 288, 150, CREAM, g, { rx: 16, stroke: BLUE, "stroke-width": 6 }); T(140 + i * 306, 700, `link ${n}`, "blue sm", g, "start"); ln(`M${140 + i * 306} 745H${340 + i * 306}`, GREY, 9, g); return g; }), lkt = T(560, 900, "Open one, and check.", "q", A);
const pdf = (p, i, x, y, s = 1) => { const g = put(G(p), x, y, s); box(-72, -96, 144, 192, CREAM, g, { rx: 10, stroke: INK, "stroke-width": 6 }); box(-72, -30, 144, 56, RED, g); T(0, 14, "PDF", "on sm", g); return g; };
const B = G(), fs = [0, 1, 2].map((i) => pdf(B, i, 230, 260 + i * 250)), nb = G(B); box(480, 200, 520, 660, BLUE, nb, { rx: 22 }); box(520, 235, 445, 590, CREAM, nb, { rx: 8 }); for (let i = 0; i < 9; i++) dot(498, 260 + i * 68, 11, CREAM, nb); T(560, 340, "Your notes say:", "bare sm", nb, "start"); const nl = ["photosynthesis", "needs light. [2]"].map((s, i) => T(560, 440 + i * 70, s, "bare", nb, "start")), na = fs.map((_, i) => ln(`M320 ${260 + i * 250}L465 ${400 + i * 110}`, GOLD, 10, B)), nx = G(B); T(740, 700, "the web", "q", nx); cross(740, 685, nx, RED, 1.6);
const D = G(), dm = me(D, 90, ["A cat on the moon"], 520), fr = G(D); box(160, 270, 800, 600, "#1b2740", fr, { rx: 14, stroke: INK, "stroke-width": 8 }); const st = rng(5); for (let i = 0; i < 40; i++) dot(180 + st() * 760, 290 + st() * 300, 2 + st() * 3, CREAM, fr); add("path", { d: "M164 800Q560 600 956 800V866H164Z", fill: "#b9b4a6" }, fr); const kt = put(cat(fr), 560, 610, 1.1), mg = G(D); dot(0, 0, 90, "none", mg, { stroke: GOLD, "stroke-width": 18 }); ln("M64 64L140 140", GOLD, 26, mg);
const E = G(), et = para(560, 200, ["“Good evening,", "and welcome.”"], "", E, "middle", 74), wv = Array.from({ length: 36 }, (_, i) => box(140 + i * 24, 560, 13, 10, BLUE, E, { rx: 6 })), now = T(560, 890, "the voice you hear now", "q", E);
const F = G(), film = G(F); box(110, 300, 900, 420, INK, film, { rx: 14 }); for (let i = 0; i < 12; i++) for (const y of [318, 672]) box(135 + i * 74, y, 40, 30, CREAM, film, { rx: 5 }); const sk = [0, 1, 2].map((i) => { const g = G(F), x = 135 + i * 292; box(x, 368, 270, 284, "#a9cbe6", g); box(x, 590, 270, 62, "#b9d6b0", g); put(car(RED, g), x + 190 - i * 55, 612, 0.24); return g; }), ft = T(560, 220, "“A red car drives home.”", "", F), fs2 = T(560, 820, "a few seconds", "q", F);
const H = G(), app = put(G(H), 330, 460); box(-150, -150, 300, 300, INK, app, { rx: 60 }); T(0, 26, "Sora", "on lg", app); const cl = G(H); box(130, 660, 400, 110, RED, cl, { rx: 14 }); T(330, 735, "closed", "on", cl); const dk = G(H); box(640, 330, 330, 280, BLUE, dk, { rx: 18 }); box(695, 330, 220, 100, CREAM, dk); box(700, 470, 210, 140, SOFT, dk); T(805, 700, "your own copy", "", dk);
const Q = G(), qf = [0, 1, 2, 3, 4].map((i) => pdf(Q, i, 190 + i * 185, 300)), qn = put(tile(620, 170, "Gemini Notebook", RED, Q), 560, 640), qp = T(560, 820, "and it shows you the place", "q", Q);
lesson((t) => {
  const end = t > at("end-0.3"); op(O, end ? go("end-0.2") : show(0.05, "web-0.3")); os.forEach((g, i) => op(g, end ? 1 : go(0.1 + i * 0.45)));
  op(A, show("web-0.1", "note-0.3")); op(an, go("web:shows-0.3")); lk.forEach((g, i) => op(g, go(`web:links+${(i * 0.2 + 0).toFixed(1)}`))); op(lkt, go("web:answer"));
  op(B, show("note-0.1", "pic-0.3")); fs.forEach((g, i) => { op(g, go(`note+${(i * 0.2).toFixed(1)}`)); op(na[i], go("note:answers-0.2")); }); op(nb, go("note:notebook-0.2")); nl.forEach((e, i) => op(e, go(`note:answers+${(i * 0.3).toFixed(1)}`))); op(nx, go("note:give-0.2"));
  op(D, show("pic-0.1", "voice-0.3")); op(fr, go("pic:describe")); op(kt, go("pic:want")); op(mg, go("pic:check-0.2")); put(mg, track(560, ["pic:hands-0.3", 0.6, 460], ["pic:letters-0.3", 0.6, 690]), track(600, ["pic:hands-0.3", 0.6, 660], ["pic:letters-0.3", 0.6, 560]));
  op(E, show("voice-0.1", "video-0.3")); et.forEach((e) => op(e, go("voice"))); wv.forEach((e, i) => { const h = 30 + 230 * Math.abs(Math.sin(i * 0.5 + t * 2.4) * Math.cos(i * 0.23 - t * 1.1)); set(e, { y: 560 - h / 2, height: h, fill: t > at("voice:hear") ? RED : BLUE }); }); op(now, go("voice:hear-0.2"));
  op(F, show("video-0.1", "gone-0.3")); op(ft, go("video")); sk.forEach((g, i) => op(g, go(`video:turn+${(i * 0.4).toFixed(1)}`))); op(fs2, go("video:few-0.2"));
  op(H, show("gone-0.1", "quiz-0.4")); const g2 = go("gone:closed-0.1"); op(app, 1 - 0.55 * g2 * go("gone:sora")); op(cl, go("gone:sora")); op(dk, go("gone:keep-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); qf.forEach((g, i) => op(g, go(`quiz:five+${(i * 0.12).toFixed(2)}`))); op(qn, go("answer")); op(qp, go("answer:shows-0.2"));
});""")

# ---------------------------------------------------------------- Y7
page("Y7-how-to-choose", "How to choose", "secret-0.3",
 d(330,"say","Secret? Keep it home.","secret","right-0.3") + d(330,"say","Exact? Ask for sources.","right","words-0.3") + d(330,"say","Not words? Special tool.","words","place-0.3") + d(330,"say","Use what is already there","place","free-0.3") + d(330,"say","Start with free","free","try-0.3") + d(330,"say","a poster for the fair","try","quiz-0.4"),
 [(400,"say","Your own blood test."), (490,"say","Which question first?")], [(640,"eq red","1  Is it secret?","answer")],
 "Five questions, and the tool almost chooses itself", "Z1 What is changing fastest", CARDS + r"""
const qs = [["Is it secret?", "allowed tool, or own computer", RED], ["Must it be exact?", "sources, and check", BLUE], ["Is it only words?", "if not, a special tool", "#805600"], ["Where is my work?", "the tool that is there", INK], ["Is free enough?", "start there", GREEN]];
const A = G(), rs = qs.map(([a, b, c], i) => { const g = G(A), y = 100 + i * 180; g.y = y; g.h = box(100, y - 8, 925, 164, "none", g, { rx: 26, stroke: GOLD, "stroke-width": 10 }); dot(180, y + 74, 60, c, g); T(180, y + 98, i + 1, "on lg", g).style.fontSize = "72px"; T(275, y + 64, a, "", g, "start"); g.b = T(275, y + 124, b, "q sm", g, "start"); g.v = T(980, y + 92, "", "lg", g, "end"); g.v.style.fontSize = "62px"; if (i < 4) g.l = ln(`M180 ${y + 140}V${y + 188}`, PALE, 10, g); return g; });
const Q = G(), sh = G(Q); sheet(210, 130, 560, 760, sh); T(490, 230, "Blood test", "bare", sh); const nm = T(260, 330, "Name: Sana Khan", "bare sm", sh, "start"), ns = T(260, 400, "No. 4471 0092", "bare sm", sh, "start"); [["Iron", 0.35], ["Sugar", 0.6], ["Vitamin D", 0.2]].forEach(([s, v], i) => { T(260, 520 + i * 115, s, "bare sm", sh, "start"); box(480, 492 + i * 115, 230, 32, SOFT, sh, { rx: 16 }); dot(480 + 230 * v, 508 + i * 115, 20, BLUE, sh); }); const bl = [box(250, 288, 420, 58, INK, sh, { rx: 6 }), box(250, 358, 420, 58, INK, sh, { rx: 6 })], doc = put(man(GREEN, Q), 900, 640, 1.05), dt = T(900, 810, "doctor", "q sm", Q); ln("M880 610", CREAM, 1, doc);
lesson((t) => {
  const end = t > at("end-0.3"), w = ["secret", "right", "words", "place", "free"], ex = t > at("try-0.2") && !end;
  op(A, t > at("end-0.3") ? go("end-0.2") : show(0.05, "quiz-0.4")); const tw = ["try:secret-0.3", "try:exact-0.4", "try:words-0.4", "try:take-0.2", "try:free-0.3"], tv = ["no", "the date", "no!", "", "yes"], ta = ["try:no-0.1", "try:only-0.1", "try:no#2-0.1", "try:take", "try:free-0.1"];
  rs.forEach((g, i) => { op(g, t < at("secret") ? go(0.2 + i * 0.4) : 1); op(g.b, go(w[i] + "+0.5")); const on = ex ? go(tw[i], 0.25) * (i < 4 ? 1 - go(tw[i + 1], 0.25) : 1) : end ? 0 : go(w[i], 0.25) * (1 - go((i < 4 ? w[i + 1] : "try") + "-0.2", 0.25)); op(g.h, on); set(g.v, { text: ex ? tv[i] : "" }); g.v.style.fill = tv[i] === "no!" ? RED : GREEN; op(g.v, ex ? go(ta[i], 0.25) : 0); });
  op(Q, show("quiz-0.1", "end-0.4")); bl.forEach((e, i) => op(e, go(i ? "answer:numbers-0.2" : "answer:name-0.2"))); op(doc, go("answer:doctor-0.3")); op(dt, go("answer:doctor-0.3"));
});""")
