import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, a1=.35, m2=.35, a2=.45, f1=.35, a3=.4, m3=.3, f2=.45, m4=.2, i1=.45, a4=.45, m5=.35, j1=.5, m6=.45, f3=.55, a5=.6, m7=.9), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(c1=W["m3"][1] - .05, c2=W["m3"][3] - .05, c3=W["m3"][5] - .05, share=W["i1"][4], gavel=end["j1"] + .05, give=W["f3"][6], stamp=W["a5"][-1] - .05, last=end["m7"] + .12); B = e.EV
def snap(t, g=.8): e.put(t, click(), g); e.put(t + .07, tick(), g); e.put(t + .02, whoosh(.18), .3 * g)
snap(.0, .5); e.put(at["a1"] - .1, tick(), .4); e.put(at["m2"] - .1, ding(1175), .3)
for i in range(5): e.put(at["f1"] + .3 + i * .42, flute(1400 + 200 * (i % 3), .1), .16)
for k in ("c1", "c2", "c3"): snap(B[k], .9)
e.put(at["f2"] - .1, thump(140, .2), .5); e.put(at["m4"] - .08, thump(180, .2), .5)
e.put(at["i1"] - .15, beep(), .3)
for i in range(8): e.put(B["share"] + i * .14, pop(420 + 60 * i), .45)
e.put(at["m5"] - .1, creak(.3), .3)
for i in range(3): e.put(at["j1"] - .3 + i * .13, thump(230, .1), .8)
e.put(B["gavel"], thump(230, .15), .9); e.put(at["m6"] - .1, squeak(), .4)
e.put(B["give"], slide(.3), .4)
for i in range(4): e.put(B["give"] + .2 + i * .12, ding(1300 + 90 * i), .22)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
for i in range(4): e.put(at["m7"] - .5 + i * .14, patter(.1), .6)
snap(B["last"], 1.1); e.put(B["last"] + .05, shimmer(), .3)
def play(x): return tuba(x, .16) * .7 if x < 200 else marimba(x, .16) * .8
C, D, E_, G, A, C2 = 523.3, 587.3, 659.3, 784, 880, 1046.5
# A bouncy jungle tune, made up.
e.finish([130.8, G, A, 130.8, C2, A, G, E_, 110, E_, G, 110, A, G, E_, D, 146.8, A, 0, 146.8, D, E_, G, A, 98, G, D, 98, E_, D, C, 0], 262, [(B["stamp"] - .2, B["stamp"] + .8), (B["gavel"] - .1, B["gavel"] + .4)], sound=play, hat=.12)
