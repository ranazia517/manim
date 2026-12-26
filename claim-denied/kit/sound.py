"""Voice timing, effects, music and captions for an episode. Everything but the Kokoro voices is synthesised here.
Usage in an episode's build_audio.py:  e = Episode(__file__, {"o1": .4}, tail=2.7); e.put(when, boom(), .9); e.finish(tune, bpm, quiet)"""
import json, subprocess, wave
from pathlib import Path
import numpy as np
SR = 24000; rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
def lp(x, n): return np.convolve(x, np.ones(n) / n, "same")
def noise(d): return rng.standard_normal(int(d * SR))
def boom():
    s = T(3); body = np.sin(2 * np.pi * np.cumsum(38 + 85 * np.exp(-s * 9)) / SR) * np.exp(-s * 1.9)
    return np.tanh(2.2 * (body + lp(noise(3), 14) * 2.2 * np.exp(-s * 2.6) + noise(3) * .5 * np.exp(-s * 26))) * .8
def thump(f=70, d=.6):
    s = T(d); return np.sin(2 * np.pi * np.cumsum(f + 90 * np.exp(-s * 35)) / SR) * np.exp(-s * 9) + lp(noise(d), 6) * np.exp(-s * 22)
def crunch():
    x = noise(.9) * np.exp(-T(.9) * 6); g = np.repeat(rng.random(int(.9 * 60) + 1) > .45, SR // 60)[: len(x)]
    ring = sum(np.sin(2 * np.pi * f * T(.9)) for f in (523, 787, 1310)) * np.exp(-T(.9) * 7) * .12
    return lp(x, 3) * g * .7 + ring
def pop(f=420): s = T(.09); return np.sin(2 * np.pi * f * s * (1 + 3 * s)) * np.exp(-s * 45)
def rustle(d=.28): s = T(d); x = noise(d); return (x - lp(x, 5)) * np.sin(np.pi * s / d) ** 2 * .35
def gull(): s = T(.33); f = 1500 - 900 * (s / .33) + 60 * np.sin(2 * np.pi * 26 * s); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .5 * np.sin(2 * p)) * np.sin(np.pi * s / .33) ** .7
def whistle(d): s = T(d); return np.sin(2 * np.pi * np.cumsum(1700 - 1250 * (s / d) ** 1.3) / SR) * np.minimum(1, s * 8) * .5
def flap(): s = T(.16); return lp(noise(.16), 12) * np.sin(np.pi * s / .16) * np.abs(np.sin(2 * np.pi * 14 * s)) * 1.6
def squeak(f=3100): s = T(.09); return np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(np.pi * s / .09)) / SR) * np.sin(np.pi * s / .09) * .5
def whoosh(d=.9): s = T(d); return lp(noise(d), 10) * (s / d) ** .4 * np.exp(-s * 3.2) * 3
def creak(d=.7): s = T(d); f = 190 + 120 * s / d; return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (np.sin(2 * np.pi * 31 * s) > .2) * .12 * np.sin(np.pi * s / d)
def ding(f=1400): s = T(.8); return (np.sin(2 * np.pi * f * s) + .4 * np.sin(2 * np.pi * f * 2.7 * s)) * np.exp(-s * 6) * .5
def tick(): s = T(.03); return np.sin(2 * np.pi * 2200 * s) * np.exp(-s * 160)
def pluck(f, d=.42): s = T(d); return sum(np.sin(2 * np.pi * f * k * s) / k ** 1.6 for k in (1, 2, 3, 4)) * np.exp(-s * 9)
def brass(f, d=.3): s = T(d); return sum(np.sin(2 * np.pi * f * k * s) / k for k in range(1, 8)) * np.minimum(1, s * 30) * np.exp(-s * 5) * .5
def load(p):
    with wave.open(str(p)) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (SR, 1, 2), p
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
def trim(x):
    e = np.sqrt(np.convolve(x * x, np.ones(240) / 240, "same")); i = np.flatnonzero(e > .012)
    return x[max(0, i[0] - 480): i[-1] + 1200]
def words(x, text):
    """Word start times: share the voiced time by word length."""
    ws = text.split(); e = np.sqrt(np.convolve(x * x, np.ones(480) / 480, "same")); c = np.cumsum(e > .02) / max(1, (e > .02).sum())
    size = np.cumsum([0] + [len(w) + 1.5 for w in ws]); size = size / size[-1]
    return [float(np.searchsorted(c, s) / SR) for s in size[:-1]]
class Episode:
    def __init__(self, file, gap, tail=2.7):
        self.H = Path(file).resolve().parent; self.cues, self.voiced, t = [], [], 0; self.EV = {}
        for id, who, text in json.loads((self.H / "lines.json").read_text()):
            x = trim(load(self.H / "voice" / f"{id}.wav")); x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .13
            t += gap.get(id, .2); self.voiced.append((t, x, who))
            self.cues.append(dict(id=id, who=who, text=text, at=round(t, 3), end=round(t + len(x) / SR, 3), words=[round(t + w, 3) for w in words(x, text)])); t += len(x) / SR
        self.at = {c["id"]: c["at"] for c in self.cues}; self.end = {c["id"]: c["end"] for c in self.cues}
        self.TOTAL = round(t + tail, 2); self.N = int(self.TOTAL * SR); self.fx = np.zeros(self.N); self.music = np.zeros(self.N)
    def put(self, when, x, g=1, buf=None):
        buf = self.fx if buf is None else buf; i = int(max(0, when) * SR); x = x[: max(0, self.N - i)]; buf[i:i + len(x)] += g * x
    def finish(self, tune, bpm, quiet=(), sound=pluck, hat=.10):
        beat = 60 / bpm; k = 0
        while k * beat < self.TOTAL:
            w = k * beat; f = tune[k % len(tune)]
            if not any(a <= w < b for a, b in quiet):
                if f: self.put(w, sound(f), .30, self.music)
                if k % 2: n = noise(.05); self.put(w, (n - lp(n, 4)) * np.exp(-T(.05) * 90), hat, self.music)
            k += 1
        voice = np.zeros(self.N)
        for w, x, _ in self.voiced: self.put(w, x, 1, voice)
        duck = 1 - .45 * np.clip(lp((np.abs(voice) > .02).astype(float), 4800) * 2, 0, 1)
        mix = np.tanh((voice + .42 * self.fx + .5 * self.music * duck) * 1.1); mix[-600:] *= np.linspace(1, 0, 600)
        A = self.H / "assets"; A.mkdir(exist_ok=True); raw = A / "raw.wav"
        with wave.open(str(raw), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32000).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", A / "voice.wav"], check=True); raw.unlink()
        env = {}
        for who in {v[2] for v in self.voiced}:
            v = np.zeros(self.N)
            for w, x, q in self.voiced:
                if q == who: self.put(w, x, 1, v)
            env[who] = [round(float(min(1, np.sqrt((v[i:i + SR // 12] ** 2).mean()) / .16)), 2) for i in range(0, self.N, SR // 12)]
        (A / "cues.js").write_text("".join(f"window.{k}={json.dumps(v)};\n" for k, v in dict(CUES=self.cues, EV={k: round(v, 3) for k, v in self.EV.items()}, TOTAL=self.TOTAL, ENV=env).items()))
        f = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(x%1*1000):03}"
        (self.H / "captions.srt").write_text("\n".join(f"{i+1}\n{f(c['at'])} --> {f(c['end'])}\n{c['text']}\n" for i, c in enumerate(self.cues)))
        print(self.TOTAL, {k: round(v, 2) for k, v in self.EV.items()}, {k: (self.at[k], self.end[k]) for k in self.at})
# ---- more sounds, added by episodes
def organ(f, d=.24): s = T(d); return sum(np.sin(2 * np.pi * f * k * s + .15 * np.sin(2 * np.pi * 6 * s)) * a for k, a in ((1, 1), (2, .6), (3, .35), (4, .3), (6, .15))) * np.minimum(1, s * 60) * np.minimum(1, (d - s) * 40) * .45
def crowd(d, g=1.0): s = T(d); x = noise(d); return (lp(x, 12) - lp(x, 60)) * (.7 + .3 * np.sin(2 * np.pi * .7 * s)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3) * 2.2 * g
def pour(d): s = T(d); x = noise(d); return (x - lp(x, 3)) * .25 * (.7 + .3 * np.sin(2 * np.pi * (9 + 5 * s) * s)) * np.minimum(1, s * 12) * np.minimum(1, (d - s) * 12)
def slide(d=.6): s = T(d); return lp(noise(d), 4) * np.exp(-s * 4) * np.minimum(1, s * 40) * 1.4
def harpsi(f, d=.5): s = T(d); return sum(np.sin(2 * np.pi * f * k * s) / k ** .7 for k in range(1, 12)) * np.exp(-s * 7) * np.minimum(1, s * 900) * .22
def splash(d=.9): s = T(d); return lp(noise(d), 6) * np.exp(-s * 4) * np.minimum(1, s * 30) * 1.5
def feet(d, n=9):  # many small running steps
    x = np.zeros(int(d * SR))
    for i in range(int(d * n)): w = int((i / n + rng.random() * .05) * SR); y = thump(130 + 60 * rng.random(), .1) * .5; x[w:w + len(y)] += y[: max(0, len(x) - w)]
    return x
def flute(f, d=.34): s = T(d); return (np.sin(2 * np.pi * f * s + .5 * np.sin(2 * np.pi * 5.5 * s)) + .25 * np.sin(4 * np.pi * f * s) + .03 * noise(d)) * np.minimum(1, s * 25) * np.minimum(1, (d - s) * 14) * .55
def munch(): s = T(.16); return lp(noise(.16), 3) * np.exp(-s * 26) * 1.6 + np.sin(2 * np.pi * 180 * s) * np.exp(-s * 40) * .5
def emu_boom(): s = T(.32); return np.sin(2 * np.pi * 95 * s) * np.sin(np.pi * s / .32) ** 2 * 1.6 + np.sin(2 * np.pi * 190 * s) * np.sin(np.pi * s / .32) ** 2 * .7
def motor(d): s = T(d); return np.sign(np.sin(2 * np.pi * 46 * s + 2 * np.sin(2 * np.pi * 3 * s))) * .12 * np.minimum(1, s * 6) * np.minimum(1, (d - s) * 6) + lp(noise(d), 20) * .3
def click(): s = T(.05); return np.sin(2 * np.pi * 900 * s) * np.exp(-s * 110) + noise(.05) * np.exp(-s * 200) * .5
def marimba(f, d=.4): s = T(d); return (np.sin(2 * np.pi * f * s) * np.exp(-s * 9) + .35 * np.sin(2 * np.pi * f * 3.93 * s) * np.exp(-s * 26)) * np.minimum(1, s * 900) * .9
def sizzle(d): s = T(d); x = noise(d); return (x - lp(x, 2)) * .22 * (.6 + .4 * (rng.random(len(s)) > .5)) * np.minimum(1, s * 6) * np.minimum(1, (d - s) * 6)
def shimmer(d=1.0): s = T(d); return sum(np.sin(2 * np.pi * f * s + i) for i, f in enumerate((1760, 2217, 2637, 3520))) * np.sin(np.pi * s / d) ** 2 * .14
def drip(): s = T(.14); return np.sin(2 * np.pi * np.cumsum(500 + 900 * (s / .14) ** 2) / SR) * np.exp(-s * 22) * .8
def pizz(f, d=.2): s = T(d); return sum(np.sin(2 * np.pi * f * k * s) / k ** 1.3 for k in range(1, 6)) * np.exp(-s * 20) * np.minimum(1, s * 700) * .6
def snip(): s = T(.12); return (noise(.12) - lp(noise(.12), 3)) * (np.exp(-s * 90) + .8 * np.exp(-np.abs(s - .06) * 160)) * .8
def patter(d, n=14):  # tiny feet
    x = np.zeros(int(d * SR))
    for i in range(int(d * n)): w = int((i / n + rng.random() * .03) * SR); y = tick() * .5; x[w:w + len(y)] += y[: max(0, len(x) - w)]
    return x
def horn(f=330, d=.22): s = T(d); return (np.sign(np.sin(2 * np.pi * f * s)) + np.sign(np.sin(2 * np.pi * f * 1.26 * s))) * .16 * np.minimum(1, s * 90) * np.minimum(1, (d - s) * 60)
def vibes(f, d=.5): s = T(d); return (np.sin(2 * np.pi * f * s) + .25 * np.sin(2 * np.pi * f * 4 * s) * np.exp(-s * 14)) * np.exp(-s * 5) * (1 + .3 * np.sin(2 * np.pi * 6 * s)) * np.minimum(1, s * 500)
def beep(f=880, d=.09): s = T(d); return np.sin(2 * np.pi * f * s) * np.minimum(1, s * 300) * np.minimum(1, (d - s) * 300) * .6
def synth(f, d=.24): s = T(d); return lp(np.sign(np.sin(2 * np.pi * f * s)) + np.sign(np.sin(2 * np.pi * f * 1.006 * s)), 14) * np.exp(-s * 9) * np.minimum(1, s * 400) * .55
def splat(): s = T(.2); return lp(noise(.2), 8) * np.exp(-s * 26) * 2 + np.sin(2 * np.pi * np.cumsum(260 - 700 * s) / SR) * np.exp(-s * 30) * .8
def gulp(): s = T(.24); return np.sin(2 * np.pi * np.cumsum(170 + 260 * np.sin(np.pi * s / .24)) / SR) * np.sin(np.pi * s / .24) * .8
def tuba(f, d=.28): s = T(d); return sum(np.sin(2 * np.pi * f * k * s) / k ** 1.4 for k in range(1, 6)) * np.minimum(1, s * 60) * np.exp(-s * 6) * .8
