import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.35, a1=.4, g2=.6, a2=.4, g3=.4, a3=.35, g4=.55, a4=.45, n1=.35, g5=.55, a5=.45, p1=.4, g6=.5, a6=.35, j1=.7, a7=.6, n2=1.3, p2=.4, g7=.5, m1=.5), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
w2, w4, w5 = W["g2"], W["g4"], W["g5"]
e.EV = dict(b1=end["a1"] + .05, foot=w2[3], tall=w2[-3] - .1, b2=end["a3"] + .05, bury=w4[6] - .1, year=w4[-1] - .1, copy=w5[8] - .1, tag=w5[-2] - .1, b3=at["a6"] + .1, b4=end["a6"] + .05, gavel=at["j1"] - .3, stamp=W["a7"][-1] - .05, shop=W["g7"][-2] - .15, last=end["m1"] + .2); B = e.EV
e.put(.05, ding(1046), .4); e.put(.2, ding(1318), .35)
for k in ("b1", "b2", "b3", "b4"): e.put(B[k], beep(), .5)
for i in range(4): e.put(at["g2"] + .1 + i * .28, crunch(), .3)
e.put(B["foot"], thump(110, .2), .7); e.put(B["foot"] + .15, crowd(.7), .3); e.put(B["tall"], slide(.4), .4)
for i in range(6): e.put(at["g4"] + .15 + i * .27, tick(), .6)
for i in range(4): e.put(B["bury"] + .1 + i * .35, crunch(), .35)
e.put(B["year"], pop(330), .5); e.put(at["a4"] - .14, rustle(), .3); e.put(at["a2"] - .14, rustle(), .3)
e.put(at["n1"] - .12, creak(.35), .45); e.put(at["g5"], crowd(1.5), .3); e.put(B["copy"], pop(260), .6); e.put(B["copy"] + .1, thump(90, .25), .6); e.put(B["tag"], pop(420), .5)
e.put(at["p1"] - .12, slide(.3), .4); e.put(B["gavel"], thump(200, .12), .9); e.put(B["gavel"] + .2, thump(200, .12), .9)
e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(at["n2"] - .1, creak(.3), .35)
for i in range(5): e.put(B["shop"] + i * .08, pop(420 + 60 * i), .45)
e.put(B["last"], ding(1318), .4); e.put(B["last"] + .15, ding(1046), .4)
def play(x): return tuba(x, .2) * .8 if x < 200 else vibes(x, .2) * .8
C, D, E_, F, G, A, B_ = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8
# Slow museum lift music.
e.finish([130.8, 0, E_, G, 98, 0, D, G, 110, 0, C, E_, 87.3, 0, A, F, 130.8, 0, G, E_, 98, 0, B_, G, 87.3, A, G, F, 98, D, F, 0], 200, [(at["n1"] - .2, end["n1"] + .2), (B["stamp"] - .2, end["p2"])], sound=play, hat=.05)
