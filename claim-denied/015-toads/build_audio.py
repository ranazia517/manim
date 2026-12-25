import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.45, t1=.35, a2=.35, t2=.6, a3=.35, t3=.35, b1=.4, a4=.5, t4=.9, a5=.6, t5=.35, a6=.4, t6=.7, a7=.8, t7=.35, a8=.8, t8=.75), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(jump=end["t3"] + .02, gulp=at["t4"] - .5, crowd=W["t6"][0] - .1, stamp=W["a8"][2] - .05, last=end["t8"] + .55); B = e.EV
def croak(f=95, d=.32): s = T(d); return np.sign(np.sin(2 * np.pi * f * s)) * (np.sin(2 * np.pi * 34 * s) > 0) * .22 * np.sin(np.pi * s / d)
for i in ("a2", "a3", "a4", "a6", "a7"): e.put(at[i] - .14, rustle(), .35)
e.put(.08, croak(), .7); e.put(at["t2"] - .4, croak(105), .7)
e.put(end["b1"] + .02, squeak(2000), .25); e.put(end["b1"] + .2, squeak(2300), .2)
e.put(B["gulp"], whoosh(.3), .5); e.put(B["gulp"] + .2, gulp(), .9)
for k in range(8): e.put(B["crowd"] + k * .16, croak(80 + 13 * (k * 5 % 7), .26), .4)
e.put(at["t7"] - .1, slide(.4), .4)
e.put(B["stamp"], thump(95, .35), .9)
for k in range(10): e.put(B["last"] + k * .15, croak(80 + 11 * (k * 3 % 8), .24), .45); e.put(B["last"] + k * .15 + .05, thump(120, .1), .35)
D, F, G, A, C, E_ = 146.8, 174.6, 196, 220, 261.6, 164.8
# A made-up swampy blues for tuba and marimba.
def play(x): return tuba(x) if x < 125 else marimba(x) * .8
e.finish([73.4, 0, F, G, 73.4, 0, A, 0, 98, 0, G, F, 98, 0, D, 0, 73.4, F, G, A, 110, 0, C, 0, 98, G, F, D, 73.4, 0, D, 0], 226, [(B["gulp"] - .1, at["t4"]), (B["crowd"], at["a7"] - .2), (end["a8"], at["t8"])], sound=play, hat=.05)
