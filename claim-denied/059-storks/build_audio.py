import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.1, a1=.45, g2=.4, a2=.35, g3=.4, l1=.45, a3=.75, g4=.4, s1=.45, m1=.6, n1=.3, q1=.3, r1=.3, a4=.4, g5=.4, s2=.45, a5=.6, s3=1.55), tail=3.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(coins=W["g1"][3], babies=W["g1"][-1], house=at["g3"] + .1, fight=at["l1"] - .2, go=at["g4"] - .1, back=W["s1"][-1], split=W["g5"][1], stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["s3"] + .12); B = e.EV
def cry(d=.45): s = T(d); f = 620 + 160 * np.sin(np.pi * s / d) + 14 * np.sin(2 * np.pi * 9 * s); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p)) * np.sin(np.pi * s / d) * .3
def ring(d=.8): s = T(d); return (np.sin(2 * np.pi * 1180 * s) + np.sin(2 * np.pi * 1420 * s)) * (np.sin(2 * np.pi * 22 * s) > 0) * np.minimum(1, s * 60) * np.minimum(1, (d - s) * 20) * .3
e.put(.05, shimmer(), .3); e.put(B["coins"], ding(1568), .35); e.put(B["babies"], cry(), .5); e.put(B["babies"] + .15, cry(.35), .3)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["g2"] - .1, shimmer(), .25); e.put(B["house"], pop(420), .5)
for i in range(4): e.put(B["fight"] + i * .24, thump(120 + 20 * (i % 2), .14), .5); e.put(B["fight"] + .1 + i * .24, creak(.16), .3)
e.put(B["go"], horn(523, .35), .35); e.put(B["go"] + .1, flap(), .4)
for i in range(5): e.put(at["s1"] - .1 + i * .4, flap(), .3)
e.put(B["back"], crunch(), .5)
for k, i in enumerate(("m1", "n1", "q1", "r1")): e.put(at[i] - .1, pop(420 + 70 * k), .5); e.put(end[i] - .05, cry(.35), .25)
e.put(B["split"], slide(.3), .4)
for i in range(4): e.put(B["split"] + .15 + i * .1, ding(1300 + 160 * i), .3)
e.put(at["s2"] - .1, flap(), .35); e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], ring(), .5); e.put(B["last"] + .15, thump(130, .2), .5); e.put(B["last"] + .35, ring(.6), .35)
for i in range(5): e.put(B["last"] + .55 + i * .22, flap(), .35)
e.put(B["last"] + 1.0, cry(), .35)
def play(x): return vibes(x) * .6 if x > 230 else pluck(x) * 1.1
C, Eb, E_, F, G, A, Bb, C2 = 523.3, 622.3, 659.3, 698.5, 784, 880, 932.3, 1046.5
# A tiptoe lullaby at racing speed, made up.
e.finish([130.8, G, E_, 164.8, C2, G, 174.6, A, F, 196, G, 0, 130.8, E_, G, 146.8, F, A, 196, Bb, G, 130.8, C, 0], 285, [(B["stamp"] - .2, B["stamp"] + .8), (B["ring"] - .1, B["ring"] + .8)], sound=play, hat=.17)
