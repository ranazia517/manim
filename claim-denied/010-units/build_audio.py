import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.5, p1=.45, n1=.25, a2=.35, p2=.3, n2=.25, a3=.45, p3=.3, n3=.15, a4=1.1, n4=.3, a5=.8, p4=1.15, n5=.35, p5=.4, a6=.6, n6=.3, a7=.35, p6=.45, a8=.9, a9=.55), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(look=end["n3"] + .1, dive=W["a5"][4] - .1, wrong=W["p6"][7] - .05, stamp=W["a9"][1] - .05, last=end["a9"] + .9); B = e.EV
e.put(0, whoosh(1.1), .5); e.put(.55, whistle(1.0), .25); e.put(1.35, sizzle(.6), .5)
for i in ("a2", "a3", "a4", "a6", "a7"): e.put(at[i] - .14, rustle(), .35)
e.put(W["p2"][2], beep(660), .5); e.put(at["n2"], beep(880), .5)
e.put(W["p3"][1], pop(360), .7); e.put(W["n3"][1], pop(560), .7)
e.put(B["look"] + .1, click(), .4); e.put(B["look"] + .55, click(), .4)
for k in range(4): e.put(W["n4"][3 + k], pop(420 + 70 * k), .4)
e.put(B["dive"], whistle(.9), .35); e.put(B["dive"] + .8, sizzle(.7), .5)
for k in range(9): e.put(at["n5"] + k * .13, tick(), .5)
for k in range(8): e.put(at["n6"] + k * .16, beep(1040 if k % 2 else 780, .07), .3)
e.put(W["p6"][3], rustle(.4), .6); e.put(B["wrong"], thump(110, .3), .8)
e.put(at["a8"] + .1, rustle(.4), .5)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], whoosh(.9), .5); e.put(B["last"] + .5, beep(700, .06), .35); e.put(B["last"] + .7, beep(500, .1), .35)
a, c, d, e_, g, A, C = 220, 261.6, 293.7, 329.6, 392, 440, 523.3
# A made-up mission control tune for a small synthesiser.
e.finish([a, 0, a, e_, 0, a, d, 0, c, 0, c, g, 0, c, e_, 0, d, 0, d, A, 0, d, g, 0, e_, d, c, 0, a, 0, 0, 0], 268, [(0, at["p1"] - .1), (B["look"] - .15, at["a4"] - .1), (end["p6"] + .05, at["a8"])], sound=synth, hat=.06)
