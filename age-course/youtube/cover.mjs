import { createRequire } from "node:module"; import fs from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");
const P=JSON.parse(fs.readFileSync("playlists.json"));
// frame, then optional crop: left, top, width as parts of the picture
const F={3:["3.1-4"],4:["4.7-4"],5:["5.9-2"],6:["6.10-2"],7:["7.6-5"],8:["8.23-3"],9:["9.6-2",0,.05,.9],10:["10.22-4"],11:["11.7-3"],12:["12.27-3",.12,.2,.76],13:["13.41-5"],14:["14.22-4"],15:["15.1-1"],16:["16.12-3"],17:["17.8-6",.1,.05,.85],18:["18.26-5",.02,.2,.62],
counting:["5.1-6"],sums:["6.11-4"],fractions:["6.16-5"],shapes:["8.26-8"],measuring:["6.22-7"],data:["7.26-2"],algebra1:["11.14-3"],forces1:["9.23-6"],light1:["10.15-5"],electric1:["7.15-3"],materials:["8.4-4"],space1:["9.10-4"],tests:["5.26-1"],
algebra2:["14.19-5"],geometry2:["13.6-2"],calculus:["16.20-4"],statistics:["16.44-1"],vectors:["17.26-3"],mechanics:["16.5-7"],heat2:["17.34-4"],electric2:["17.22-7"],waves2:["16.34-2"],quantum:["18.32-4"],space2:["17.7-3"],thinking:["18.39-8"]};
const stage=a=>a<6?"#d9402a":a<9?"#3a8a47":a<13?"#1f5fb4":a<16?"#6b3fa0":"#14264a";
const font=`@import url("https://fonts.googleapis.com/css2?family=EB+Garamond:wght@600&family=Baloo+2:wght@700&display=block");`;
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:1000},deviceScaleFactor:2});
const only=process.argv.slice(2);
for(const g of P){const k=g.age??g.key; if(only.length&&!only.includes(String(k)))continue;
 const [fr,l=0,t=0,w=1]=F[k],img=fs.readFileSync(`fr/${fr}.png`).toString("base64"),age=g.kind=="age",kid=(age?g.age:g.hi)<13&&(!age||g.age<9),W=1000/w,H=562.5/w;
 const c=age?stage(g.age):g.subject=="Math"?"#1f5fb4":"#c9341f";
 const nm=age?g.title.split("| ")[1]:g.name, sc=age?g.title.match(/\((.*)\)/)[1].replace("After ","After<br>").split(", ").join("<br>"):`Ages ${g.lo} to ${g.hi}`;
 await p.setContent(`<style>${font}body{margin:0;width:1000px;height:1000px;overflow:hidden;background:${age?c:"#f7f2e6"};color:${age?"#fff":c};font-family:${kid?'"Baloo 2"':'"EB Garamond"'};font-weight:${kid?700:600};font-variant-numeric:lining-nums}
 .a{height:562px;background:url(data:image/png;base64,${img}) ${-l*W}px ${-t*H}px/${W}px ${H}px no-repeat;border-bottom:14px solid ${age?"#f2b632":c}}
 .b{height:400px;padding:0 54px;display:flex;flex-direction:column;justify-content:center;line-height:1}
 .r{display:flex;align-items:center;justify-content:space-between}.n{white-space:nowrap}
 i{font-style:normal;color:#ffe08a}.s{white-space:nowrap;font-size:52px;line-height:1.1;text-align:right;color:${age?"#fff":"#22252b"}}</style><div class="a"></div><div class="b">`+
 (age?`<div class="r"><span style="font-size:${kid?225:230}px" class="n">Age ${g.age}</span><span class="s">Math and<br>Physics<br><i>${sc}</i></span></div><div class="n f" style="font-size:66px;margin-top:${kid?0:26}px;color:#ffe08a">${nm}</div>`
 :`<div class="t" style="font-size:112px;line-height:1.02">${nm}</div><div class="r" style="margin-top:24px"><span class="s">${g.subject}</span><span class="s">${sc}</span></div>`)+`</div>`,{waitUntil:"networkidle"});
 await p.evaluate(()=>document.fonts.ready);if(!await p.evaluate(()=>[...document.fonts].some(f=>f.status==="loaded")))throw Error("font");
 await p.evaluate(()=>{for(const [q,f] of [[".f",e=>e.scrollWidth>892],[".t",e=>e.offsetHeight>245||e.scrollWidth>892]]){const e=document.querySelector(q);if(!e)continue;let s=parseFloat(getComputedStyle(e).fontSize);while(f(e)&&s>30)e.style.fontSize=--s+"px"}});
 await p.screenshot({path:"out/"+g.cover});}
await b.close();
