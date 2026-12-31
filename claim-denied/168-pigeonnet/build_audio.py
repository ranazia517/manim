import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(fast=W["p1"][3]-.05, card=W["p2"][3]-.05, four=W["p2"][10]-.05, cab=W["p3"][6]-.05, race=W["p3"][-1]-.05, two=W["p4"][1]-.05, one=W["p4"][10]-.05, pct=W["p5"][0]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def fl(t, n=6, d=.2, g=.4): [e.put(t + i * d, flap(), g) for i in range(n)]
fl(.05, 11); e.put(B["fast"], whoosh(), .5); e.put(B["card"] - .1, click(), .7); magic(B["four"], .3); e.put(at["c1"] - .2, ding(1760), .2); e.put(B["cab"], beep(700), .3); e.put(B["cab"] + .15, beep(900), .3); fl(B["cab"], 12, .2, .3); e.put(B["race"], horn(440, .3), .2)
fl(at["c2"] - .3, 9); e.put(B["two"], ding(1175), .3); fl(B["one"] - .7, 9, .2, .35); e.put(B["one"], ding(1568), .3); [e.put(at["c3"] - .3 + i * .8, whoosh(1.2), .35) for i in range(4)]; e.put(B["pct"], beep(300, .3), .35); e.put(B["pct"] + .5, creak(), .12)
[e.put(at["c4"] - .3 + i * .17, tick(), .5) for i in range(9)]; [e.put(B["last"] + .5 + i * .25, beep(620), .12) for i in range(4)]; fl(B["last"] + 1, 4); e.put(B["last"] + 1.75, thump(140, .15), .6); magic(B["last"] + 2, .3)
e.finish([220, 277.2, 329.6, 440, 185, 220, 277.2, 370, 146.8, 185, 220, 293.7, 164.8, 207.7, 246.9, 329.6], 244, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.12)
