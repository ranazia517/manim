import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cone=W["p1"][6]-.05, joke=W["p2"][6]-.05, goes=W["p2"][11]-.05, back=W["p2"][16]-.05, hun=W["p3"][5]-.05, high=W["p4"][7]-.05, tho=W["p4"][10]-.05, sig=W["p4"][13]-.05, gave=W["p5"][4]-.05, stamp=W["a5"][2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def tok(t, g=.6): e.put(t, thump(210, .12), g)
e.put(.05, gull(), .1); tok(B["cone"]); e.put(B["joke"], ding(1320), .35); e.put(B["goes"], whoosh(), .5); tok(B["back"], .8); e.put(at["c1"] - .2, brass(294, .25), .12); [tok(at["p3"] + .1 + i * .16, .35) for i in range(12)]; bang(B["hun"], .5)
[e.put(at["c2"] - .3 + i * .9, whoosh(1.2), .35) for i in range(3)]; e.put(B["high"] - .2, slide(.7), .3); e.put(B["tho"] - .2, crowd(2.4), .35); magic(B["sig"], .3); e.put(at["p5"], crowd(2), .4); magic(at["p5"] + .3, .4); bang(B["gave"], .5); tok(at["c4"] + 1.4, .5)
e.put(B["last"] + 1.4, whistle(.35), .1); tok(B["last"] + 1.75, .9); e.put(B["last"] + 2, pop(), .4)
e.finish([196, 246.9, 293.7, 392, 220, 277.2, 329.6, 440, 146.8, 220, 293.7, 370, 196, 246.9, 293.7, 392], 248, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=flute, hat=.12)
