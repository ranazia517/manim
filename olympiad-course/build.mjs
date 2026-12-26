// Writes lessons/<slug>/script.json and index.html from modules/<module>.mjs.
// Usage: node build.mjs m1 [M1.1 ...]   A module's file calls lesson({...}) once for each lesson, in order.
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const wide = (s) => s.replace(/</g, "＜").replace(/>/g, "＞");
const HOME = dirname(fileURLToPath(import.meta.url)), PLAN = JSON.parse(readFileSync(join(HOME, "plan.json")));
const [mod, ...only] = process.argv.slice(2), clean = (w) => w.replace(/[^\p{L}\p{N}_'-]/gu, "").toLowerCase();
const REFS = {
  Math: ["UK Mathematics Trust, past papers and solutions: https://ukmt.org.uk/", "NRICH, University of Cambridge, free problems: https://nrich.maths.org/"],
  Physics: ["British Physics Olympiad, past papers: https://www.bpho.org.uk/", "Isaac Physics, University of Cambridge, free problems: https://isaacphysics.org/"],
};
const words = (l) => (Array.isArray(l) ? l[0] : l), pause = (l, d) => (Array.isArray(l) ? l[1] : d);
export const slugOf = (p) => `${p.lesson}-${p.title.toLowerCase().replace(/²/g, "2").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`;

globalThis.lesson = (o) => {
  if (only.length && !only.includes(o.id)) return;
  const k = PLAN.findIndex((p) => p.lesson === o.id), plan = PLAN[k], next = PLAN[k + 1], slug = slugOf(plan), dir = join(HOME, "lessons", slug), title = o.title || plan.title;
  mkdirSync(join(dir, "assets"), { recursive: true });
  const lines = [], MARKS = {}, sounds = [["0.35", "jingle", 0.5], ["2.0", "whoosh", 0.4]];
  const scenes = o.scenes.map((z) => ({ ...z }));
  scenes.push({ k: "turn", turn: o.turn, next: o.next?.[0] ?? next?.title, say: [o.turnSay || "Now it is your turn. Here are three problems.", ...o.turn.map(([, say], i) => `[!pop]${["Easy", "Medium", "Contest level"][i]}. ${say}`), "Stop the video here, and try all three. The answers are in the description.", ["" + (o.next?.[1] ?? `Next time: ${next?.title}.`) + " See you there!", 0.6]] });
  scenes.forEach((z, i) => {
    const say = [...z.say];
    if (z.try) { z.tryAt = String(say.length + 1); z.hintAt = String(say.length + z.try.length); say.push(...z.try); z.wait ??= 12; }
    if (i) sounds.push([`s${i}l1-0.4`, "whoosh", 0.25]);
    MARKS[i] = {};
    say.forEach((l, j) => {
      const id = `s${i}l${j + 1}`, count = {}, raw = words(l).replace(/([^\s\[\]]+)((?:\[[^\]]*\])+)/g, "$2$1").trim().split(/\s+/), last = j === say.length - 1, out = raw.map((w) => {
        const m = /^((?:\[[^\]]*\])*)(.*)$/.exec(w), c = clean(m[2]); count[c] = (count[c] || 0) + 1;
        for (const [, tag] of m[1].matchAll(/\[([^\]]*)\]/g)) { const [name, sound] = tag.split("!"), ref = `${id}:${c}#${count[c]}`; if (name) { if (MARKS[i][name]) throw new Error(`${o.id} scene ${i}: mark ${name} twice`); MARKS[i][name] = ref; } if (sound) sounds.push([ref, ...sound.split("*").map((v, q) => (q ? +v : v))]); }
        return m[2];
      });
      const line = { id, text: out.join(" "), pause: last && z.try ? z.wait + 0.4 : pause(l, last ? 1.2 : 0.7) };
      if (o.say) for (const [a, b] of Object.entries(o.say)) if (line.text.includes(a)) line.say = (line.say || line.text).replaceAll(a, b);
      if (!j) line.chapter = z.tag || { puzzle: "The puzzle", idea: z.name || "The idea", solve: "The solution", trap: "The trap", more: "One more problem", turn: "Your turn" }[z.k];
      lines.push(line);
    });
    z.clocks = say.map((l, j) => [j + 1, Array.isArray(l) && l[2] === "clock" ? Math.floor(l[1]) : 0]).filter(([, n]) => n);
    for (const [j, w] of z.clocks) for (let q = 1; q < w; q++) sounds.push([`s${i}l${j}.end+${q}`, "click", 0.25]);
    if (z.try) for (let q = 1; q < z.wait; q++) sounds.push([`s${i}l${say.length}.end+${q}`, "click", 0.25]);
    z.n = say.length;
  });
  const n = lines.reduce((a, l) => a + l.text.split(" ").length, 0);
  const answers = `Your turn, the three problems:\n${o.turn.map(([t], i) => `${i + 1}. ${plainText(t)}`).join("\n")}\n\nAnswers:\n${o.turn.map(([, , a], i) => `${i + 1}. ${a}`).join("\n")}`;
  const script = { title: `${o.id} ${title}`, voice: "af_heart", speed: 0.8, lead_in: 2.75, tail: 1.4,
    // YouTube refuses the signs < and > in a text, so the wide signs stand in for them.
    youtube: { title: wide(`${o.yt} | ${plan.subject} Olympiad ${o.id}`), about: wide(`${o.about}\n\n${answers}`), learn: o.learn.map(wide), references: [...(o.refs || []), ...REFS[plan.subject]], tags: [...(o.tags || []), `${plan.subject.toLowerCase()} olympiad`], next: next ? `${next.lesson} ${next.title}` : "" }, sounds, lines };
  writeFileSync(join(dir, "script.json"), JSON.stringify(script, null, 1) + "\n");
  for (const f of ["age-course/shared/kids.js", "age-course/shared/props.js", "olympiad-course/shared/olym.js", "course/shared/lesson.js", "course/shared/lesson.css"]) copyFileSync(join(HOME, "..", f), join(dir, "assets", f.split("/").pop()));
  const cues = join(dir, "assets/cues.js"), total = existsSync(cues) ? +/TOTAL = ([\d.]+)/.exec(readFileSync(cues, "utf8"))[1] : 1;
  const js = scenes.map((z) => `{ k: "${z.k}", n: ${z.n}, name: ${JSON.stringify(z.name || "")}, ${z.tag ? `tag: ${JSON.stringify(z.tag)}, ` : ""}${z.clocks.length ? `clocks: ${JSON.stringify(z.clocks)}, ` : ""}${z.tryAt ? `tryAt: "${z.tryAt}", hintAt: "${z.hintAt}", wait: ${z.wait}, hint: ${JSON.stringify(z.hint || "")}, hintY: ${z.hintY || 0}, ` : ""}${z.k === "turn" ? `turn: ${JSON.stringify(z.turn)}, size: ${o.turnSize || 0}, next: ${JSON.stringify(z.next)}` : `draw: ${z.draw}`} }`).join(",\n");
  writeFileSync(join(dir, "index.html"), `<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>${o.id} ${title}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="assets/cues.js"></script>
<script src="assets/lesson.js"></script>
<script>window.AGE = 10; window.LABEL = ${JSON.stringify(`${plan.subject} olympiad  ·  ${o.id}`)}; window.MARKS = ${JSON.stringify(MARKS)};</script>
<script src="assets/kids.js"></script>
<script src="assets/props.js"></script>
<script src="assets/olym.js"></script>
<link rel="stylesheet" href="assets/lesson.css" />
<style>
#art text.kid { font-family: "EB Garamond", serif; font-weight: 500; font-variant-numeric: lining-nums tabular-nums; stroke: none; }
foreignObject { overflow: visible; }
.tx { display: flex; align-items: center; font-family: "EB Garamond", serif; font-weight: 500; font-variant-numeric: lining-nums; }
.tx > div { white-space: pre-wrap; }
.tx sup, .tx sub { font-size: 0.62em; line-height: 0; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; line-height: 1; margin: 0 0.08em; font-size: 0.82em; }
.fr > span:first-child { border-bottom: 0.06em solid currentColor; padding: 0 0.12em 0.06em; }
.fr > span:last-child { padding: 0.04em 0.12em 0; }
.rt { position: relative; display: inline-block; border-top: 0.05em solid currentColor; padding: 0 0.1em 0 0.06em; margin-left: 0.56em; line-height: 1.08; min-width: 0.4em; }
.rt svg { position: absolute; left: -0.55em; top: -0.05em; width: 0.57em; height: calc(100% + 0.02em); overflow: visible; }
.rt path { fill: none; stroke: currentColor; stroke-width: 0.055em; vector-effect: non-scaling-stroke; stroke-linejoin: round; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="1920" data-height="1080">
  <svg id="art" viewBox="0 0 1920 1080"></svg>
  <audio id="voice" class="clip" data-start="0" data-duration="${(total - 1.4).toFixed(2)}" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
document.fonts.load('500 100px "EB Garamond"');
O.film({ id: "${o.id}", title: ${JSON.stringify(o.card || title)} }, [
${js}
]);
</script>
</body>
</html>
`);
  thumbs[slug] = o.thumb;
  console.log(slug, n, "words");
};
const plainText = (t) => t.replace(/\{f:([^|{}]*)\|([^{}]*)\}/g, "$1/$2").replace(/\{rt:([^{}]*)\}/g, "√$1").replace(/\{@?[^:{}]+:([^{}]*)\}/g, "$1").replace(/~/g, "").replace(/\n/g, " ").replace(/\^\{([^}]*)\}/g, "^($1)").replace(/</g, "less than").replace(/>/g, "more than");
const file = join(HOME, "thumbs.json"), thumbs = existsSync(file) ? JSON.parse(readFileSync(file)) : {};
await import(`./modules/${mod}.mjs`);
writeFileSync(file, `{\n${Object.keys(thumbs).sort((a, b) => a.localeCompare(b, "en", { numeric: true })).map((k) => ` ${JSON.stringify(k)}: ${JSON.stringify(thumbs[k])}`).join(",\n")}\n}\n`);
