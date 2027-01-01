import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.12, f1=.25, a2=.35, f2=.25, a3=.5, g1=.35, a4=.3, g2=.25, a5=.6, g3=.2, a6=.7, g4=.3, a7=1.35, g5=.25, a8=.75, g6=.3, a9=.8, g7=2.1, a10=.45), tail=3.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(heads=W["f1"][2] - .05, scatter=at["g2"] - .05, jam=end["g4"] + .15, crash=W["g6"][2] + .05, chew=end["a9"] + .25, medal=W["g7"][8], stamp=W["a10"][3] + .05, bite=W["a10"][3] + 2.1); B = e.EV
for k in range(9): e.put(B["heads"] + k * .11, pop(300 + 45 * k), .32)
for i in ("a3", "a4", "a6"): e.put(at[i] - .12, rustle(), .4)
for k in range(4): e.put(W["g1"][2] + k * .1, tick(), .5)
for k in range(5): e.put(W["g1"][5] + k * .08, thump(150, .15), .35)
for k in range(26): e.put(B["scatter"] + k * .06, thump(110 + 60 * rng.random(), .1), .3)
for k in range(16): e.put(at["g3"] + .5 + k * .17, thump(75, .2), .16 + .012 * k)
for k in range(3): e.put(B["jam"] + k * .24, click(), .8)
e.put(B["jam"] + .85, emu_boom(), .7)
e.put(at["g5"] - .1, motor(B["crash"] - at["g5"] + .1), .55); e.put(B["crash"], crunch(), .7); e.put(B["crash"] + .05, thump(70, .5), .7); e.put(end["g6"] + .2, emu_boom(), .5)
for k in range(6): e.put(B["chew"] + .2 + k * .26, munch(), .6)
e.put(B["medal"], ding(1500), .6); e.put(B["stamp"], thump(95, .35), .9)
for k in range(4): e.put(B["bite"] + .1 + k * .24, munch(), .6)
c, d, f, g, a, C, D = 523.3, 587.3, 698.5, 784, 880, 1046.5, 1174.7
# A made-up whistled march.
e.finish([c, 0, f, f, g, a, f, 0, g, 0, a, g, f, d, c, 0, c, 0, f, f, a, C, a, 0, g, a, g, d, f, 0, f, 0], 232, [(B["jam"] - .2, at["a7"] - .1), (B["chew"] - .2, at["g7"] - .15), (end["a3"] - .9, at["g1"] - .1)], sound=lambda x: flute(x) * .8, hat=.13)
