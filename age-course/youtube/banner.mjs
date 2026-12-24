import { createRequire } from "node:module"; import fs from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");
const i=f=>"data:image/png;base64,"+fs.readFileSync(`fr/${f}.png`).toString("base64");
// 2560x1440; phones show the middle 1546x423, computers the middle 2560x423, TVs all of it
const strip=["4.7-4","6.16-5","9.6-2","13.41-5","17.7-3"];
const card=(f,x,y,w,r)=>`<img src="${i(f)}" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg)">`;
let s="";
s+=card("3.1-4",1312,612,330,-4)+card("10.15-5",1520,560,330,2)+card("18.26-7",1705,640,300,5);
s+=card("6.10-2",60,560,330,-5)+card("7.6-5",2190,560,320,-4);
const top=["4.7-4","8.4-4","9.10-4","5.9-2","6.22-7","10.22-4"],bot=["13.41-5","16.20-4","13.6-2","16.34-2","17.7-3","18.39-8"];
top.forEach((f,k)=>s+=card(f,60+k*415,150+(k%2)*36,370,(k%2?2:-2)));
bot.forEach((f,k)=>s+=card(f,60+k*415,1040+(k%2)*36,370,(k%2?-2:2)));
const b=await chromium.launch(),p=await b.newPage({viewport:{width:2560,height:1440}});
await p.setContent(`<style>@import url("https://fonts.googleapis.com/css2?family=EB+Garamond:wght@600&display=block");
body{margin:0;width:2560px;height:1440px;overflow:hidden;background:#14264a;position:relative;font-family:"EB Garamond";font-weight:600;color:#fff;font-variant-numeric:lining-nums}
.g{position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.045) 2px,transparent 2px) 0 0/80px 80px,linear-gradient(90deg,rgba(255,255,255,.045) 2px,transparent 2px) 0 0/80px 80px}
img{position:absolute;border:8px solid #fff;border-radius:14px;box-shadow:0 10px 24px rgba(0,0,0,.35)}
.t{position:absolute;left:540px;top:566px;width:780px;line-height:1.02}</style><div class="g"></div>${s}
<div class="t"><div style="font-size:97px">Math, physics and AI, made visible</div><div style="font-size:47px;color:#ffe08a;margin-top:22px">Short lessons, from age 3 to university</div></div>`,{waitUntil:"networkidle"});
await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:"out/channel-banner.png"});await b.close();
