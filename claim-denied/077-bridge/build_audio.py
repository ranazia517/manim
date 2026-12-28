import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.45, w1=.5, a2=.75, c2=.4, w2=.4, a3=.5, w3=.5, c3=.4, w4=.5, a4=.9, c4=.5, a5=2.7, w5=1.35, c5=.35), tail=4.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gap=W["c1"][4] - .1, step=W["w1"][3] - .1, north=W["c2"][-2], med=W["w2"][-1], diff=W["w3"][0], plus=W["c3"][-1] - .1, minus=W["w4"][1] - .05, twice=W["a4"][4], dig=end["c4"] - .1, fit=end["c4"] + 1.1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .55, last=end["c5"] + .1); B = e.EV
e.put(.02, pop(480), .5); e.put(B["gap"] - .3, creak(.4), .4); e.put(B["gap"], thump(90, .35), .9)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(B["step"], slide(.5), .4); e.put(B["step"] + .5, thump(130, .2), .6)
e.put(at["c2"] - .15, splash(.8), .45); e.put(at["c2"] + .1, whoosh(1), .25); e.put(B["north"], ding(880), .3); e.put(end["c2"] - .05, gull(), .3)
e.put(at["w2"] - .15, splash(.5), .3); e.put(B["med"], ding(1175), .3)
e.put(B["diff"], click(), .6); e.put(B["diff"] + .12, click(), .5)
e.put(B["plus"], pop(700), .6); e.put(B["plus"] + .08, ding(1319), .3)
e.put(B["minus"], rustle(.3), .5); e.put(B["minus"] + .1, thump(100, .25), .8); e.put(end["w4"] + .1, brass(147, .5), .4)
e.put(B["twice"], thump(80, .3), .5)
e.put(B["dig"], motor(1.25), .45); e.put(B["dig"] + .1, creak(1), .4); e.put(B["fit"], thump(80, .4), 1); e.put(B["fit"] + .1, ding(1568), .4); e.put(B["fit"] + .45, horn(440, .3), .35); e.put(B["fit"] + .5, crowd(1, .6), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(at["w5"] - .3, splash(.6), .4); e.put(at["w5"] + .4, creak(.3), .2)
e.put(B["last"] + .25, creak(.4), .4); e.put(B["last"] + .7, thump(120, .2), .7); e.put(B["last"] + .75, splash(.8), .6); e.put(B["last"] + 1.5, gull(), .3); e.put(B["last"] + 1.75, rustle(), .4)
def play(x): return tuba(x) * .7 if x < 200 else vibes(x, .5)
# A cheerful builders' march.
e.finish([130.8, 523.3, 659.3, 523.3, 98, 493.9, 587.3, 784, 110, 523.3, 659.3, 880, 98, 587.3, 698.5, 493.9], 196, [(B["gap"] - .2, B["gap"] + .5), (end["w4"] - .1, at["a4"] - .1), (B["fit"] - .1, B["fit"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (B["last"], B["last"] + 1.4)], sound=play, hat=.12)
