import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(two=W["p2"][3]-.05, bub=W["p2"][-2]-.05, no=W["p3"][0], gh=W["p3"][-5]-.05, comp=W["p4"][5]-.05, soft=W["p4"][-3]-.05, every=W["p5"][1]-.05, name=W["p5"][-2]-.05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def pops(t, n=4, d=.13, g=.5): [e.put(t + i * d, pop(), g) for i in range(n)]
pops(.1, 3); pops(1.3, 4, .15, .8); e.put(B["two"], whoosh(), .4); e.put(B["two"] + .5, rustle(), .5); pops(B["bub"], 5); e.put(at["c1"] + .5, whoosh(), .3); e.put(at["c1"] + .8, squeak(700), .25)
bang(B["no"] + .05, .8); e.put(B["gh"], rustle(), .6); magic(B["gh"], .2); e.put(end["c2"], gulp(), .4); bang(at["p4"] + .1, .5)
for i in range(3): e.put(B["comp"] + .1 + i * .15, beep(), .25)
e.put(B["soft"], rustle(), .6); e.put(at["c3"], creak(), .3); [bang(at["p5"] + .1 + i * .13, .35) for i in range(5)]; magic(B["name"], .35); pops(at["c4"], 6, .35, .55)
pops(B["last"] + .8, 9, .33, .8)
e.finish([196, 246.9, 293.7, 392, 164.8, 246.9, 329.6, 392, 220, 261.6, 329.6, 440, 146.8, 220, 293.7, 370], 252, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.14)
