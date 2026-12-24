import { createRequire } from "node:module"; import fs from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");
const P=JSON.parse(fs.readFileSync("playlists.json")),e=f=>"data:image/png;base64,"+fs.readFileSync(f).toString("base64");
const row=(n,t,s,q)=>`<h2><b>${n}</b>${t}<small>${s}</small></h2><div class="r">${q.map(g=>`<div class="c"><img src="${e(g.f??"small/"+g.cover.split("/")[1])}"><p>${g.n??g.title}</p></div>`).join("")}</div>`;
const A=(a,b)=>P.filter(g=>g.age>=a&&g.age<=b),T=s=>P.filter(g=>g.shelf==s);
const Y="small/";
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:1.5});
await p.setContent(`<style>body{margin:0;background:#fff;font-family:Arial,sans-serif;color:#0f0f0f;padding:0 0 40px}.bn{width:100%;height:264px;object-fit:cover;display:block}
h2{font-size:25px;margin:30px 40px 12px}h2 b{display:inline-block;background:#0f0f0f;color:#fff;border-radius:50%;width:36px;text-align:center;line-height:36px;font-size:19px;margin-right:12px}small{font-weight:400;font-size:17px;color:#606060;margin-left:14px}
.r{display:flex;flex-wrap:wrap;gap:14px;padding:0 40px}.c{width:205px}.c img{width:205px;height:205px;border-radius:12px;display:block}.c p{font-size:14px;line-height:1.3;margin:7px 0 0}</style>
<img class="bn" src="${e("out/channel-banner.png")}">`+
row(1,"Little ones: ages 3 to 5","made for kids",A(3,5))+row(2,"Primary: ages 6 to 8","made for kids",A(6,8))+row(3,"Growing up: ages 9 to 12","made for kids",A(9,12))+
row(4,"Teens: ages 13 to 15","",A(13,15))+row(5,"Before university: ages 16 to 18","",A(16,18))+
row(6,"Kids: pick a topic","same lessons, sorted by subject",T("kids"))+row(7,"Teens: pick a topic","same lessons, sorted by subject",T("teens"))+
row(8,"Learn AI from zero","your two other courses",[{f:Y+"math.png",n:"Visual Math for Machine Learning"},{f:Y+"llm.png",n:"The ABC of LLMs"}]),{waitUntil:"load"});
await p.screenshot({path:"out/channel-home-preview.png",fullPage:true});await b.close();
