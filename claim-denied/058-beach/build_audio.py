import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(o1=.1, a1=.6, o2=.4, a2=.35, r1=.45, a3=.4, p1=.4, a4=.35, p2=.6, p3=1.0, o3=.5, r2=.35, a5=.6, o4=.8, a6=.4), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gone=W["o1"][1], trucks=at["o2"] - .1, wake=W["r1"][-6], step=end["p2"] + .1, stamp=W["a5"][-2] - .05, hose=end["a6"] + .1, last=end["a6"] + .12); B = e.EV
def wave(d=1.4): s = T(d); return lp(noise(d), 14) * np.sin(np.pi * s / d) ** 2 * 1.6
e.put(0, wave(), .4); e.put(B["gone"], whoosh(.6), .7); e.put(B["gone"] + .25, thump(90, .3), .7); e.put(at["a1"] - .1, tick(), .4)
e.put(B["trucks"], motor(end["o2"] - B["trucks"]), .3)
for i in range(3): e.put(B["trucks"] + .2 + i * .7, horn(300 + 40 * i, .14), .22)
e.put(at["a2"] - .1, tick(), .4); e.put(at["r1"] - .2, pop(600), .5); e.put(B["wake"], thump(140, .15), .6); e.put(B["wake"] + .05, squeak(), .4)
e.put(at["a3"] - .1, tick(), .4); e.put(at["p1"] - .1, click(), .4); e.put(at["p1"] + .6, crunch(), .3); e.put(at["a4"] - .1, tick(), .4)
e.put(at["p2"] - .4, thump(80, .3), .6); e.put(at["p2"] - .38, click(), .7)
e.put(B["step"], thump(100, .25), .8); e.put(B["step"] + .02, crunch(), .4)
for i in range(3): e.put(B["step"] + .35 + i * .22, tick(), .4)
e.put(at["o3"] - .1, pop(380), .5); e.put(at["r2"] - .12, pop(620), .5); e.put(at["r2"], ding(1320), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["o4"] - .5, wave(), .4); e.put(at["a6"] - .1, tick(), .4)
e.put(B["hose"] + .1, whoosh(.4), .5); e.put(B["hose"] + .35, splash(), .5)
for i in range(7): e.put(B["hose"] + .7 + i * .23, gulp(), .6)
e.put(B["hose"] + 2.35, pop(200), .6)
def play(x): return marimba(x) * 1.0 if x > 230 else pluck(x) * 1.1
C, D, E_, F, G, A, C2, D2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 1046.5, 1174.7
# An easy island tune, made up.
e.finish([130.8, E_, G, 196, C2, G, 174.6, A, F, 196, 0, D, 130.8, G, E_, 146.8, F, A, 196, D2, G, 130.8, C, 0], 270, [(B["stamp"] - .2, B["stamp"] + .8), (at["p2"] - .4, at["o3"] - .1)], sound=play, hat=.18)
