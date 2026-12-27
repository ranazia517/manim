"""Narrate an episode, add its sounds and write its timings and captions.

Usage: python build.py episodes/001-read-it-again
Needs kokoro-onnx and its voice files; see ../course/README.md.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

HERE = Path(__file__).parent
sys.path[:0] = [str(HERE.parent / "course"), str(HERE.parent / "age-course")]
from build_voice import CACHE, stamp, word_times  # noqa: E402
from sounds import MAKE, SR, moment  # noqa: E402


def main(folder):
    script = json.loads((folder / "script.json").read_text())
    kokoro = Kokoro(str(CACHE / "models/kokoro-v1.0.onnx"), str(CACHE / "voices/voices-v1.0.bin"))
    t, cues, captions, chunks = 0.15, {}, [], []
    chunks.append(np.zeros(int(t * 24000), np.float32))
    for line in script["lines"]:
        say = line.get("say", line["text"])
        audio, rate = kokoro.create(say, voice=script["voice"], speed=script["speed"], lang="en-us")
        start, t = t, t + len(audio) / rate
        cues[line["id"]] = [round(start, 3), round(t, 3), [[w, round(start + s, 2)] for w, s in word_times(say, audio, rate)]]
        captions.append((start, t, line["text"]))
        chunks += [audio.astype(np.float32), np.zeros(int(line["pause"] * rate), np.float32)]
        t = sum(map(len, chunks)) / rate
    voice = np.concatenate(chunks + [np.zeros(rate, np.float32)])
    total = round(len(voice) / rate, 2)
    mix = np.interp(np.arange(int(total * SR)) / SR, np.arange(len(voice)) / rate, voice)
    mix *= 0.8 / np.abs(mix).max()
    for ref, name in script["sounds"]:
        k = int(moment(ref, cues) * SR)
        x = MAKE[name]()[: len(mix) - k]
        mix[k:k + len(x)] += 0.16 * x / np.abs(x).max()
    sf.write(folder / "raw.wav", mix, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", folder / "raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", folder / "voice.wav"], check=True)
    (folder / "raw.wav").unlink()
    lines = {line["id"]: line["text"] for line in script["lines"]}
    (folder / "cues.js").write_text(f"window.CUES = {json.dumps(cues)};\nwindow.LINES = {json.dumps(lines, ensure_ascii=False)};\nwindow.TOTAL = {total};\n")
    (folder / "captions.srt").write_text("\n".join(
        f"{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n" for i, (a, b, text) in enumerate(captions, 1)))
    print(total, "s", {k: v[:2] for k, v in cues.items()})


if __name__ == "__main__":
    main(Path(sys.argv[1]))
