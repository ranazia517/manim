"""Mixes the sound effects of a lesson (script.json "sounds") under its narration.

Usage: python age-course/sounds.py lessons/3.1-one-two-three
Every sound is made here from sine waves and noise, so nothing needs a licence.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
rng = np.random.default_rng(3)
time = lambda d: np.arange(int(d * SR)) / SR
fade = lambda t, a, d: np.minimum(1, t / a) * np.exp(-t / d)
sweep = lambda f: np.sin(2 * np.pi * np.cumsum(f) / SR)


def noise(d, low, high):
    """Noise between two frequencies."""
    n = int(d * SR)
    f = np.fft.rfft(rng.standard_normal(n))
    hz = np.fft.rfftfreq(n, 1 / SR)
    f[(hz < low) | (hz > high)] = 0
    x = np.fft.irfft(f, n)
    return x / np.abs(x).max()


def bell(f, d=0.5):
    t = time(d)
    return fade(t, 0.004, d / 4) * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t))


def tune(notes, step, d=0.6):
    out = np.zeros(int((step * len(notes) + d) * SR))
    for i, f in enumerate(notes):
        b, k = bell(f, d), int(i * step * SR)
        out[k:k + len(b)] += b
    return out


def drum(loud):
    t = time(0.7)
    return (fade(t, 0.002, 0.16) * sweep(95 + 70 * np.exp(-t / 0.05)) + 0.25 * fade(t, 0.001, 0.03) * noise(0.7, 200, 3000)) * loud


t = time
MAKE = {
    "jingle": lambda: tune([523, 659, 784, 1047], 0.17, 0.8),
    "yay": lambda: tune([784, 988, 1175], 0.09, 0.7),
    "ding": lambda: bell(1047, 0.7),
    "bell": lambda: bell(880, 1.6),
    "tick": lambda: bell(660, 0.25),
    "pop": lambda: fade(t(0.16), 0.004, 0.04) * sweep(350 + 700 * t(0.16) / 0.16),
    "boing": lambda: fade(t(0.55), 0.01, 0.2) * sweep(190 + 130 * np.sin(2 * np.pi * 9 * t(0.55)) * np.exp(-t(0.55) / 0.25) + 120 * t(0.55)),
    "oops": lambda: np.concatenate([bell(392, 0.3)[: int(0.2 * SR)], bell(311, 0.5)]),
    "whoosh": lambda: np.sin(np.pi * t(0.5) / 0.5) ** 2 * noise(0.5, 300, 2500) * 0.7,
    "splash": lambda: fade(t(0.8), 0.01, 0.18) * noise(0.8, 500, 6000) + 0.4 * fade(t(0.8), 0.01, 0.08) * sweep(500 - 300 * t(0.8)),
    "plop": lambda: fade(t(0.3), 0.005, 0.07) * sweep(700 - 1500 * np.minimum(t(0.3), 0.3)),
    "clap": lambda: fade(t(0.18), 0.001, 0.025) * noise(0.18, 900, 5000),
    "step": lambda: fade(t(0.12), 0.002, 0.025) * sweep(170 - 400 * t(0.12)),
    "roll": lambda: np.sin(np.pi * t(1.3) / 1.3) * noise(1.3, 60, 420) * (0.7 + 0.3 * np.sin(2 * np.pi * 11 * t(1.3))),
    "slide": lambda: np.sin(np.pi * t(1.6) / 1.6) ** 0.7 * noise(1.6, 700, 2600) * 0.6,
    "thud": lambda: fade(t(0.35), 0.002, 0.07) * sweep(120 - 120 * t(0.35)),
    "loud": lambda: drum(1.0),
    "soft": lambda: drum(0.16),
    "click": lambda: fade(t(0.06), 0.001, 0.008) * noise(0.06, 1500, 6000),
    "puff": lambda: fade(t(0.35), 0.03, 0.09) * noise(0.35, 300, 2200),
    "sizzle": lambda: np.sin(np.pi * t(1.5) / 1.5) * noise(1.5, 3000, 9000) * 0.5,
    "munch": lambda: np.concatenate([fade(t(0.14), 0.004, 0.03) * noise(0.14, 600, 3500)] * 3),
}


def moment(ref, cues):
    """The same moments as lesson.js: "one", "one.end", "one:duck#2", each with + or - seconds."""
    m = re.fullmatch(r"(\w+)(\.end)?(?::([^#+]+?))?(?:#(\d+))?([+-][\d.]+)?", ref)
    if re.fullmatch(r"[\d.]+", ref):
        return float(ref)
    start, stop, words = cues[m[1]]
    s = stop if m[2] else start
    if m[3]:
        s = [w[1] for w in words if w[0] == m[3].lower()][int(m[4] or 1) - 1]
    return s + float(m[5] or 0)


def main(lesson):
    o, cues = json.loads((lesson / "script.json").read_text()), {}
    text = (lesson / "assets/cues.js").read_text()
    for k, v in re.findall(r"^  (\w+): (\[.*\]),$", text, re.M):
        cues[k] = json.loads(v)
    total = float(re.search(r"TOTAL = ([\d.]+)", text)[1])
    assets = lesson / "assets"
    if not (assets / "speech.wav").exists() or (assets / "voice.wav").stat().st_mtime > (assets / "mixed").stat().st_mtime:
        (assets / "voice.wav").replace(assets / "speech.wav")
    voice, rate = sf.read(assets / "speech.wav")
    assert rate == SR
    mix = np.zeros(int(total * SR))
    mix[:len(voice)] = voice
    for ref, name, *loud in o.get("sounds", []):
        x, k = MAKE[name](), int(moment(str(ref), cues) * SR)
        x = 0.3 * (loud[0] if loud else 1) * x / (1 if name == "soft" else np.abs(x).max())
        x = x[: len(mix) - k]
        mix[k:k + len(x)] += x
    mix = np.tanh(mix * 1.02) if np.abs(mix).max() > 0.98 else mix
    sf.write(assets / "voice.wav", mix, SR)
    (assets / "mixed").touch()


if __name__ == "__main__":
    for lesson in sys.argv[1:]:
        main(Path(lesson))
