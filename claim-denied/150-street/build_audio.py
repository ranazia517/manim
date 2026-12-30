import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(door=W["p2"][-1]-.05, short=W["p3"][6]-.05, name=W["p3"][-1]-.05, ruler=W["p4"][9]-.05, three=W["p5"][-1]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.4, whoosh(.3), .4); bang(.9, .6); magic(1.1, .4); e.put(at["p2"] + .7, pop(), .4); e.put(at["p2"] + 1.6, pop(), .4); e.put(B["door"], thump(120, .15), .7); e.put(end["c1"], creak(), .4)
bang(B["short"], .5); e.put(B["name"], ding(1319), .5); e.put(B["name"] - .3, pop(), .4); e.put(end["c2"], creak(), .3); e.put(B["ruler"], slide(.4), .5); e.put(B["ruler"] + .5, tick(), .7); e.put(end["c3"], squeak(1100), .3)
e.put(at["p5"] + .1, ding(1047), .4); magic(B["three"], .5); e.put(end["c4"], horn(), .3)
e.put(B["last"] + .8, feet(.5), .6); e.put(B["last"] + 1.4, ding(1047), .4); e.put(B["last"] + 1.9, feet(.5), .6); e.put(B["last"] + 2.5, ding(1047), .4); e.put(B["last"] + 3.0, thump(120, .2), .7)
e.finish([146.8, 293.7, 370, 440, 146.8, 293.7, 370, 440, 196, 392, 493.9, 587.3, 110, 329.6, 440, 554.4], 206, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.12)
