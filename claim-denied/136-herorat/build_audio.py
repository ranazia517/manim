import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(light=W["p3"][-6] - .1, half=W["p4"][-7] - .5, human=W["p4"][-5] - .1, ret=W["p5"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


bang(.75, .5); magic(.8, .4); e.put(at["p2"], patter(2.4), .4); e.put(end["c1"], munch(), .4)
e.put(at["p3"] + .2, creak(), .5); magic(B["light"], .4); e.put(end["c2"] + .1, tuba(82, .5), .3)
e.put(at["p4"], patter(1.8), .4); bang(B["half"], .5); bang(B["human"], .6); e.put(end["c3"], gulp(), .4)
for i in range(12): e.put(at["p5"] - .1 + i * .07, pop(), .3)
bang(B["ret"], .5); magic(B["ret"], .3); e.put(end["c4"], munch(), .5)
e.put(B["last"] + 1.1, patter(1.0), .5); e.put(B["last"] + 2.2, squeak(900), .3); e.put(B["last"] + 2.6, patter(1.2), .5); e.put(B["last"] + 2.6, whoosh(.5), .4)
e.finish([146.8, 440, 587.3, 740, 146.8, 440, 587.3, 740, 196, 392, 587.3, 784, 220, 440, 554.4, 659.3], 244, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=brass, hat=.14)
