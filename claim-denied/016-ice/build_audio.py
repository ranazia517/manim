import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(s1=.2, a1=.4, s2=.35, a2=.45, s3=.4, w1=.5, s4=.35, o1=1.7, a3=.5, s5=.35, a4=.35, s6=.3, a5=.45, s7=.35, a6=.4, s8=.6, a7=1.1), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cast=W["s2"][0] - .05, bang=end["s4"] + .45, zip=end["s4"] + 1.0, melt=at["s8"] - .1, stamp=W["a7"][4] - .05, last=end["a7"] + .9); B = e.EV
e.put(.02, brass(261.6, .16), .5); e.put(.18, brass(329.6, .16), .5); e.put(.34, brass(392, .3), .5)
for i in ("a1", "a2", "a3", "a4", "a5", "a6"): e.put(at[i] - .14, rustle(), .35)
e.put(B["cast"], ding(1500), .4)
e.put(W["s3"][8] - .1, splash(), .7); e.put(at["w1"] - .3, drip(), .5); e.put(end["w1"] + .05, drip(), .5)
e.put(B["bang"], thump(180, .3), 1.0); e.put(B["bang"] + .02, crunch(), .7)
for k in range(5): e.put(B["bang"] + .08 + k * .12, ding(2100 - 200 * k), .3)
e.put(B["zip"], whistle(.3), .35); e.put(B["zip"] + .28, flap(), .6)
e.put(at["s5"], horn(100, .6), .5); e.put(W["s6"][0], thump(80, .3), .6)
e.put(at["s7"] + 1.2, squeak(1500), .3)
for k in range(7): e.put(B["melt"] + k * .33, drip(), .45)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], whistle(.35), .3); e.put(B["last"] + .35, splash(), .6)
C, E_, G, A, F, D, B_ = 261.6, 329.6, 392, 220, 174.6, 293.7, 246.9
# A made-up shopping-channel jingle.
def play(x): return tuba(x) * .8 if x < 125 else vibes(x) * .9
e.finish([65.4, C, E_, G, 110, C, E_, C, 87.3, A, C, E_, 98, B_, D, G, 65.4, E_, G, E_, 110, 0, C, A, 87.3, C, A, F, 98, D, B_, 0], 252, [(B["bang"] - .1, at["o1"] - .1), (at["s8"] - .5, at["a7"] - .1)], sound=play, hat=.06)
