import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(n1=.1, a1=.6, n2=.5, g1=.8, a2=.8, n3=.5, g2=.8, a3=.8, n4=.5, g3=.8, a4=.8, n5=.5, g4=.8, a5=1.8, g5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(seven=W["n1"][-2] - .1, arrive=W["n2"][-1] - .1, snow=W["n3"][0] - .05, trees=W["n3"][1] - .05, tun=W["n3"][-1] - .3, mil=W["n4"][0] - .1, ship=W["n5"][1] - .1, days=W["n5"][-2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def clack(t, n=4, g=.3):
    for k in range(n): e.put(t + k * .3, thump(150, .06), g); e.put(t + k * .3 + .09, thump(130, .06), g)
clack(.02, 5); e.put(.05, horn(440, .35), .3); e.put(B["seven"], ding(1319), .4)
e.put(B["arrive"] - .3, slide(.3), .2); e.put(B["arrive"], ding(988), .4)
clack(at["g1"] - .4, 6, .16); e.put(end["g1"] + .05, squeak(420), .3)
for k in ("snow", "trees"): e.put(B[k], pop(400), .5)
e.put(B["tun"], whoosh(.6), .7); clack(at["g2"] - .4, 6, .2)
e.put(B["mil"], crowd(1.0, .5), .6); e.put(end["g3"] + .1, tick(), .5); e.put(end["g3"] + .3, tick(), .5)
e.put(B["ship"], horn(110, .7), .6); e.put(B["days"], ding(1319), .4)
for k in range(3): e.put(end["g4"] + .02 + k * .16, munch(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, horn(440, .3), .25)
clack(at["g5"] - .5, 14, .12); clack(B["last"] + .3, 14, .2); e.put(B["last"] + 1.5, whoosh(.5), .7); e.put(B["last"] + 2.8, whoosh(.4), .4); e.put(B["last"] + 3.4, squeak(420), .3); e.put(B["last"] + 3.6, horn(440, .3), .2)
e.finish([130.8, 392, 523.3, 659.3, 98, 392, 493.9, 587.3, 110, 440, 523.3, 659.3, 87.3, 440, 523.3, 698.5, 130.8, 523.3, 659.3, 784, 98, 493.9, 587.3, 784], 200, [(at["g1"] - .3, end["g1"] + .3), (at["g2"] - .3, end["g2"] + .3), (at["g3"] - .2, end["g3"] + .5), (at["g4"] - .2, end["g4"] + .6), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.12)
