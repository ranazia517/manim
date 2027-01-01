import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.12, c1=.3, a2=.3, c2=.45, c3=.3, s1=.6, a3=.25, s2=.2, a4=.75, s3=.3, a5=.45, s4=.45, s5=.45, b1=.6, a6=.3, b2=.65, m1=.75, a7=.35, m2=1.0, a8=.9))
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(run=W["s2"][4], tip=W["s3"][4], look=end["a7"] + .15, stamp=W["a8"][3] + .1); B = e.EV
for i in ("s1", "b1", "m1"): e.put(at[i] - .55, whoosh(.6), .5)
e.put(end["c1"] + .05, flap(), .5); e.put(at["a1"], gull(), .25); e.put(end["c2"] + .05, gull(), .2)
for i in ("c3", "s5"): e.put(W[i][0], pop(500), .5)
e.put(B["run"], feet(end["a4"] - B["run"] + .2, 16), .5)
for k in range(4): e.put(B["run"] + k * .75, creak(.6), .3 + .08 * k)
e.put(B["tip"] - .1, creak(1.0), .7); e.put(B["tip"] + .25, splash(), .7)
e.put(at["s4"] - .1, rustle(), .5); e.put(end["b2"] + .15, ding(700), .35); e.put(at["m1"] - .1, thump(90, .3), .4)
for k in range(3): e.put(B["look"] + .12 * k, squeak(1500 + 200 * k), .16)
e.put(B["stamp"], thump(95, .35), .9)
d, f, g, a, bb, c, cs, D, E4 = 293.7, 349.2, 392, 440, 466.2, 523.3, 554.4, 587.3, 659.3
# A made-up court minuet for harpsichord.
e.finish([D, a, f, a, D, f * 2, E4, cs, a, cs, E4, a, bb, g, d, g, bb, D, a, f, d, a, cs, 0], 208, [(end["a7"] + .1, at["m2"] - .05), (end["a5"], at["s4"]), (end["a8"], B["stamp"] + .4)], sound=lambda x: harpsi(x) * .8, hat=.02)
