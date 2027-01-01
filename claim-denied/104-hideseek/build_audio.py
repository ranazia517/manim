import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, a1=.6, m2=.5, x1=.9, a2=.8, m3=.5, x2=.9, a3=.8, m4=.5, x3=.9, a4=.8, m5=.5, x4=.8, a5=1.8, x5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(hide=W["m1"][-4] - .1, seek=W["m2"][-3] - .1, big=W["m3"][-1] - .1, num=W["m4"][0] - .05, lamp=W["x3"][-1] - .1, no=W["m5"][2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, crowd(end["m1"], .5), .3)
for k in range(8): e.put(.1 + k * .2, feet(.12), .4)
e.put(B["hide"], creak(.4), .35); e.put(B["seek"], pop(520), .5); e.put(B["seek"] + .2, pop(420), .4)
e.put(at["x1"] - .4, creak(.5), .4); e.put(end["x1"] + .1, creak(.3), .35); e.put(end["x1"] + .35, thump(110, .15), .5)
e.put(at["m3"], ding(784), .3); e.put(B["big"], crowd(.8, .8), .35)
e.put(at["x2"] - .35, squeak(500), .3); e.put(end["x2"] + .1, munch(), .4)
for k in range(6): e.put(B["num"] + k * .2, pop(360 + 50 * k), .35)
e.put(at["x3"] - .3, click(), .8); e.put(B["lamp"], ding(1568), .3); e.put(end["x3"] + .25, click(), .8)
e.put(B["no"], thump(90, .3), .8); e.put(B["no"] + .05, horn(196, .4), .2)
e.put(at["x4"] - .3, rustle(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
for i, x in enumerate([.6, 1.1, 1.6, 2.1, 2.6]): e.put(B["last"] + x, creak(.25), .3); e.put(B["last"] + x + .05, pop(400 + 80 * i), .35)
e.put(B["last"] + 3.5, squeak(700), .3); e.put(B["last"] + 4.0, ding(1319), .3)
# Tiptoe, tiptoe, stop.
e.finish([98, 392, 466.2, 587.3, 554.4, 466.2, 110, 440, 523.3, 659.3, 622.3, 523.3, 116.5, 466.2, 587.3, 698.5, 659.3, 587.3, 73.4, 370, 440, 523.3, 493.9, 440], 250, [(at["x1"] - .4, end["x1"] + .5), (at["x2"] - .3, end["x2"] + .4), (at["x3"] - .3, end["x3"] + .4), (at["x4"] - .3, end["x4"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.15)
