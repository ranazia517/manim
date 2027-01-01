// Record the two voices with Kokoro, run inside the browser. Usage: node voice.mjs <episode folder> [line ids]
import { createRequire } from "node:module"; import http from "node:http"; import fs from "node:fs"; import { execFileSync } from "node:child_process";
const { chromium } = createRequire(import.meta.url)("playwright");
// The page asks this server for the model. It is kept on disk, so it is downloaded once; a busy reply is waited out.
const K=process.env.HOME+"/.cache/kokoro-web/", HF="https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/";
const s=http.createServer(async(q,r)=>{r.setHeader("Cross-Origin-Opener-Policy","same-origin");r.setHeader("Cross-Origin-Embedder-Policy","credentialless");
 if(!q.url.startsWith("/c/")){r.setHeader("content-type","text/html");return r.end(fs.readFileSync(new URL("voice.html", import.meta.url)))}
 const n=q.url.slice(3).split("?")[0],f=K+n; if(!/^[\w./-]+$/.test(n)||n.includes("..")){r.statusCode=400;return r.end()}
 for(let i=0;!fs.existsSync(f)&&i<5;i++){fs.mkdirSync(f.replace(/\/[^/]*$/,""),{recursive:true});try{execFileSync("curl",["-sfL","-m","120","-o",f+".part",HF+n]);fs.renameSync(f+".part",f)}catch{await new Promise(d=>setTimeout(d,15000*(i+1)))}}
 if(!fs.existsSync(f)){r.statusCode=404;return r.end()}
 r.setHeader("content-length",fs.statSync(f).size);fs.createReadStream(f).pipe(r)}).listen(8123);
const b=await chromium.launch(),p=await b.newPage(); p.on("console",m=>m.type()=="error"&&console.log(m.text().slice(0,200)));
await p.goto("http://localhost:8123/"); await p.waitForFunction(()=>window.ok,null,{timeout:200000});
const ok=await p.evaluate(()=>window.ok); if(ok!==1){console.log(ok);process.exit(1)}
const [dir, ...only]=process.argv.slice(2); const V=JSON.parse(fs.readFileSync(dir+"/voices.json"));fs.mkdirSync(dir+"/voice",{recursive:true});
for(const [id,w,t] of JSON.parse(fs.readFileSync(dir+"/lines.json"))){ if(only.length&&!only.includes(id))continue;
 const a=await p.evaluate(async([t,v,s])=>{const r=await window.tts.generate(t,{voice:v,speed:s});const u=new Uint8Array(r.toWav());let x="";for(let i=0;i<u.length;i+=8192)x+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(x)},[t,...V[w]]);
 execFileSync("ffmpeg",["-v","error","-y","-i","-","-c:a","pcm_s16le",`${dir}/voice/${id}.wav`],{input:Buffer.from(a,"base64")}); console.log(id) }
await b.close(); s.close();
