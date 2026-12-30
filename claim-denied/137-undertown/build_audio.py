import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(hot=W["p2"][3]-.1, r1=W["p3"][0], r2=W["p3"][2]-.05, r3=W["p3"][4]-.05, r4=W["p3"][-2]-.1, opal=W["p4"][-4]-.1, grass=W["p5"][-9]-.1, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

bang(.5, .6); magic(.6, .4); e.put(at["p2"], sizzle(1.6), .3); bang(B["hot"], .5)
for k in ("r1","r2","r3"): e.put(B[k], pop(), .7)
e.put(B["r4"], splash(), .5); e.put(end["c1"], squeak(700), .25); e.put(end["c2"], drip(), .5)
for i in range(4): e.put(at["p4"] + .2 + i * .45, crunch(), .4)
magic(B["opal"], .6); e.put(end["c3"], gulp(), .4); e.put(at["p5"] + .3, tick(), .6); bang(B["grass"], .5); e.put(end["c4"], click(), .4)
e.put(B["last"] + 1.1, creak(), .5); e.put(B["last"] + 1.3, slide(), .4); bang(B["last"] + 2.2, .6); e.put(B["last"] + 3, pop(), .6)
e.finish([130.8, 392, 523.3, 659.3, 130.8, 392, 523.3, 659.3, 174.6, 440, 523.3, 698.5, 196, 392, 493.9, 587.3], 226, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.12)
