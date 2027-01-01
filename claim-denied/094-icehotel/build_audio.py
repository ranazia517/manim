import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.1, a1=.6, o1=.6, h2=.6, a2=.7, o2=.6, a3=.8, h3=.6, a4=.7, h4=.5, a5=1.8, o3=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(alarm=W["h1"][-2] - .1, rules=W["o1"][-1] - .1, beds=W["h2"][4] - .1, pil=W["o2"][1] - .1, skin=W["o2"][-2] - .1, melt=W["h3"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def wind(d): return lp(noise(d), 22) * 1.1 * np.minimum(1, T(d) * 2) * np.minimum(1, (d - T(d)) * 2)
def alarm(n=3): return np.concatenate([np.concatenate([beep(2600, .1), np.zeros(int(.07 * SR))]) for _ in range(n)])
e.put(.02, wind(end["h1"]), .3); e.put(B["alarm"], alarm(4), .3)
e.put(at["o1"] - .2, thump(150, .2), .6); e.put(B["rules"], thump(120, .2), .7)
e.put(at["h2"] - .1, shimmer(1), .4); e.put(B["beds"], shimmer(.8), .4); e.put(B["beds"] + .1, ding(1760), .3)
e.put(B["pil"], thump(110, .3), .5); e.put(B["pil"] + .02, rustle(), .4); e.put(B["skin"], thump(100, .3), .5); e.put(B["skin"] + .05, rustle(), .4)
for k in range(9): e.put(at["h3"] - .1 + k * .2, drip(), .5)
e.put(B["melt"], splash(1), .5); e.put(B["melt"] + .1, slide(.8), .3)
e.put(at["h4"] - .2, pour(1.2), .35); e.put(end["h4"], ding(1319), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
for k in range(3): e.put(at["o3"] - .3 + k * .5, drip(), .4)
e.put(B["last"] + .4, splash(1), .5)
for k in range(10): e.put(B["last"] + .8 + k * .37, drip(), .4)
e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 2.6, alarm(6), .3); e.put(B["last"] + 4.1, squeak(700), .2)
# A glassy little tune with frost on it.
e.finish([220, 880, 1046.5, 1318.5, 1046.5, 880, 174.6, 880, 1046.5, 1396.9, 1046.5, 880, 130.8, 784, 1046.5, 1318.5, 1046.5, 784, 164.8, 830.6, 987.8, 1318.5, 987.8, 830.6], 230, [(at["o1"] - .3, end["o1"] + .4), (at["a3"] - .2, at["h3"]), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=vibes, hat=.07)
