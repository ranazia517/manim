// Writes lessons/<slug>/script.json and index.html from modules/<nn>.mjs, which calls video({...}) once.
// Usage: node build.mjs 01 [02 ...]
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const HOME = dirname(fileURLToPath(import.meta.url)), clean = (w) => w.replace(/[^\p{L}\p{N}_'-]/gu, "").toLowerCase(), wide = (s) => s.replace(/</g, "＜").replace(/>/g, "＞");
const STYLE = /<style>[\s\S]*<\/style>/.exec(readFileSync(join(HOME, "../olympiad-course/build.mjs"), "utf8"))[0];
const words = (l) => (Array.isArray(l) ? l[0] : l), pause = (l, d) => (Array.isArray(l) ? l[1] : d), file = join(HOME, "thumbs.json"), thumbs = existsSync(file) ? JSON.parse(readFileSync(file)) : {};
const GSAP = join(homedir(), ".cache/explainers/gsap.min.js"); // a copy on disk, so that many pages at once do not depend on the network
if (!existsSync(GSAP)) { mkdirSync(dirname(GSAP), { recursive: true }); writeFileSync(GSAP, await (await fetch("https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js")).text()); }
let nn;
globalThis.video = (o) => {
  const slug = `${nn}-${o.title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`, dir = join(HOME, "lessons", slug);
  mkdirSync(join(dir, "assets"), { recursive: true });
  const lines = [], MARKS = {}, sounds = [["0.35", "jingle", 0.5], ["2.0", "whoosh", 0.4]], scenes = o.scenes.map((z) => ({ ...z }));
  scenes.forEach((z, i) => {
    const say = [...z.say]; MARKS[i] = {};
    if (z.try) { z.tryAt = String(say.length + 1); z.hintAt = String(say.length + z.try.length); say.push(...z.try); z.wait ??= 6; }
    if (i) sounds.push([`s${i}l1-0.4`, "whoosh", 0.22]);
    say.forEach((l, j) => {
      const key = `s${i}l${j + 1}`, count = {}, last = j === say.length - 1, out = words(l).trim().split(/\s+/).map((w) => {
        const m = /^((?:\[[^\]]*\])*)(.*)$/.exec(w), c = clean(m[2]); count[c] = (count[c] || 0) + 1;
        for (const [, tag] of m[1].matchAll(/\[([^\]]*)\]/g)) { const [name, sound] = tag.split("!"), ref = `${key}:${c}#${count[c]}`; if (name) { if (MARKS[i][name]) throw new Error(`Scene ${i}: mark ${name} twice`); MARKS[i][name] = ref; } if (sound) sounds.push([ref, ...sound.split("*").map((v, q) => (q ? +v : v))]); }
        return m[2];
      });
      const line = { id: key, text: out.join(" "), pause: last && z.try ? z.wait + 0.4 : pause(l, last ? 1.1 : 0.55) };
      for (const [a, b] of Object.entries(o.say || {})) if (line.text.includes(a)) line.say = (line.say || line.text).replaceAll(a, b);
      if (!j && z.chapter) line.chapter = z.chapter;
      lines.push(line);
    });
    if (z.try) for (let q = 1; q < z.wait; q++) sounds.push([`s${i}l${say.length}.end+${q}`, "click", 0.25]);
    z.n = say.length;
  });
  const script = { title: o.title, voice: "af_heart", speed: o.speed || 0.88, lead_in: 2.75, tail: 2, youtube: { title: wide(o.yt), about: wide(o.about), learn: o.learn.map(wide), references: o.refs, tags: o.tags, next: "" }, sounds, lines };
  writeFileSync(join(dir, "script.json"), JSON.stringify(script, null, 1) + "\n");
  for (const f of ["age-course/shared/kids.js", "age-course/shared/props.js", "olympiad-course/shared/olym.js", "course/shared/lesson.js", "course/shared/lesson.css", "explainers/shared/explain.js"]) copyFileSync(join(HOME, "..", f), join(dir, "assets", f.split("/").pop()));
  copyFileSync(GSAP, join(dir, "assets/gsap.min.js"));
  const cues = join(dir, "assets/cues.js"), total = existsSync(cues) ? +/TOTAL = ([\d.]+)/.exec(readFileSync(cues, "utf8"))[1] : 1;
  const js = scenes.map((z) => `{ k: "${z.k}", n: ${z.n}, night: ${!!z.night}, name: ${JSON.stringify(z.name || " ")}, ${z.tag ? `tag: ${JSON.stringify(z.tag)}, ` : ""}${z.tryAt ? `tryAt: "${z.tryAt}", hintAt: "${z.hintAt}", wait: ${z.wait}, hint: ${JSON.stringify(z.hint || "")}, hintY: ${z.hintY || 0}, ` : ""}draw: ${z.draw} }`).join(",\n");
  writeFileSync(join(dir, "index.html"), `<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>${o.title}</title>
<script src="assets/gsap.min.js"></script>
<script src="assets/cues.js"></script>
<script src="assets/lesson.js"></script>
<script>window.AGE = 15; window.LABEL = ${JSON.stringify(`${o.subject}, explained in pictures`)}; window.MARKS = ${JSON.stringify(MARKS)};</script>
<script src="assets/kids.js"></script>
<script src="assets/props.js"></script>
<script src="assets/explain.js"></script>
<script src="assets/olym.js"></script>
<link rel="stylesheet" href="assets/lesson.css" />
${STYLE}
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="1920" data-height="1080">
  <svg id="art" viewBox="0 0 1920 1080"></svg>
  <audio id="voice" class="clip" data-start="0" data-duration="${(total - 2).toFixed(2)}" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
document.fonts.load('500 100px "EB Garamond"');
${o.js || ""}
O.film({ id: "", title: ${JSON.stringify(o.card || o.title)} }, [
${js}
]);
</script>
</body>
</html>
`);
  thumbs[slug] = o.thumb;
  console.log(slug, lines.reduce((a, l) => a + l.text.split(" ").length, 0), "words");
};
for (nn of process.argv.slice(2)) await import(`./modules/${nn}.mjs`);
writeFileSync(file, `{\n${Object.keys(thumbs).sort().map((k) => ` ${JSON.stringify(k)}: ${JSON.stringify(thumbs[k])}`).join(",\n")}\n}\n`);
