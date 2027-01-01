import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cm=W["p2"][3]-.05, sea=W["p2"][7]-.05, exp=W["p3"][2]-.05, tall=W["p3"][-3]-.05, me=W["p4"][2]-.05, iron=W["p4"][6]-.05, walk=W["p4"][10]-.05, forty=W["p5"][1]-.05, kilo=W["p5"][-2]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


[e.put(.1 + i * .55, thump(70, .3), .9) for i in range(4)]; e.put(.2, gull(), .15); bang(B["cm"], .4); [e.put(B["sea"] + i * .23, thump(80, .2), .6) for i in range(7)]; e.put(B["sea"], splash(), .25); e.put(at["c1"] - .2, brass(294, .25), .1)
e.put(B["exp"], ding(1320), .35); e.put(B["tall"] - .5, slide(.5), .3); bang(B["tall"], .5); e.put(at["c2"] - .1, squeak(), .15); bang(B["me"], .5); e.put(B["iron"] - .2, tick(), .5); e.put(B["iron"], thump(140, .2), .8); [e.put(B["walk"] + i * .52, thump(70, .3), .8) for i in range(4)]
[e.put(at["c3"] + i * .52, pop(260), .3) for i in range(4)]; magic(B["forty"], .4); bang(B["kilo"], .5); e.put(B["kilo"], ding(880), .3)
[e.put(B["last"] + .6 + i * .63, thump(75, .3), .9) for i in range(4)]; e.put(B["last"] + 3.2, squeak(), .15)
e.finish([146.8, 174.6, 220, 174.6, 130.8, 164.8, 196, 164.8, 116.5, 146.8, 174.6, 146.8, 110, 138.6, 164.8, 220], 262, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.1)
