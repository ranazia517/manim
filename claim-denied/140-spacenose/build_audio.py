import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(win=W["p2"][-4]-.1, sick=W["p3"][-1]-.1, good=W["p4"][-5]-.1, bad=W["p4"][-3]-.1, open=W["p5"][4]-.05, stank=W["p5"][-1]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.3, whoosh(.5), .3); magic(.7, .4); e.put(at["p2"], shimmer(), .3); bang(B["win"], .5); e.put(end["c1"], squeak(500), .3)
e.put(B["sick"], slide(), .5); e.put(end["c2"], tuba(82, .5), .3)
for i in range(5): e.put(at["p4"] + .1 + i * .12, pop(), .5)
magic(B["good"], .4); bang(B["bad"], .6); e.put(end["c3"], ding(784), .25); e.put(B["open"], crunch(), .6); bang(B["stank"], .6); e.put(end["c4"], tick(), .4)
for i in range(4): e.put(B["last"] + .9 + i * .3, thump(140, .12), .4)
e.put(B["last"] + 2.3, whoosh(1.4), .7); e.put(B["last"] + 2.3, boom(), .5)
e.finish([110, 440, 554.4, 659.3, 110, 440, 554.4, 659.3, 146.8, 440, 587.3, 740, 164.8, 415.3, 493.9, 659.3], 232, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.13)
