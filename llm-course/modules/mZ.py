"""Module Z, Where we are heading and what to do: words and pictures of its seven lessons.
Every figure was read in its source on 22 December 2026."""
from kit import *

WEF = "World Economic Forum, Future of Jobs Report 2027 (December 2026): https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf"
METR = "METR, capability update (20 November 2026): https://metr.org/blog/2026-11-20-q4-2026-capability-update/"
LEAP = "Forecasting Research Institute, LEAP Wave 8, timelines (June 2026): https://leap.forecastingresearch.org/reports/wave8"
SUPPORT = "Brynjolfsson, Li and Raymond, Generative AI at Work: https://arxiv.org/abs/2304.11771"
BASTANI = "Bastani et al., Generative AI without guardrails can harm learning, PNAS (2025): https://doi.org/10.1073/pnas.2422633122"

script("Z1-what-is-changing-fastest", title="What is changing fastest", yt="AI in 2026: The 3 Things Changing Fastest | ABC of LLMs Z1",
 about="Three things in AI are moving very fast: how long a task a model can finish, how much an answer costs, and how small a good model can be. The numbers as measured in 2026, the small print, and what is not changing fast at all.",
 learn=["Task length: from one hour to up to 27 hours", "What “half of the time” means in that number", "Prices: about 13 times cheaper a year", "What changes slowly"],
 refs=[METR, "METR, Clarifying limitations of time horizon (January 2026): https://metr.org/notes/2026-01-22-time-horizon-limitations/", "Epoch AI, The plunging price of thought (September 2026): https://epoch.ai/publications/the-plunging-price-of-thought", "Google, Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/"],
 tags=["future of AI", "AI agents", "METR", "AI prices", "AI progress 2026"],
 lines=[
 ("open", "AI changes quickly, but not all of it at the same speed. Here are three things that move fastest, in December 2026.", .8, "Three fast things"),
 ("task", "One is the length of a job. In early 2025, the best models could finish computer jobs that take a skilled person about an hour.", .9, "Longer jobs"),
 ("now", "In November 2026, the same testers measured up to twenty seven hours.", 1),
 ("half", "But read the small print. That means it worked about half of the time, and only on jobs that are easy to check.", 1.1),
 ("price", "Two is the price. One research group found that the same quality gets about thirteen times cheaper every year.", 1, "Lower prices"),
 ("small", "Three is the size. Good models now fit on a laptop, and small ones even on a phone.", 1, "Smaller models"),
 ("slow", "Other things move slowly. It still makes mistakes. And people, schools and laws need years to change.", 1.1, "What moves slowly"),
 ("quiz", "Your turn. A job costs one hundred dollars today. It gets thirteen times cheaper, two years in a row. What does it cost then?", 4.5, "Your turn"),
 ("answer", "About sixty cents. One hundred, divided by thirteen, and divided by thirteen again.", 1),
 ("end", "Longer jobs, lower prices, smaller models. And still, mistakes.", 1)])

script("Z2-what-experts-disagree-about", title="What experts disagree about", yt="When Will AGI Arrive? Why Experts Disagree | ABC of LLMs Z2",
 about="One expert says two years, another says never. We look at what a panel of 205 experts really answered in 2026, why their answers are so far apart, what most of them do agree on, and three questions to ask whenever you hear a date.",
 learn=["What general AI (AGI) means, and why that is not settled", "What 205 experts answered in spring 2026", "What they disagree about, and what they agree on", "Three questions for any prediction"],
 refs=[LEAP, "International AI Safety Report 2026: https://internationalaisafetyreport.org/", "The panel's middle answers are given on the condition that general AI comes before 2100, which the middle expert gave an 80% chance."],
 tags=["AGI", "when will AGI arrive", "AI predictions", "future of AI"],
 lines=[
 ("open", "One expert says, two years. Another says, never. Why do people who know so much disagree so much?", .8, "What is general AI?"),
 ("word", "Many of them argue about general AI. It means a machine that can do most thinking jobs as well as a person. But even that meaning is not settled.", 1),
 ("when", "In spring 2026, two hundred and five experts were asked when it would come, if it comes this century. The middle answer was 2050.", 1, "When?"),
 ("wide", "But look how wide the answers are. One chance in four that it comes by 2039. And one in four that it comes after 2065.", 1.2),
 ("how", "They also disagree about how. Are bigger models enough, or do we need new ideas?", 1, "How, and is it good?"),
 ("good", "And about whether it helps us. More than half of the experts expect mostly good. Of the public, only four in ten do.", 1.1),
 ("agree", "What do they share? Most think it will matter a great deal. The most likely size, they said, is that of electricity.", 1, "What they share"),
 ("ask", "So when you hear a date, ask three things. Who says it? What do they mean? And what are they selling?", 1, "Three questions"),
 ("quiz", "Your turn. The boss of an AI company says, next year our AI will think like a human. What do you ask?", 4.5, "Your turn"),
 ("answer", "What do you mean by, think like a human? And remember, the boss is selling it.", 1),
 ("end", "Nobody knows the date. Ask what they mean, and why they say it.", 1)])

script("Z3-what-it-means-for-jobs", title="What it means for jobs", yt="Will AI Take My Job? What the Numbers Really Say | ABC of LLMs Z3",
 about="Will AI take my job? We look at three real sources: the UN's labour agency, a survey of employers from December 2026, and studies of young workers. Then you get a better question to ask about your own work.",
 learn=["Why a job is a bundle of tasks", "One job in four could be touched, says the ILO", "What employers expect by 2032", "Why the first job may get harder to find, and what is still unsure"],
 refs=["ILO, One in four jobs at risk of being transformed by GenAI (May 2025): https://www.ilo.org/resource/news/one-four-jobs-risk-being-transformed-genai-new-ilo%E2%80%93nask-global-index-shows", WEF, "Brynjolfsson, Chandar and Chen, Canaries in the Coal Mine? (August 2026 update): https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf", "Young workers and AI-exposed occupations, Current Population Survey 2015-2026: https://arxiv.org/abs/2612.08082", "The employer figures cover all causes of change, not only AI."],
 tags=["will AI take my job", "AI and jobs", "future of work", "WEF jobs report"],
 lines=[
 ("open", "Will AI take my job? Many people ask this. Let's see what the numbers really say.", .8, "A job is many tasks"),
 ("tasks", "First, a job is not one thing. It is a bundle of tasks. A teacher explains, grades papers, writes letters, and comforts a child.", .9),
 ("some", "AI can help a lot with some of them, and hardly touches the others.", .9),
 ("ilo", "In 2025, the labor agency of the United Nations looked at thousands of tasks. About one job in four could be touched. Most of those will change, they think, and not disappear.", 1.1, "What the numbers say"),
 ("wef", "In 2026, employers were asked about the next five years. They expect two hundred seventeen million new jobs, and one hundred twenty eight million gone.", 1),
 ("but", "So the total grows. But the new job may be in another city, and need other skills. Cashiers and office clerks may lose the most.", 1.1),
 ("young", "The first job may be harder to find. In the United States, fewer young people work in the jobs that AI touches most. How much of that comes from AI is still not clear.", 1.1),
 ("quiz", "Your turn. A nurse has three tasks. Write the report, plan the week, calm a frightened patient. Which one is hardest to hand to AI?", 4.5, "Your turn"),
 ("answer", "To calm the patient. The report and the plan can get some help.", 1),
 ("end", "Look at your tasks, not at your job title.", 1)])

script("Z4-skills-that-matter", title="Skills that matter", yt="4 Skills AI Can't Replace (Backed by Data) | ABC of LLMs Z4",
 about="If AI can do so much, what is worth learning? In December 2026 employers named the skills that matter most, and seven of the top ten are not technical. We turn the list into four simple skills that anyone can train.",
 learn=["The ten core skills employers named", "Know: why your subject still matters", "Ask and check: the two AI skills", "People: the skill under all the others"],
 refs=[WEF, "UNESCO, AI competency framework for students: https://www.unesco.org/en/articles/ai-competency-framework-students"],
 tags=["skills for the future", "AI literacy", "what to learn", "future skills 2027"],
 lines=[
 ("open", "If AI can do so much, what is still worth learning? In 2026, employers all over the world gave their answer.", .8, "What employers say"),
 ("top", "At the top is AI literacy. That means knowing what these tools can do, and what they cannot.", .9),
 ("seven", "But seven of the top ten are not technical at all. Staying flexible. Thinking clearly. Being creative. Staying curious. Working together.", 1.1),
 ("four", "Let's make it simple. Four skills, and each one helps the others.", .8, "Four skills"),
 ("know", "One. Know your subject. If you do not know what good looks like, you cannot see a mistake.", 1),
 ("ask", "Two. Ask clearly. Say what you want, who it is for, and what it should look like.", 1),
 ("check", "Three. Check. Find the source, do the sum again, or ask someone who knows.", 1),
 ("people", "Four. People. Listen, explain, and keep your word. Nobody trusts a tool. They trust you.", 1.1),
 ("quiz", "Your turn. AI writes you a contract in ten seconds. Which skill do you need most now?", 4.5, "Your turn"),
 ("answer", "Check. And if you do not know the subject, ask someone who does.", 1),
 ("end", "Know, ask, check, and care about people.", 1)])

script("Z5-for-children-and-students", title="For children and students", yt="Does ChatGPT Make Students Worse? The Experiment | ABC of LLMs Z5",
 about="Nearly a thousand students practiced math with a chatbot, and then took the exam without it. What happened tells you how to study with AI, and how not to. With one simple rule that works in every subject.",
 learn=["What happened in the experiment", "Why quick answers can hurt learning", "Try, hint, explain: the rule that works", "What is still worth learning"],
 refs=[BASTANI, "OECD, Digital Education Outlook 2026: https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html", "The experiment was done with one subject, math, and with the model GPT-4."],
 tags=["AI and learning", "ChatGPT homework", "study with AI", "students and AI"],
 lines=[
 ("open", "In Turkey, nearly a thousand high school students practiced math. Some had a chatbot, and some did not.", .8, "The experiment"),
 ("up", "With the chatbot, their practice went forty eight percent better.", .8),
 ("down", "Then came the exam, without the chatbot. And those students did seventeen percent worse than the ones who never had it.", 1.2),
 ("why", "Why? Many just asked for the answer. The chatbot did the thinking, so they did not.", 1),
 ("tutor", "Another group had a chatbot that gave hints instead of answers. They did fine in the exam.", 1.1),
 ("rule", "So here is the rule. First, try it yourself. Then ask for a hint, not for the answer. Then explain it back in your own words.", 1.1, "The rule"),
 ("learn", "And what should you learn? Reading, writing and math, more than ever. They are how you notice that the machine is wrong.", 1.1, "What to learn"),
 ("quiz", "Your turn. You must write a story for school. What do you ask? Write it for me? Or, ask me five questions about my hero?", 4.5, "Your turn"),
 ("answer", "Five questions about my hero. Then the story is still yours.", 1),
 ("end", "Let it be your coach, not your player.", 1)])

script("Z6-for-workers-and-business", title="For workers and business owners", yt="How to Start Using AI at Work (Small and Safe) | ABC of LLMs Z6",
 about="Do not start with a big AI project. Start with one small task, measure it honestly, and keep a person in charge. With an example you can copy, a real study of more than five thousand workers, and three rules for the wall.",
 learn=["How to pick the first task", "How to measure honestly: count the checking", "What a study of 5,172 workers found", "Three rules for every team"],
 refs=[SUPPORT, "NIST, AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework", "The minutes in the example are made up, to show the sum."],
 tags=["AI for business", "AI at work", "small business AI", "AI productivity"],
 lines=[
 ("open", "You have a job, or a small business. Where do you start with AI? Not with a big plan. With one small task.", .8, "Pick one task"),
 ("pick", "Pick one that comes back every week, takes time, and does little harm if it goes wrong. Say, a weekly report.", 1),
 ("before", "First, measure it without AI. Say, sixty minutes.", .9, "Measure it"),
 ("after", "Then with AI. Ten minutes to write it, and twenty minutes to check it. Always count the checking. You save thirty minutes.", 1.1),
 ("study", "What happens in real life? In one study, more than five thousand people who answer customers got an AI helper. They solved fifteen percent more problems an hour.", 1, "A real study"),
 ("who", "New workers gained the most. The best ones gained very little.", 1),
 ("rules", "Then agree on three rules. What must never go in? Who checks it? And who decides, in the end?", 1.1, "Three rules"),
 ("quiz", "Your turn. AI saves you ten minutes of writing, but adds fifteen minutes of checking. Do you keep it?", 4.5, "Your turn"),
 ("answer", "Not for this task. You lose five minutes. Try another one.", 1),
 ("end", "One small task, measured, with a person in charge.", 1)])

script("Z7-your-30-day-plan", title="Your 30-day plan", yt="Learn to Use AI in 30 Days: One Small Step a Day | ABC of LLMs Z7",
 about="The last lesson of the course, and the first day of using it. Four weeks, ten minutes a day: play, check, use, and share. Then two days to decide what you want to keep doing yourself.",
 learn=["Week 1: play", "Week 2: check", "Week 3: use it for one real task", "Week 4: share what you know", "Two days to look back"],
 refs=["The whole course, lessons A1 to Z7.", "Lesson D2 for what never to type, C5 for how to check an answer, and Y7 for how to choose a tool."],
 tags=["learn AI", "AI for beginners", "30 day AI challenge", "how to use AI"],
 lines=[
 ("open", "This is the last lesson. So here is a plan for thirty days. One small step, ten minutes a day.", .8, "Thirty days"),
 ("play", "Week one, play. Every day, ask one real question. About food, or a word, or your garden.", 1, "Four weeks"),
 ("check", "Week two, check. Every day, take one answer, and look it up. Count how often it was wrong.", 1),
 ("use", "Week three, use it. Take one task of your own, and do it with AI every day. Ask a little better each time.", 1),
 ("share", "Week four, share. Show someone what you learned. Your mother, a friend, the person at the next desk.", 1),
 ("look", "Then two days to look back. What will I keep using? And what do I want to keep doing myself?", 1.2, "Two days to think"),
 ("back", "At the start of this course, you learned one thing. It guesses the next word. Now you know how it does that, where it goes wrong, and who makes it.", 1.2, "How far you came"),
 ("quiz", "Your turn, one last time. What will you ask it on day one?", 4.5, "Your turn"),
 ("answer", "Any real question is a good one. Just remember to check.", 1),
 ("end", "Use it. Check it. And keep thinking for yourself.", 1.5)])

# ---------------------------------------------------------------- Z1
page("Z1-what-is-changing-fastest", "What is changing fastest", "task-0.3",
 d(330,"say","1  Longer jobs","task","price-0.3") + d(430,"mid q","early 2025: about 1 hour","task:hour-0.6","now-0.3") + d(430,"mid q","Nov 2026: up to 27 hours","now:twenty-0.3","price-0.3") + d(530,"say red","right half of the time","half:half-0.3","price-0.3") + d(330,"say","2  Lower prices","price","small-0.3") + d(430,"mid q","13 times cheaper a year","price:thirteen-0.3","small-0.3") + d(330,"say","3  Smaller models","small","slow-0.3") + d(330,"say","And some things are slow","slow","quiz-0.4"),
 [(400,"say","$100 today."), (490,"say","In two years?")], [(640,"eq red","about 60 cents","answer")],
 "Longer jobs, lower prices, smaller models. And still, mistakes.", "Z2 What experts disagree about", CARDS + r"""
const O = G(), os = [["longer jobs", BLUE], ["lower prices", GREEN], ["smaller models", "#805600"]].map(([s, c], i) => { const g = G(O), y = 170 + i * 265; chip(g, 130, y, 860, 210, "", c); T(260, y + 130, i + 1, "on lg", g); T(350, y + 124, s, "on", g, "start").style.fontSize = "72px"; return g; });
const A = G(), W = 860; T(130, 180, "early 2025", "q", A, "start"); const b1 = box(130, 215, W / 27, 120, BLUE, A), h1 = T(190, 292, "1 hour", "", A, "start"), n2 = T(130, 450, "November 2026", "q", A, "start"), b2 = box(130, 485, 1, 120, RED, A), h2 = T(560, 562, "up to 27 hours", "on", A); const co = Array.from({ length: 10 }, (_, i) => { const g = G(A), x = 190 + (i % 5) * 180, y = 740 + Math.floor(i / 5) * 140; dot(x, y, 54, i % 2 ? RED : GREEN, g); (i % 2 ? cross : tick)(x, y, g, CREAM, 0.95); return g; });
const B = G(), pr = [["$100", 640, "now"], ["$7.69", 640 / 13, "1 year"], ["$0.59", 640 / 169, "2 years"]].map(([s, h, w], i) => { const g = G(B), x = 170 + i * 290; g.h = h; g.r = box(x, 850, 210, 0, i ? GREEN : INK, g, { rx: h > 20 ? 10 : 2 }); g.s = T(x + 105, 830, s, "", g); T(x + 105, 920, w, "q sm", g); return g; }); base(120, 1010, 850, B);
const D = G(), rack = G(D); [0, 1, 2, 3, 4].forEach((i) => { box(120, 260 + i * 108, 260, 92, INK, rack, { rx: 8 }); for (let j = 0; j < 4; j++) dot(160 + j * 40, 306 + i * 108, 9, GOLD, rack); }); const lap = G(D); box(465, 470, 300, 210, INK, lap, { rx: 14 }); box(482, 486, 266, 178, CREAM, lap, { rx: 6 }); box(435, 680, 360, 26, GREY, lap, { rx: 12 }); put(bot(lap), 615, 588, 0.55); const phn = G(D); box(870, 500, 120, 230, INK, phn, { rx: 22 }); box(880, 522, 100, 186, CREAM, phn, { rx: 6 }); put(bot(phn), 930, 625, 0.36); const dl = [["a server", 250, 870, rack], ["a laptop", 615, 780, lap], ["a phone", 930, 800, phn]].map(([s, x, y, g]) => T(x, y, s, "q sm", g)); const a1 = to(395, 455, 580, D), a2 = to(790, 855, 610, D);
const E = G(), sl = [["it makes mistakes", RED], ["people learn slowly", BLUE], ["laws take years", INK]].map(([s, c], i) => { const g = G(E), y = 180 + i * 250; dot(210, y + 80, 74, CREAM, g, { stroke: c, "stroke-width": 12 }); g.k = ln("M0 0V-48", c, 11, g); g.m = ln("M0 0H34", c, 11, g); g.k.setAttribute("transform", `translate(210 ${y + 80})`); g.m.setAttribute("transform", `translate(210 ${y + 80})`); g.y = y; T(340, y + 98, s, "", g, "start"); return g; });
const Q = G(), qs = [["$100", "today"], ["÷ 13", "after 1 year"], ["÷ 13", "after 2 years"]].map(([a, b], i) => { const g = G(Q), y = 200 + i * 230; T(420, y + 40, a, "lg", g, "end"); T(480, y + 34, b, "q", g, "start"); return g; }), qa = ["$7.69", "$0.59"].map((s, i) => T(1010, 470 + i * 230, s, "red", Q, "end"));
lesson((t) => {
  const end = t > at("end-0.3"); op(O, end ? go("end-0.2") : show(0.05, "task-0.3")); os.forEach((g, i) => op(g, end ? 1 : go(0.1 + i * 0.5)));
  op(A, show("task-0.1", "price-0.3")); op(h1, go("task:hour-0.5")); set(b1, { width: (W / 27) * go("task:finish-0.2") + 0.01 }); op(n2, go("now")); const k = go("now:measured-0.2", 1.6); set(b2, { width: W * k + 0.01 }); op(b2, go("now")); op(h2, go("now:twenty")); co.forEach((g, i) => op(g, go(`half:worked+${(i * 0.08).toFixed(2)}`, 0.2)));
  op(B, show("price-0.1", "small-0.3")); pr.forEach((g, i) => { const h = g.h * go(["price", "price:thirteen-0.2", "price:every-0.2"][i], 0.8); set(g.r, { y: 850 - h, height: Math.max(0.01, h) }); set(g.s, { y: 825 - h }); op(g, go(["price", "price:thirteen-0.2", "price:every-0.2"][i])); });
  op(D, show("small-0.1", "slow-0.3")); op(rack, go("small")); op(lap, go("small:laptop-0.4")); op(a1, go("small:laptop-0.4")); op(phn, go("small:phone-0.4")); op(a2, go("small:phone-0.4"));
  op(E, show("slow-0.1", "quiz-0.4")); sl.forEach((g, i) => { op(g, go(["slow", "slow:people-0.2", "slow:laws-0.2"][i])); g.k.setAttribute("transform", `translate(210 ${g.y + 80}) rotate(${t * 40})`); g.m.setAttribute("transform", `translate(210 ${g.y + 80}) rotate(${t * 4})`); });
  op(Q, show("quiz-0.1", "end-0.4")); qs.forEach((g, i) => op(g, go(["quiz", "quiz:thirteen-0.2", "quiz:two-0.2"][i]))); qa.forEach((g, i) => op(g, go(i ? "answer:thirteen#2-0.1" : "answer:thirteen-0.1")));
});""")

# ---------------------------------------------------------------- Z2
page("Z2-what-experts-disagree-about", "What experts disagree about", "word-0.3",
 d(330,"say","General AI, or AGI","word","when-0.3") + d(430,"mid q","no meaning all agree on","word:even-0.3","when-0.3") + d(330,"say","The middle answer: 2050","when:middle-0.3","how-0.3") + d(530,"mid q","LEAP panel, 205 experts,<br>spring 2026","when","how-0.3") + d(330,"say","How do we get there?","how","good-0.3") + d(330,"say","Is it good for us?","good","agree-0.3") + d(330,"say","It will matter a lot","agree","ask-0.3") + d(330,"say","Hear a date? Ask three things","ask","quiz-0.4"),
 [(400,"say","“Human AI next year!”"), (490,"say","What do you ask?")], [(640,"eq red","What do you mean?","answer")],
 "Nobody knows the date. Ask what they mean, and why they say it.", "Z3 What it means for jobs", CARDS + r"""
const A = G(), p1 = put(man(BLUE, A), 290, 720, 1.4), p2 = put(man(RED, A), 830, 720, 1.4), s1 = G(A), s2 = G(A); bubble(110, 250, 400, 180, s1); T(310, 360, "two years", "bare", s1); bubble(610, 250, 400, 180, s2, "r"); T(810, 360, "never", "bare", s2);
const B = G(), gb = put(bot(B), 560, 330, 1.25), jobs = [["write", 200, 640], ["count", 440, 640], ["plan", 680, 640], ["teach", 920, 640], ["judge", 320, 790], ["design", 560, 790], ["advise", 800, 790]].map(([s, x, y]) => put(tile(220, 110, s, BLUE, B, "on sm"), x, y)), qm = T(560, 940, "How many? How well?", "red", B);
const X = (y) => 130 + ((y - 2026) / 54) * 860, D = G(); ln("M130 640H1000", INK, 7, D); [2030, 2040, 2050, 2060, 2070, 2080].forEach((y) => { ln(`M${X(y)} 625V655`, INK, 6, D); T(X(y), 720, y, "q sm", D); }); const band = box(X(2039), 500, X(2065) - X(2039), 110, GOLD, D, { rx: 14, opacity: 0.55 }), mid = add("path", { d: `M${X(2050)} 610V400`, stroke: RED, "stroke-width": 12, "stroke-linecap": "round" }, D), mt = T(X(2050), 370, "2050", "lg red", D), lo = T(X(2039) - 10, 480, "1 in 4 by 2039", "sm", D), hi = T(X(2065) + 20, 480, "1 in 4 after 2065", "sm", D), hd = T(560, 190, "if general AI comes before 2100", "q", D), half = T((X(2039) + X(2065)) / 2, 850, "half of the chance is in this band", "sm", D);
const E = G(), w1 = G(E), w2 = G(E); [70, 110, 160].forEach((r, i) => put(bot(w1), 180 + [0, 95, 235][i] * 0.8, 640 - r * 0.6, r / 150)); T(310, 840, "bigger models?", "", w1); const lb = G(w2); dot(810, 500, 115, GOLD, lb); box(765, 600, 90, 90, GREY, lb, { rx: 14 }); ln("M780 520L800 470L820 520L842 470M800 610V520M822 610V520", INK, 7, lb); T(810, 840, "new ideas?", "", w2); const vs = T(560, 560, "or", "q", E);
const F = G(), gd = [["experts", 57.5, BLUE], ["the public", 42, RED]].map(([s, v, c], i) => { const g = G(F), y = 330 + i * 270; T(130, y - 26, s, "", g, "start"); box(130, y, 860, 110, SOFT, g, { rx: 12 }); g.r = box(130, y, 0.01, 110, c, g, { rx: 12 }); g.n = T(970, y + 74, "", "lg", g, "end"); g.v = v; return g; }), gt = T(560, 200, "expect mostly good effects", "", F), gm = ln("M560 285V760", INK, 5, F, { "stroke-dasharray": "4 16" }), gh = T(560, 830, "half", "q sm", F);
const H = G(), bul = G(H); dot(560, 420, 190, GOLD, bul); ln("M500 470L530 380L560 470L590 380L620 470M530 600V470M590 600V470", INK, 11, bul); box(490, 600, 140, 130, GREY, bul, { rx: 18 }); ln("M490 645H630M490 685H630", CREAM, 7, bul); const ray = Array.from({ length: 9 }, (_, i) => { const a = Math.PI * (1.05 + i * 0.1125 * 0.98); return ln(`M${560 + 225 * Math.cos(a)} ${420 + 225 * Math.sin(a)}L${560 + 285 * Math.cos(a)} ${420 + 285 * Math.sin(a)}`, GOLD, 12, H); }), ht = T(560, 850, "as big as electricity", "", H);
const Q3 = G(), qs = [["Who says it?", BLUE], ["What do they mean?", RED], ["What are they selling?", "#805600"]].map(([s, c], i) => { const g = G(Q3), y = 270 + i * 260; dot(200, y, 76, c, g); T(200, y + 28, i + 1, "on lg", g); T(310, y + 18, s, "", g, "start"); return g; });
const Q = G(), bs = put(man(INK, Q), 330, 700, 1.5), tie = add("path", { d: "M330 690L312 716L330 800L348 716Z", fill: RED }, Q), qb = G(Q); bubble(130, 180, 850, 220, qb); T(555, 275, "Next year our AI will", "bare", qb); T(555, 345, "think like a human!", "bare", qb); const pt = put(tile(330, 130, "for sale", GOLD, Q, "bare"), 780, 760);
lesson((t) => {
  const end = t > at("end-0.3"); op(A, show(0.05, "word-0.3")); op(s1, go("open:two-0.3")); op(s2, go("open:never-0.4"));
  op(B, show("word-0.1", "when-0.3")); gb.look(0, 0.4, t); jobs.forEach((g, i) => op(g, go(`word:machine+${(i * 0.2).toFixed(1)}`))); op(qm, go("word:even-0.2"));
  op(D, show("when-0.1", "how-0.3")); op(hd, go("when:if-0.2")); [mid, mt].forEach((e) => op(e, go("when:2050-0.4"))); op(band, 0.55 * go("wide")); op(lo, go("wide:one-0.2")); op(hi, go("wide:one#2-0.2")); op(half, go("wide:2065"));
  op(E, show("how-0.1", "good-0.3")); op(w1, go("how")); op(vs, go("how:or-0.2")); op(w2, go("how:or-0.1"));
  op(F, show("good-0.1", "agree-0.3")); gd.forEach((g, i) => { const k = go(i ? "good:public-0.3" : "good:more-0.3", 1); op(g, go(i ? "good:public-0.4" : "good")); set(g.r, { width: Math.max(0.01, 8.6 * g.v * k) }); set(g.n, { text: k > 0 ? Math.round(g.v * k * 10) / 10 + "%" : "" }); }); 
  op(H, show("agree-0.1", "ask-0.3")); ray.forEach((e, i) => op(e, go("agree:electricity-0.3") * (0.65 + 0.35 * Math.sin(t * 5 + i)))); op(ht, go("agree:electricity-0.5"));
  op(Q3, end ? go("end-0.2") : show("ask-0.1", "quiz-0.4")); qs.forEach((g, i) => op(g, end ? 1 : go(["ask", "ask:mean-0.7", "ask:selling-0.7"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); op(qb, go("quiz:says-0.4")); op(pt, go("answer:selling-0.4"));
});""")

# ---------------------------------------------------------------- Z3
page("Z3-what-it-means-for-jobs", "What it means for jobs", "tasks-0.3",
 d(330,"say","A job is many tasks","tasks","ilo-0.3") + d(330,"say","1 job in 4 is touched","ilo:one-0.3","wef-0.3") + d(430,"mid q","ILO, 2025","ilo","wef-0.3") + d(330,"say","89 million more","wef:twenty-0.4","but-0.3") + d(430,"mid q","by 2032, all causes,<br>what employers expect","wef:five-0.3","but-0.3") + d(330,"say","But not the same jobs","but","young-0.3") + d(330,"say","The first job","young","quiz-0.4") + d(430,"mid q","two US studies, ages 22–25","young:united-0.3","quiz-0.4"),
 [(400,"say","A nurse, three tasks."), (490,"say","Which is hardest?")], [(640,"eq red","calm the patient","answer")],
 "Look at your tasks, not at your job title", "Z4 Skills that matter", CARDS + r"""
const A = G(), am = put(man(BLUE, A), 560, 560, 1.6), aq = T(560, 210, "Will AI take my job?", "lg", A); aq.style.fontSize = "76px";
const B = G(), th = put(man(GREEN, B), 560, 540, 1.15), tl = T(560, 735, "a teacher", "q", B), tk = [["explains", 260, 230, 0.6], ["grades papers", 850, 230, 0.8], ["writes letters", 260, 825, 0.9], ["comforts a child", 850, 825, 0.05]].map(([s, x, y, v]) => { const g = put(G(B), x, y); box(-170, -90, 340, 180, CREAM, g, { rx: 20, stroke: INK, "stroke-width": 6 }); T(0, -10, s, "bare sm", g); box(-130, 30, 260, 26, SOFT, g, { rx: 13 }); g.r = box(-130, 30, 0.01, 26, RED, g, { rx: 13 }); g.v = v; ln(`M0 0`, INK, 1, g); return g; }), key = G(B); box(120, 962, 60, 24, RED, key, { rx: 12 }); T(195, 985, "how much AI can help (our example)", "q sm", key, "start").style.fontSize = "38px";
const D = G(), pp = Array.from({ length: 40 }, (_, i) => { const x = 175 + (i % 8) * 110, y = 200 + Math.floor(i / 8) * 165, a = put(man("#9aa3ad", D), x, y, 0.52), b = put(man(GOLD, D), x, y, 0.52); return b; });
const E = G(), wf = [["new jobs", 217, GREEN], ["jobs gone", 128, RED]].map(([s, v, c], i) => { const g = G(E), x = 200 + i * 330; g.r = box(x, 830, 240, 0.01, c, g, { rx: 12 }); g.v = v; T(x + 120, 900, s, "", g); g.n = T(x + 120, 800, "", "lg", g); return g; }), net = G(E); ln("M830 180V445M800 180H860M800 445H860", INK, 7, net); T(880, 330, "+89", "lg", net, "start"); T(880, 385, "million", "q sm", net, "start"); base(150, 1000, 830, E); T(200, 965, "millions of jobs", "q sm", E, "start"); const f5 = T(560, 330, "the next five years", "lg", E);
const F = G(), dn = [["cashiers", 660], ["office clerks", 860]].map(([s, y], i) => { const g = G(F); chip(g, 130, y - 80, 460, 150, s, RED); add("path", { d: arrow(700, y - 60, 700, y + 75, 20), fill: RED }, g); return g; }), up = G(F); T(130, 540, "expected to lose the most", "q", up, "start"); const mv = G(F); const oj = G(F); chip(oj, 130, 150, 330, 150, "old job", INK); to(480, 640, 225, mv); chip(mv, 660, 150, 330, 150, "new job", GREEN); T(825, 370, "another city, other skills", "sm", mv);
const H = G(), dr = G(H); box(340, 210, 440, 640, "#805600", dr, { rx: 10 }); box(380, 250, 360, 600, CREAM, dr); const lf = add("path", { d: "", fill: "#a9752a" }, dr), kid = put(man(BLUE, H), 200, 760, 0.9), ys = [["19% behind", "payroll data", RED], ["9% behind", "a public survey", BLUE]].map(([a, b, c], i) => { const g = G(H), x = 330 + i * 460; chip(g, x - 210, 330, 420, 170, a, c); T(x, 565, b, "q sm", g); return g; }), qq = T(560, 790, "how much is AI? not clear", "red", H);
const Q = G(), qc = ["write the report", "plan the week", "calm a frightened patient"].map((s, i) => put(tile(780, 180, s, BLUE, Q), 560, 260 + i * 260));
lesson((t) => {
  const end = t > at("end-0.3"); op(A, show(0.05, "tasks-0.3"));
  op(B, end ? go("end-0.2") : show("tasks-0.1", "ilo-0.3")); const w = ["tasks:explains-0.2", "tasks:grades-0.2", "tasks:writes-0.2", "tasks:comforts-0.2"]; tk.forEach((g, i) => { op(g, end ? 1 : go(w[i])); set(g.r, { width: Math.max(0.01, 260 * g.v * (end ? 1 : go(g.v < 0.2 ? "some:hardly-0.2" : "some:help-0.2", 0.8))) }); }); op(key, end ? 1 : go("some"));
  op(D, show("ilo-0.1", "wef-0.3")); pp.forEach((e, i) => op(e, i % 4 === 1 ? go(`ilo:one+${(i * 0.02).toFixed(2)}`) : 0));
  op(E, show("wef-0.1", "but-0.3")); wf.forEach((g, i) => { const k = go(i ? "wef:one-0.2" : "wef:two-0.2", 1.1), h = 3 * g.v * k; set(g.r, { y: 830 - h, height: Math.max(0.01, h) }); set(g.n, { y: 805 - h, text: k > 0 ? Math.round(g.v * k) : "" }); }); op(net, go("wef:gone-0.3")); op(f5, go("wef") * (1 - go("wef:two-0.7", 0.3)));
  op(F, show("but-0.1", "young-0.3")); op(oj, go("but")); op(mv, go("but:new-0.3")); op(up, go("but:cashiers-0.4")); dn.forEach((g, i) => op(g, go(i ? "but:office-0.2" : "but:cashiers-0.2")));
  op(H, show("young-0.1", "quiz-0.4")); const sh = go("young:harder-0.4", 1), st = go("young:united-0.3"); op(dr, 1 - st); op(kid, 1 - st); const xw = mix(110, 340, sh); lf.setAttribute("d", `M380 250L${380 + xw} ${250 + (340 - xw) * 0.15}V${850 - (340 - xw) * 0.1}L380 850Z`); ys.forEach((g, i) => op(g, go(i ? "young:jobs-0.2" : "young:fewer-0.2"))); op(qq, go("young:clear-0.8"));
  op(Q, show("quiz-0.1", "end-0.4")); const an = go("answer"); qc.forEach((g, i) => { op(g, go(`quiz+${(0.1 + i * 0.5).toFixed(1)}`)); set(g.box, { fill: i === 2 && an > 0.5 ? RED : BLUE }); });
});""")

# ---------------------------------------------------------------- Z4
page("Z4-skills-that-matter", "Skills that matter", "top-0.3",
 d(330,"say","The top ten","top","four-0.3") + d(430,"mid q","share of employers who<br>call it a core skill","top","four-0.3") + d(610,"say red","7 of 10: not technical","seven:seven-0.3","four-0.3") + d(330,"say","Four simple skills","four","know-0.3") + d(330,"say","1  Know","know","ask-0.3") + d(330,"say","2  Ask","ask","check-0.3") + d(330,"say","3  Check","check","people-0.3") + d(330,"say","4  People","people","quiz-0.4"),
 [(400,"say","A contract from AI."), (490,"say","Which skill now?")], [(640,"eq red","3  Check","answer")],
 "Know, ask, check, and care about people", "Z5 For children and students", CARDS + r"""
const A = G(), ts = [["AI literacy", 53, 1], ["AI and data", 52, 1], ["staying flexible", 46, 0], ["clear thinking", 45, 0], ["being creative", 42, 0], ["leading others", 39, 0], ["staying curious", 39, 0], ["working together", 39, 0], ["technical basics", 33, 1], ["serving customers", 31, 0]].map(([s, v, c], i) => { const g = G(A), y = 90 + i * 91; T(455, y + 48, s, "sm", g, "end"); g.r = box(480, y, 0.01, 66, BLUE, g, { rx: 8 }); g.v = v; g.c = c; g.n = T(0, y + 49, v + "%", "q sm", g, "start"); return g; });
const ic = [(g) => { put(book(110, 150, CREAM, g), 0, 75); ln("M-35 -45H35M-35 -20H35M-35 5H35", BLUE, 8, g); }, (g) => { bubble(-85, -70, 170, 105, g, "l", CREAM, CREAM); T(0, 6, "?", "bare", g); }, (g) => { dot(-10, -12, 50, "none", g, { stroke: CREAM, "stroke-width": 15 }); ln("M28 26L66 64", CREAM, 19, g); }, (g) => { put(man(CREAM, g), -42, 6, 0.6); put(man(CREAM, g), 48, 6, 0.6); }], sk = [["know", BLUE], ["ask", GREEN], ["check", RED], ["people", "#805600"]];
const B = G(), fs = sk.map(([s, c], i) => { const g = put(G(B), 330 + (i % 2) * 460, 310 + Math.floor(i / 2) * 440); g.o = box(-215, -205, 430, 410, "none", g, { rx: 36, stroke: GOLD, "stroke-width": 14 }); box(-200, -190, 400, 380, c, g, { rx: 28 }); ic[i](put(G(g), 0, -40, 1.2)); T(0, 145, s, "on", g).style.fontSize = "66px"; return g; });
const K = G(), k1 = [0, 1].map((i) => { const g = G(K), x = 330 + i * 460; sheet(x - 190, 260, 380, 460, g); T(x, 350, "6 × 7", "bare", g); T(x, 470, i ? "= 48" : "= 42", "bare lg", g); g.m = (i ? cross : tick)(x, 620, g, i ? RED : GREEN, 1.8); return g; }), kt = T(560, 860, "you can see it only if you know it", "", K);
const S = G(), sm = me(S, 230, ["A letter to parents.", "Friendly, one page,", "about the school trip."], 640), sl = [["what", 292], ["how", 354], ["about what", 416]].map(([s, y], i) => { const g = G(S); return g; }), sb = put(bot(S), 290, 760, 1.1), sp = sheet(560, 580, 380, 340, S), sn = [0, 1, 2, 3, 4].map((i) => ln(`M600 ${650 + i * 50}H${890 - (i * 47) % 110}`, GREY, 9, S));
const U = G(), us = [["find the source", BLUE], ["do the sum again", GREEN], ["ask someone who knows", "#805600"]].map(([s, c], i) => { const g = G(U), y = 200 + i * 240; box(130, y, 860, 180, CREAM, g, { rx: 22, stroke: c, "stroke-width": 7 }); tick(220, y + 92, g, c, 1.5); T(310, y + 108, s, "bare", g, "start"); return g; });
const P = G(), p1 = put(man(BLUE, P), 330, 640, 1.6), p2 = put(man(RED, P), 790, 640, 1.6), b1 = G(P); bubble(150, 190, 400, 160, b1); T(350, 288, "I promise.", "bare", b1); const hr = put(add("path", { d: "M0 40C-74 -12 -46 -64 0 -28C46 -64 74 -12 0 40Z", fill: RED }, P), 790, 380, 1.5), ut = T(560, 920, "they trust you", "", P);
const Q = G(), con = G(Q); sheet(260, 130, 600, 740, con); T(560, 235, "Contract", "bare lg", con); [0, 1, 2, 3, 4, 5, 6].forEach((i) => ln(`M320 ${320 + i * 62}H${800 - (i * 71) % 190}`, GREY, 9, con)); ln("M320 800H560", INK, 6, con); T(690, 812, "sign?", "red", con); const mg = G(Q); dot(0, 0, 110, "none", mg, { stroke: GOLD, "stroke-width": 20 }); ln("M80 80L170 170", GOLD, 30, mg);
const W0 = G(); put(man(BLUE, W0), 400, 620, 1.7); put(bot(W0), 800, 620, 1.3); const wq = T(560, 260, "?", "lg red", W0); wq.style.fontSize = "190px";
lesson((t) => {
  const end = t > at("end-0.3"); op(W0, show(0.05, "open:in-0.3")); op(A, show("open:in-0.1", "four-0.3")); ts.forEach((g, i) => { const k = go(i ? `open:gave+${(i * 0.12).toFixed(2)}` : "open:gave", 0.8), w = 8 * g.v * k; op(g, go(`open:in+${(i * 0.08).toFixed(2)}`)); set(g.r, { width: Math.max(0.01, w), fill: t > at("seven") && !g.c ? RED : BLUE }); set(g.n, { x: 495 + w }); op(g.n, k); });
  op(B, end ? go("end-0.2") : show("four-0.1", "know-0.3")); fs.forEach((g, i) => { op(g, end ? 1 : go(`four+${(i * 0.3).toFixed(1)}`)); op(g.o, 0); });
  op(K, show("know-0.1", "ask-0.3")); k1.forEach((g, i) => { op(g, go(i ? "know:subject-0.2" : "know")); op(g.m, go(i ? "know:mistake-0.3" : "know:good-0.2")); }); op(kt, go("know:cannot-0.2"));
  op(S, show("ask-0.1", "check-0.3")); op(sm, go("ask:ask")); sb.look(0.6, -0.8, t); op(sp, go("ask:look-0.4")); sn.forEach((e, i) => op(e, go(`ask:look+${(i * 0.12 - 0 + 0.01).toFixed(2)}`)));
  op(U, show("check-0.1", "people-0.3")); us.forEach((g, i) => op(g, go(["check:find-0.3", "check:do-0.2", "check:ask-0.3"][i])));
  op(P, show("people-0.1", "quiz-0.4")); op(b1, go("people:keep-0.3")); op(hr, go("people:trust-0.2")); op(ut, go("people:they-0.2"));
  op(Q, show("quiz-0.1", "end-0.4")); op(mg, go("answer")); put(mg, 500 + 130 * Math.sin(t * 1.1), 460 + 90 * Math.cos(t * 0.9));
});""")

# ---------------------------------------------------------------- Z5
page("Z5-for-children-and-students", "For children and students", "up-0.3",
 d(330,"say","practice","up","down-0.3") + d(430,"eq blue","+48%","up:forty-0.2","down-0.3") + d(330,"say","the exam, alone","down","why-0.3") + d(430,"eq red","−17%","down:seventeen-0.2","why-0.3") + d(330,"say","Who did the thinking?","why","tutor-0.3") + d(330,"say","Hints, not answers","tutor","rule-0.3") + d(330,"say","Try. Hint. Explain.","rule","learn-0.3") + d(330,"say","Reading, writing, math","learn","quiz-0.4"),
 [(400,"say","A story for school."), (490,"say","What do you ask?")], [(640,"say red","“Ask me five questions”","answer")],
 "Let it be your coach, not your player", "Z6 For workers and business owners", CARDS + r"""
const A = G(), st = Array.from({ length: 12 }, (_, i) => { const x = 180 + (i % 6) * 152, y = 300 + Math.floor(i / 6) * 400; return put(man(i < 6 ? BLUE : GREY, A), x, y, 0.72); }), at1 = T(560, 150, "with a chatbot", "blue", A), at2 = T(560, 555, "without", "q", A), ab = put(bot(A), 560, 470, 0.01); op(ab, 0);
const B = G(), Y0 = 560, zero = ln("M130 560H1000", INK, 6, B), zt = T(990, 540, "same as without it", "q sm", B, "end"), r1 = box(200, Y0, 220, 0.01, BLUE, B, { rx: 8 }), r2 = box(520, Y0, 220, 0.01, RED, B, { rx: 8 }), n1 = T(310, 250, "+48%", "lg blue", B), n2 = T(630, 740, "−17%", "lg red", B), l1 = T(310, 620, "practice", "", B), l2 = T(630, 810, "exam", "", B);
const D = G(), k1 = me(D, 110, ["What is the answer?"], 540), k2 = it(D, 270, ["x = 7"], 260), kb = put(bot(D), 300, 660, 1.25), kp = put(man(BLUE, D), 820, 690, 1.35), th = [[330, 440, 14], [360, 410, 20]].map(([x, y, r]) => dot(x + 40, y + 5, r, GOLD, D)), zz = T(930, 520, "z z z", "q", D);
const E = G(), e1 = me(E, 110, ["What is the answer?"], 540), e2 = it(E, 270, ["What have you tried?"], 580), e3 = me(E, 430, ["I took 3 from both sides."], 660), e4 = it(E, 590, ["Good. Now divide by 2."], 620), ex = put(tile(560, 130, "exam: no loss", GREEN, E), 560, 870);
const F = G(), ru = [["Try it yourself", BLUE], ["Ask for a hint", "#805600"], ["Explain it back", GREEN]].map(([s, c], i) => { const g = G(F), y = 270 + i * 260; dot(200, y, 76, c, g); T(200, y + 28, i + 1, "on lg", g); T(310, y + 18, s, "", g, "start"); return g; });
const H = G(), bk = [["reading", BLUE, 300], ["writing", RED, 560], ["math", GREEN, 820]].map(([s, c, x]) => { const g = put(G(H), x, 560); book(210, 330, c, g); T(0, -150, s, "on", g); return g; }), hm = it(H, 700, ["7 × 8 = 54"], 360), hx = cross(560, 755, H, RED, 1.3), ht = T(640, 772, "no, it is 56", "", H, "start"); ln("M130 565H990", INK, 8, H);
const Q = G(), qa = me(Q, 220, ["Write it for me."], 760), qb = me(Q, 450, ["Ask me five questions", "about my hero."], 760), hero = put(cat(Q), 560, 830, 0.95), cape = add("path", { d: "M480 860Q400 900 420 985L560 930L700 985Q720 900 640 860Z", fill: RED }, Q); Q.insertBefore(cape, hero);
lesson((t) => {
  const end = t > at("end-0.3"); op(A, show(0.05, "up-0.3")); st.forEach((e, i) => op(e, go(i < 6 ? 0.2 + i * 0.12 : `open:some#2+${((i - 6) * 0.08).toFixed(2)}`))); op(at1, go("open:chatbot-0.4")); op(at2, go("open:some#2"));
  op(B, show("up-0.1", "why-0.3")); const a = 260 * go("up:forty-0.3", 0.9), c = (260 * 17 / 48) * go("down:seventeen-0.3", 0.9); set(r1, { y: Y0 - a, height: Math.max(0.01, a) }); set(r2, { height: Math.max(0.01, c) }); op(n1, go("up:forty")); op(n2, go("down:seventeen")); op(l1, go("up")); op(l2, go("down:exam-0.2"));
  op(D, show("why-0.1", "tutor-0.3")); op(k1, go("why")); op(k2, go("why:answer-0.1")); kb.look(0, 0, t); th.forEach((e, i) => { op(e, 0); }); op(zz, go("why:not-0.6") * (0.7 + 0.3 * Math.sin(t * 3)));
  op(E, show("tutor-0.1", "rule-0.3")); op(e1, go("tutor")); op(e2, go("tutor:gave-0.3")); op(e3, go("tutor:hints-0.1")); op(e4, go("tutor:answers-0.3")); op(ex, go("tutor:exam-0.6"));
  op(F, end ? go("end-0.2") : show("rule-0.1", "learn-0.3")); ru.forEach((g, i) => op(g, end ? 1 : go(["rule", "rule:hint-0.5", "rule:explain-0.3"][i])));
  op(H, show("learn-0.1", "quiz-0.4")); bk.forEach((g, i) => op(g, go(`learn+${(i * 0.3).toFixed(1)}`))); op(hm, go("learn:notice-0.3")); op(hx, go("learn:machine")); op(ht, go("learn:wrong-0.3"));
  op(Q, show("quiz-0.1", "end-0.4")); op(qa, go("quiz:write#2-0.2")); op(qb, go("quiz:ask#2-0.2")); op(hero, go("quiz")); op(cape, go("quiz"));
});""")

# ---------------------------------------------------------------- Z6
page("Z6-for-workers-and-business", "For workers and business owners", "pick-0.3",
 d(330,"say","Pick one task","pick","before-0.3") + d(330,"say","60 minutes without AI","before","after-0.3") + d(330,"say","30 minutes with AI","after:twenty-0.3","study-0.3") + d(430,"mid q","writing and checking","after:twenty-0.3","study-0.3") + d(330,"say","A real study","study","study:fifteen-0.4") + d(330,"eq blue","+15%","study:fifteen-0.3","rules-0.3") + d(450,"mid q","problems solved per hour,<br>5,172 workers","study:fifteen-0.3","rules-0.3") + d(330,"say","Three rules for the wall","rules","quiz-0.4"),
 [(400,"say","10 saved, 15 added."), (490,"say","Do you keep it?")], [(640,"eq red","not for this task","answer")],
 "One small task, measured, with a person in charge", "Z7 Your 30-day plan", CARDS + r"""
const A = G(), big = G(A); sheet(190, 150, 740, 560, big); T(560, 260, "The Big AI Plan", "bare", big); [0, 1, 2, 3, 4].forEach((i) => ln(`M250 ${340 + i * 68}H${860 - (i * 90) % 230}`, GREY, 10, big)); const bx = cross(560, 440, A, RED, 6), one = put(tile(520, 150, "one small task", GREEN, A), 560, 850);
const B = G(), pk = [["comes back every week", "pick:comes-0.3"], ["takes time", "pick:takes-0.2"], ["little harm if wrong", "pick:little-0.2"]].map(([s, w], i) => { const g = G(B), y = 160 + i * 170; g.w = w; tick(200, y + 62, g, GREEN, 1.4); T(290, y + 80, s, "", g, "start"); return g; }), wr = put(tile(560, 150, "the weekly report", BLUE, B), 560, 800);
const D = G(), S = 14; T(130, 250, "without AI", "q", D, "start"); const w0 = box(130, 285, 0.01, 150, INK, D, { rx: 10 }), t0 = T(550, 380, "60 minutes", "on", D), wt = T(130, 560, "with AI", "q", D, "start"), w1 = box(130, 595, 0.01, 150, BLUE, D), w2 = box(130 + 10 * S, 595, 0.01, 150, "#805600", D), t1 = T(130 + 5 * S, 690, "10", "on", D), t2 = T(130 + 20 * S, 690, "check 20", "on sm", D), sv = box(130 + 30 * S, 595, 30 * S, 150, "none", D, { stroke: GREEN, "stroke-width": 7, "stroke-dasharray": "18 14", rx: 10 }), ts = T(130 + 45 * S, 690, "30 saved", "", D);
const E = G(), bars2 = [["new workers", 640], ["the best ones", 60]].map(([s, h], i) => { const g = G(E), x = 230 + i * 380; g.h = h; g.r = box(x, 800, 260, 0.01, i ? GREY : BLUE, g, { rx: 10 }); T(x + 130, 870, s, "", g); return g; }), ag = Array.from({ length: 60 }, (_, i) => put(man(BLUE, E), 150 + (i % 12) * 74, 250 + Math.floor(i / 12) * 130, 0.4)); const bl = base(150, 960, 800, E), et = T(560, 950, "who gained (sketch)", "q sm", E);
const F = G(), ru = [["What never goes in?", RED], ["Who checks it?", BLUE], ["Who decides?", GREEN]].map(([s, c], i) => { const g = G(F), y = 270 + i * 260; dot(200, y, 76, c, g); T(200, y + 28, i + 1, "on lg", g); T(310, y + 18, s, "", g, "start"); return g; });
const Q = G(), qz = ln("M560 230V800", INK, 6, Q), s1 = box(560 - 280, 320, 280, 150, GREEN, Q), s2 = box(560, 550, 420, 150, RED, Q), u1 = T(420, 415, "saves 10", "on", Q), u2 = T(770, 645, "adds 15", "on", Q), u3 = T(560, 900, "5 minutes lost", "red", Q);
lesson((t) => {
  const end = t > at("end-0.3"); op(A, show(0.05, "pick-0.3")); op(bx, go("open:not-0.1")); op(big, 1 - 0.25 * go("open:one-0.2")); op(one, end ? 1 : go("open:one-0.3"));
  op(B, show("pick-0.1", "before-0.3")); pk.forEach((g) => op(g, go(g.w))); op(wr, go("pick:weekly-0.3"));
  op(D, end ? go("end-0.2") : show("before-0.1", "study-0.3")); const K = (m, s) => (end ? 1 : go(m, s)); set(w0, { width: Math.max(0.01, 60 * S * K("before:measure-0.2", 1.2)) }); op(t0, K("before:sixty-0.2", 0.5)); op(wt, K("after", 0.4)); set(w1, { width: Math.max(0.01, 10 * S * K("after:ten-0.2", 0.6)) }); op(t1, K("after:ten", 0.4)); set(w2, { width: Math.max(0.01, 20 * S * K("after:twenty-0.2", 0.8)) }); op(t2, K("after:twenty+0.2", 0.4)); op(sv, K("after:save-0.2", 0.5)); op(ts, K("after:save-0.2", 0.5));
  op(E, show("study-0.1", "rules-0.3")); const w = go("who-0.2"); ag.forEach((e, i) => op(e, go(`study+${(i * 0.03).toFixed(2)}`, 0.2) * (1 - w))); bars2.forEach((g, i) => { op(g, w); const h = g.h * go(i ? "who:best-0.2" : "who:new-0.1", 0.9); set(g.r, { y: 800 - h, height: Math.max(0.01, h) }); }); [bl, et].forEach((e) => op(e, w));
  op(F, show("rules-0.1", "quiz-0.4")); ru.forEach((g, i) => op(g, go(["rules:what-0.3", "rules:who-0.3", "rules:who#2-0.3"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); const a = go("quiz:ten-0.3"), c = go("quiz:fifteen-0.3"); set(s1, { x: 560 - 280 * a, width: Math.max(0.01, 280 * a) }); set(s2, { width: Math.max(0.01, 420 * c) }); op(u1, a); op(u2, c); op(u3, go("answer:lose-0.3"));
});""")

# ---------------------------------------------------------------- Z7
page("Z7-your-30-day-plan", "Your 30-day plan", "play-0.3",
 d(330,"say","Week 1: play","play","check-0.3") + d(430,"mid q","one real question a day","play:ask-0.2","check-0.3") + d(330,"say","Week 2: check","check","use-0.3") + d(430,"mid q","look up one answer a day","check:look-0.3","use-0.3") + d(330,"say","Week 3: use it","use","share-0.3") + d(430,"mid q","one task of your own","use:task-0.3","share-0.3") + d(330,"say","Week 4: share","share","look-0.3") + d(430,"mid q","teach one person","share:show-0.2","look-0.3") + d(330,"say","Days 29 and 30: think","look","back-0.3") + d(330,"say","How far you came","back","quiz-0.4"),
 [(400,"say","Day one."), (490,"say","What will you ask?")], [(640,"eq red","anything real","answer")],
 "Use it. Check it. And keep thinking for yourself.", "start again at A1, with a friend", CARDS + r"""
const cols = [BLUE, "#805600", GREEN, RED, INK], A = G(), days = Array.from({ length: 30 }, (_, i) => { const g = G(A), w = Math.floor(i / 7), x = 105 + (i % 7) * 132, y = 130 + w * 168; box(x, y, 118, 150, CREAM, g, { rx: 14, stroke: "#b9b0a0", "stroke-width": 4 }); g.f = box(x, y, 118, 150, cols[w], g, { rx: 14 }); g.n = T(x + 59, y + 92, i + 1, "bare", g); g.w = w; return g; }), wk = ["play", "check", "use", "share", "think"];
const lb = G(A); T(395, 905, "", "", lb); const say = T(400, 905, "", "lg", A, "start");
const B = G(), ks = [["next", RED], ["word", RED]], ln1 = T(560, 170, "The cat sat on the …", "lg", B), ch = [["mat", 62], ["floor", 21], ["bed", 9]].map(([s, v], i) => { const g = G(B), y = 270 + i * 110; T(330, y + 52, s, "", g, "end"); g.r = box(360, y, 0.01, 74, i ? BLUE : RED, g, { rx: 8 }); g.v = v; return g; }), kn = [["how it works", BLUE], ["where it goes wrong", RED], ["who makes it", GREEN]].map(([s, c], i) => put(tile(700, 110, s, c, B), 560, 690 + i * 130));
const Q = G(), qb = put(bot(Q), 330, 600, 1.4), qm = me(Q, 170, ["…"], 560), cur = box(490, 200, 5, 60, CREAM, Q);
lesson((t) => {
  const end = t > at("end-0.3"), w = ["play", "check", "use", "share", "look"]; op(A, end ? go("end-0.2") : show(0.05, "back-0.3"));
  days.forEach((g, i) => { const j = i - g.w * 7; op(g, go(0.05 + i * 0.05, 0.3)); const k = end ? 1 : go(`${w[g.w]}+${(0.2 + j * (g.w > 3 ? 1.2 : 0.45)).toFixed(2)}`, 0.3); op(g.f, k); g.n.style.fill = k > 0.5 ? CREAM : INK; });
  op(B, show("back-0.1", "quiz-0.4")); ch.forEach((g, i) => { const k = go(`back:guesses+${(i * 0.15).toFixed(2)}`, 0.7); op(g, k); set(g.r, { width: Math.max(0.01, 9 * g.v * k) }); }); kn.forEach((g, i) => op(g, go(["back:how-0.2", "back:where-0.2", "back:who-0.2"][i])));
  op(Q, show("quiz-0.1", "end-0.4")); qb.look(0.8, -0.8, t); set(qm.t[0], { text: t > at("answer") ? "Hello! Tell me about …" : "" }); op(cur, t < at("answer") && t % 1 < 0.55 ? 1 : 0);
});""")
