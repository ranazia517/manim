import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.35, a1=.5, b1=.4, a2=.95, b2=.4, b3=.75, b4=.45, a3=.6, b5=.4, k2=1.0, b6=.5, a4=1.0, b7=.45, a5=1.7, k3=.8, b8=.4), tail=2.8)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(lie1=end["b1"] + .15, true1=end["b2"] + .05, drain=W["b4"][6] - .1, splash=end["b5"] - .25, true2=end["b6"] + .15, lie2=end["b7"] + .15, stamp=W["a5"][0] - .05, lie3=end["b8"] + .35, last=end["b8"] + .35); B = e.EV
def buzz(d=.5): s = T(d); return np.sign(np.sin(2 * np.pi * 116 * s)) * .4 * np.minimum(1, s * 60) * np.minimum(1, (d - s) * 30)
def good(): return np.concatenate([beep(880, .1) if False else ding(1320)])
def squelch(f=.12): return splat() * .5
for k in ("lie1", "lie2"): e.put(B[k], buzz(), .55)
e.put(B["lie3"], buzz(.7), .5)
for k in ("true1", "true2"): e.put(B[k], ding(1320), .6)
e.put(0, drip(), .6); e.put(.3, drip(), .5)
for i in ("a1", "a2", "a3", "a4", "a5"): e.put(at[i] - .14, rustle(), .35)
e.put(at["b3"] - .3, creak(.4), .45)
for k in range(5): e.put(at["b3"] + .2 + k * .42, squeak(420 + 40 * k), .22)
for k in range(5): e.put(at["b4"] + .1 + k * .28, splat(), .3)
e.put(B["drain"], pop(), .8); e.put(B["drain"] + .1, gulp(), .6)
e.put(at["b5"] - .1, slide(1.5), .4); e.put(B["splash"], splash(), .9)
e.put(end["b6"] - .1, munch(), .35)
e.put(B["stamp"], thump(95, .35), .9)
def play(x): return tuba(x, .22) if x < 170 else vibes(x, .35)
# A made-up sneaking tune.
D, F, G, Ab, A, C, E_ = 587.3, 698.5, 784, 830.6, 880, 523.3, 659.3
e.finish([73.4, D, F, Ab, 110, G, F, D, 73.4, A, Ab, G, 98, F, 87.3, E_, 73.4, C, D, F, 110, E_, D, C], 250, [(at["k2"] - .6, at["k2"]), (B["lie1"], at["a2"]), (B["lie2"], at["a5"] - .4)], sound=play, hat=.07)
