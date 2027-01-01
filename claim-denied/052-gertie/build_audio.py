import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.1, a1=.4, f2=.35, w1=.45, f3=.5, b1=.5, a2=.55, f4=.35, a3=.45, f5=.4, a4=1.5, b2=.45, f6=.5, a5=.4, a6=1.05, f7=.95), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cash=W["f1"][-1], lemon=W["w1"][4], safe=W["b1"][5], wave=at["a3"] + .1, crash=end["f5"] + .3, two=W["a4"][2], sign=W["b2"][1], years=W["a5"][3], bars=end["a5"] + .1, stamp=W["a6"][-2] - .05, last=end["f7"] + .12); B = e.EV
def ring(t):
    for i in range(7): e.put(t + i * .045, ding(1568 if i % 2 else 1318), .2)
def wind(t, d, g): e.put(t, lp(noise(d), 700) * np.sin(np.pi * np.linspace(0, 1, int(d * SR)))[:len(noise(d))], g)
import numpy as np
e.put(B["cash"], ding(1318), .4); e.put(B["cash"] + .06, shimmer(), .3); e.put(0, splash(), .16)
ring(at["a1"] - .34); e.put(at["f2"] - .1, pop(500), .35)
for i in range(4): e.put(at["w1"] - .3 + i * .8, creak(.6), .4)
e.put(B["lemon"], crunch(), .45); e.put(B["lemon"] + .2, squeak(), .3)
for i in range(5): e.put(at["f3"] - .3 + i * .26, creak(.22), .3); e.put(at["f3"] - .3 + i * .26, pop(400 + 80 * (i % 2)), .3)
e.put(at["b1"] - .2, thump(130, .25), .6); e.put(B["safe"], ding(1175), .4)
for k, d, g in (("a2", 2.2, .5), ("a3", 2.4, .7), ("f5", 3.2, .8)):
    try: wind(at[k] - .2, d, g)
    except Exception as x: print("wind", x)
ring(at["a2"] - .4); e.put(at["a2"] + .3, whistle(1.1), .14); e.put(B["wave"], creak(.9), .5); e.put(B["wave"] + .7, creak(.9), .5)
e.put(at["f5"] + .2, creak(.8), .5)
for i in range(4): e.put(B["crash"] - .15 + i * .09, pluck(180 - 25 * i), .5)
e.put(B["crash"], thump(60, .5), 1.); e.put(B["crash"] + .06, crunch(), .8); e.put(B["crash"] + .5, splash(), .9); e.put(B["crash"] + .85, splash(), .5)
e.put(B["two"], tick(), .4); e.put(at["b2"] - .1, feet(.6) if False else patter(.6), .6); e.put(B["sign"] + .1, squeak(), .4); e.put(B["sign"] + .45, whoosh(.3), .5); e.put(B["sign"] + .8, thump(110, .3), .7)
e.put(at["f6"] - .1, splash(), .2); ring(at["a5"] - .34)
for i in range(3): e.put(B["years"] + i * .11, thump(230, .1), .75)
for i in range(6): e.put(B["bars"] + i * .05, ding(300 + 10 * i), .16)
e.put(B["bars"] + .05, thump(90, .3), .8)
e.put(at["a6"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .2, whoosh(.5), .4)
e.put(at["f7"] - .4, creak(.35), .4); e.put(B["last"] + .25, creak(.6), .45); e.put(B["last"] + .8, thump(150, .2), .5); e.put(B["last"] + 1.0, pop(400), .4)
def play(x): return tuba(x, .16) * .7 if x < 200 else marimba(x, .16) * .85
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A breezy holiday tune, made up.
e.finish([130.8, G, E_, G, 110, A, G, E_, 87.3, F, A, C2, 98, B_, G, 0, 130.8, C2, G, E_, 110, C, E_, A, 146.8, F, D, F, 98, D, G, 0], 232, [(B["stamp"] - .2, B["stamp"] + .8), (B["crash"] - .5, B["crash"] + 1.5)], sound=play, hat=.13)
