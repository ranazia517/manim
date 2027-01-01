import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.45, f1=.35, a2=.4, k1=.4, a3=.35, k2=.35, k3=.3, a4=.4, k4=.35, f2=1.5, f3=.45, a5=.4, f4=.5, a6=.6, k5=.4, f5=.5, f6=.7, a7=.6), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(flood=end["k4"] + .05, drop=W["f3"][3] - .1, stamp=W["a7"][3] - .05, last=end["a7"] + .9); B = e.EV
for i in ("a2", "a3", "a4", "a5", "a6"): e.put(at[i] - .14, rustle(), .35)
for k in range(4): e.put(.1 + k * .3, drip(), .4)
e.put(at["k2"], creak(), .5)
for k in range(14): e.put(B["flood"] + k * .1, thump(90 + 12 * (k % 4), .12), .4)
e.put(B["flood"], whoosh(.9), .6)
e.put(at["f2"], ding(1200), .3); e.put(B["drop"], slide(.4), .7); e.put(B["drop"] + .4, thump(100, .2), .6)
e.put(end["f4"] + .05, flap(), .5); e.put(end["a6"] + .05, pop(), .4)
for k in range(5): e.put(at["k5"] + .2 + k * .14, ding(1500 + 90 * k), .22)
e.put(W["f5"][5], thump(130, .2), .8)
for k in range(3): e.put(end["f6"] + .05 + k * .2, drip(), .4)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], whistle(.35), .3); e.put(B["last"] + .35, thump(110, .15), .7)
A, C, E_, D, F, G, Gs = 220, 261.6, 164.8, 146.8, 174.6, 196, 207.7
# A made-up tango for plucked strings: far too sad for onions.
def play(x): return tuba(x) * .8 if x < 125 else pizz(x) * .9
e.finish([110, 0, E_, A, 0, C, 110, C * 2, 73.4, 0, F, A, 0, D * 2, 73.4, 0, 82.4, 0, Gs, 246.9, 0, E_ * 2, 82.4, 0, 110, 0, C, E_ * 2, 0, C, A, 0], 236, [(B["flood"], at["f2"] - .1), (end["f4"], at["a6"] - .1), (end["f6"], at["a7"] - .05)], sound=play, hat=.04)
