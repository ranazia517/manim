// One picture of a finished lesson at some seconds: node shot1.mjs <lesson> out-prefix 154 211
import { chromium, open, slugs } from "./browser.mjs";
const [l, out, ...ts] = process.argv.slice(2), b = await chromium.launch(), [p, bad] = await open(b, slugs([l])[0]); if (bad.length) console.log(bad);
for (const t of ts) { await p.evaluate((t) => seek(+t), t); await p.screenshot({ path: `${out}${t}.png` }); } await b.close();
