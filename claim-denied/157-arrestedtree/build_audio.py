import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(walk=W["p2"][-3]-.1, shout=W["p3"][2]-.1, chain=W["p3"][-1]-.1, year=W["p4"][1]-.05, still=W["p4"][-2]-.05, sign=W["p5"][-4]-.3, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def chainy(t, g=.6): [e.put(t + i * .07, ding(700 + 140 * (i % 3)), .16 * g) for i in range(6)]; e.put(t, click(), g)
chainy(.3); bang(.75, .5); e.put(B["walk"], feet(1.4), .7); e.put(B["walk"], creak(), .5); e.put(end["c1"], rustle(), .4)
e.put(B["shout"], brass(196, .4), .3); chainy(B["chain"], 1.0); bang(B["chain"], .5); e.put(end["c2"], rustle(), .3); e.put(B["year"], pop(), .4); chainy(B["still"], .7)
e.put(end["c3"], creak(), .3); bang(B["sign"], .5); e.put(end["c4"], rustle(), .4)
for i in range(6): e.put(B["last"] + .7 + i * .52, thump(110, .14), .5); e.put(B["last"] + .85 + i * .52, rustle(), .25)
e.put(B["last"] + 1.6, creak(), .4)
e.finish([146.8, 220, 293.7, 349.2, 146.8, 220, 277.2, 329.6, 130.8, 196, 261.6, 329.6, 110, 220, 277.2, 329.6], 240, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=tuba, hat=.1)
