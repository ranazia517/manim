import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(bel=W["p2"][7] - .1, ned=W["p2"][-1] - .1, look=W["p3"][3] - .1, two=W["p3"][-2] - .1, tax=W["p4"][-2] - .1, early=W["p5"][-4] - .5, move=W["p5"][-2] - .1, **{"pass": W["c1"][-2] - .1}, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


bang(.5, .5); bang(.8, .5); e.put(at["p2"] + .1, whoosh(1.2), .3); bang(B["bel"], .5); bang(B["ned"], .5)
e.put(at["c1"] - .3, creak(), .6); e.put(B["pass"], rustle(), .4); e.put(end["c1"] + .05, creak(), .3)
bang(B["look"], .4); e.put(B["two"], ding(1319), .4); e.put(B["two"] + .2, ding(1568), .4); e.put(at["c2"] - .2, creak(), .5)
for k in (0, .22, .5, .72): e.put(end["c2"] + .02 + k * .8, whoosh(.14), .3)
e.put(at["p4"] + .5, creak(), .6); magic(B["tax"], .4); e.put(end["c3"] + .02, thump(80, .35), .8); bang(B["early"], .5); e.put(B["move"], whoosh(.5), .5); e.put(B["move"] + .5, clink() if "clink" in globals() else ding(1760), .4)
e.put(end["c4"] + .1, tuba(82, .5), .3)
for i in range(5): e.put(B["last"] + 1.05 + i * .7, thump(120, .12), .6)
e.finish([174.6, 440, 523.3, 698.5, 174.6, 440, 523.3, 698.5, 233.1, 466.2, 587.3, 698.5, 130.8, 392, 523.3, 659.3], 236, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.14)
