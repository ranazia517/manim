import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(silent=W["p2"][5] - .1, two=W["p3"][-2] - .1, note=W["p4"][-1] - .05, ticket=W["p5"][3] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def chord(t, d, g=.16, n=(131, 139, 147, 156, 165, 233, 330)):
    for f in n: e.put(t, organ(f, d), g / 2)
chord(.05, at["a1"] - .1, .12); bang(.9, .5); e.put(end["c1"], creak(), .5)
chord(at["p3"] - .1, end["p3"] - at["p3"], .12); bang(B["two"], .5); e.put(end["c2"] - .1, whoosh(.5), .3)
e.put(at["p4"] + .6, crowd(1.4, .4), .3); chord(at["p4"], B["note"] - at["p4"], .08); chord(B["note"], end["p4"] - B["note"] + .3, .2, (131, 139, 147, 156, 165, 220, 233, 330)); e.put(B["note"], ding(880), .3); chord(at["c3"] - .2, end["c3"] - at["c3"], .08)
bang(at["p5"], .5); e.put(B["ticket"], rustle(), .4); magic(B["ticket"], .4); e.put(end["c4"] + .1, tuba(82, .5), .3)
chord(B["last"] + .6, 4.4, .14)
e.finish([130.8, 392, 493.9, 587.3, 110, 440, 523.3, 659.3, 146.8, 440, 523.3, 698.5, 98, 392, 493.9, 698.5], 208, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.14)
