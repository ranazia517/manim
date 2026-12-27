import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(i1=.1, a1=.45, i2=.4, k1=.55, d1=.7, a2=1.7, i3=.5, a3=.5, k2=.6, d2=.35, a4=.45, i4=.7, a5=.6, k3=.95, i5=.4), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
def clink(f=2100): s = T(.5); return (np.sin(2 * np.pi * f * s) + .6 * np.sin(2 * np.pi * f * 1.51 * s) + .3 * np.sin(2 * np.pi * f * 2.3 * s)) * np.exp(-s * 11) * .35
def wind(d): s = T(d); return lp(noise(d), 30) * (.6 + .4 * np.sin(2 * np.pi * .4 * s)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
kf = W["k1"][-4]; df = W["d1"][-5]
e.EV = dict(whisky=W["i1"][-1], kflag=kf, kbot=W["k1"][-1], dflag=df, dbot=W["d1"][-1], fast=end["d1"] + .1, crack=at["i4"] - .5, stamp=W["a5"][-2] - .05, last=end["i5"] + .12); B = e.EV
e.put(0, wind(3), .5); e.put(B["whisky"], clink(), .7)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["i2"] - .1, pop(260), .4)
e.put(at["k1"] - .2, motor(.9), .25); e.put(B["kflag"], thump(110, .2), .8); e.put(B["kbot"], clink(1900), .7)
e.put(at["d1"] - .15, whoosh(), .4); e.put(B["dflag"], thump(100, .2), .8); e.put(B["dbot"], clink(2400), .7)
for i in range(6): e.put(B["fast"] + .1 + i * .22, thump(105 + 14 * (i % 2), .12), .55); e.put(B["fast"] + .18 + i * .22, clink(1900 + 260 * (i % 2)), .45)
e.put(at["i3"] - .1, creak(), .35); e.put(at["k2"] - .1, pop(420), .4); e.put(at["d2"] - .1, pop(520), .4); e.put(end["d2"], clink(2300), .6)
e.put(B["crack"], crunch(), .8); e.put(B["crack"] + .05, thump(70, .4), .8)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["k3"] - .15, click(), .5); e.put(at["i5"] - .08, pop(260), .4)
e.put(B["last"] + .15, feet(.9), .35); e.put(B["last"] + 1.1, thump(90, .3), .9); e.put(B["last"] + 1.45, clink(1700), .7); e.put(B["last"] + 1.9, ding(1320), .3)
def play(x): return brass(x) * .55 if 230 < x else tuba(x) * .8
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A very polite military march, made up.
e.finish([130.8, G, 0, 196, E_, G, 130.8, C2, 0, 174.6, A, G, 196, F, 0, 146.8, D, F, 196, B_, G, 130.8, C, 0], 255, [(B["stamp"] - .2, B["stamp"] + .8), (at["a2"] - .1, end["i3"] + .1)], sound=play, hat=.15)
