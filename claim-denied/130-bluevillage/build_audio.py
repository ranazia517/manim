import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(film=W["p2"][1] - .1, church=W["p2"][4] - .1, come=W["p4"][-1] - .1, many=W["p4"][-4] - .1, blue=W["p5"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


for i in range(6): e.put(.15 + i * .2, whoosh(.3), .3); e.put(.2 + i * .2, splat(), .22)
bang(B["film"], .6); magic(B["church"], .4); e.put(end["c1"] + .05, creak(), .4)
for i in range(4): e.put(at["p3"] + i * .55, rustle(), .4)
e.put(at["c2"] - .1, drip(), .5); e.put(end["c2"], drip(), .5); e.put(B["come"] - 1.7, feet(1.4), .5); e.put(B["many"], crowd(1.2, .5), .4); bang(B["many"], .6)
for d in (.5, 1.1, 1.6): e.put(at["c3"] + d, click(), .7)
e.put(end["c3"] + .05, creak(), .3); e.put(at["p5"] + .6, thump(120, .15), .5); bang(B["blue"], .6); e.put(B["blue"], crowd(1.0, .6), .4); e.put(end["c4"] + .1, vibes(262, .5), .3)
for i in range(8): e.put(B["last"] + 1.2 + i * .37, whoosh(.28), .22)
magic(B["last"] + 4.25, .5)
e.finish([164.8, 493.9, 659.3, 830.6, 174.6, 523.3, 698.5, 880, 196, 587.3, 784, 987.8, 174.6, 523.3, 698.5, 880], 236, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.14)
