import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, k1=.35, a1=.4, k2=.3, m2=.45, a2=.45, m3=.35, a3=.5, k3=.4, n1=.55, m4=.5, n2=.45, m5=.5, n3=.8, a4=.45, k4=.4, a5=.6, m6=.95, k5=.45), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(open=W["m1"][5], doors=W["k1"][-2], more=at["k2"] + .05, slide=W["m2"][-1] - .1, mag=at["m3"] + .05, lit=W["m3"][2], puff=at["a3"] + .2, h1=W["n1"][-1], shake=at["m4"] + .05, h2=W["n2"][1], h3=W["n2"][3], sweep=at["m5"] + .1, stamp=W["a5"][-2] - .05, last=end["k5"] + .12); B = e.EV
def gears(t, n, g=.3):
    for i in range(n): e.put(t + i * .11, tick() if i % 2 else click(), g)
gears(0, 9, .35); e.put(B["open"] - .05, creak(.35), .5); e.put(B["open"] + .1, pop(620), .5)
e.put(at["k1"] - .1, thump(150, .2), .6); e.put(B["doors"], creak(.3), .4); gears(B["doors"] + .1, 7, .4)
e.put(at["a1"] - .1, tick(), .4); e.put(B["more"], creak(.25), .4); gears(B["more"] + .1, 8, .4)
e.put(B["slide"], slide(.4), .6); e.put(B["slide"] + .4, thump(170, .15), .5); e.put(at["a2"] - .1, tick(), .4)
for i in range(4): e.put(B["mag"] + i * .1, click(), .55)
e.put(B["lit"], sizzle(.4), .3); e.put(B["lit"] + .05, shimmer(), .3)
e.put(B["puff"], whoosh(.6), .25); e.put(B["puff"] + .5, whoosh(.6), .22); gears(at["k3"] - .05, 9, .35)
for i, f in enumerate((523, 659, 784)): e.put(at["n1"] - .42 + i * .1, brass(f, .12), .22)
e.put(B["h1"], thump(260, .1), .8); e.put(B["shake"], creak(.2), .4); e.put(B["shake"] + .3, creak(.2), .4); e.put(end["m4"] + .05, thump(260, .1), .7)
for k in ("h2", "h3"): e.put(B[k], thump(260, .1), .8); e.put(B[k] + .05, squeak(), .25)
e.put(B["sweep"], whoosh(.35), .8)
for i in range(16): e.put(B["sweep"] + .15 + i * .045, thump(300 + 40 * (i * 5 % 7), .06), .5)
e.put(at["n3"] - .1, pop(420), .4); e.put(at["a4"] - .1, tick(), .4); e.put(at["k4"] - .05, ding(1175), .4)
for i in range(8): e.put(at["k4"] + i * .1, rustle(), .16)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["m6"] - .35, thump(210, .1), .6); e.put(at["m6"] - .2, thump(210, .1), .6); e.put(at["m6"] - .02, creak(.4), .4)
e.put(B["last"] + .05, thump(110, .25), .9); gears(B["last"] + .3, 12, .3)
def play(x): return tuba(x, .15) * .7 if x < 200 else harpsi(x, .15) * .8
C, D, E_, F, G, A, B_, C2, D2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5, 1174.7
# A clockwork minuet, made up.
e.finish([130.8, G, E_, G, C2, G, 98, F, D, F, B_, G, 110, E_, C, E_, A, E_, 87.3, A, F, A, C2, A, 98, D2, B_, G, F, D, 130.8, C, E_, C, G, 0], 250, [(B["stamp"] - .2, B["stamp"] + .8), (B["sweep"] - .1, B["sweep"] + .9)], sound=play, hat=.1)
