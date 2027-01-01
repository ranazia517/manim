import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(late=W["p1"][3]-.05, then=W["p1"][7]-.05, free=W["p1"][-1]-.05, per=W["p2"][1]-.05, draw=W["p2"][3]-.05, meet=W["p2"][5]-.05, own=W["p2"][-4]-.05, ex=W["p3"][7]-.05, wat=W["c2"][4]-.05, one=W["p4"][0]-.05, two=W["p4"][5]-.05, mil=W["p5"][1]-.05, frog=W["p5"][5]-.05, cray=W["p5"][8]-.05, stamp=W["a5"][5] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def wood(t, n=5, d=.12, g=.45): [e.put(t + i * d, thump(150 + 30 * (i % 3), .12), g) for i in range(n)]
e.put(.1, splash(), .15); bang(B["late"], .5); wood(B["then"], 7); magic(B["free"], .4); [bang(B[k], .55) for k in ("per", "draw", "meet")]; e.put(B["own"], creak(), .2); e.put(at["c1"] - .2, munch(), .5); wood(at["p3"] + .2, 12); [e.put(B["ex"] + i * .16, pop(500 + 90 * i), .5) for i in range(3)]
e.put(at["c2"] - .2, rustle(), .4); e.put(B["wat"], splash(), .3); wood(at["p4"], 14, .14, .4); e.put(B["two"], ding(1320), .3); e.put(end["c3"], creak(), .15); [e.put(at["p5"] + i * .07, ding(1500 + 60 * i), .12) for i in range(12)]; e.put(B["frog"], gulp(), .6); e.put(B["frog"] + .3, gulp(), .5); e.put(B["cray"], click(), .6); e.put(B["cray"] + .15, click(), .5)
[e.put(at["c4"] - .3 + i * .13, munch(), .5) for i in range(3)]; [e.put(B["last"] + .5 + i * .16, feet(.2), .3) for i in range(4)]; [e.put(B["last"] + 1.1 + i * .1, munch(), .6) for i in range(4)]; bang(B["last"] + 1.75, .8); e.put(B["last"] + 1.9, patter(1), .4)
e.finish([146.8, 220, 293.7, 370, 146.8, 220, 293.7, 370, 196, 246.9, 293.7, 392, 220, 277.2, 329.6, 440], 252, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.12)
