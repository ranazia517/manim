// Writes lessons/<slug>/script.json and index.html from modules/m<NN>.mjs.
// Usage: node build.mjs 1 [1.1 ...]   A module's file calls lesson({...}) once for each lesson.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const HOME = dirname(fileURLToPath(import.meta.url)), PLAN = JSON.parse(readFileSync(join(HOME, "plan.json")));
const [mod, ...only] = process.argv.slice(2), clean = (w) => w.replace(/[^\p{L}\p{N}_'-]/gu, "").toLowerCase();
const slugOf = (p) => `${p.lesson}-${p.title.toLowerCase().normalize("NFKD").replace(/[‖ₜ]/g, "").replace(/∈/g, "in").replace(/ℝ/g, "r").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`;
globalThis.REF = {
  gbc: "Goodfellow, Bengio and Courville, Deep Learning (free online): https://www.deeplearningbook.org/", mml: "Deisenroth, Faisal and Ong, Mathematics for Machine Learning (free PDF): https://mml-book.github.io/", notation: "The notation page of Deep Learning: https://www.deeplearningbook.org/contents/notation.html",
  pml1: "Kevin Murphy, Probabilistic Machine Learning: An Introduction (free): https://probml.github.io/pml-book/book1.html", pml2: "Kevin Murphy, Probabilistic Machine Learning: Advanced Topics (free): https://probml.github.io/pml-book/book2.html", bop: "Richard Hammack, Book of Proof (free): https://richardhammack.github.io/BookOfProof/", cvx: "Boyd and Vandenberghe, Convex Optimization (free): https://web.stanford.edu/~boyd/cvxbook/", mackay: "David MacKay, Information Theory, Inference, and Learning Algorithms (free): https://www.inference.org.uk/itila/book.html", rl: "Sutton and Barto, Reinforcement Learning (free): http://incompleteideas.net/book/the-book-2nd.html", udl: "Simon Prince, Understanding Deep Learning (free): https://udlbook.github.io/udlbook/", cookbook: "Petersen and Pedersen, The Matrix Cookbook (free): https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf",
  attention: "Vaswani and others, Attention Is All You Need: https://arxiv.org/abs/1706.03762", adam: "Kingma and Ba, Adam: https://arxiv.org/abs/1412.6980", ddpm: "Ho, Jain and Abbeel, Denoising Diffusion Probabilistic Models: https://arxiv.org/abs/2006.11239", vae: "Kingma and Welling, Auto-Encoding Variational Bayes: https://arxiv.org/abs/1312.6114", resnet: "He and others, Deep Residual Learning: https://arxiv.org/abs/1512.03385", lora: "Hu and others, LoRA: https://arxiv.org/abs/2106.09685", dpo: "Rafailov and others, Direct Preference Optimization: https://arxiv.org/abs/2305.18290", ppo: "Schulman and others, Proximal Policy Optimization: https://arxiv.org/abs/1707.06347", chinchilla: "Hoffmann and others, Training Compute-Optimal Large Language Models: https://arxiv.org/abs/2203.15556", grpo: "Shao and others, DeepSeekMath: https://arxiv.org/abs/2402.03300", r1: "DeepSeek-AI, DeepSeek-R1: https://arxiv.org/abs/2501.12948", mamba: "Gu and Dao, Mamba: https://arxiv.org/abs/2312.00752", flow: "Lipman and others, Flow Matching for Generative Modeling: https://arxiv.org/abs/2210.02747", clip: "Radford and others, CLIP: https://arxiv.org/abs/2103.00020", katex: "KaTeX, supported symbols and how to type them: https://katex.org/docs/supported.html",
};
globalThis.arx = (who, id) => `${who}: https://arxiv.org/abs/${id}`;
globalThis.lesson = (o) => {
  if (only.length && !only.includes(o.id)) return;
  const k = PLAN.findIndex((p) => p.lesson === o.id), plan = PLAN[k], next = PLAN[k + 1], slug = slugOf(plan), dir = join(HOME, "lessons", slug), title = o.title || plan.title;
  mkdirSync(join(dir, "assets"), { recursive: true });
  const scenes = o.scenes.map((z) => ({ ...z })), [ask, asked, answer, answered] = o.turn, wait = o.wait || 5;
  scenes.push({ name: "Your turn", say: [["Your turn. " + ask, wait], [answer, 0.9]], src: `(s) => { s.t(960, 220, "Your turn", 60, { c: "r" }); s.t(960, 440, ${JSON.stringify(asked)}, ${o.qs || 88}, { w: 1640 }).in(0.5); const a = s.R("1.end"), b = s.R("2"), n = s.box(960, 660, 900, 14, "o", { fill: "o", r: 7, sw: 0 }).in("1.end-0.2", "fade").out("2-0.1"); s.each(() => { const k = s.clamp((s.now() - a) / (b - a)); n.b.setAttribute("width", (900 * (1 - k)).toFixed(0)); n.b.setAttribute("x", (-450 * (1 - k)).toFixed(0)); }); s.t(960, 720, ${JSON.stringify(answered)}, ${o.as || 92}, { c: "b", w: 1640 }).in("2"); }` });
  scenes.push({ name: "Remember", say: [[o.keep[0], 1.8]], src: `(s) => { s.t(960, 470, ${JSON.stringify(o.keep[1] || o.keep[0])}, ${o.ks || 100}, { w: 1500 }).in(0.1); s.t(960, 850, ${JSON.stringify(next ? `Next: ${next.title}` : "The end of the course")}, 50, { c: "q" }).in("1.end-0.6"); }` });
  const lines = [], MARKS = {};
  scenes.forEach((z, i) => { MARKS[i] = {}; z.say.forEach((l, j) => {
    const [txt, pause] = Array.isArray(l) ? l : [l], last = j === z.say.length - 1, id = `s${i}l${j + 1}`, count = {};
    const out = txt.trim().split(/\s+/).map((w) => { const m = /^((?:\[\w+\])*)(.*)$/.exec(w), c = clean(m[2]); if (!c) { if (m[1]) throw new Error(`${o.id}: mark on no word in "${txt}"`); return m[2]; } count[c] = (count[c] || 0) + 1; for (const [, t] of m[1].matchAll(/\[(\w+)\]/g)) { if (MARKS[i][t] || /^\d+$/.test(t)) throw new Error(`${o.id} scene ${i}: mark ${t} twice or a number`); MARKS[i][t] = [id, c, count[c]]; } return m[2]; });
    if (/[\[\]]/.test(out.join(""))) throw new Error(`${o.id}: stray bracket in "${txt}"`);
    lines.push({ id, text: out.join(" "), pause: pause ?? (last ? 1 : 0.55), ...(j ? {} : { chapter: z.name }) });
  }); });
  const refs = (o.refs || []).map((r) => REF[r] || r), bad = refs.find((r) => !/https?:/.test(r)); if (bad) throw new Error(`${o.id}: reference ${bad}`);
  const safe = (t) => t.replace(/</g, "＜").replace(/>/g, "＞");
  writeFileSync(join(dir, "script.json"), JSON.stringify({ title: `${o.id} ${title}`, voice: "af_heart", speed: 0.92, lead_in: 2.3, tail: 1.2, youtube: { title: safe(`${o.yt} | ML Paper Math ${o.id}`), about: safe(o.about), learn: o.learn.map(safe), references: refs, tags: o.tags || [], next: next ? `${next.lesson} ${next.title}` : "The course is complete" }, lines }, null, 1) + "\n");
  const cues = join(dir, "assets/cues.js"), total = existsSync(cues) ? +/TOTAL = ([\d.]+)/.exec(readFileSync(cues, "utf8"))[1] : 1, js = scenes.map((z) => `{ draw: ${z.src || z.draw} }`).join(",\n");
  writeFileSync(join(dir, "index.html"), `<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>${o.id} ${title}</title>
<link rel="stylesheet" href="../../shared/vendor/katex.min.css" />
<link rel="stylesheet" href="../../shared/vendor/text.css" />
<link rel="stylesheet" href="../../shared/paper.css" />
<script src="../../shared/vendor/gsap.min.js"></script>
<script src="../../shared/vendor/katex.min.js"></script>
<script src="assets/cues.js"></script>
<script>window.MARKS = ${JSON.stringify(MARKS)};</script>
<script src="../../shared/paper.js"></script>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="1920" data-height="1080">
<audio id="voice" class="clip" data-start="0" data-duration="${(total - 1.2).toFixed(2)}" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
film({ id: "${o.id}", title: ${JSON.stringify(o.card || title)}, label: "How to read the math in ML papers", thumb: ${JSON.stringify(o.thumb)}, scenes: [
${js}
] });
</script>
</body>
</html>
`);
  thumbs[slug] = o.thumb; console.log(slug, lines.reduce((a, l) => a + l.text.split(" ").length, 0), "words");
};
globalThis.R = String.raw; globalThis.SCENE = (name, say, src) => ({ name, say, src });
const file = join(HOME, "thumbs.json"), thumbs = existsSync(file) ? JSON.parse(readFileSync(file)) : {};
await import(`./modules/m${mod}.mjs`);
writeFileSync(file, `{\n${Object.keys(thumbs).sort((a, b) => a.localeCompare(b, "en", { numeric: true })).map((k) => ` ${JSON.stringify(k)}: ${JSON.stringify(thumbs[k])}`).join(",\n")}\n}\n`);
