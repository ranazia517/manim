import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.1, a1=.6, k2=.5, a2=.8, k3=.5, a3=.7, p1=.5, a4=.8, p2=.5, k4=.9, a5=1.8, p3=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(pipe=W["k1"][4] - .1, big=W["k2"][5] - .1, canal=W["k3"][-1] - .15, life=W["p1"][-1] - .15, ever=W["p2"][-1] - .1, tap=W["k4"][4] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def glug(n=5): return np.concatenate([gulp() for _ in range(n)])
e.put(.02, glug(6), .4); e.put(B["pipe"], thump(140, .25), .8); e.put(B["pipe"] + .05, pour(1), .3)
e.put(at["k2"] - .2, motor(1.3), .35); e.put(B["big"], crunch(), .6); e.put(B["big"] + .05, horn(294, .4), .3); e.put(B["big"] + .5, horn(294, .4), .3)
e.put(at["k3"] - .2, slide(1), .3); e.put(B["canal"], splash(.7), .5); e.put(B["canal"] + .2, glug(4), .4)
e.put(at["p1"] - .2, pop(520), .4); e.put(B["life"], ding(1319), .35); e.put(B["life"] + .12, ding(1760), .3); e.put(end["p1"], crowd(.9, 1), .3)
for k in range(9): e.put(at["p2"] + .1 + k * .17, pop(420 + 40 * k), .35)
e.put(B["ever"], shimmer(.8), .4)
for k in range(5): e.put(B["tap"] - .1 + k * .16, squeak(500 + 60 * k), .15)
e.put(B["tap"] + .5, crowd(1, 1), .35); e.put(end["k4"] - .1, drip(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], pop(560), .3)
e.put(B["last"] + .5, creak(.5), .3); e.put(B["last"] + 1.0, squeak(520), .2); e.put(B["last"] + 1.15, pour(3.4), .5); e.put(B["last"] + 1.5, rustle(), .35); e.put(B["last"] + 3.2, splat(), .4); e.put(B["last"] + 3.4, splash(1), .35); e.put(B["last"] + 4.3, gulp(), .7)
# An oompah tune for a pipe with a purpose.
e.finish([98, 392, 293.7, 392, 73.4, 392, 293.7, 392, 110, 440, 329.6, 440, 73.4, 370, 293.7, 440, 98, 493.9, 392, 587.3, 73.4, 440, 370, 293.7], 250, [(at["k4"] - .2, end["k4"] + .2), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=brass, hat=.12)
