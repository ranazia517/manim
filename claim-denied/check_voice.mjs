// Transcribe the recorded lines beside the script. Usage: node check_voice.mjs <episode folder>
import { createRequire } from "node:module"; import fs from "node:fs"; import { execFileSync, spawnSync } from "node:child_process";
const H = process.env.HOME + "/.cache/hyperframes/", base = H + "optional/" + fs.readdirSync(H + "optional").find((x) => x.startsWith("sherpa"));
if (!process.env.LD_LIBRARY_PATH?.includes("sherpa")) { const so = execFileSync("find", [base, "-name", "libonnxruntime*"]).toString().split("\n")[0]; process.exit(spawnSync("node", process.argv.slice(1), { stdio: "inherit", env: { ...process.env, LD_LIBRARY_PATH: so.replace(/\/[^/]*$/, "") } }).status); }
const s = createRequire(base + "/node_modules/x.js")("sherpa-onnx-node"), m = H + "parakeet/parakeet-tdt-0.6b-v3-int8/", f = (n) => m + fs.readdirSync(m).find((x) => x.startsWith(n)), dir = process.argv[2], tmp = fs.mkdtempSync("/tmp/asr-");
const r = new s.OfflineRecognizer({ featConfig: { sampleRate: 16000, featureDim: 80 }, modelConfig: { transducer: { encoder: f("encoder"), decoder: f("decoder"), joiner: f("joiner") }, tokens: f("tokens"), numThreads: 4, provider: "cpu", modelType: "nemo_transducer" } });
const norm = (x) => x.toLowerCase().replace(/[^a-z0-9 ]/g, "").trim();
for (const [id, , text] of JSON.parse(fs.readFileSync(dir + "/lines.json"))) {
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", `${dir}/voice/${id}.wav`, "-ar", "16000", "-c:a", "pcm_s16le", tmp + "/x.wav"]);
  const w = s.readWave(tmp + "/x.wav"), t = r.createStream(); t.acceptWaveform({ sampleRate: w.sampleRate, samples: w.samples }); r.decode(t); const got = r.getResult(t).text;
  console.log(norm(got) === norm(text) ? "ok  " : "DIFF", id, "|", text, "|", got);
}
