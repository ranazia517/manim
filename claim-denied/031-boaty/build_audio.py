import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.45, s1=1.0, a1=.5, h2=.4, a2=.45, h3=.4, s2=.5, r1=.5, m1=.6, a3=.5, m2=.6, y1=.7, s3=.55, a4=1.1, y2=.85, s4=.6), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
n = len(W["h1"])
e.EV = dict(name=W["h1"][n - 2] - .08, count=W["h3"][2] - .1, five=at["m2"] - .1, sub=at["y1"] - .35, give=at["s3"] + .5, stamp=W["a4"][0] - .05, dive=at["y2"] - .2, last=end["s4"] + .2); B = e.EV
def roll(d): s = T(d); return noise(d) * (np.sin(2 * np.pi * 17 * s) > 0) * .22 * np.linspace(.3, 1, len(s))
def fan(): return np.concatenate([brass(f, d) for f, d in ((523, .12), (523, .12), (784, .4))])
e.put(0, roll(B["name"]), .5); e.put(B["name"], fan(), .4); e.put(B["name"] + .1, pop(), .8); e.put(end["h1"], crowd(1.0), .35)
e.put(at["s1"] - .3, horn(110, .3), .35)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .35)
for k in range(10): e.put(B["count"] + k * .13, tick(), .4)
e.put(B["count"] + 1.35, ding(1500), .4)
e.put(at["s2"] - .12, horn(92, .35), .4)
e.put(at["r1"] - .1, pop(), .6)
e.put(at["m1"] - .15, whistle(.35), .4)
e.put(B["five"], slide(.4), .35)
e.put(B["sub"], splash(), .6); e.put(B["sub"] + .2, beep(1100, .09), .35)
e.put(B["give"], whoosh(.35), .5); e.put(B["give"] + .35, ding(1760), .4)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["dive"], drip(), .6); e.put(end["y2"] + .05, beep(1100, .09), .3)
e.put(B["last"], horn(98, .5), .35)
def play(x): return tuba(x, .22) if x < 200 else organ(x, .2) * .5
# A made-up gala march.
C, D, E_, F, G, A, B_ = 523.3, 587.3, 659.3, 698.5, 784, 880, 493.9
e.finish([130.8, G, E_, G, 98, F, D, F, 130.8, E_, C, E_, 98, D, B_, D, 87.3, A, F, A, 130.8, G, E_, C], 270, [(0, end["h1"] + .8), (B["five"], end["m2"])], sound=play, hat=.07)
