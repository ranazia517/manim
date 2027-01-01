import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(proof=W["p2"][3]-.05, swim=W["p2"][-6]-.1, deep=W["p3"][1]-.05, dive=W["p3"][-1]-.05, ink=W["p4"][1]-.05, press=W["p4"][3]-.05, num=W["p5"][2]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def bubs(t, n=5, g=.3): [e.put(t + i * .11, drip(), g) for i in range(n)]
e.put(.05, splash(), .5); bubs(.6); bang(.8, .4); bubs(at["p2"] + .1, 3); e.put(B["proof"], pop(), .6); e.put(B["swim"], splash(), .5); bubs(B["swim"] + .3)
bubs(end["c1"], 3); e.put(B["deep"], pop(), .5); e.put(B["dive"] - .6, whoosh(), .25); e.put(B["dive"], splash(), .7); bubs(end["c2"], 5)
e.put(B["ink"], pop(), .4); bang(B["press"] + .1, .9); e.put(B["press"] + .1, creak(), .4); bubs(at["p5"], 6); magic(B["num"], .3); bubs(end["c4"], 2)
e.put(B["last"] + .9, whoosh(), .3); magic(B["last"] + 2.4, .35); bubs(B["last"] + 2.6, 8)
e.finish([174.6, 261.6, 349.2, 440, 220, 261.6, 329.6, 440, 146.8, 220, 293.7, 440, 130.8, 233.1, 329.6, 392], 246, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.1)
