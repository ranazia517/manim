// node render.mjs episodes/001-read-it-again            the video, next to the script
// node render.mjs episodes/001-read-it-again sheet.jpg  a contact sheet, a frame every 1.5 s
import { createRequire } from "node:module";
import { execFileSync, spawn } from "node:child_process";
import { once } from "node:events";
import { cpus, tmpdir } from "node:os";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url)), dir = resolve(process.argv[2]), sheet = process.argv[3], FPS = 30;
const tmp = mkdtempSync(join(tmpdir(), "idea-"));

async function open() {
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on("pageerror", (e) => { console.error(e); process.exit(1); });
  await page.goto(`file://${here}/index.html`);
  for (const path of [join(dir, "cues.js"), join(here, "stage.js"), join(dir, "scene.js")]) await page.addScriptTag({ path });
  await page.evaluate(() => Promise.all([500, 700, 800].map((w) => document.fonts.load(`${w} 40px "Inter Display"`))));
  return [browser, page];
}
const frame = async (page, t) => { await page.evaluate((t) => seek(t), t); return page.screenshot({ type: "jpeg", quality: 95 }); };

async function part(k, n) {
  const [browser, page] = await open(), frames = Math.round((await page.evaluate("TOTAL")) * FPS), out = join(tmp, `${k}.mp4`);
  const video = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", FPS, "-c:v", "mjpeg", "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], { stdio: ["pipe", "inherit", "inherit"] });
  for (let i = Math.round((frames * k) / n); i < Math.round((frames * (k + 1)) / n); i++)
    if (!video.stdin.write(await frame(page, i / FPS))) await once(video.stdin, "drain");
  video.stdin.end();
  const [code] = await once(video, "close");
  await browser.close();
  if (code) throw new Error("ffmpeg failed");
  return out;
}

if (sheet) {
  const [browser, page] = await open(), total = await page.evaluate("TOTAL");
  let n = 0;
  for (let t = 0.7; t < total; t += 1.5) writeFileSync(join(tmp, `${String(n++).padStart(3, "0")}.jpg`), await frame(page, t));
  await browser.close();
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", join(tmp, "%03d.jpg"), "-vf", `scale=270:-1,tile=9x${Math.ceil(n / 9)}:padding=6`, "-frames:v", "1", "-update", "1", sheet]);
} else {
  const n = cpus().length, files = await Promise.all(Array.from({ length: n }, (_, k) => part(k, n)));
  writeFileSync(join(tmp, "list.txt"), files.map((f) => `file '${f}'`).join("\n"));
  execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(tmp, "list.txt"), "-i", join(dir, "voice.wav"),
    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", join(dir, `${basename(dir)}.mp4`)]);
}
rmSync(tmp, { recursive: true });
