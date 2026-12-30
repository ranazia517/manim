import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sand=W["p1"][3]-.05, dry=W["p2"][6]-.05, bored=W["p2"][-3]-.05, bite=W["p3"][-6]-.25, crumb=W["p3"][-3]-.05, hid=W["p4"][8]-.05, meet=W["p5"][1]+.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


e.put(.1, organ(82, 3.0) if False else synth(82, 2.5), .25); e.put(.05, pop(), .7); e.put(.1, rustle(), .5); magic(B["sand"] + .2, .3)
e.put(B["dry"], crunch(), .4); e.put(B["bored"], creak(), .3); e.put(end["c1"], ding(1319), .3)
e.put(B["bite"], munch(), .8)
for i in range(9): e.put(B["bite"] + .3 + i * .13, tick(), .4)
for i in range(6): e.put(at["c2"] + i * .15, tick(), .3)
for i in range(4): e.put(at["p4"] + .5 + i * .3, beep(900), .22)
e.put(B["hid"], rustle(), .7); e.put(B["hid"] + .2, slide(.3), .4); e.put(end["c3"], squeak(700), .3)
e.put(B["meet"], crowd(1.6, .5), .5); [bang(B["meet"] + i * .22, .6) for i in range(3)]
for i in range(14): e.put(B["last"] + .8 + i * .13, tick(), .35)
e.put(B["last"] + .8, shimmer(), .3); e.put(B["last"] + 1.7, whoosh(), .3)
e.finish([130.8, 196, 261.6, 329.6, 110, 164.8, 220, 261.6, 146.8, 220, 293.7, 349.2, 98, 196, 246.9, 293.7], 244, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.12)
