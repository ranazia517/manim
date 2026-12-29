import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.1, a1=.6, f2=.5, t1=.7, a2=.8, f3=.5, a3=.7, f4=.5, t2=.8, a4=.8, f5=.5, t3=.8, a5=1.8, t4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(stuck=W["f1"][-1] - .1, sta=W["f2"][-1] - .1, new=W["f3"][-2] - .1, num=W["f4"][0] - .05, breath=W["t2"][-2] - .1, saw=W["f5"][0] - .1, fit=end["f5"] + .2, salad=W["t3"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, horn(392, .5), .22); e.put(.05, motor(1.6), .25); e.put(B["stuck"], crunch(), .8); e.put(B["stuck"], squeak(900), .35); e.put(B["stuck"] + .15, thump(70, .4), .8)
e.put(B["sta"], pop(260), .5); e.put(B["sta"] + .1, creak(.4), .3)
e.put(at["t1"] - .3, horn(196, .3), .25); e.put(end["t1"], creak(.3), .25)
e.put(B["new"], ding(1319), .4); e.put(end["f3"] + .05, squeak(500), .3)
for k in range(7): e.put(B["num"] + k * .2, pop(420 + 40 * k), .35)
e.put(B["breath"], whoosh(.8), .5); e.put(end["t2"] + .25, pop(180), .6)
for k in range(5): e.put(B["saw"] + k * .24, noise(.16) * .5, .4)
e.put(B["fit"], ding(1047), .4); e.put(B["fit"], thump(80, .3), .5)
e.put(B["salad"], munch(), .6); e.put(end["t3"] + .1, munch(), .6)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
e.put(B["last"] + .5, motor(1.6), .3); e.put(B["last"] + 1.0, horn(262, .5), .3); e.put(B["last"] + 2.0, crunch(), .9); e.put(B["last"] + 2.05, thump(60, .5), .9); e.put(B["last"] + 2.6, rustle(), .3); e.put(B["last"] + 3.6, horn(196, .25), .25); e.put(B["last"] + 4.0, creak(.4), .3)
# Clickety-clack, slightly too wide for the bar.
e.finish([87.3, 349.2, 87.3, 440, 87.3, 523.3, 98, 392, 98, 466.2, 98, 587.3, 110, 440, 110, 523.3, 110, 659.3, 130.8, 392, 130.8, 523.3, 130.8, 466.2], 268, [(at["t1"] - .3, end["t1"] + .3), (at["t2"] - .3, end["t2"] + .5), (at["t3"] - .3, end["t3"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .5)], sound=pizz, hat=.16)
