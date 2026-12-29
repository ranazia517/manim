// Writes lessons/<slug>/script.json and index.html from modules/m<NN>.mjs.
// Usage: node build.mjs 1 [1.1 ...]   A module's file calls lesson({...}) once for each lesson.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const HOME = dirname(fileURLToPath(import.meta.url)), PLAN = JSON.parse(readFileSync(join(HOME, "plan.json")));
const [mod, ...only] = process.argv.slice(2), clean = (w) => w.replace(/[^\p{L}\p{N}_'-]/gu, "").toLowerCase();
const slugOf = (p) => `${p.lesson}-${p.title.toLowerCase().normalize("NFKD").replace(/[‖ₜ]/g, "").replace(/∈/g, "in").replace(/ℝ/g, "r").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`;
globalThis.REF = {
  os: "Diez, Cetinkaya-Rundel and Barr, OpenIntro Statistics (free): https://www.openintro.org/book/os/", ims: "Cetinkaya-Rundel and Hardin, Introduction to Modern Statistics (free): https://openintro-ims.netlify.app/",
  isl: "James, Witten, Hastie, Tibshirani and Taylor, An Introduction to Statistical Learning (free): https://www.statlearning.com/", nist: "NIST/SEMATECH e-Handbook of Statistical Methods (free): https://www.itl.nist.gov/div898/handbook/",
};
globalThis.lesson = (o) => {
  if (only.length && !only.includes(o.id)) return;
  const k = PLAN.findIndex((p) => p.lesson === o.id), plan = PLAN[k], next = PLAN[k + 1], slug = slugOf(plan), dir = join(HOME, "lessons", slug), title = o.title || plan.title;
  mkdirSync(join(dir, "assets"), { recursive: true });
  const scenes = o.scenes.map((z) => ({ ...z })), T = o.turn;
  // Three problems: [asked aloud, asked on the page, answered aloud, answered on the page] each.
  if (T.length !== 3) throw new Error(`${o.id}: three problems, please`);
  scenes.push({ name: "Your turn", say: ["Your turn. Here are three problems.", ...T.slice(0, 2).map(([q]) => [q, 0.8]), [T[2][0], 0.7], ["Stop the video, and try them.", o.wait || 6], ...T.map(([, , a], i) => [a, i < 2 ? 0.7 : 1.1])], src: `(s) => { const Q = ${JSON.stringify(T.map(([, q, , a]) => [q, a]))}, C = ["e", "b", "r"]; s.t(960, 130, "Your turn", 72, { c: "r" }).in(0.1);
    Q.forEach(([q, a], i) => { const y = 310 + i * 245, m = String(i + 2); s.box(960, y, 1640, 215, "l", { fill: "w", r: 22, sw: 4 }).in(m, "fade"); s.dot(200, y, 46, C[i], { t: String(i + 1), size: 58, tc: "d" }).in(m); s.t(285, y, q, ${o.qs || 50}, { a: "l", w: 860 }).in(m, "fade"); s.ln([[1190, y - 78], [1190, y + 78]], "l", 4).in(m, "fade"); s.t(1480, y, "?", 110, { c: "l" }).in(m, "fade").out(String(i + 6) + "-0.2"); s.t(1480, y, a, ${o.as || 48}, { c: C[i], w: 520 }).in(String(i + 6), "fade"); });
    const a = s.R("5.end"), b = s.R("6") - 0.2, n = s.box(960, 960, 900, 14, "o", { fill: "o", r: 7, sw: 0 }).in("5.end-0.2", "fade").out("6-0.2"); s.each(() => { const k = s.clamp((s.now() - a) / (b - a)); n.b.setAttribute("width", (900 * (1 - k)).toFixed(0)); n.b.setAttribute("x", (-450 * (1 - k)).toFixed(0)); }); }` });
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
  writeFileSync(join(dir, "script.json"), JSON.stringify({ title: `${o.id} ${title}`, voice: "af_heart", speed: 0.9, lead_in: 2.3, tail: 1.2, youtube: { title: safe(`${o.yt} | Statistics ${o.id}`), about: safe(o.about), learn: o.learn.map(safe), references: refs, tags: o.tags || [], next: next ? `${next.lesson} ${next.title}` : "The course is complete" }, lines }, null, 1) + "\n");
  const cues = join(dir, "assets/cues.js"), total = existsSync(cues) ? +/TOTAL = ([\d.]+)/.exec(readFileSync(cues, "utf8"))[1] : 1, js = scenes.map((z) => `{ name: ${JSON.stringify(z.name)}, draw: ${z.src || z.draw} }`).join(",\n");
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
<script src="../../shared/stats.js"></script>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="1920" data-height="1080">
<audio id="voice" class="clip" data-start="0" data-duration="${(total - 1.2).toFixed(2)}" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
film({ id: "${o.id}", title: ${JSON.stringify(o.card || title)}, label: "Statistics for data analysis, from zero to expert", thumb: ${JSON.stringify(o.thumb)}, scenes: [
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
