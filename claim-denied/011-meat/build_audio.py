import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.12, a1=.35, f2=.3, a2=.35, f3=.3, a3=1.0, f4=.35, a4=.3, f5=.3, t1=1.3, a5=.45, t2=.35, a6=.5, d1=.4, d2=.3, t3=1.4, a7=.9), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(rain=W["f1"][4], plop=end["f3"] + .3, bite=end["f5"] + .35, first=W["d2"][3], all=W["d2"][5], stamp=W["a7"][1] - .05, last=end["a7"] + .9); B = e.EV
for k in range(9): e.put(B["rain"] + .1 + k * .19 + .05 * rng.random(), splat(), .45)
for i in ("a1", "a2", "a4", "a5"): e.put(at[i] - .14, rustle(), .35)
for k in range(5): e.put(at["f2"] + k * .16, splat(), .3)
e.put(B["plop"], whistle(.35), .25); e.put(B["plop"] + .35, splat(), .9)
e.put(at["f4"] + .1, ding(1300), .3)
for k in range(4): e.put(B["bite"] + k * .19, munch(), .7)
e.put(at["t2"], squeak(1700), .2)
e.put(at["d1"], flap(), .5); e.put(at["d1"] + .5, flap(), .5); e.put(W["d1"][3], munch(), .5); e.put(W["d1"][3] + .25, munch(), .5)
e.put(B["first"], slide(.4), .7)
for k in range(5): e.put(B["all"] + k * .22, slide(.4), .55); e.put(B["all"] + .3 + k * .22, splat(), .4)
e.put(end["d2"] + .45, gulp(), .9); e.put(end["d2"] + .95, gulp(), .8)
e.put(end["t3"] + .05, whoosh(.5), .7); e.put(end["t3"] + .1, feet(.7), .6)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], whistle(.35), .3); e.put(B["last"] + .35, splat(), .9)
F, A, C, Bb, D, G = 87.3, 220, 261.6, 116.5, 146.8, 98
# A made-up farmyard waltz for tuba and accordion.
def play(x): return tuba(x) if x < 150 else organ(x, .16) * .5
e.finish([F, A, A, F, C, C, Bb, D * 2, D * 2, Bb, D * 2, D * 2, G, Bb * 2, Bb * 2, G, Bb * 2, C, F, A, C, F, 0, 0], 196, [(B["plop"], at["a3"] - .1), (B["bite"] - .1, at["t1"] - .1), (end["d2"], at["a7"] - .1)], sound=play, hat=.05)
