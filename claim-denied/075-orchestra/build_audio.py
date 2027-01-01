import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.45, c2=.5, a2=3.3, c3=.55, x1=.55, a3=1.35, c4=.5, p1=2.1, c5=.55, a4=.55, c6=.55, a5=1.6, x2=1.35), tail=4.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(worst=W["c1"][3] - .1, count=W["c2"][1], play=end["c2"] + .3, playend=at["a2"] - .35, sax=W["x1"][3] - .1, honk=end["x1"] + .1, hall=W["c4"][2], cheer=end["c4"] + .1, stop=at["p1"], bad=W["c5"][-1] - .1, hit=W["c6"][-2], stamp=W["a5"][-1] - .05, ring=end["a5"] + .55, last=end["x2"] + .1); B = e.EV
R = np.random.default_rng(75)
def honkwave(f, d): s = T(d); v = f * (1 + .035 * np.sin(2 * np.pi * 7 * s) + .05 * np.exp(-s * 12)); ph = 2 * np.pi * np.cumsum(v) / SR; return np.tanh(2.5 * (np.sin(ph) + .6 * np.sin(2 * ph) + .3 * np.sin(3 * ph))) * np.minimum(1, s * 30) * np.minimum(1, (d - s) * 14) * .3
def scrape(f, d): s = T(d); v = f * (1 + .02 * np.sin(2 * np.pi * 5.5 * s)); ph = np.cumsum(v) / SR; return (2 * (ph % 1) - 1) * np.minimum(1, s * 14) * np.minimum(1, (d - s) * 10) * .26 + (noise(d) - lp(noise(d), 4)) * .03
def awful(t, tune, gain=.5):
    # Seven players, each with an instrument out of tune, late, and sometimes on the wrong note.
    for i, (kind, oct) in enumerate(((scrape, 1), (scrape, 1), (scrape, 2), (honkwave, 1), (honkwave, .5), (flute, 2), (brass, .5))):
        off, late = 2 ** (R.uniform(-.75, .75) / 12), R.uniform(-.02, .12)
        for (b, f, d) in tune:
            wrong = 2 ** (R.choice([-2, -1, 1, 2, 3]) / 12) if R.random() < .22 else 1
            e.put(max(0, t + b + late + R.uniform(-.05, .05)), kind(f * oct * off * wrong, max(.12, d * R.uniform(.8, 1.15))), gain * .52)
q = .27; D4, FS4, A4, A5, FS5 = 293.7, 370, 440, 880, 740
waltz = [(0, D4, q), (q, D4, q), (2 * q, FS4, q), (3 * q, A4, q), (4 * q, A4, q * 1.6), (6 * q, A5, q * .7), (7 * q, A5, q * .7), (8.2 * q, FS5, q * .7), (9.2 * q, FS5, q * 1.2)]
fifth = [(0, 392, .15), (.17, 392, .15), (.34, 392, .15), (.51, 311.1, .75)]
e.put(.02, pop(480), .5); e.put(B["worst"], thump(110, .25), .8); awful(end["c1"] - .02, [(0, 440, .4)], .4)
for c in ("a1", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
for i in range(4): e.put(W["c2"][1 + i], click(), .5)
awful(B["play"], waltz, .62)
e.put(B["playend"] + .02, thump(170, .15), .6); e.put(B["playend"] + .1, ding(700), .2)
e.put(at["c3"], crowd(end["c3"] - at["c3"], .2), .3); e.put(B["sax"], pop(600), .5)
e.put(B["honk"], honkwave(233, .5), .6); e.put(B["honk"] + .55, honkwave(196, .5), .6)
e.put(B["hall"], thump(90, .3), .7); awful(B["cheer"], fifth, .62); e.put(B["cheer"] + .75, crowd(1.3, 1), .8)
e.put(B["stop"] - .12, whistle(.3), .3); e.put(B["bad"], slide(.4), .3); e.put(B["bad"] + .05, honkwave(150, .3), .35)
e.put(B["hit"], ding(1319), .4); e.put(B["hit"] + .15, ding(1760), .4); awful(end["c6"] + .1, [(0, D4, .2), (.22, FS4, .2), (.44, A4, .5)], .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["last"] + .25, whoosh(.5), .4); e.put(B["last"] + .5, honkwave(175, .9), .7); e.put(B["last"] + 1.45, splat(), .4); e.put(B["last"] + 1.7, rustle(), .4)
def play(x): return tuba(x) * .7 if x < 200 else pizz(x)
# A tidy concert-hall waltz of our own, for contrast.
e.finish([98, 493.9, 493.9, 98, 587.3, 587.3, 110, 523.3, 523.3, 110, 659.3, 587.3], 216, [(end["c1"] - .1, at["a1"]), (W["c2"][1] - .1, at["a2"] - .1), (B["honk"] - .05, at["a3"]), (B["cheer"] - .1, at["p1"] + .5), (end["c6"], at["a5"] - .1), (B["stamp"] - .2, B["stamp"] + .8), (B["last"], B["last"] + 1.5)], sound=play, hat=.12)
