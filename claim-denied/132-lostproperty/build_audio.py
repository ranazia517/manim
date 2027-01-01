import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(wig=W["p2"][-1] - .1, many=W["c1"][-4] - .1, lots=W["p3"][0] - .05, four=W["p5"][2] - .1, keep=W["p5"][6] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


for i in range(6): e.put(.02 + i * .28, thump(70 + 18 * (i % 2), .12), .4)
bang(.8, .6); bang(B["wig"], .5); magic(B["wig"], .3); e.put(at["c1"] - .35, flap(), .5)
for i in range(9): e.put(B["many"] + i * .05, pop(), .25)
for i in range(12): e.put(at["p3"] + i * .16, thump(100 + 10 * (i % 4), .1), .35)
bang(B["lots"], .5); e.put(at["c2"] - .3, patter(2.4), .4); e.put(end["c2"] + .1, tuba(82, .5), .3)
for i in range(13): e.put(at["p4"] + i * .2, thump([70, 150, 110, 150][i % 4], .12), .4); e.put(at["p4"] + i * .2, tick(), .3)
for i in range(9): e.put(at["c3"] - .2 + i * .2, thump([70, 150, 110, 150][i % 4], .12), .25)
magic(B["four"], .4); bang(B["keep"], .6); e.put(end["c4"] + .05, creak(), .3)
for i in range(8): e.put(B["last"] + 1.4 + i * .349, thump(120, .12), .5); e.put(B["last"] + 1.4 + i * .349, squeak(700), .12)
e.finish([110, 440, 523.3, 659.3, 146.8, 440, 587.3, 698.5, 98, 392, 493.9, 587.3, 130.8, 392, 523.3, 659.3], 230, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.14)
