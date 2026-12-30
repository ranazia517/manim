import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(dish=W["p2"][-1] - .1, ten=W["p3"][0] - .1, homes=W["p4"][0] - .1, two=W["p4"][2] - .1, stop=W["p5"][3] - .1, stay=W["p5"][4] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


e.put(.7, whoosh(.25), .4); bang(.8, .6); e.put(.95, crowd(1.0, .5), .3)
e.put(B["dish"] - .1, whoosh(.25), .4); bang(B["dish"], .7); e.put(at["c1"] - .3, creak(), .5); e.put(end["c1"] + .05, squeak(300), .2)
bang(B["ten"], .6); magic(B["ten"] + .2, .4); e.put(at["c2"] - .1, motor(1.6), .3); e.put(end["c2"] - .2, horn(), .25)
bang(B["homes"], .5); e.put(B["two"], ding(1319), .4); e.put(B["two"] + .5, ding(1568), .4); e.put(at["c3"] - .2, creak(), .5); e.put(end["c3"] + .1, tuba(82, .5), .3)
e.put(B["stop"], click(), .7); e.put(B["stop"] + .05, noise(.5), .1); bang(B["stay"], .6); magic(B["stay"], .3); e.put(end["c4"] + .1, vibes(262, .5), .3)
e.put(B["last"] + 1.6, creak(), .4); e.put(B["last"] + 2.5, whoosh(.25), .4); bang(B["last"] + 2.65, .7); magic(B["last"] + 2.8, .5)
e.finish([196, 392, 493.9, 587.3, 196, 392, 493.9, 587.3, 261.6, 523.3, 659.3, 784, 196, 493.9, 587.3, 784, 146.8, 440, 587.3, 740, 196, 392, 493.9, 587.3], 240, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.14)
