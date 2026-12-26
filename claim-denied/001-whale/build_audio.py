"""Mix voice, effects and music for the Short; write assets/voice.wav, assets/cues.js and captions.srt.
Everything except the two Kokoro voices (voice/*.wav, made by voice.mjs) is synthesised here, so there is nothing to license."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
H = Path(__file__).parent; SR = 24000; rng = np.random.default_rng(7)
lines = json.loads((H / "lines.json").read_text())
# Silence before each line, in seconds: the comedy timing lives here.
GAP = dict(a1=.12, o1=.10, a2=.30, o2=.18, a3=.12, o3=.22, a4=.30, o4=.15, a5=.22, o5=.10, a6=.22, o6=.18, a7=0,
           o7=3.0, a8=.18, o8=.30, a9=1.25, o9=.22, a10=.18, o10=.10, a11=.18, o11=.42, a12=.95)
def load(p):
    with wave.open(str(p)) as w:
        x, r, width, ch = w.readframes(w.getnframes()), w.getframerate(), w.getsampwidth(), w.getnchannels()
    assert (r, ch, width) == (SR, 1, 2), (p, r, ch, width)
    return np.frombuffer(x, "<i2").astype(float) / 32768
def trim(x):
    e = np.sqrt(np.convolve(x * x, np.ones(240) / 240, "same")); i = np.flatnonzero(e > .012)
    return x[max(0, i[0] - 480): i[-1] + 1200]
def words(x, text):
    """Word start times: share the voiced time by word length."""
    ws = text.split(); e = np.sqrt(np.convolve(x * x, np.ones(480) / 480, "same")); c = np.cumsum(e > .02) / max(1, (e > .02).sum())
    size = np.cumsum([0] + [len(w) + 1.5 + 0 for w in ws]); size = size / size[-1]
    return [round(float(np.searchsorted(c, s) / SR), 3) for s in size[:-1]]
t, cues, voiced = 0, [], []
for id, who, text in lines:
    x = trim(load(H / "voice" / f"{id}.wav")); x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .13
    t += GAP[id]; cues.append(dict(id=id, who=who, text=text, at=round(t, 3), end=round(t + len(x) / SR, 3), words=[round(t + w, 3) for w in words(x, text)]))
    voiced.append((t, x)); t += len(x) / SR
at = {c["id"]: c["at"] for c in cues}; end = {c["id"]: c["end"] for c in cues}
TOTAL = round(end["a12"] + 2.7, 2); N = int(TOTAL * SR); fx = np.zeros(N); music = np.zeros(N)
EV = dict(boom=round(end["o6"] + .75, 3), thud=round(end["o8"] + .35, 3), stamp=round(at["a12"] + .12, 3))
def put(buf, when, x, g=1):
    i = int(when * SR); x = x[: max(0, N - i)]; buf[i:i + len(x)] += g * x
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
# Effects
B, D, S = EV["boom"], EV["thud"], EV["stamp"]
put(fx, B, boom(), .95); put(fx, B + .02, crunch(), .4)
for k in range(9): put(fx, B + 1.0 + k * .17 + rng.random() * .08, thump(110, .25), .16)      # bits landing on sand
fall = min(1.0, D - at["o8"] - .3); put(fx, D - fall, whistle(fall), .10)
put(fx, D, thump(48, .9), .9); put(fx, D, crunch(), .55); put(fx, S, thump(95, .35), .85)
for i in ("o2", "a4", "o4", "o5", "o7", "o8", "a9", "o10", "a12"): put(fx, max(0, at[i] - .16), rustle(), .5)      # paper scene changes
for k in range(20): put(fx, at["a6"] + .35 + (at["o6"] - at["a6"] - .25) * k / 20, pop(330 + 18 * k), .16)       # crates
for w in (at["o2"] + .5, at["o7"] + .1, at["o7"] + 1.7, at["a8"] + 1.4): put(fx, w, gull(), .07); put(fx, w + .38, gull(), .05)
s = np.arange(N) / SR; sea = lp(noise(TOTAL)[:N], 9) * (.55 + .45 * np.sin(2 * np.pi * s / 3.4))
beach = ((s > at["o2"] - .1) & (s < at["a4"])) | ((s > at["o5"]) & (s < at["a6"])) | ((s > at["o7"] - .1) & (s < at["o8"])); fx += .10 * sea * lp(beach.astype(float), 2400)
# Music: a sneaky pizzicato bass; it stops dead for the fuse, the falling blubber and the verdict.
def pluck(f, d=.42): s = T(d); return sum(np.sin(2 * np.pi * f * k * s) / k ** 1.6 for k in (1, 2, 3, 4)) * np.exp(-s * 9)
beat = 60 / 116; tune = [110, 0, 164.8, 0, 130.8, 0, 164.8, 155.6, 98, 0, 146.8, 0, 123.5, 0, 146.8, 103.8]; k = 0
while k * beat / 1 < TOTAL:
    w = k * beat; f = tune[k % 16]
    quiet = B - .8 < w < at["o7"] - .1 or end["o8"] - .1 < w < at["a9"] or end["a11"] - .05 < w < S + .25
    if not quiet:
        if f: put(music, w, pluck(f), .30)
        if k % 2: put(music, w, (lambda x: (x - lp(x, 4)) * np.exp(-T(.05) * 90))(noise(.05)), .10); put(music, w, pluck(tune[(k - 1) % 16] * 4 or 440, .16), .06)
    k += 1
voice = np.zeros(N)
for w, x in voiced: put(voice, w, x)
duck = 1 - .45 * np.clip(lp((np.abs(voice) > .02).astype(float), 4800) * 2, 0, 1)
mix = voice + .42 * fx + .5 * music * duck; mix = np.tanh(mix * 1.1)
mix[-600:] *= np.linspace(1, 0, 600)
(H / "assets").mkdir(exist_ok=True); raw = H / "assets/raw.wav"
with wave.open(str(raw), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32000).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", H / "assets/voice.wav"], check=True); raw.unlink()
(H / "assets/cues.js").write_text("window.CUES=" + json.dumps(cues) + ";\nwindow.EV=" + json.dumps(EV) + f";\nwindow.TOTAL={TOTAL};\n")
# How open each mouth is, 12 times a second, so the lips follow the voice.
env = {}
for who in "AO":
    v = np.zeros(N)
    for (w, x), l in zip(voiced, lines):
        if l[1] == who: put(v, w, x)
    env[who] = [round(float(min(1, np.sqrt((v[i:i + SR // 12] ** 2).mean()) / .16)), 2) for i in range(0, N, SR // 12)]
(H / "assets/cues.js").open("a").write("window.ENV=" + json.dumps(env) + ";\n")
f = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(x%1*1000):03}"
(H / "captions.srt").write_text("\n".join(f"{i+1}\n{f(c['at'])} --> {f(c['end'])}\n{c['text']}\n" for i, c in enumerate(cues)))
print(TOTAL, EV)
