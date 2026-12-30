// Contact sheet of a lesson. Usage: node shots.mjs <lesson> out.jpg [s0l2.end-0.1 or seconds ...]; without moments: the end of every spoken line, 12 pictures a sheet (out-1.jpg ...).
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { chromium, open, slugs } from "./browser.mjs";
const [name, out, ...moments] = process.argv.slice(2), browser = await chromium.launch(), [page, bad] = await open(browser, slugs([name])[0], 0.45); if (bad.length) { console.log(bad.join("\n")); process.exit(1); }
const list = moments.length ? moments : await page.evaluate(() => Object.keys(CUES).map((k) => `${k}.end+0.2`)), tmp = mkdtempSync(join(tmpdir(), "shots-")), per = 12;
for (const [i, m] of list.entries()) { await page.evaluate((m) => seek(L.at(m)), m); await page.screenshot({ path: join(tmp, `${String(Math.floor(i / per)).padStart(2, "0")}-${String(i % per).padStart(2, "0")}.png`) }); }
for (let k = 0; k * per < list.length; k++) { const n = Math.min(per, list.length - k * per); execFileSync("ffmpeg", ["-v", "error", "-y", "-i", join(tmp, `${String(k).padStart(2, "0")}-%02d.png`), "-vf", `tile=${n > 2 ? 3 : n}x${Math.ceil(n / 3)}:padding=6:color=black`, "-frames:v", "1", list.length > per ? out.replace(/(\.\w+)$/, `-${k + 1}$1`) : out]); }
rmSync(tmp, { recursive: true }); await browser.close(); console.log(list.length, "pictures");
