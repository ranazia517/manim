import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(more=W["p2"][-4]-.05, pock=W["p3"][4]-.05, bask=W["p3"][8]-.05, wheel=W["p3"][-1]-.05, years=W["p4"][-2]-.05, prot=W["p5"][4]-.05, vis=W["p5"][6]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


bang(.4, .8); e.put(.42, crunch(), .4); [bang(1.3 + i * .16, .5) for i in range(5)]; magic(1.95, .3); e.put(at["p2"] + .1, shimmer(), .3)
for i in range(6): e.put(B["more"] + i * .07, tick(), .5)
e.put(B["pock"], rustle(), .5); e.put(B["bask"], creak(), .5); e.put(B["wheel"], creak(), .6); e.put(B["wheel"], motor(.6) if False else feet(.8), .5); e.put(at["c2"], creak(), .4); e.put(end["c1"], thump(120, .1), .4)
for i in range(9): e.put(at["p4"] + .2 + i * .33, thump(200 + 40 * (i % 3), .07), .45)
magic(B["prot"], .3); e.put(B["vis"], crowd(1.2, .5), .35); e.put(at["c4"], brass(262, .4), .25)
bang(B["last"] + 1.05, .8); e.put(B["last"] + 1.0, squeak(600), .4); [bang(B["last"] + 1.95 + i * .22, .45) for i in range(4)]
e.finish([196, 293.7, 392, 493.9, 164.8, 246.9, 329.6, 392, 130.8, 261.6, 329.6, 392, 146.8, 293.7, 370, 440], 250, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.1)
