// The picture behind each thumbnail with a ruler (to choose thumb.from). Usage: node grab.mjs out.png OM1.2 ...
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { chromium, HOME, open, slugs } from "./browser.mjs";
const [out, ...ids] = process.argv.slice(2), b = await chromium.launch(), S = [];
await Promise.all(slugs(ids).map(async (l, i) => {
  const [p] = await open(b, l, 0.5); const o = JSON.parse(readFileSync(join(HOME, "lessons", l, "thumb.json")));
  await p.evaluate(({ scene = 0, at, l }) => {
    const [, m, end = "", d = ""] = /^(\w+?)(\.end)?([+-][\d.]+)?$/.exec(at), base = /^\d+$/.test(m) ? `s${scene}l${m}` : (end ? MARKS[scene][m].split(":")[0] : MARKS[scene][m]); seek(L.at(base + end) + Number(d || 0));
    let h = `<div style="position:fixed;right:300px;top:0;font:700 60px sans-serif;color:#c00">${l}</div>`; for (let x = 200; x < 1920; x += 200) h += `<div style="position:fixed;left:${x}px;top:0;height:1080px;border-left:2px solid #0a07;font:600 34px sans-serif;color:#070">${x}</div>`; for (let y = 200; y < 1080; y += 200) h += `<div style="position:fixed;top:${y}px;left:0;width:1920px;border-top:2px solid #0a07;font:600 34px sans-serif;color:#070">${y}</div>`; document.body.insertAdjacentHTML("beforeend", h);
  }, { ...o, l: l.split("-")[0] }); S[i] = (await p.screenshot({ type: "jpeg" })).toString("base64"); await p.close();
}));
const p = await b.newPage({ viewport: { width: 1980, height: 10 } }); await p.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:6px">` + S.map((s) => `<img style="width:100%" src="data:image/jpeg;base64,${s}">`).join("")); await p.screenshot({ path: out, fullPage: true }); await b.close();
