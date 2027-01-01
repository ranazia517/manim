import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(b1=.1, a1=.45, b2=.45, a2=.4, c1=.45, b3=.45, a3=.45, b4=.45, g1=.5, a4=.6, h1=1.15, a5=.55, m1=.45, a6=.65, b5=1.5, m2=1.1), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(open=W["b1"][3] - .1, wheels=W["b2"][1], cash=W["b3"][4], keep=W["b3"][-3], age=W["b4"][4], tap=at["h1"] - .95, stamp=W["a6"][-2] - .05, ring=end["a6"] + .55, door=end["b5"] + .25, last=end["m2"] + .1); B = e.EV
def heavy(d=.9): s = T(d); return lp(noise(d), 260)[: len(s)] * np.sin(np.pi * s / d) * 1.1 + .1 * np.sin(2 * np.pi * (90 + 30 * s) * s) * np.sin(np.pi * s / d)
def knock(f): s = T(.16); return (np.sin(2 * np.pi * f * s) + .5 * np.sin(2 * np.pi * f * 2.7 * s)) * np.exp(-s * 34) * .7
def burp(d=.8): s = T(d); f = 105 - 45 * s + 9 * np.sin(2 * np.pi * 21 * s); p = 2 * np.pi * np.cumsum(f) / SR; return sum(np.sin(k * p) / k ** .8 for k in range(1, 10)) * (.7 + .3 * np.sin(2 * np.pi * 24 * s)) * np.sin(np.pi * s / d) ** .6 * .22
e.put(.02, click(), .6); e.put(B["open"] - .1, heavy(), .7); e.put(B["open"] + .25, ding(1568), .3)
for c in ("a1", "a2", "a3", "a4", "a5"): e.put(at[c] - .1, tick(), .4)
for i in range(6): e.put(B["wheels"] + i * .12, thump(110 + 14 * i, .14), .45)
e.put(at["c1"] - .1, thump(80, .25), .6); e.put(B["cash"], slide(.3), .4); e.put(B["cash"] + .2, ding(1760), .35); e.put(B["keep"], thump(100, .2), .6)
for i in range(3): e.put(B["age"] + i * .3, ding(1175 + 200 * i), .3)
e.put(at["g1"] - .15, creak(.35), .5)
for i, f in enumerate((520, 560, 540)): e.put(B["tap"] + i * .27, knock(f), .8)
e.put(at["m1"] - .15, pop(760), .5); e.put(at["m1"] - .02, squeak(), .35); e.put(at["a6"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], click(), .5); e.put(B["door"], heavy(), .7); e.put(B["last"] + .35, burp(), 1.0); e.put(B["last"] + 1.4, squeak(), .3)
for i in range(3): e.put(B["door"] + .75 + i * .22, munch(), .5)
def play(x): return tuba(x) * .7 if x < 260 else marimba(x) * .9
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A small turning tune in three, made up.
e.finish([130.8, E_, G, 98, G, E_, 174.6, A, C2, 130.8, G, 0, 146.8, F, A, 98, B_, G, 196, F, D, 130.8, E_, C], 255, [(B["tap"] - .2, end["h1"]), (B["stamp"] - .2, B["stamp"] + .8), (B["ring"], e.end["b5"] + 1.2)], sound=play, hat=.13)
