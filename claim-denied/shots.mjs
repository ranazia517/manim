// Contact sheet of chosen moments. Usage: node shots.mjs <episode folder> out.jpg t1 t2 ...
import { createRequire } from "node:module"; import { resolve } from "node:path"; import { execFileSync } from "node:child_process"; import { mkdtempSync } from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright"), [dir, out, ...ts] = process.argv.slice(2), tmp = mkdtempSync("/tmp/shots-");
const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on("pageerror", (e) => console.log("ERR", e.message));
await pg.goto("file://" + resolve(dir, "index.html"), { waitUntil: "networkidle" }); await pg.evaluate(() => document.fonts.load("40px Lilita"));
let i = 0; for (const t of ts) { await pg.evaluate((t) => __timelines.main.time(t), +t); await pg.screenshot({ path: `${tmp}/${String(i++).padStart(3, "0")}.png` }); }
await b.close(); execFileSync("ffmpeg", ["-v", "error", "-y", "-i", `${tmp}/%03d.png`, "-vf", `scale=400:-1,tile=${Math.min(5, ts.length)}x${Math.ceil(ts.length / 5)}:padding=6`, "-frames:v", "1", out]);
