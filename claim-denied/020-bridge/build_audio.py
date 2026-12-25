import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(b1=.15, w1=.2, a1=.35, b2=.35, w2=.3, a2=.4, w3=.4, b3=.25, w4=.3, b4=.25, w5=2.0, a3=.45, b5=.4, a4=.35, b6=.45, e1=.5, b7=.6, a5=.45, w6=.9, b8=.4), tail=2.9)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(left=W["w3"][5], right=W["w4"][4], bump=W["b4"][2], wob=end["b4"] + .15, shut=at["b5"] - .1, fit=W["e1"][3] - .1, stamp=W["a5"][5] - .05, last=end["b8"] + .4); B = e.EV
e.put(.02, squeak(900), .4); e.put(.14, squeak(900), .4)
for i in ("a1", "a2", "a3", "a4", "a5"): e.put(at[i] - .14, rustle(), .35)
for k in range(12): e.put(at["w3"] + k * .2, thump(130, .1), .3)
e.put(B["left"], creak(.8), .6); e.put(B["right"], creak(.8), .6); e.put(B["bump"], thump(100, .3), .8); e.put(B["bump"] + .03, squeak(1200), .4)
k, i = B["wob"], 0
while k < end["w5"] + .1: e.put(k, creak(.42), .55); e.put(k + .05, thump([95, 120][i % 2], .2), .7); k += .5; i += 1
e.put(B["shut"] + .1, thump(70, .5), .8)
for k in range(6): e.put(at["b6"] - .4 + k * .13, tick(), .5)
for k in range(5): e.put(B["fit"] + k * .22, squeak(700 + 90 * k), .5); e.put(B["fit"] + .06 + k * .22, click(), .5)
e.put(B["stamp"], thump(95, .35), .9)
for k in range(6): e.put(at["w6"] - .5 + k * .16, thump(150, .08), .3)
e.put(B["last"] + .1, creak(.6), .6); e.put(B["last"] + .8, squeak(700), .5)
C, E_, G, A, F, D, B_ = 261.6, 329.6, 392, 220, 174.6, 293.7, 246.9
# A made-up slow waltz that sways, for marimba and tuba.
def play(x): return tuba(x) * .8 if x < 125 else marimba(x) * .9
e.finish([87.3, C, A * 2, 65.4, C, E_, 98, B_, F * 2, 65.4, G, E_, 73.4, D, F * 2, 98, D, B_, 65.4, E_, C, 98, 0, B_], 186, [(B["wob"] - .1, at["w5"] - .3), (B["shut"], at["a4"] - .1)], sound=play, hat=.05)
