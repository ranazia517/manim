import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sea=W["p2"][2]-.05, fort=W["p2"][9]-.05, moved=W["p3"][2]-.05, ctry=W["p3"][-2]-.05, one=W["p4"][0], s1=W["p5"][5]-.05, s2=W["p5"][6]-.05, s3=W["p5"][-1]-.05, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.1, whoosh(1.2), .3); e.put(.3, gull(), .3); bang(1.0, .6); e.put(B["sea"], splash(), .4); bang(B["fort"], .6); e.put(end["c1"], gull(), .4); e.put(B["moved"], thump(80, .2), .6); e.put(B["moved"] + .25, creak(), .3)
magic(B["ctry"], .5); e.put(end["c2"], gulp(), .5); e.put(B["one"], ding(1319), .5); e.put(end["c3"], thump(140, .15), .6)
for k in ("s1", "s2", "s3"): e.put(B[k], pop(), .5)
e.put(B["s3"] + .1, flap(), .4); e.put(end["c4"], gulp(), .5)
e.put(B["last"] + .8, motor(2.0), .2); e.put(B["last"] + .9, creak(), .4); e.put(B["last"] + 1.8, creak(), .4); e.put(B["last"] + 2.6, gull(), .4); e.put(B["last"] + 3.2, splat(), .5)
e.finish([130.8, 392, 523.3, 659.3, 130.8, 392, 523.3, 659.3, 174.6, 349.2, 440, 523.3, 196, 349.2, 392, 493.9], 212, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=flute, hat=.12)
