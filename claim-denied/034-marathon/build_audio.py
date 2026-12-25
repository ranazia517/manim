import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.45, j1=.35, k2=.4, j2=.35, k3=.55, j3=.4, k4=.6, j4=.4, k5=.55, a1=.6, f1=.4, a2=.4, f2=.35, f3=.45, a3=.5, c1=1.7, j5=.35, c2=.45), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(car=at["j2"] - .1, bite=W["k3"][-1] + .1, nap=W["j3"][2] - .1, tape=W["k5"][3] - .05, wreath=W["f3"][3] - .1, stamp=W["a3"][-1] - .05, wake=at["c1"] - .25, last=end["c2"] + .15); B = e.EV
def bark(): s = T(.16); f = 420 - 900 * s; return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .3 + noise(.16) * .15) * np.sin(np.pi * s / .16)
def snore(): s = T(.8); return lp(noise(.8), 9) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 34 * s))) * np.sin(np.pi * s / .8) * 1.1
e.put(.02, thump(140, .2), .9); e.put(.02, noise(.12) * np.exp(-T(.12) * 40), .5)
e.put(.1, crowd(end["k1"] + .2), .4); e.put(.4, feet(end["k1"] - .2, 16), .5)
e.put(at["j1"] - .1, ding(900), .25)
e.put(end["k2"] - .3, slide(.4), .5)
e.put(B["car"], motor(end["j2"] - B["car"] + .3), .55); e.put(B["car"] + .3, horn(300, .14), .3); e.put(B["car"] + .5, horn(300, .2), .3)
for k in (0, .22): e.put(B["bite"] + k, munch(), .7)
e.put(end["k3"] + .2, gulp(), .4); e.put(B["nap"], thump(90, .25), .6); e.put(end["j3"] - .3, snore(), .45)
for k in (-.45, -.22, 1.35, 1.6): e.put(at["k4"] + k, bark(), .6)
e.put(at["k4"], feet(end["j4"] - at["k4"], 18), .4); e.put(at["j4"] - .2, bark(), .5)
e.put(at["k5"] - .3, crowd(end["k5"] - at["k5"] + 1.0, 1.4), .6); e.put(B["tape"], whoosh(.3), .4); e.put(B["tape"], ding(1500), .4)
for i in ("a1", "a2", "a3"): e.put(at[i] - .14, rustle(), .35)
e.put(at["a1"] - .3, slide(.3), .4)
e.put(at["f1"] - .1, sizzle(end["f1"] - at["f1"] + .2), .5); e.put(end["f1"] - .1, thump(80, .3), .6)
e.put(B["wreath"], shimmer(.8), .6)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .55, snore(), .5); e.put(B["wake"], pop(), .5); e.put(B["last"], thump(90, .25), .6); e.put(B["last"] + .3, snore(), .5)
def play(x): return tuba(x, .16) if x < 200 else pizz(x, .2) * 1.3 + flute(x, .2) * .35
# A made-up galop.
G, A, B_, C, D, E_, F, G2 = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
e.finish([98, D, G2, D, 146.8, F, E_, D, 130.8, E_, C, E_, 98, D, B_, G, 110, C, A, C, 146.8, D, F, A, 98, B_, D, B_, 98, G], 200, [(at["a1"] - .3, end["a2"]), (B["stamp"] - .2, end["c2"])], sound=play, hat=.1)
