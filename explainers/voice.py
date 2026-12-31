"""Narrates lessons and adds their sounds. Usage: python explainers/voice.py 01-... [more]
A line that was spoken before is taken from the cache, so a changed video costs only its changed lines."""
import hashlib
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
os.environ["COURSE"] = str(HERE)
sys.path[:0] = [str(HERE.parent / "course"), str(HERE.parent / "age-course")]
import build_voice  # noqa: E402
import sounds  # noqa: E402

sounds.MAKE["steam"] = sounds.MAKE["sizzle"]

CACHE = Path.home() / ".cache/olympiad-voice"
CACHE.mkdir(parents=True, exist_ok=True)
Real, model = build_voice.Kokoro, []


class Kokoro:
    def __init__(self, *paths):
        self.paths = paths

    def create(self, text, **how):
        f = CACHE / (hashlib.sha256(repr((text, sorted(how.items()))).encode()).hexdigest() + ".npy")
        if not f.exists():
            if not model:
                model.append(Real(*self.paths))
            np.save(f, model[0].create(text, **how)[0].astype(np.float32))
        return np.load(f), 24000


build_voice.Kokoro = Kokoro
write = build_voice.youtube


def youtube(*args):
    """The explainers stand alone: no next lesson, and they are videos, not lessons."""
    y = write(*args)
    y["description"] = "\n\n".join(p for p in y["description"].split("\n\n") if not p.startswith("Next lesson:")).replace("In this lesson:", "In this video:")
    return y


build_voice.youtube = youtube
for name in sys.argv[1:]:
    lesson = HERE / "lessons" / name
    (lesson / "assets/speech.wav").unlink(missing_ok=True)
    print(name, end=" ", flush=True)
    build_voice.main(lesson)
    sounds.main(lesson)
