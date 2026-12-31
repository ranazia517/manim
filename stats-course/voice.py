"""Narrates lessons. Usage: python voice.py <lesson> ...   Lines spoken before come from a cache."""
import hashlib
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
os.environ["COURSE"] = str(HERE)
sys.path.insert(0, str(HERE.parent / "course"))
import build_voice  # noqa: E402
import captions  # noqa: E402

CACHE = Path.home() / ".cache/stats-voice"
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
copy = build_voice.shutil.copy
build_voice.shutil.copy = lambda a, b, **k: None if Path(a).parent.name == "shared" else copy(a, b, **k)  # pages read the shared files where they are
for name in sys.argv[1:]:
    print(name, end=" ", flush=True)
    build_voice.main(HERE / "lessons" / name)
    captions.main(HERE / "lessons" / name)
