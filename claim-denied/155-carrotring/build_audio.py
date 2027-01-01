import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(ring1=W["p1"][4]-.05, lost=W["p2"][1]+.1, floor=W["p3"][-3]-.3, none=W["p3"][-2]-.05, pull=W["p4"][4]-.05, fell=W["p5"][3]-.05, gard=W["p5"][9]-.1, sheep=W["p5"][-1]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


e.put(.3, pop(), .7); e.put(.35, rustle(), .5); magic(.75, .35); e.put(B["lost"], slide(.4), .4); e.put(B["lost"] + .5, ding(1900), .3)
e.put(B["floor"] - .1, creak(), .6); bang(B["floor"] + .4, .6); e.put(B["none"], thump(80, .3), .6); e.put(end["c2"], squeak(700), .3)
for i in range(6): e.put(at["p4"] + .1 + i * .14, tick(), .4)
e.put(B["pull"], pop(), .8); e.put(B["pull"], rustle(), .5); magic(B["pull"] + .3, .35); magic(at["c3"], .3)
e.put(B["fell"] + .45, splat(), .4); e.put(B["fell"] + .4, ding(1900), .3); e.put(B["gard"], whoosh(), .4); e.put(B["sheep"], munch(), .7); e.put(end["c4"], munch(), .6)
e.put(B["last"] + .6, creak(), .5); e.put(B["last"] + 1.3, pop(), .9); magic(B["last"] + 1.6, .35)
e.finish([174.6, 261.6, 349.2, 440, 146.8, 220, 293.7, 349.2, 233.1, 293.7, 349.2, 466.2, 196, 261.6, 329.6, 392], 248, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.1)
