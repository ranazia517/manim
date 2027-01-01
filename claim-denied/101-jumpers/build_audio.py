import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.1, a1=.6, k2=.5, p1=.8, a2=.8, k3=.5, p2=.8, a3=.8, k4=.5, p3=.8, a4=.8, k5=.5, p4=.8, a5=1.8, p5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(knit=W["k1"][5] - .1, oil=W["k2"][1] - .1, on=W["k2"][4] - .1, full=W["k3"][-2] - .1, cow=W["p2"][-1] - .1, stop=W["k4"][-1] - .1, toys=W["k5"][1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def honk(f=520, d=.16): s = T(d); return lp(np.sign(np.sin(2 * np.pi * f * (1 - .6 * s) * s)), 6) * .4 * np.sin(np.pi * s / d) ** .5
e.put(.02, honk(), .25); e.put(.2, honk(610), .2); e.put(B["knit"], ding(1319), .35)
for k in range(8): e.put(.1 + k * .22, tick(), .3)
e.put(B["oil"], splat(), .6); e.put(B["on"], pop(520), .6); e.put(B["on"] + .08, rustle(), .3)
for k in range(5): e.put(at["p1"] - .3 + k * .1, noise(.05) * .4, .4)
e.put(end["p1"] + .05, honk(480), .25)
for k in range(7): e.put(at["k3"] + k * .22, thump(130 + 10 * k, .12), .5)
e.put(B["full"], creak(.4), .35); e.put(B["full"] + .1, pop(260), .5)
e.put(at["p2"] - .3, rustle(), .5); e.put(B["cow"], horn(147, .5), .25); e.put(end["p2"] + .1, rustle(), .4)
e.put(B["stop"], squeak(700), .3); e.put(B["stop"] + .1, thump(100, .3), .7)
for k in range(4): e.put(B["stop"] + .3 + k * .18, thump(150, .12), .5)
for k in range(6): e.put(at["p3"] - .3 + k * .2, tick(), .5)
for k in range(4): e.put(B["toys"] + k * .13, squeak(700 + 90 * k), .25)
e.put(end["p4"] + .1, squeak(500), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1047), .35)
e.put(at["p5"] - .2, slide(.3), .3)
e.put(B["last"] + .5, whoosh(.3), .4); e.put(B["last"] + .8, thump(90, .3), .6); e.put(B["last"] + 1.5, rustle(), .35); e.put(B["last"] + 2.8, honk(), .3); e.put(B["last"] + 3.1, honk(640), .3); e.put(B["last"] + 3.7, honk(430, .3), .3)
# A waddle in three, one knit, two purl.
e.finish([130.8, 523.3, 659.3, 146.8, 587.3, 698.5, 164.8, 659.3, 784, 174.6, 698.5, 880, 164.8, 659.3, 784, 146.8, 587.3, 698.5, 196, 493.9, 587.3, 130.8, 523.3, 659.3], 226, [(at["p1"] - .3, end["p1"] + .3), (at["p2"] - .3, end["p2"] + .4), (at["p3"] - .3, end["p3"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .5)], sound=marimba, hat=.14)
