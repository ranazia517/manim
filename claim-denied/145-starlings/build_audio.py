import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sit=W["p2"][-6]-.05, lost=W["p3"][2]-.05, nob=W["p4"][-3]-.05, hold=W["p5"][-3]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.3, flap(), .5); e.put(.8, ding(262), .5); magic(1.0, .3)
for i in range(9): e.put(B["sit"] + i * .09, pop(), .35)
e.put(B["sit"] + .9, creak(), .4); e.put(end["c1"], creak(), .3); bang(B["lost"], .6)
for i in range(5): e.put(end["c2"] + i * .13, tick(), .5)
e.put(at["p4"], beep(660), .3); bang(B["nob"], .6); e.put(end["c3"], squeak(1800), .25); e.put(at["p5"], beep(880), .3); e.put(B["hold"], creak(), .5); e.put(end["c4"], flap(), .4)
for i in range(3): e.put(B["last"] + .8 + i * .35, pop(), .5)
e.put(B["last"] + 2.3, slide(.4), .4); e.put(B["last"] + 2.45, squeak(620), .4); e.put(B["last"] + 2.7, flap(), .8); e.put(B["last"] + 2.9, flap(), .6)
e.finish([196, 294, 392, 494, 196, 330, 392, 523, 220, 330, 440, 523, 147, 294, 370, 440], 216, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.16)
