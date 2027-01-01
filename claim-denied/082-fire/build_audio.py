import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, a1=.6, p2=.6, a2=.9, v1=.65, p3=.7, a3=.9, x1=.5, y1=.3, a5=2.1, p4=1.4, a6=.7), tail=4.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(eight=W["p1"][-2] - .1, add=W["p2"][3] - .1, drop=W["p2"][5] - .05, best=W["v1"][4] - .05, mil=W["p3"][2] - .1, comp=W["p3"][-1] - .1, up=W["x1"][-1] - .1, down=W["y1"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, knit=W["p4"][-1] - .1, last=end["a6"] + .1); B = e.EV
def crackle(d):
    out = lp(noise(d), 30) * .5
    for _ in range(int(d * 9)):
        k = int(rng.random() * (d - .05) * SR); n = int(.012 * SR); out[k:k + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / (n / 5)) * (.4 + rng.random())
    return out * np.minimum(1, T(d) * 8)[:len(out)] * np.minimum(1, (d - T(d)) * 8)[:len(out)]
e.put(0, click(), .5); e.put(0, crackle(end["p1"] + .4), .28); e.put(B["eight"], pop(600), .45)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
e.put(at["p2"] - .25, crackle(end["p2"] - at["p2"] + .9), .4); e.put(B["drop"], thump(110, .25), .8); e.put(B["drop"] + .06, crunch(), .3); e.put(B["drop"] + .1, sizzle(.7), .35)
e.put(at["v1"] - .3, crackle(end["v1"] - at["v1"] + .7), .25); e.put(end["v1"] - .1, munch(), .5)
for i in range(6): e.put(B["mil"] + i * .07, pop(440 + 70 * i), .25)
for i in range(7): e.put(B["comp"] - .1 + i * .13, ding(1568 if i % 2 else 1319), .22)
e.put(at["x1"] - .1, thump(90, .2), .5); e.put(B["up"], slide(.3), .4); e.put(at["y1"] - .1, thump(80, .2), .5); e.put(B["down"], whistle(.3), .3); e.put(end["y1"] + .15, crowd(1.0, .8), .45)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .2, sizzle(.8), .4)
e.put(B["ring"], click(), .5); t0 = B["ring"] + .2
while t0 < B["last"] + 4.2: e.put(t0, tick(), .3); e.put(t0 + .13, click(), .2); t0 += .42
e.put(B["knit"], ding(1047), .35); e.put(B["last"] + .5, pop(700), .4); e.put(B["last"] + 1.35, rustle(), .4)
def play(x): return pluck(x) * .7 if x > 240 else pizz(x) * .8
# A slow evening tune by the fire.
e.finish([110, 440, 523.3, 659.3, 82.4, 493.9, 587.3, 659.3, 87.3, 440, 523.3, 698.5, 98, 493.9, 587.3, 784], 150, [(at["p2"] - .3, at["a2"] - .2), (at["v1"] - .3, end["v1"]), (B["comp"] - .1, at["x1"]), (B["stamp"] - .2, B["stamp"] + .9), (at["a6"] - .2, B["last"] + .6)], sound=play, hat=.05)
