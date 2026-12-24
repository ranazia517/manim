import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.15, a1=.35, c2=.35, a2=.7, c3=.35, n1=.35, c4=.35, l1=.35, c5=.35, c6=.45, a3=1.3, c7=.35, a4=.8, c8=.4, a5=.5, c9=.35, a6=.7, a7=1.0), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(shirt=W["c7"][2] - .1, bury=W["c8"][3] - .1, jets=end["c6"] + .1, stamp=W["a7"][2] - .05, last=end["a7"] + .9); B = e.EV
e.put(at["c1"] - .1, horn(110, .8), .5)
for i in ("a1", "a2", "a3", "a4", "a5"): e.put(at[i] - .14, rustle(), .35)
for k in range(4): e.put(at["c2"] + .1 + k * .3, gull(), .28)
e.put(end["c2"] + .1, splat(), .5)
e.put(at["n1"] - .08, thump(140, .2), .8); e.put(at["l1"] - .08, thump(120, .25), .9)
e.put(at["c5"], horn(110, .8), .3); e.put(at["c6"], horn(110, .8), .7); e.put(B["jets"], whoosh(.9), 1.0); e.put(B["jets"] + .3, whoosh(.9), .7)
e.put(B["shirt"], flap(), .6); e.put(end["c7"] + .1, ding(1300), .3)
e.put(at["c8"], sizzle(1.3), .5); e.put(B["bury"] + .05, crunch(), .5); e.put(B["bury"] + .55, crunch(), .5)
e.put(at["c9"], creak(), .3); e.put(at["a6"], horn(110, .8), .25)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], whistle(.35), .3); e.put(B["last"] + .35, splat(), .9)
D, A, G, E_, Fs, B_, Cs = 146.8, 220, 196, 164.8, 185, 246.9, 277.2
# A made-up sea shanty on accordion and tuba.
def play(x): return tuba(x) if x < 130 else organ(x, .17) * .5
e.finish([73.4, D * 2, A, 55, Cs, E_, 73.4, D * 2, Fs * 2, 98, B_, D * 2, 98, G, B_, 55, A, Cs, 73.4, A, D * 2, 55, A, 0], 210, [(end["c2"], at["a2"] - .1), (B["jets"], at["a3"] - .1), (end["a6"] + .1, at["a7"] - .1)], sound=play, hat=.05)
