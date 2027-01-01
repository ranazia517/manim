import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.12, k1=.3, a2=.4, k2=.3, a3=.25, k3=.15, a4=.15, k4=.2, a5=.7, k5=.15, a6=.5, k6=.25, a7=.75, k7=.35, k8=.3, a8=1.2, k9=.25, a9=.2, k10=.7, a10=.9))
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(slide=W["k6"][3], rush=end["k8"] - .5, banner=at["k10"] + .1, stamp=at["a10"] + .15); B = e.EV
for i in ("a3", "a4", "k4", "a5", "a6", "k6", "k8", "a8", "a9"): e.put(at[i] - .16, rustle(), .5)
e.put(at["k1"] - .15, thump(120, .25), .4); e.put(at["k3"], ding(1500), .4)
for k in range(6): e.put(at["k4"] + k * .09, pop(420 + 50 * k), .3)
for k in range(24): e.put(W["k4"][2] + k * .055, pop(400 + 30 * (k % 12)), .2)
e.put(at["k5"], pour(end["k5"] - at["k5"] + .4), .8)
e.put(B["slide"], slide(.7), .9); e.put(B["slide"] + .05, crowd(1.4), .5); e.put(end["a7"] + .1, tick(), .5)
e.put(at["k8"], crowd(end["k8"] - at["k8"] + 1.1), .45); e.put(B["rush"], crowd(1.5), .9)
for k in range(24): e.put(B["rush"] + k * .06, thump(90 + 20 * rng.random(), .2), .16)
e.put(at["k9"] - .1, thump(80, .4), .6); e.put(B["banner"], thump(100, .3), .6); e.put(B["stamp"], thump(95, .35), .85)
c, d, e4, f, g, a, b, C = 261.6, 293.7, 329.6, 349.2, 392, 440, 493.9, 523.3
# A made-up ballpark organ waltz.
e.finish([c, g, e4, d, g, f, e4, C, g, d, b, g, a, C, f, d, b, g, c, g, C, b, a, g], 176, [(B["slide"] - .05, at["k7"] - .1), (end["k10"], B["stamp"] + .25)], sound=lambda x: organ(x, .22) * .55, hat=.05)
