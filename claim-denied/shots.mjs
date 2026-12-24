// Contact sheet of chosen moments, drawn side by side by four browsers. Usage: node shots.mjs <episode folder> out.jpg t1 t2 ...
// A time may be a cue: "g3", "g3+0.4", "g3>0.2" (after its end), "g3:5" (its sixth word) or an event such as "stamp-0.3".
import { createRequire } from "node:module"; import { resolve } from "node:path"; import { execFileSync } from "node:child_process"; import { mkdtempSync } from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright"), [dir, out, ...ts] = process.argv.slice(2), tmp = mkdtempSync("/tmp/shots-");
const when = (x) => { if (!isNaN(+x)) return +x; const m = x.match(/^([a-z0-9]+?)(?::(\d+))?([>+-]\d*\.?\d*)?$/i), c = CUES.find((c) => c.id === m[1]), d = m[3] ? +m[3].replace(">", "") : 0; if (!c && !(m[1] in EV)) throw new Error("no cue " + x); return (c ? (m[2] ? c.words[+m[2]] : m[3]?.[0] === ">" ? c.end : c.at) : EV[m[1]]) + d; };
await Promise.all([0, 1, 2, 3].map(async (k) => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on("pageerror", (e) => console.log("ERR", e.message));
  await pg.goto("file://" + resolve(dir, "index.html"), { waitUntil: "networkidle" }); await pg.evaluate(() => document.fonts.load("40px Lilita"));
  for (let i = k; i < ts.length; i += 4) { const s = Date.now(); await pg.evaluate(`__timelines.main.time((${when})(${JSON.stringify(ts[i])}))`); await pg.screenshot({ path: `${tmp}/${String(i).padStart(3, "0")}.png` }); if (Date.now() - s > 6000) console.log("slow frame", ts[i], Date.now() - s, "ms"); }
  await b.close();
}));
execFileSync("ffmpeg", ["-v", "error", "-y", "-i", `${tmp}/%03d.png`, "-vf", `scale=400:-1,tile=${Math.min(6, ts.length)}x${Math.ceil(ts.length / 6)}:padding=6`, "-frames:v", "1", "-update", "1", out]);
