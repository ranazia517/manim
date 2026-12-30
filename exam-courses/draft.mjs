// A first look before the voice: guesses when each word is spoken, so that check and shots work on a silent lesson.
// Usage: node draft.mjs M9.1-... [more]. The real times come with ./t voice.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const HOME = dirname(fileURLToPath(import.meta.url));
for (const l of process.argv.slice(2)) {
  const dir = join(HOME, "lessons", l), file = join(dir, "assets/cues.js"), html = join(dir, "index.html");
  if (existsSync(file) && !readFileSync(file, "utf8").startsWith("// draft")) continue;
  const o = JSON.parse(readFileSync(join(dir, "script.json"))); let t = o.lead_in, js = "// draft\nwindow.CUES = {\n";
  for (const line of o.lines) {
    const a = t, w = [];
    for (const raw of (line.say || line.text).split(/\s+/)) { const c = raw.toLowerCase().replace(/[^\p{L}\p{N}_'-]/gu, "").replace(/^eigh$/, "a"); if (!c) continue; w.push([c, +t.toFixed(2)]); t += 0.13 + 0.052 * c.length + (/[.?!:]$/.test(raw) ? 0.5 : /[,;]$/.test(raw) ? 0.28 : 0); }
    js += `  ${line.id}: [${a.toFixed(3)}, ${t.toFixed(3)}, ${JSON.stringify(w)}],\n`; t += line.pause;
  }
  writeFileSync(file, `${js}};\nwindow.TOTAL = ${(t + o.tail).toFixed(3)};\n`);
  writeFileSync(html, readFileSync(html, "utf8").replace(/data-duration="1"/g, `data-duration="${(t + o.tail).toFixed(3)}"`));
}
