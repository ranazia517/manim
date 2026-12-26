import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(b1=.5, t1=.55, b2=.45, a1=.5, b3=.45, l1=.6, a2=.5, b4=.4, t2=.55, b5=.5, a3=.6, b6=.45, l2=.6, a4=1.1, l3=.9, a5=.6), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(paper=at["b2"] + .5, shh=W["l1"][-1] - .1, bribe=W["b4"][-1] - .25, wig=W["l2"][2] - .1, stamp=W["a4"][0] - .05, bridge=at["l3"] - .1, last=end["a5"] + .2); B = e.EV
e.put(0, creak(.35), .45); e.put(.2, tick(), .5); e.put(.32, tick(), .5)
e.put(at["t1"] - .3, creak(.4), .5)
e.put(B["paper"], rustle(), .6)
for i in ("a1", "a2", "a3", "a4", "a5"): e.put(at[i] - .14, rustle(), .35)
e.put(at["l1"] - .3, pop(), .6); e.put(at["l1"] - .15, shimmer(), .3)
for k in range(5): e.put(B["bribe"] + k * .1, ding(1700 + 90 * k), .3)
e.put(at["t2"] - .15, creak(.5), .55); e.put(at["t2"] + .3, thump(60, .4), .7)
e.put(end["b5"] + .02, squeak(700), .3)
e.put(at["l2"] - .2, whoosh(.4), .5); e.put(B["wig"], pop(), .7)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["bridge"], pop(), .7); e.put(B["last"], ding(1500), .5)
def play(x): return tuba(x, .22) if x < 200 else flute(x, .26) * .7
# A made-up Paris waltz.
A, B_, C, D, E_, F, G, Gs = 880, 987.8, 1046.5, 587.3, 659.3, 698.5, 784, 830.6
e.finish([110, E_, A, 164.8, C, B_, 110, A, E_, 146.8, F, A, 82.4, Gs, B_, 110, A, E_], 320, [(at["b1"], end["t1"]), (at["b5"], at["a3"])], sound=play, hat=.05)
