import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(l1=.1, a1=.6, l2=.5, p1=.8, a2=.8, l3=.5, p2=.8, a3=.8, l4=.5, p3=.8, a4=.8, l5=.5, p4=.8, a5=1.8, p5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(one=W["l1"][-4] - .1, friend=W["l2"][-1] - .1, rent=W["l3"][3] - .1, wild=W["l4"][-1] - .1, little=W["l5"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def wheek(f=900, d=.22): s = T(d); return np.sin(2 * np.pi * np.cumsum(f + 900 * s / d) / SR) * .35 * np.sin(np.pi * s / d) ** .6
e.put(.02, ding(1047), .3); e.put(.25, wheek(), .3); e.put(B["one"], pop(260), .5); e.put(B["one"] + .3, whistle(.25), .2)
e.put(at["l2"] + .5, wheek(700), .2); e.put(B["friend"], shimmer(.5), .3)
e.put(at["p1"] - .3, munch(), .4); e.put(end["p1"] + .05, munch(), .4)
e.put(B["rent"], ding(1319), .4); e.put(B["rent"] + .15, ding(1568), .3)
e.put(at["p2"] - .4, thump(120, .2), .6); e.put(end["p2"] + .05, wheek(), .3); e.put(end["p2"] + .3, wheek(1000), .3)
for k in range(5): e.put(B["wild"] - .5 + k * .16, wheek(800 + 90 * k, .12), .25)
for k in range(9): e.put(at["p3"] - .35 + k * .17, thump(110 if k % 2 else 170, .1), .55); e.put(at["p3"] - .35 + k * .17, tick(), .35)
e.put(end["p3"] + .1, crunch(), .4)
e.put(B["little"], ding(1760), .35); e.put(B["little"] + .1, ding(2093), .3)
for k in range(3): e.put(end["p4"] + .05 + k * .16, munch(), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1047), .35)
e.put(B["last"] + .5, click(), .8); e.put(B["last"] + .8, click(), .8); e.put(B["last"] + 1.5, thump(120, .2), .6); e.put(B["last"] + 1.7, wheek(), .3); e.put(B["last"] + 2.6, slide(.3), .3); e.put(B["last"] + 3.0, click(), .7); e.put(B["last"] + 3.3, wheek(1000), .3); e.put(B["last"] + 4.1, click(), .7)
# Small feet on a big mountain.
e.finish([174.6, 698.5, 880, 1046.5, 130.8, 880, 174.6, 698.5, 932.3, 1174.7, 130.8, 932.3, 116.5, 698.5, 932.3, 1174.7, 174.6, 880, 130.8, 784, 932.3, 1046.5, 130.8, 784], 240, [(at["p1"] - .3, end["p1"] + .3), (at["p2"] - .3, end["p2"] + .3), (at["p3"] - .4, end["p3"] + .3), (at["p4"] - .3, end["p4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.13)
