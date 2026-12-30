import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(live=W["p2"][5]-.05, hund=W["p2"][-2]-.05, home=W["p3"][-1]-.1, four=W["p4"][-2]-.05, copy=W["p5"][-1]-.05, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.4, click(), .5); e.put(1.3, splat(), .6); magic(1.4, .3); e.put(B["live"], pop(), .7); e.put(B["live"] + .3, gulp(), .5)
for i in range(6): e.put(B["hund"] + i * .07, tick(), .5)
e.put(end["c1"], gulp(), .4); e.put(at["p3"] + .1, pour(.8), .4); e.put(B["home"], ding(1319), .4); e.put(end["c2"], pop(), .4); e.put(at["p4"], creak(), .5); e.put(B["four"], shimmer(), .4); e.put(end["c3"], thump(70, .3), .5)
e.put(at["p5"] + .5, splat(), .5); e.put(B["copy"], ding(1568), .5); e.put(end["c4"], munch(), .4)
for i in range(5): e.put(B["last"] + .8 + i * .4, gulp(), .4)
e.put(B["last"] + 1.0, slide(1.6), .4); bang(B["last"] + 2.9, .5); e.put(B["last"] + 3.3, ding(1047), .4)
e.finish([174.6, 440, 523.3, 698.5, 146.8, 440, 523.3, 587.3, 196, 392, 493.9, 587.3, 130.8, 392, 523.3, 659.3], 200, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=tuba, hat=.12)
