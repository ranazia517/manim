import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(v1=.1, a1=.6, v2=.5, z1=.8, a2=.8, v3=.5, z2=.8, a3=.8, v4=.5, z3=.8, a4=.8, v5=.5, z4=.8, a5=1.8, z5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(wiz=W["v1"][5] - .1, pay=W["v1"][-1] - .1, con=W["v2"][-1] - .1, cost=W["v3"][0] - .05, rain=W["v4"][-1] - .1, stop=W["v5"][1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, shimmer(.8), .5); e.put(B["wiz"], thump(90, .3), .6); e.put(B["wiz"] + .02, shimmer(.6), .5); e.put(B["pay"], ding(1319), .4)
e.put(at["v2"] + .2, rustle(), .3); e.put(B["con"], thump(110, .2), .6)
e.put(at["z1"] - .3, shimmer(.6), .4); e.put(at["z1"] + .9, pop(300), .6)
for k in range(5): e.put(B["cost"] + k * .13, ding(1300 + 90 * k), .22)
e.put(at["z2"] - .2, pop(420), .4); e.put(end["z2"] + .05, ding(1568), .3)
for k in range(4): e.put(at["v4"] + .1 + k * .24, thump(110, .12), .5)
e.put(B["rain"], boom(), .5)
for k in range(14): e.put(B["rain"] + .2 + k * .11, drip(), .25)
e.put(at["z3"] - .3, flap(), .4)
for k in range(10): e.put(at["z3"] - .3 + k * .15, drip(), .2)
e.put(B["stop"], thump(80, .3), .7); e.put(end["v5"] + .1, tuba(87, .5), .35)
e.put(at["z4"] - .35, whoosh(.3), .5); e.put(end["z4"] + .02, pop(250), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
for k in range(5): e.put(at["z5"] - .3 + k * .05, tick(), .5)
e.put(B["last"] + .8, shimmer(1.0), .6); e.put(B["last"] + 1.3, boom(), .5); e.put(B["last"] + 1.35, pop(220), .8)
for t in (2.3, 3.9): e.put(B["last"] + t, brass(98, .12), .3); e.put(B["last"] + t + .16, brass(131, .16), .3)
# A spell in the town square.
e.finish([110, 523.3, 659.3, 880, 103.8, 523.3, 659.3, 830.6, 98, 493.9, 587.3, 784, 92.5, 440, 587.3, 740, 87.3, 440, 523.3, 698.5, 82.4, 415.3, 493.9, 659.3], 238, [(at["z1"] - .3, end["z1"] + .3), (at["z2"] - .3, end["z2"] + .3), (at["z3"] - .3, end["z3"] + .3), (at["z4"] - .3, end["z4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.13)
