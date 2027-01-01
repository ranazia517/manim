import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.12, g1=.25, a2=.35, g2=.5, a3=.2, g3=.15, a4=.15, g4=.25, a5=.15, g5=.12, a6=.2, g6=.35, a7=3.3, g7=.15, a8=.45, g8=.5, a9=1.0))
at, end = e.at, e.end
D = end["g6"] + .1                                    # the door
e.EV = dict(door=D, swarm=D + .6, hangar=D + 2.25, car=at["g7"] + 1.0, stamp=at["a9"] + .1)
B = e.EV
e.put(0, whoosh(.8), .5)
for i in ("a3", "g3", "a4", "g4", "g5", "g6", "a8"): e.put(at[i] - .16, rustle(), .5)
for k in range(5): e.put(at["a2"] + .1 + k * .5, tick(), .5)
for k in range(3): e.put(at["a3"] + k * .4, tick(), .5)
e.put(at["g2"] - .35, squeak(), .5); e.put(at["a3"] + .1, squeak(3500), .4)
for k in range(14): e.put(at["g5"] + .2 + k * .12, flap(), .3); e.put(at["g5"] + .2 + k * .12, squeak(2800 + 90 * k), .12)
for k in range(8): e.put(at["g5"] + 2.3 + k * .13, pop(500 + 40 * k), .2)
e.put(D, creak(.6), 1)
for k in range(34): w = B["swarm"] + rng.random() * 1.6; e.put(w, flap(), .4); e.put(w, squeak(2600 + 1300 * rng.random()), .13)
for k in range(8): e.put(B["swarm"] + .1 + k * (.24 - .012 * k), tick(), .8)
e.put(B["hangar"], boom(), .7); e.put(B["hangar"] + .1, whoosh(1.4), .8)
e.put(B["car"], thump(60, .8), .8); e.put(B["car"], whoosh(1.2), .9)
e.put(end["a8"] + .12, squeak(3300), .4); e.put(end["g8"] + .25, tick(), .8); e.put(end["g8"] + .5, tick(), .8); e.put(end["g8"] + .75, tick(), .8)
e.put(B["stamp"], thump(95, .35), .85)
# A small, stubborn military march in place of the pilot's tiptoe bass.
A, C, D4, E4, F, G = 220, 261.6, 293.7, 329.6, 349.2, 196
e.finish([110, 0, A, A, 110, 0, C, 0, 98, 0, G, G, 98, 0, 246.9, 0, 110, 0, A, C, 110, 0, E4, 0, 87.3, 0, F, 0, 82.4, E4, D4, 0], 208,
         [(D - .1, at["a7"] - .1), (end["g8"], B["stamp"] + .25)], sound=lambda f: brass(f, .22) * .5, hat=.16)
