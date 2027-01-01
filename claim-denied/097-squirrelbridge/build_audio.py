import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.6, c2=.6, a2=.7, c3=.6, q1=.8, a3=.8, c4=.6, a4=.8, q2=.6, a5=1.8, q3=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sq=W["c1"][-4] - .15, none=W["c1"][-2] - .1, cost=W["c2"][0] - .1, eur=W["c2"][-1] - .1, five=W["c3"][-1] - .1, all=W["c4"][3] - .1, trips=W["c4"][-3] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def chit(n=4): return np.concatenate([np.concatenate([squeak(1500 + 250 * (i % 3)), np.zeros(int(.03 * SR))]) for i in range(n)])
def road(d): return lp(noise(d), 14) * .9 * np.minimum(1, T(d) * 3) * np.minimum(1, (d - T(d)) * 3)
e.put(.02, road(end["c1"]), .25); e.put(B["sq"], chit(5), .3); e.put(B["none"], tuba(98, .6), .4); e.put(B["none"] + .3, whistle(.5), .1)
for k in range(7): e.put(B["cost"] + k * .16, ding(1200 + 90 * k), .22)
e.put(B["eur"], thump(110, .3), .7)
for k in range(5): e.put(at["c3"] - .1 + k * .2, chit(1), .35)
e.put(B["five"], pop(300), .6); e.put(B["five"] + .1, tuba(87, .4), .35)
e.put(at["q1"] - .3, chit(3), .35); e.put(end["q1"] + .05, munch(), .5)
e.put(B["all"] - .1, crowd(1.2, 1), .25); e.put(B["all"], patter(1.8), .6)
for k in range(9): e.put(B["all"] + .1 + k * .19, chit(2), .22)
e.put(B["trips"], ding(1319), .35)
e.put(at["q2"] - .2, chit(3), .3); e.put(end["q2"], chit(5), .25)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
for k in range(3): e.put(B["stamp"] + .2 + k * .09, thump(380 - 40 * k, .06), .5)
e.put(B["last"] + .5, creak(.5), .4); e.put(B["last"] + 1.0, crunch(), .3); e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 2.3, munch(), .5); e.put(B["last"] + 3.0, pop(660), .5); e.put(B["last"] + 3.05, chit(4), .4); e.put(B["last"] + 3.7, munch(), .5); e.put(B["last"] + 4.4, ding(1319), .25)
# Quick little feet on wooden bars.
e.finish([146.8, 587.3, 880, 740, 587.3, 880, 110, 659.3, 880, 554.4, 659.3, 880, 123.5, 587.3, 740, 493.9, 587.3, 740, 98, 493.9, 587.3, 784, 740, 659.3], 272, [(B["none"] - .1, end["c1"] + .5), (at["q1"] - .3, end["q1"] + .4), (at["q2"] - .2, end["q2"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=marimba, hat=.12)
