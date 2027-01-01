import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.25, a1=.35, d2=.35, a2=.4, d3=1.3, a3=.4, c1=.5, d4=1.25, n1=.75, a4=.45, n2=.35, a5=.4, n3=.55, a6=.5, n4=.35, m1=.7, a7=.5, d5=1.0), tail=3.0)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(shine=W["d1"][8], fall=end["a2"] + .1, type=W["c1"][9] - .05, hit=at["m1"] - .3, stamp=W["a7"][4] - .05, last=end["d5"] + .5); B = e.EV
for k in range(6): e.put(.03 + k * .09, synth(220 * 2 ** (k * 2 / 12), .12), .3)
e.put(B["shine"], ding(1800), .4)
for i in ("a1", "a2", "a3", "a4", "a5", "a6", "a7"): e.put(at[i] - .14, rustle(), .35)
for k in range(9): e.put(B["fall"] + k * .13, flap(), .5); e.put(B["fall"] + .06 + k * .13, rustle(.12), .35)
e.put(B["fall"] + 1.15, thump(80, .4), .8)
for k in range(12): e.put(at["c1"] - .3 + k * .1, click(), .22)
for k in range(4): e.put(B["type"] + k * .14, click(), .7)
e.put(B["type"] + .75, ding(1300), .5); e.put(end["c1"] + .8, whoosh(.4), .4); e.put(end["c1"] + 1.1, thump(90, .3), .8)
e.put(at["n1"] - .55, motor(.6), .22); e.put(at["n1"] - .05, creak(.25), .3)
e.put(at["n3"] - .35, whoosh(.4), .4); e.put(at["n3"] - .05, thump(60, .5), 1.0)
e.put(W["n4"][5], pop(700), .3)
e.put(B["hit"], slide(.3), .3); e.put(B["hit"] + .3, splat(), .5)
e.put(B["stamp"], thump(95, .35), .9); e.put(at["d5"] - .3, pop(500), .6); e.put(B["last"], whistle(.35), .3); e.put(B["last"] + .35, splat(), .6)
C, E_, G, A, F, D, B_ = 261.6, 329.6, 392, 220, 174.6, 293.7, 246.9
# A made-up little computer tune: bleeps over a plucked bass.
def play(x): return pluck(x, .3) * .9 if x < 125 else synth(x * 2, .16) * .55
e.finish([110, C, E_, 0, 110, E_, C, 0, 87.3, F, A, C, 98, 0, B_, D, 110, C, 0, E_, 82.4, B_, 0, G, 87.3, A, C, 0, 98, D, B_, 98], 264, [(at["n1"] - .5, at["a4"] - .1), (B["stamp"] - .1, at["d5"] - .1)], sound=play, hat=.08)
