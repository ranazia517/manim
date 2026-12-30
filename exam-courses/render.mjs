// Renders lessons to 1080p MP4, 30 frames a second. Usage: node render.mjs <lesson> ...
// A frame that is the same as the one before is reused; the parts of a video are captured side by side.
import { execFileSync, spawn } from "node:child_process";
import { once } from "node:events";
import { cpus, tmpdir } from "node:os";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const FPS = 30, parts = Number(process.env.PARTS || cpus().length);
const browsers = await Promise.all(Array.from({ length: parts }, () => chromium.launch()));
async function capture(slug, out, k) {
  const [page, bad] = await open(browsers[k], slug); if (bad.length) throw new Error(bad.join("; "));
  const frames = Math.round((await page.evaluate(() => TOTAL)) * FPS), from = Math.round((frames * k) / parts), to = Math.round((frames * (k + 1)) / parts);
  const video = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-tune", "animation", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", out], { stdio: ["pipe", "inherit", "inherit"] });
  const cdp = await page.context().newCDPSession(page); let shot = null, drawn = 0;
  for (let i = from; i < to; i++) {
    const dirty = await page.evaluate((t) => seek(t), i / FPS);
    if (dirty || !shot) { shot = Buffer.from((await cdp.send("Page.captureScreenshot", { format: "jpeg", quality: 95, optimizeForSpeed: true })).data, "base64"); drawn++; }
    if (!video.stdin.write(shot)) await once(video.stdin, "drain");
  }
  video.stdin.end(); const [code] = await once(video, "close"); await page.close(); if (code) throw new Error("ffmpeg failed");
  return [drawn, to - from];
}
for (const slug of slugs(process.argv.slice(2))) {
  const dir = join(HOME, "lessons", slug), tmp = mkdtempSync(join(tmpdir(), "lesson-")), began = Date.now(), files = Array.from({ length: parts }, (_, k) => join(tmp, `${k}.mp4`));
  const counts = await Promise.all(files.map((f, k) => capture(slug, f, k)));
  writeFileSync(join(tmp, "list.txt"), files.map((f) => `file '${f}'`).join("\n"));
  execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(tmp, "list.txt"), "-i", join(dir, "assets/voice.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", join(dir, `${slug}.mp4`)]);
  rmSync(tmp, { recursive: true }); console.log(slug, `${counts.reduce((a, c) => a + c[0], 0)} of ${counts.reduce((a, c) => a + c[1], 0)} frames drawn, ${Math.round((Date.now() - began) / 1000)} s`);
}
await Promise.all(browsers.map((b) => b.close()));
