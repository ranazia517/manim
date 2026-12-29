import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.1, a1=.6, k2=.5, a2=.55, k3=.5, p1=.65, a3=.6, k4=.55, o1=1.0, b1=1.1, a5=1.7, k5=1.2, a6=.5), tail=4.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(early=W["k1"][-3] - .1, clock=W["k2"][-1] - .1, zero=end["k3"] - .25, wake=at["p1"] + .02, four=W["k4"][0] - .05, bow=W["o1"][2] - .1, hours=W["b1"][3] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, bow2=W["a6"][1] - .1, last=end["a6"] + .1); B = e.EV
def rail(d, f=5):
    out = np.zeros(int(SR * (d + .3)))
    for i in range(int(d * f)):
        for q in (0, .07):
            x = thump(105, .06) * .8; k = int((i / f + q) * SR); out[k:k + len(x)] += x[:len(out) - k]
    return out
def bell(t0, n, gain):
    for i in range(n): e.put(t0 + i * .075, ding(1760 if i % 2 else 1976), gain)
def ticks(t0, t1, gain):
    i = 0
    while t0 + i * .5 < t1: e.put(t0 + i * .5, tick() if i % 2 else click(), gain); i += 1
e.put(0, whoosh(1.1), .5); e.put(0, rail(1.7, 6), .4); bell(.02, 4, .12); e.put(B["early"], pop(600), .5)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
ticks(at["k2"] - .3, end["k2"] + .3, .4); e.put(B["clock"], thump(100, .25), .6); bell(B["clock"] + .1, 6, .14)
ticks(at["k3"] - .3, end["k3"], .4); e.put(B["zero"], splat(), .3); e.put(B["zero"] + .05, thump(80, .25), .6)
e.put(at["p1"] - .25, rail(end["p1"] - at["p1"] + .4), .45); e.put(B["wake"], squeak(700), .2)
for i in range(4): e.put(B["four"] + i * .2, pop(500 + 90 * i), .4)
e.put(end["k4"] + .1, slide(.6), .4); e.put(end["k4"] + .55, drip(), .4)
for i in range(5): e.put(at["o1"] - .5 + i * .17, click(), .5)
e.put(B["bow"], creak(.7), .4); e.put(end["o1"] - .1, crowd(.7, .4), .3)
e.put(at["b1"] - .3, lp(noise(end["b1"] - at["b1"] + .6), 3000), .05); e.put(B["hours"], thump(80, .3), .7); e.put(end["b1"] + .05, drip(), .4); e.put(end["b1"] + .3, drip(), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(784), .3)
bell(B["ring"], 9, .17); ticks(at["k5"], end["k5"], .35)
e.put(B["bow2"], creak(.5), .4); ticks(B["last"] + .3, B["last"] + 4, .35); e.put(B["last"] + 1.1, rustle(), .4); bell(B["last"] + 2.6, 4, .1)
def play(x): return pizz(x) * .9 if x < 260 else marimba(x) * .8
# Tick-tock tune: short bass on the beat, wooden notes between.
e.finish([146.8, 587.3, 740, 587.3, 110, 659.3, 554.4, 659.3, 123.5, 587.3, 493.9, 587.3, 98, 493.9, 554.4, 659.3], 212, [(at["a2"], at["k3"]), (B["zero"], at["p1"]), (B["four"] - .1, at["o1"] - .5), (at["b1"] - .3, end["b1"]), (B["stamp"] - .2, at["k5"]), (at["a6"] - .2, B["last"] + 1)], sound=play, hat=.14)
