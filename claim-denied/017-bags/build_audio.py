import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.25, a1=.4, r2=.35, a2=.4, r3=.4, j1=2.2, r4=.35, a3=.5, m1=.45, a4=.45, m2=.6, a5=.45, m3=.4, r5=.35, a6=1.15, w1=.4, a7=.55), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gulp=W["r1"][8] + .1, crash=end["r3"] + .55, plug=at["r5"] - .2, off=end["r5"] + .1, stamp=W["a7"][7] - .05, last=end["a7"] + .9); B = e.EV
for k, f in enumerate((523.3, 392, 659.3)): e.put(.02 + k * .16, vibes(f, .8), .5)
for i in ("a1", "a2", "a3", "a4", "a5", "a6"): e.put(at[i] - .14, rustle(), .35)
e.put(at["r2"], motor(2.6), .12)
e.put(at["r3"] + .2, click(), .5); e.put(at["r3"] + 1.0, click(), .5)
e.put(B["crash"] - .5, whoosh(.5), .5); e.put(B["crash"], boom(), .8); e.put(B["crash"] + .02, crunch(), .9)
for k in range(6): e.put(B["crash"] + .25 + k * .2, thump(120 - 8 * k, .2), .6); e.put(B["crash"] + .33 + k * .2, [pop, flap][k % 2](), .5)
e.put(at["j1"] - .15, flap(), .5); e.put(at["r4"] - .1, squeak(1400), .3)
e.put(at["m1"] - .1, creak(.4), .35)
for k in range(8): e.put(at["m2"] - .45 + k * .16, tick(), .5)
e.put(B["plug"], click(), 1.0); e.put(B["off"], slide(.6), .3); e.put(B["off"] + .05, whistle(.6), .3)
e.put(at["w1"] - .3, horn(330, .12), .3); e.put(at["w1"] - .12, horn(330, .12), .3)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], motor(1.0), .15); e.put(B["last"] + 1.0, crunch(), .5); e.put(B["last"] + 1.05, squeak(1400), .4)
C, E_, G, A, F, D, B_, Fs = 261.6, 329.6, 392, 220, 174.6, 293.7, 246.9, 185
# A made-up airport-lounge bossa.
def play(x): return pizz(x, .35) * .9 if x < 125 else vibes(x) * .8
e.finish([65.4, 0, E_, G, 98, 0, B_, E_, 73.4, 0, F, C, 98, 0, B_, D, 82.4, 0, G, B_, 110, 0, C, E_, 73.4, F, A, 0, 98, B_, 0, D], 232, [(B["crash"] - .1, at["j1"] - .1), (B["plug"] - .1, at["a6"] - .15)], sound=play, hat=.07)
