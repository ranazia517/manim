import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(nor=W["p2"][8]-.05, frz=W["p2"][-1]-.05, cave=W["p3"][9]-.05, train=W["p4"][2]-.05, photo=W["p4"][6]-.05, mins=W["p5"][-4]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

bang(.75, .6); e.put(1.2, whoosh(.8), .35); e.put(at["p2"] + .1, whoosh(.5), .3); e.put(B["nor"], pop(), .5); e.put(B["frz"], shimmer(), .6); e.put(end["c1"], squeak(900), .3)
e.put(at["p3"], drip(), .5); e.put(B["cave"], pop(), .5); e.put(B["cave"] + .5, drip(), .5); e.put(end["c2"], rustle(), .5); e.put(B["train"] - .3, horn(), .3); e.put(B["photo"], click(), 1.0); e.put(end["c3"], click(), .9); e.put(end["c3"] + .25, click(), .8)
bang(B["mins"], .5); e.put(at["p5"] + .2, motor(1.0), .25); e.put(end["c4"], snip(), .6)
e.put(B["last"] + .7, whoosh(1.6), .5); e.put(B["last"] + .9, whoosh(1.0), .5); e.put(B["last"] + 2.3, thump(60, .4), .8); e.put(B["last"] + 3.2, click(), 1.0); e.put(B["last"] + 3.25, shimmer(), .4)
e.finish([146.8, 349.2, 440, 587.3, 146.8, 349.2, 440, 587.3, 116.5, 349.2, 466.2, 587.3, 110, 329.6, 440, 554.4], 190, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.14)
