// Finds nearly empty stretches before rendering, with the scene and line they fall in: node empty.mjs 6.1 6.2 ...
import { chromium, open, slugs } from "./browser.mjs";
import { mkdtempSync, rmSync } from "node:fs"; import { execFileSync } from "node:child_process"; import { tmpdir } from "node:os"; import { join } from "node:path";
const b = await chromium.launch();
for (const l of slugs(process.argv.slice(2))) {
  const [p] = await open(b, l, 0.25), n = await p.evaluate(() => window.TOTAL), d = mkdtempSync(join(tmpdir(), "empty-")); const len = n;
  let k = 0; for (let t = 0.5; t < len; t += 1) { await p.evaluate((t) => seek(t), t); await p.screenshot({ path: join(d, `${String(k++).padStart(4, "0")}.png`) }); }
  const raw = execFileSync("ffmpeg", ["-v", "error", "-framerate", "1", "-i", join(d, "%04d.png"), "-vf", "crop=iw*0.9375:ih*0.8333:iw*0.03125:ih*0.0741,scale=300:150,format=gray", "-f", "rawvideo", "-"], { maxBuffer: 1 << 28 }); rmSync(d, { recursive: true });
  const W = 300, H = 150, F = []; for (let i = 0; i < k; i++) { let c = 0; for (let y = 0; y < H; y++) for (let x = 1; x < W; x++) { const q = i * W * H + y * W + x; if (Math.abs(raw[q] - raw[q - 1]) > 12) c++; } F.push(c / (H * (W - 1))); }
  const out = []; let s = -1; [...F, 1].forEach((v, i) => { if (v < 0.004) { if (s < 0) s = i; } else if (s >= 0) { if (i - s > 1) out.push([s, i]); s = -1; } });
  console.log(l.split("-")[0], out.length ? out.map(([a, z]) => `${a} to ${z} s`).join(", ") : "ok"); await p.close();
}
await b.close();
