import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.4, a1=.45, g2=.4, p1=.55, p2=.35, w1=.5, a2=.55, o1=.45, a3=.4, o2=.45, g3=.5, b1=.5, a4=.5, g4=.45, g5=.75, a5=1.1, g6=.85, a6=.45), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(tv=at["p1"] - .3, phones=at["o1"] - .12, sprig=W["o2"][5] - .1, stamp=W["a5"][0] - .05, bush=at["g6"] + .1, pour=end["a6"] + .2, last=end["a6"] + .2); B = e.EV
def ring(d=.5): s = T(d); return (np.sin(2 * np.pi * 1250 * s) + np.sin(2 * np.pi * 1480 * s)) * (np.sin(2 * np.pi * 22 * s) > 0) * .22 * np.minimum(1, (d - s) * 12)
e.put(0, creak(.3), .35); e.put(.12, thump(110, .25), .5)
for i in ("a1", "a2", "a3", "a4", "a5"): e.put(at[i] - .14, rustle(), .35)
e.put(B["tv"], click(), .8); e.put(B["tv"] + .05, noise(.25) * .15, .8)
for w in (3, 7): e.put(W["p1"][w], rustle(), .4)
e.put(at["w1"] - .12, pop(), .7); e.put(end["w1"] + .02, squeak(900), .35)
e.put(B["phones"] - .1, ring(.45), .5); e.put(end["o1"] - .35, ring(.6), .4); e.put(at["a3"] + .1, ring(.4), .25)
e.put(B["sprig"], splat(), .5)
e.put(at["g3"] - .1, squeak(500), .3)
for k in range(3): e.put(at["b1"] + .1 + k * .55, thump(120 - 10 * k, .18), .55)
e.put(at["g5"] - .5, slide(.45), .45)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["bush"], pop(), .7); e.put(B["pour"], gulp(), .5); e.put(B["pour"] + .3, drip(), .6); e.put(B["pour"] + .8, ding(1500), .5)
def play(x): return tuba(x, .22) if x < 200 else pizz(x, .25)
# A made-up tarantella.
A, B_, C, D, E_, F, G = 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
e.finish([110, E_, C, 164.8, A, C, 146.8, D, F, 110, E_, C, 164.8, B_, D, 123.5, 830.6, E_, 110, A, C, 164.8, E_, C], 330, [(at["w1"] - .1, end["w1"]), (end["g4"], at["a5"] - .3)], sound=play, hat=.07)
