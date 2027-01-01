import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.75, a1=.4, c2=.35, a2=.45, c3=.35, a3=.45, c4=.35, p1=.45, a4=.4, p2=.4, c5=.5, h1=.4, m1=.35, a5=.45, c6=.45, a6=.6, c7=.5, a7=.7, w1=.75), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(prize=W["c5"][3] - .1, crowd=at["c4"] + .1, stamp=W["a6"][-1] - .05, wy=end["a7"] + .15, last=end["w1"] + .2); B = e.EV
e.put(.06, ding(1318), .6); e.put(.35, thump(70, .3), .9); e.put(.5, creak(.2), .3)
e.put(at["a1"] - .12, rustle(), .3); e.put(at["c2"] - .1, brass(392, .3), .35); e.put(at["a2"] - .14, rustle(), .4)
for i in range(9): e.put(at["c3"] + 1.2 + i * .1, click(), .4)
e.put(at["a3"] - .1, tick(), .5)
for i in range(10): e.put(B["crowd"] + i * .13, pop(300 + 25 * i), .4)
e.put(B["crowd"] + .3, crowd(1.4), .3); e.put(at["p1"] - .05, squeak(), .35)
e.put(end["p2"] + .02, tuba(110, .25), .4)
e.put(B["prize"], shimmer(.8), .5); e.put(B["prize"] + .1, ding(1568), .4)
e.put(at["h1"] - .15, rustle(), .6); e.put(at["m1"] - .15, whoosh(.25), .4)
for i in range(4): e.put(at["m1"] + .1 + i * .15, tick(), .5)
e.put(at["a5"] - .12, slide(.3), .35); e.put(at["c6"] - .05, brass(523, .4), .4)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .1, crowd(.8), .35); e.put(at["c7"] - .1, shimmer(.6), .4)
e.put(at["a7"] - .3, ding(1318), .6)
for i in range(3): e.put(B["wy"] + i * .22, thump(75, .2), .8)
e.put(end["w1"] + .25, horn(220, .4), .3)
def play(x): return tuba(x, .16) * .8 if x < 200 else marimba(x, .16) * .9
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A waiting-room tune, made up.
e.finish([130.8, E_, G, E_, 98, D, F, 0, 87.3, A, G, F, 98, B_, G, 0, 130.8, C2, G, E_, 110, C2, A, E_, 146.8, D, F, A, 98, G, 130.8, 0], 260, [(at["c5"] - .2, at["c5"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (end["a7"], at["w1"])], sound=play, hat=.08)
