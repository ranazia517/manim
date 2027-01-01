import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
def pea(d=.35): s = T(d); return np.sin(2 * np.pi * np.cumsum(2500 + 180 * np.sign(np.sin(2 * np.pi * 26 * s))) / SR) * np.minimum(1, s * 60) * np.minimum(1, (d - s) * 60) * .5
e = Episode(__file__, dict(d1=.1, c1=.3, a1=.4, d2=.4, d3=.35, d4=.35, a2=.35, d5=.4, a3=.75, k1=.35, a4=.4, k2=.5, c2=.6, b1=.4, d6=.45, c3=.6, a5=.55, b2=.9), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(stop=end["d1"] - .05, days=W["d2"][-2], boat=W["d3"][-4], train=end["d5"] - .15, small=at["k2"] - .3, take=W["d6"][-4], on=at["c3"] - .3, stamp=W["a5"][-2] - .05, last=end["b2"] + .12); B = e.EV
e.put(0, motor(at["c1"]), .2); e.put(B["stop"], squeak(), .5); e.put(.02, horn(330, .2), .35)
e.put(at["c1"] - .08, pea(), .3); e.put(at["a1"] - .1, tick(), .4)
e.put(at["d2"] - .1, whoosh(), .4); e.put(B["days"], pop(480), .5)
e.put(at["d3"] - .1, crunch(), .4); e.put(B["boat"], horn(110, .7), .5); e.put(B["boat"], splash(), .3)
t = at["d4"] - .1
while t < end["d4"]: e.put(t, thump(100, .1), .35); e.put(t + .1, thump(85, .1), .3); t += .36
e.put(at["a2"] - .1, tick(), .4)
e.put(B["train"], horn(262, .7), .5); e.put(B["train"] + .02, horn(330, .7), .4)
e.put(at["a3"] - .1, tick(), .4); e.put(at["k1"] - .1, pop(260), .5); e.put(at["a4"] - .1, tick(), .4)
for i in range(4): e.put(B["small"] + i * .22, thump(110, .1), .35)
e.put(at["c2"] - .1, tick(), .3); e.put(at["b1"] - .15, ding(1760), .5); e.put(at["b1"], ding(1760), .4)
for i in range(3): e.put(at["d6"] + .1 + i * .35, creak(), .4)
e.put(B["take"], whoosh(), .5); e.put(B["on"], thump(120, .25), .7); e.put(B["on"] + .1, shimmer(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["last"], motor(1.3), .3); e.put(B["last"] + .1, horn(330, .2), .35); e.put(B["last"] + .5, ding(1760), .4); e.put(B["last"] + .8, patter(.6), .3)
def play(x): return tuba(x) * .9 if x < 230 else pluck(x) * .8
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A bouncy motoring march, made up.
e.finish([130.8, G, 196, E_, 130.8, C2, 196, G, 174.6, A, 130.8, F, 196, B_, 196, D], 300, [(B["stamp"] - .2, B["stamp"] + .8), (B["train"], B["train"] + .7)], sound=play, hat=.16)
