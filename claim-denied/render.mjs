// Render an episode to a vertical MP4. Usage: node claim-denied/render.mjs claim-denied/001-whale
// Every picture is held for two frames (12 a second in a 24 fps file), so only 12 a second are drawn.
import { createRequire } from "node:module"; import { spawn, execFileSync } from "node:child_process"; import { once } from "node:events";
import { cpus, tmpdir } from "node:os"; import { mkdtempSync, rmSync, writeFileSync } from "node:fs"; import { basename, join, resolve } from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright"), dir = resolve(process.argv[2]), parts = cpus().length, tmp = mkdtempSync(join(tmpdir(), "short-")), out = join(dir, basename(dir) + ".mp4");
async function part(k) {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }), bad = []; pg.on("pageerror", (e) => bad.push(e.message));
  await pg.goto(`file://${dir}/index.html`, { waitUntil: "networkidle" });
  if (!(await pg.evaluate(async () => (await document.fonts.load("40px Lilita")).length))) bad.push("The font did not load");
  if (bad.length) throw new Error(bad.join("; "));
  const n = Math.round((await pg.evaluate(() => window.TOTAL)) * 12), from = Math.round(n * k / parts), to = Math.round(n * (k + 1) / parts), file = join(tmp, `${k}.mp4`);
  const v = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "12", "-c:v", "mjpeg", "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-r", "24", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", file], { stdio: ["pipe", "inherit", "inherit"] });
  for (let i = from; i < to; i++) { await pg.evaluate((t) => __timelines.main.time(t), i / 12); if (!v.stdin.write(await pg.screenshot({ type: "jpeg", quality: 95 }))) await once(v.stdin, "drain"); }
  v.stdin.end(); const [code] = await once(v, "close"); await b.close(); if (code || bad.length) throw new Error("render failed " + bad); return file;
}
const files = await Promise.all(Array.from({ length: parts }, (_, k) => part(k)));
writeFileSync(join(tmp, "list.txt"), files.map((f) => `file '${f}'`).join("\n"));
execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(tmp, "list.txt"), "-i", join(dir, "assets/voice.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]);
rmSync(tmp, { recursive: true }); console.log(out);
