import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sock=W["p2"][-1]-.1, hand=W["p3"][1]-.05, miles=W["p4"][2]-.05, two=W["p5"][-6]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.45, whoosh(.4), .5); e.put(.7, tick(), .9); magic(.8, .4); e.put(at["p2"] + .1, ding(1760), .4); e.put(B["sock"], pop(), .6); e.put(end["c1"], squeak(800), .2)
bang(B["hand"], .5); e.put(end["p3"] - .5, whoosh(.5), .5); e.put(end["c2"], whoosh(.4), .4); e.put(end["c2"] + .4, whoosh(.4), .4)
e.put(at["p4"], tick(), .9); e.put(B["miles"], whistle(1.4), .3); e.put(end["c3"], drip(), .4); e.put(B["two"], pop(), .5); e.put(B["two"] + .15, pop(), .5); e.put(end["c4"], vibes(220, .8), .3)
e.put(B["last"] + .8, motor(1.3), .3); e.put(B["last"] + 2.1, squeak(1500), .3); e.put(B["last"] + 2.7, slide(.3), .4); bang(B["last"] + 2.9, .5); e.put(B["last"] + 3.4, ding(1047), .4)
e.finish([123.5, 370, 466.2, 622.3, 123.5, 370, 466.2, 622.3, 164.8, 415.3, 493.9, 659.3, 185, 370, 466.2, 554.4], 228, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.12)
