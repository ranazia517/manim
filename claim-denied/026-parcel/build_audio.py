import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.55, m1=.4, k2=.35, f1=.5, m2=.5, a1=.55, k3=.55, t1=.75, k4=.5, g1=.8, a2=.5, k5=.45, b1=.65, a3=.5, b2=.4, a4=1.2, k6=.9), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cross=W["f1"][3] - .05, stamps=W["f1"][5] - .1, dial=at["m2"] - .1, s1=W["k3"][0], s2=W["k3"][1], s3=W["k3"][2], train=at["t1"] - .45, door=at["g1"] - .5, ban=W["b1"][2] - .05, again=W["b2"][1] - .1, stamp=W["a4"][0] - .05, small=end["k6"] + .3, last=end["k6"] + .3); B = e.EV
def rails(d):
    y = np.zeros(int(d * SR) + SR)
    for k in range(int(d / .62) + 1):
        for o in (0, .13):
            i = int((k * .62 + o) * SR); h = lp(noise(.07), 14) * np.exp(-T(.07) * 50) * 2.2; y[i:i + len(h)] += h
    return y[:int(d * SR)]
def toot(): s = T(.7); return sum(np.sin(2 * np.pi * f * s) for f in (523, 659, 784)) * np.minimum(1, s * 14) * np.minimum(1, (.7 - s) * 7) * .13
e.put(.05, thump(130, .2), .7); e.put(.2, squeak(700), .3)
e.put(at["m1"] - .1, creak(.3), .3)
e.put(B["cross"], thump(120, .15), .7); e.put(B["stamps"], rustle(), .5); e.put(B["stamps"] + .1, ding(1300), .4)
e.put(B["dial"], squeak(520), .3); e.put(B["dial"] + .5, ding(1000), .4)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .35)
for i, k in enumerate(("s1", "s2", "s3")): e.put(B[k], thump(150 + 20 * i, .14), .85)
e.put(B["train"], toot(), .7); e.put(B["train"] + .2, rails(end["k4"] - B["train"]), .45)
e.put(B["door"], ding(880), .5); e.put(B["door"] + .18, ding(700), .5)
e.put(at["k5"] - .1, munch(), .5)
e.put(B["ban"], thump(100, .25), .9)
e.put(B["again"], whistle(.35), .3); e.put(B["again"] + .2, feet(.8), .4)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["small"], thump(170, .16), .9); e.put(B["small"] + .12, pop(700), .4)
def play(x): return pizz(x, .26) if x < 200 else vibes(x, .2)
C, D, E_, F, G, A, B_, C2 = 261.6, 293.7, 329.6, 349.2, 392, 440, 493.9, 523.3
# A made-up walking tune.
e.finish([130.8, G, E_, G, 98, A, G, E_, 174.6, A, C2, A, 98, B_, G, D], 200, [(B["train"], at["t1"]), (B["small"] - .1, B["small"] + .4)], sound=play, hat=.08)
