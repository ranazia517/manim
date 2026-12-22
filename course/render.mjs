// Renders lessons to 1080p MP4. Usage: node course/render.mjs 1.1-what-ml-does-with-math [more lessons]
// A lesson's picture depends only on the time, so a frame that is the same as
// the one before is reused, and the video is captured in parts side by side.
// `hyperframes render` gives the same picture but takes about four times longer.
import { createRequire } from "node:module";
import { spawn, execFileSync } from "node:child_process";
import { once } from "node:events";
import { cpus, tmpdir } from "node:os";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const here = resolve(process.env.COURSE || dirname(fileURLToPath(import.meta.url))), FPS = 30, parts = Number(process.env.PARTS || cpus().length);
const FONTS = "https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=IBM+Plex+Mono&display=block";

async function capture(dir, out, k) {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const bad = [];
  page.on("pageerror", (e) => bad.push(e.message));
  await page.goto(`file://${dir}/index.html`, { waitUntil: "networkidle" });
  await page.addStyleTag({ url: FONTS });
  await page.evaluate(() => Promise.all(["400 40px", "italic 400 40px", "500 40px"].map((f) => document.fonts.load(`${f} "EB Garamond"`)).concat(document.fonts.load('40px "IBM Plex Mono"'))));
  if (!(await page.evaluate(() => [...document.fonts].some((f) => /Garamond/.test(f.family) && f.status === "loaded")))) bad.push("The font did not load");
  if (bad.length) throw new Error(bad.join("; "));
  const frames = Math.round((await page.evaluate(() => window.TOTAL)) * FPS), from = Math.round((frames * k) / parts), to = Math.round((frames * (k + 1)) / parts);
  const video = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", out], { stdio: ["pipe", "inherit", "inherit"] });
  const cdp = await page.context().newCDPSession(page);
  let last = null, shot = null, drawn = 0;
  for (let i = from; i < to; i++) {
    const same = await page.evaluate((t) => { window.__timelines.main.time(t); const s = document.getElementById("root").outerHTML, same = s === window.__last; window.__last = s; return same; }, i / FPS);
    if (!same || !shot) { shot = Buffer.from((await cdp.send("Page.captureScreenshot", { format: "jpeg", quality: 97, optimizeForSpeed: true })).data, "base64"); drawn++; }
    if (!video.stdin.write(shot)) await once(video.stdin, "drain");
  }
  video.stdin.end();
  const [code] = await once(video, "close");
  await browser.close();
  if (code) throw new Error("ffmpeg failed");
  return [drawn, to - from];
}

for (const slug of process.argv.slice(2)) {
  const dir = join(here, "lessons", slug), tmp = mkdtempSync(join(tmpdir(), "lesson-")), began = Date.now();
  const files = Array.from({ length: parts }, (_, k) => join(tmp, `${k}.mp4`));
  const counts = await Promise.all(files.map((f, k) => capture(dir, f, k)));
  writeFileSync(join(tmp, "list.txt"), files.map((f) => `file '${f}'`).join("\n"));
  execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(tmp, "list.txt"), "-i", join(dir, "assets/voice.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", join(dir, `${slug}.mp4`)]);
  rmSync(tmp, { recursive: true });
  console.log(slug, `${counts.reduce((a, c) => a + c[0], 0)} of ${counts.reduce((a, c) => a + c[1], 0)} frames drawn, ${Math.round((Date.now() - began) / 1000)} s`);
}
