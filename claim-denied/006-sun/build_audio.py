import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.12, a1=.25, d2=.2, a2=.7, b1=.25, a3=.35, s1=.55, s2=.35, b2=.4, a4=.35, d3=.3, a5=.8, d4=.25, b3=1.15, s3=.35, a6=1.4, b4=.35, a7=.7, s4=1.0), tail=3.0)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(beam=W["d2"][3] - .1, mirror=W["s2"][8] - .05, egg=at["d3"] + .3, wheel=end["d4"] + .12, move=end["s3"] - .1, net=W["b4"][4] + .1, stamp=end["a7"] + .3); B = e.EV
for k in range(3): e.put(.35 + k * .42, drip(), .5)
e.put(.1, sizzle(1.2), .4)
for w in (B["beam"], B["mirror"]): e.put(w, shimmer(1.2), .7); e.put(w, sizzle(1.1), .5)
for i in ("a2", "a4", "b3"): e.put(at[i] - .14, rustle(), .45)
e.put(at["s1"] - .3, shimmer(1.4), .5); e.put(at["b2"] - .05, thump(110, .25), .35); e.put(W["b2"][8], ding(1900), .35)
e.put(B["egg"], pop(300), .6); e.put(B["egg"] + .05, sizzle(end["a5"] - B["egg"]), .8)
e.put(B["wheel"], creak(.3), .5); e.put(B["wheel"] + .28, thump(90, .4), .7); e.put(B["wheel"] + .3, crunch(), .3)
for k in range(3): e.put(B["move"] + k * .4, whoosh(.4), .55); e.put(B["move"] + k * .4 + .3, squeak(900 + 200 * k), .2)
e.put(W["b4"][1], ding(1200), .5); e.put(B["net"], whoosh(.7), .7); e.put(B["net"] + .45, flap(), .7)
e.put(B["stamp"], thump(95, .35), .9); e.put(at["s4"] - .25, shimmer(1.2), .5)
c, d, e4, f, g, a, b, C, D, E5 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5, 1174.7, 1318.5
# A made-up sunny marimba tune.
e.finish([g, 0, C, e4, 0, g, a, 0, f, 0, a, C, 0, D, C, 0, g, 0, E5, C, 0, a, g, e4, f, g, 0, e4, d, 0, c, 0], 252, [(at["s1"] - .4, at["s1"] + .1), (B["egg"] + .2, at["a5"] - .1), (B["wheel"], at["b3"] - .2), (B["net"] + .6, at["a7"] - .1)], sound=marimba, hat=.09)
