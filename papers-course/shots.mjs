// Contact sheet: node shots.mjs <out.jpg> <lesson> [n frames | scene:moment ...]   With several lessons, one sheet each: out-<id>.jpg
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { join } from "node:path";
import { tmpdir } from "node:os";
import { chromium, open, slugs } from "./browser.mjs";
const [out, ...args] = process.argv.slice(2), ids = args.filter((a) => /^\d+\.\d+$/.test(a)), rest = args.filter((a) => !ids.includes(a)), browser = await chromium.launch(), made = [];
for (const slug of slugs(ids)) {
  const [page, bad] = await open(browser, slug, 0.22); if (bad.length) { console.log(slug, "ERROR", bad.join("; ")); continue; }
  const n = Number(rest[0]) || 0, times = await page.evaluate(([n, ms]) => ms.length && !n ? ms.map((m) => { const [i, r] = m.split(":"); return whenIs(+i, isNaN(r) || /^\d+$/.test(r) ? r : +r); }) : n ? Array.from({ length: n }, (_, i) => 2.6 + (i * (TOTAL - 3.4)) / (n - 1)) : Object.entries(CUES).filter(([k]) => +/^s(\d+)/.exec(k)[1] < new Set(Object.keys(CUES).map((q) => q.split("l")[0])).size - 2 || k.endsWith("l2") && 0).map(([, [a, b]]) => b - 0.05), [n, rest]), tmp = mkdtempSync(join(tmpdir(), "shots-"));
  for (const [i, t] of times.entries()) { await page.evaluate((t) => { seek(t); }, t); await page.screenshot({ path: join(tmp, `${String(i).padStart(3, "0")}.png`) }); }
  const f = ids.length > 1 ? out.replace(/(\.\w+)$/, `-${slug.split("-")[0]}$1`) : out;
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", join(tmp, "%03d.png"), "-vf", `tile=5x${Math.ceil(times.length / 5)}:padding=6:color=black`, "-frames:v", "1", "-q:v", "4", f]); made.push(f); rmSync(tmp, { recursive: true }); await page.close();
  console.log(f, times.map((t) => t.toFixed(0)).join(" "));
}
await browser.close();
if (made.length > 1) { execFileSync("ffmpeg", ["-v", "error", "-y", ...made.flatMap((f) => ["-i", f]), "-filter_complex", `${made.map((_, i) => `[${i}]pad=2136:ih+14:0:0:red[a${i}]`).join(";")};${made.map((_, i) => `[a${i}]`).join("")}vstack=inputs=${made.length}`, "-frames:v", "1", "-q:v", "4", out]); console.log("all:", out); }
