// Writes lessons/<id-title>/script.json and index.html from modules/<id>.mjs, which calls lesson({...}) once.
// Titles, units and syllabus points come from plan.json. Usage: node build.mjs OM1.1 [more ...]
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const HOME = dirname(fileURLToPath(import.meta.url)), clean = (w) => w.replace(/[^\p{L}\p{N}_'-]/gu, "").toLowerCase();
const plan = JSON.parse(readFileSync(join(HOME, "plan.json"))), ALL = plan.flatMap((c) => c.units.flatMap((u) => u.lessons.map((l) => ({ ...l, course: c, unit: u }))));
const CARD = { OM: ["O Level", "Mathematics", "4024", "O Level Maths 4024"], OA: ["O Level", "Add. Maths", "4037", "O Level Add Maths 4037"], OP: ["O Level", "Physics", "5054", "O Level Physics 5054"], AM: ["A Level", "Mathematics", "9709", "A Level Maths 9709"], AP: ["A Level", "Physics", "9702", "A Level Physics 9702"] };
const PDF = { OM: "744869-2028-2030", OA: "744873-2028-2030", OP: "764158-2029", AM: "744634-2028-2030", AP: "744626-2028-2030" };
const plain = (s) => s.replace(/</g, "＜").replace(/>/g, "＞"), slugOf = (l) => `${l.id}-${l.title.replace("μ", "mu").replace("σ", "sigma").normalize("NFD").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`;
globalThis.r = String.raw;
// The voice reads a lone "a" as the article, "uh". Where it is a letter (a variable, point A), say "eigh"; captions keep the a.
// Write a~ in a lesson to force the letter where these rules miss it.
const NEXT = /^(plus|minus|times|is|are|and|or|to|equals|over|squared|cubed|must|can|has|goes|cannot|lies|on|in|[b-zB-Z])[,.:;?!]?$/;
const letterA = (s) => { const w = s.split(" "); return w.map((x, i) => {
  const m = /^(["(]?)([aA])(~?)([,.:;?!)]*)$/.exec(x); if (!m) return x;
  const first = !i || /[.?!:]$/.test(w[i - 1]), n = w[i + 1] || "", sign = /^(plus|minus|times)[,.]?$/.test(n) && (/^(sign|signs|in)\b/.test(w[i + 2] || "") || /[.,]$/.test(n));
  return m[3] || m[4] || (m[2] === "A" && !first) || (NEXT.test(n) && !sign) ? `${m[1]}eigh${m[4]}` : x; }).join(" "); };
let id;
globalThis.lesson = (o) => {
  const L = ALL.find((l) => l.id === id); if (!L) throw new Error(`${id} is not in the plan`);
  const code = L.course.code, [level, subject, number, name] = CARD[code], slug = slugOf(L), dir = join(HOME, "lessons", slug), next = ALL.filter((l) => l.course === L.course); mkdirSync(join(dir, "assets"), { recursive: true });
  const lines = [], MARKS = {}, sounds = [["0.35", "jingle", 0.4], ["2.05", "whoosh", 0.35]];
  o.scenes.forEach((z, i) => {
    MARKS[i] = {}; z.clocks = []; if (i) sounds.push([`s${i}l1-0.4`, "whoosh", 0.2]);
    z.say.forEach((l, j) => {
      const [str, stop] = Array.isArray(l) ? l : [l], key = `s${i}l${j + 1}`, count = {}, last = j === z.say.length - 1;
      const text = str.trim().split(/\s+/).map((w) => {
        const m = /^((?:\[[^\]]*\])*)(.*)$/.exec(w), c = clean(m[2]); count[c] = (count[c] || 0) + 1;
        for (const [, tag] of m[1].matchAll(/\[([^\]]*)\]/g)) { const [n, sound] = tag.split("!"), ref = `${key}:${c}#${count[c]}`; if (n) { if (MARKS[i][n]) throw new Error(`${id} scene ${i}: mark ${n} twice`); MARKS[i][n] = ref; } if (sound) sounds.push([ref, ...sound.split("*").map((v, q) => (q ? +v : v))]); }
        return m[2];
      }).join(" ");
      const line = { id: key, text, pause: stop ?? (last ? 1.4 : 0.8) };
      if (stop >= 4) { z.clocks.push([j + 1, stop - 0.4]); for (let q = 1; q < stop; q++) sounds.push([`${key}.end+${q}`, "click", 0.16]); }
      line.text = text.replace(/~/g, ""); let say = text; for (const [a, b] of Object.entries(o.say || {})) say = say.replaceAll(a, b); say = letterA(say); if (say !== line.text) line.say = say;
      if (!j) line.chapter = z.chapter || z.tag || { hook: "Why this matters", ex: "Worked example", exam: "Exam question", trap: "Common mistakes", recap: "Summary" }[z.k] || L.title;
      lines.push(line);
    });
    for (const w of z.work || []) if (w[2] && MARKS[i][w[0]]) sounds.push([`${MARKS[i][w[0]]}+0.7`, "pop", 0.2]);
    z.n = z.say.length;
  });
  const after = next[next.indexOf(L) + 1], yt = `${o.yt || L.title} | ${name}`;
  const about = `${o.about} Lesson ${L.id.slice(2)} of ${L.course.name} (${/^\d/.test(L.ref) ? `syllabus ${number}, ${L.ref.length > 4 ? "points" : "point"} ${L.ref}` : `syllabus ${number}`}).`;
  const youtube = { title: plain(yt), about: plain(about), learn: o.learn.map(plain), references: [`Cambridge syllabus ${number}: https://www.cambridgeinternational.org/Images/${PDF[code]}-syllabus.pdf`, ...(o.refs || [])], tags: [...new Set([name.toLowerCase(), L.title.toLowerCase(), `cambridge ${number}`, ...(o.tags || [])])], next: after ? after.title : "this was the last lesson" };
  if (youtube.title.length > 100) throw new Error(`${id}: YouTube title too long`);
  writeFileSync(join(dir, "script.json"), JSON.stringify({ title: L.title, voice: "af_heart", speed: 0.9, lead_in: 2.75, tail: 2.2, youtube, sounds, lines }, null, 1) + "\n");
  const cues = join(dir, "assets/cues.js"), total = existsSync(cues) ? +/TOTAL = ([\d.]+)/.exec(readFileSync(cues, "utf8"))[1] : 1, J = JSON.stringify;
  const js = o.scenes.map(({ say, draw, chapter, ...z }) => `{ ...${J(z)}, name: ${J(z.tag || chapter || " ")}, draw: ${draw || "null"} }`).join(",\n");
  const css = /<style>([\s\S]*)<\/style>/.exec(readFileSync(join(HOME, "../olympiad-course/build.mjs"), "utf8"))[1], src = (f) => `<script src="../../${f}"></script>`;
  writeFileSync(join(dir, "index.html"), `<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<title>${L.id} ${L.title}</title>
<link rel="stylesheet" href="../../shared/vendor/text.css" /><link rel="stylesheet" href="../../shared/vendor/katex.min.css" /><link rel="stylesheet" href="../../../course/shared/lesson.css" />
<style>${css}
.tx .katex { font-size: 1.04em; white-space: nowrap; line-height: 1.2; } .tx i { font-style: italic; } .tx table { border-collapse: collapse; } .tx td { border: 3px solid #d9d1c0; padding: .1em .5em; text-align: center; }
</style>
${src("shared/vendor/gsap.min.js")}${src("shared/vendor/katex.min.js")}
<script src="assets/cues.js"></script>
${src("../course/shared/lesson.js")}
<script>window.AGE = 15; window.MARKS = ${J(MARKS)}; window.CARD = ${J({ course: code, level, subject, num: L.id.slice(2), unit: L.unit.name.replace(/ \(AS\)$/, ""), code: /^\d/.test(L.ref) ? `${number}  ·  ${L.ref.split(", ").slice(0, 2).join(", ")}` : number })};</script>
${src("../age-course/shared/kids.js")}${src("../age-course/shared/props.js")}${src("shared/explain.js")}${src("shared/exam.js")}${src("shared/olym.js")}
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="1920" data-height="1080">
  <svg id="art" viewBox="0 0 1920 1080"></svg>
  <audio id="voice" class="clip" data-start="0" data-duration="${(total - 2).toFixed(2)}" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
${o.js || ""}
window.SCENES = () => [
${js}
];
const FACES = ["500 40px 'EB Garamond'", "400 40px 'EB Garamond'", "600 40px 'EB Garamond'", "italic 500 40px 'EB Garamond'", "40px KaTeX_Main", "bold 40px KaTeX_Main", "italic 40px KaTeX_Math", "40px KaTeX_Size1", "40px KaTeX_Size2", "40px KaTeX_Size3", "40px KaTeX_Size4", "40px KaTeX_AMS"];
window.READY = Promise.all(FACES.map((f) => document.fonts.load(f, "aπ×²"))).then(() => {
  O.film({ id: ${J(`${L.id}  ·  ${number}`)}, title: ${J(o.card || L.title)}, course: "${code}" }, SCENES());
  // seek(t): draws the page at t and says whether anything changed
  const eye = new MutationObserver(() => {}); eye.observe(document.getElementById("art"), { subtree: true, childList: true, characterData: true, attributes: true, attributeOldValue: true });
  window.seek = (t) => { window.__timelines.main.time(t); return eye.takeRecords().some((q) => q.type !== "attributes" || q.oldValue !== q.target.getAttribute(q.attributeName)); };
});
</script>
</body>
</html>
`);
  writeFileSync(join(dir, "thumb.json"), J({ course: code, name, ...o.thumb, ...(o.thumb?.draw ? { draw: String(o.thumb.draw) } : {}) }) + "\n");
  const n = lines.reduce((a, l) => a + l.text.split(" ").length, 0), wait = lines.reduce((a, l) => a + l.pause, 0);
  console.log(slug, n, "words, about", (n / 135 + wait / 60).toFixed(1), "min");
};
for (id of process.argv.slice(2)) await import(`./modules/${id}.mjs`);
