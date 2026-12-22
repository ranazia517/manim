"""Narrate a lesson and time its animation.

Reads <lesson>/script.json, speaks every line with Kokoro (a local voice model),
then writes:
  assets/voice.wav   the narration
  assets/cues.js     when each line starts and ends, read by index.html
  captions.srt       subtitles
and sets the video's length in index.html.

Usage: python course/build_voice.py course/lessons/2.4-dot-product
The model files are downloaded by the first `npx hyperframes tts` run.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

CACHE = Path.home() / ".cache/hyperframes/tts"


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def main(lesson):
    script = json.loads((lesson / "script.json").read_text())
    kokoro = Kokoro(
        str(CACHE / "models/kokoro-v1.0.onnx"), str(CACHE / "voices/voices-v1.0.bin")
    )
    t = script.get("lead_in", 0.6)
    rate = 24000
    chunks = [np.zeros(int(t * rate), dtype=np.float32)]
    cues, captions = {}, []
    for line in script["lines"]:
        audio, rate = kokoro.create(
            line.get("say", line["text"]),
            voice=script.get("voice", "af_heart"),
            speed=script.get("speed", 1.0),
            lang="en-us",
        )
        start, t = t, t + len(audio) / rate
        cues[line["id"]] = [round(start, 3), round(t, 3)]
        captions.append((start, t, line["text"]))
        pause = np.zeros(int(line.get("pause", 0.35) * rate), dtype=np.float32)
        chunks += [audio.astype(np.float32), pause]
        t += len(pause) / rate
    voice = np.concatenate(chunks)
    voice *= 0.84 / np.abs(voice).max()
    total = round(len(voice) / rate + script.get("tail", 0.5), 2)

    assets = lesson / "assets"
    assets.mkdir(exist_ok=True)
    # Bring the voice to about the loudness YouTube plays at.
    sf.write(assets / "raw.wav", voice, rate)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", assets / "raw.wav",
         "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", assets / "voice.wav"],
        check=True,
    )
    (assets / "raw.wav").unlink()
    (assets / "cues.js").write_text(
        f"window.CUES = {json.dumps(cues)};\nwindow.TOTAL = {total};\n"
    )
    (lesson / "captions.srt").write_text(
        "\n".join(
            f"{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n"
            for i, (a, b, text) in enumerate(captions, 1)
        )
    )
    page = lesson / "index.html"
    html = page.read_text()
    html = re.sub(r'(id="root"[^>]*?data-duration=")[^"]*', rf"\g<1>{total}", html, flags=re.S)
    html = re.sub(r'(<audio[^>]*?data-duration=")[^"]*', rf"\g<1>{len(voice) / rate:.2f}", html, flags=re.S)
    page.write_text(html)
    print(f"{len(cues)} lines, {total} s")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
