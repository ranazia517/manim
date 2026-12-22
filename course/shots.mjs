// Contact sheet of a lesson, to check its frames without rendering it.
// Usage: node course/shots.mjs 1.1-what-ml-does-with-math out.jpg [times or moments]
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");
const [slug, out, ...moments] = process.argv.slice(2), dir = join(resolve(process.env.COURSE || dirname(fileURLToPath(import.meta.url))), "lessons", slug);
const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 0.34 });
page.on("pageerror", (e) => console.log(slug, "ERROR", e.message));
await page.goto(`file://${dir}/index.html`, { waitUntil: "networkidle" });
await page.addStyleTag({ url: "https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=IBM+Plex+Mono&display=block" });
await page.evaluate(() => document.fonts.ready);
const total = await page.evaluate(() => window.TOTAL), tmp = mkdtempSync(join(tmpdir(), "shots-")), seen = [];
const list = moments.length ? moments : Array.from({ length: 24 }, (_, i) => String(1.5 + (i * (total - 3)) / 23));
for (const [i, m] of list.entries()) {
  seen.push((await page.evaluate((m) => { const t = L.at(m); window.__timelines.main.time(t); return t; }, m)).toFixed(1));
  await page.waitForTimeout(30);
  await page.screenshot({ path: join(tmp, `${String(i).padStart(2, "0")}.png`) });
}
execFileSync("ffmpeg", ["-v", "error", "-y", "-i", join(tmp, "%02d.png"), "-vf", `tile=4x${Math.ceil(list.length / 4)}:padding=6:color=black`, "-frames:v", "1", out]);
rmSync(tmp, { recursive: true });
console.log(slug, `${total} s`, seen.join(" "));
await browser.close();
