// Record the two voices with Kokoro, run inside the browser. Usage: node voice.mjs <episode folder> [line ids]
import { createRequire } from "node:module"; import http from "node:http"; import fs from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");
const s=http.createServer((q,r)=>{r.setHeader("content-type","text/html");r.setHeader("Cross-Origin-Opener-Policy","same-origin");r.setHeader("Cross-Origin-Embedder-Policy","credentialless");r.end(fs.readFileSync(new URL("voice.html", import.meta.url)))}).listen(8123);
const b=await chromium.launch(),p=await b.newPage(); p.on("console",m=>m.type()=="error"&&console.log(m.text().slice(0,200)));
await p.goto("http://localhost:8123/"); await p.waitForFunction(()=>window.ok,null,{timeout:200000});
const ok=await p.evaluate(()=>window.ok); if(ok!==1){console.log(ok);process.exit(1)}
const [dir, ...only]=process.argv.slice(2); const V={A:["bf_emma",1.0],O:["am_michael",1.02]};
for(const [id,w,t] of JSON.parse(fs.readFileSync(dir+"/lines.json"))){ if(only.length&&!only.includes(id))continue;
 const a=await p.evaluate(async([t,v,s])=>{const r=await window.tts.generate(t,{voice:v,speed:s});const u=new Uint8Array(r.toWav());let x="";for(let i=0;i<u.length;i+=8192)x+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(x)},[t,...V[w]]);
 fs.writeFileSync(`${dir}/voice/${id}.wav`,Buffer.from(a,"base64")); console.log(id) }
await b.close(); s.close();
