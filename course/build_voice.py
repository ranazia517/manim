"""Narrate a lesson and time its animation.

Reads <lesson>/script.json, speaks every line with Kokoro (a local voice model),
then writes:
  assets/voice.wav   the narration
  assets/cues.js     when each line and each word is spoken, read by index.html
  captions.srt       subtitles
  youtube.json       title, description, chapters, references and tags for YouTube
copies the shared style and helpers into assets/, and sets the video's length in
index.html.

Usage: python course/build_voice.py course/lessons/2.4-dot-product
The model files are downloaded by the first `npx hyperframes tts` run.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

# What every description of the course says; another course has its own course.json.
COURSE = {"about": "This is part of Visual Math for Machine Learning, a course that starts from basic "
                   "arithmetic and builds up to the math behind modern AI.",
          "hashtags": "#MachineLearning #Math #MathForML",
          "tags": ["machine learning math", "math for machine learning", "visual math", "learn machine learning"]}
if "COURSE" in os.environ:
    COURSE = json.loads((Path(os.environ["COURSE"]) / "course.json").read_text())
CACHE = Path.home() / ".cache/hyperframes/tts"


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def word_times(text, audio, rate):
    """Estimate when each word starts, in seconds from the start of the line.

    Time is shared out by word length, then pinned to the real silences that
    follow punctuation.
    """
    words = text.split()
    weights, breaks = [], []
    for i, word in enumerate(words):
        weights.append(len(word) + 1 + (6 if word[-1] in ".?!:;" else 3 if word[-1] == "," else 0))
        if word[-1] in ".?!:;," and i < len(words) - 1:
            breaks.append(i + 1)
    total = len(audio) / rate
    guess = np.concatenate([[0], np.cumsum(weights)]) / sum(weights) * total

    hop = int(rate * 0.01)
    level = np.array([np.abs(audio[i:i + hop]).max() for i in range(0, len(audio), hop)])
    quiet = np.concatenate([[False], level < 0.02 * level.max(), [False]])
    edges = np.flatnonzero(np.diff(quiet.astype(int)))
    gaps = [(a, b) for a, b in zip(edges[::2], edges[1::2]) if b - a >= 8]

    known = [(0, 0.0)]
    for i in breaks:
        near = [b * 0.01 for a, b in gaps if known[-1][1] + 0.1 < b * 0.01 < total - 0.05]
        best = min(near, key=lambda t: abs(t - guess[i]), default=None)
        if best is not None and abs(best - guess[i]) < 0.7:
            known.append((i, best))
    known.append((len(words), total))
    index, times = zip(*known)
    at = np.interp(guess, guess[list(index)], times)
    return [[re.sub(r"[^\w'-]", "", w).lower(), round(float(t), 2)] for w, t in zip(words, at)]


def youtube(script, cues, total):
    """Write out the video's title, description and tags."""
    info = script["youtube"]
    hashtags, extra = COURSE.get("hashtags"), COURSE.get("tags")
    if "ages" in COURSE:  # a course by age: lesson 12.2 is for age 12
        age = int(script["title"].split(".")[0])
        hashtags, extra = next((h, [t.format(age=age) for t in ts]) for top, h, ts in COURSE["ages"] if age <= top)
    marks = [(0 if i == 0 else cues[line["id"]][0], line["chapter"])
             for i, line in enumerate(script["lines"]) if "chapter" in line]
    chapters = []
    for t, name in marks:  # YouTube needs every chapter to last at least 10 seconds.
        if (not chapters or t - chapters[-1][0] >= 10) and total - t >= 10:
            chapters.append((t, name))
    parts = [
        info["about"],
        "In this lesson:\n" + "\n".join(f"• {x}" for x in info["learn"]),
        # YouTube shows no chapters for a video with fewer than three.
        *(["Chapters:\n" + "\n".join(f"{int(t) // 60}:{int(t) % 60:02} {name}" for t, name in chapters)]
          if len(chapters) > 2 else []),
        "References and further reading:\n" + "\n".join(f"• {x}" for x in info["references"]),
        f"Next lesson: {info['next']}",
        *([f"All the lessons of age {age}, in order: https://www.youtube.com/playlist?list={COURSE['playlists'][str(age)]}"]
          if "playlists" in COURSE else []),
        COURSE["about"],
        COURSE.get("made", "Animated with HyperFrames. The narration is a computer-generated voice."),
        hashtags,
    ]
    description = "\n\n".join(parts)
    tags = info.get("tags", []) + [t for t in extra if t not in info.get("tags", [])]
    assert len(info["title"]) <= 100 and len(description) <= 5000 and len(",".join(tags)) <= 450
    assert "<" not in description and ">" not in description  # YouTube refuses these.
    return {"title": info["title"], "description": description, "tags": tags,
            "category": "Education", "language": "en"}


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
            voice=line.get("voice", script.get("voice", "af_heart")),
            speed=line.get("speed", script.get("speed", 1.0)),
            lang="en-us",
        )
        if "pitch" in line:  # a cartoon voice: 1.25 is a quarter higher and faster
            old = np.arange(len(audio)) / line["pitch"]
            audio = np.interp(np.arange(int(old[-1])), old, audio).astype(np.float32)
        start, t = t, t + len(audio) / rate
        words = word_times(line.get("say", line["text"]), audio, rate)
        cues[line["id"]] = [round(start, 3), round(t, 3), [[w, round(start + s, 2)] for w, s in words]]
        captions.append((start, t, line["text"]))
        pause = np.zeros(int(line.get("pause", 0.35) * rate), dtype=np.float32)
        chunks += [audio.astype(np.float32), pause]
        t += len(pause) / rate
    voice = np.concatenate(chunks)
    voice *= 0.84 / np.abs(voice).max()
    total = round(len(voice) / rate + script.get("tail", 0.5), 2)

    assets = lesson / "assets"
    assets.mkdir(exist_ok=True)
    for part in (Path(__file__).parent / "shared").iterdir():
        shutil.copy(part, assets / part.name)
    # Bring the voice to about the loudness YouTube plays at.
    sf.write(assets / "raw.wav", voice, rate)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", assets / "raw.wav",
         "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", assets / "voice.wav"],
        check=True,
    )
    (assets / "raw.wav").unlink()
    (assets / "cues.js").write_text(
        "window.CUES = {\n"
        + "".join(f"  {k}: {json.dumps(v)},\n" for k, v in cues.items())
        + f"}};\nwindow.TOTAL = {total};\n"
    )
    (lesson / "captions.srt").write_text(
        "\n".join(
            f"{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n"
            for i, (a, b, text) in enumerate(captions, 1)
        )
    )
    if "youtube" in script:
        details = youtube(script, cues, total)
        (lesson / "youtube.json").write_text(json.dumps(details, indent=2, ensure_ascii=False) + "\n")
    page = lesson / "index.html"
    html = page.read_text()
    html = re.sub(r'(id="root"[^>]*?data-duration=")[^"]*', rf"\g<1>{total}", html, flags=re.S)
    html = re.sub(r'(<audio[^>]*?data-duration=")[^"]*', rf"\g<1>{len(voice) / rate:.2f}", html, flags=re.S)
    page.write_text(html)
    print(f"{len(cues)} lines, {total} s")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
