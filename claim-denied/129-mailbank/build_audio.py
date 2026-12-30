import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cheap=W["p2"][-1] - .1, many=W["p3"][3] - .1, ten=W["p3"][-4] - .1, late=W["p4"][-2] - .1, utah=W["p5"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


bang(.2, .7); e.put(.3, creak(), .3)
for i in range(5): e.put(at["p2"] + i * .385, whoosh(.25), .3); e.put(at["p2"] + .3 + i * .385, thump(110, .12), .5)
magic(B["cheap"], .4); e.put(at["c1"] - .3, thump(70, .3), .6); e.put(end["c1"] + .05, creak(), .4)
for i in range(18): e.put(at["p3"] + i * .13, tick(), .35)
bang(B["many"], .6); bang(B["ten"], .5); e.put(at["c2"] - .2, thump(75, .3), .5); e.put(end["c2"] + .1, vibes(262, .5), .3)
e.put(at["p4"], rustle(), .4); bang(B["late"], .7); e.put(B["late"] + .3, tuba(82, .5), .3); e.put(at["c3"] - .25, thump(70, .3), .5); e.put(end["c3"], creak(), .4)
magic(at["p5"], .4); bang(B["utah"], .5); bang(at["c4"] - .2, .5); e.put(end["c4"] + .1, tuba(98, .4), .3)
for i in range(6): e.put(B["last"] + .9 + (i + 1) / 1.6, thump(110 + 12 * i, .14), .6)
magic(B["last"] + 4.75, .5)
e.finish([146.8, 440, 587.3, 740, 146.8, 440, 587.3, 740, 196, 493.9, 587.3, 784, 196, 493.9, 587.3, 784, 220, 554.4, 659.3, 784, 146.8, 440, 587.3, 740], 232, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.14)
