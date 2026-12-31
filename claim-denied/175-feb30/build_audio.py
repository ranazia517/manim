import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(yr=W["p2"][3]-.05, slow=W["p2"][-1]-.05, skip=W["p3"][3]-.05, war=W["p3"][12]-.05, forgot=W["p3"][-1]-.05, nobody=W["p4"][0]-.05, one=W["p4"][7]-.05, tend=W["p4"][-6]-.05, gave=W["p5"][1]-.05, more=W["p5"][-4]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


e.put(.1, rustle(), .5); e.put(.9, slide(.5), .3); e.put(B["yr"], ding(1320), .35); e.put(B["slow"] - 1, creak(1.4), .3); e.put(at["c1"] - .2, rustle(), .4); [e.put(B["skip"] + i * .35, snip(), .5) for i in range(3)]; e.put(B["war"], boom(), .5); e.put(B["war"] + .9, boom(), .3)
e.put(B["forgot"], pop(300), .5); e.put(at["c2"] - .2, slide(.4), .2); bang(B["one"], .4); bang(B["tend"], .5); [e.put(at["c3"] + i * .3, tick(), .5) for i in range(5)]; bang(B["gave"], .4); e.put(B["more"], thump(160, .2), .8); e.put(B["more"], rustle(), .5); magic(B["more"] + .1, .4); e.put(at["c4"] - .1, crowd(2), .3)
[e.put(B["last"] + 1.2 + i * .7, pop(500 + 90 * i), .5) for i in range(4)]
e.finish([220, 277.2, 329.6, 440, 185, 220, 277.2, 370, 146.8, 185, 220, 293.7, 164.8, 207.7, 246.9, 329.6], 256, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.1)
