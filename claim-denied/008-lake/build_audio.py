import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.12, f1=.3, a2=.5, f2=.3, a3=.4, f3=.35, a4=1.1, m1=.55, a5=.4, m2=.35, d1=.6, a6=.3, d2=.35, m3=1.0, a7=.4, m4=.3, a8=2.2, f4=.35, a9=.55, f5=.3, a10=.9), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(swirl=at["f3"] - .1, grow=W["d2"][1], burst=end["m4"] + .3, fish=W["f5"][8] - .05, stamp=W["a10"][1] - .05, last=end["a10"] + .8); B = e.EV
for i in ("a2", "a3", "a5", "a6", "a7", "a9"): e.put(at[i] - .14, rustle(), .4)
e.put(at["f1"] - .1, creak(), .4); e.put(at["f2"] + .1, thump(130, .15), .5)
for k in range(7): e.put(B["swirl"] + k * .42, pour(.7), .5 + .04 * k)
e.put(at["a4"] - .75, slide(), .6)
for k in range(4): e.put(at["m1"] - .3 + k * .5, splash(), .35)
for k in range(12): e.put(at["m1"] + k * .47, drip(), .35)
e.put(W["m2"][3], pop(400), .5)
e.put(W["d1"][3], pop(900), .4)
e.put(B["grow"], crunch(), .7); e.put(B["grow"] + .3, thump(70, .5), .9); e.put(B["grow"] + .3, pour(1.3), .8)
e.put(W["m3"][5], sizzle(.9), .5)
for k in range(10): e.put(at["m4"] + k * .17, tick(), .5)
for k in range(5): e.put(B["burst"] + k * .24, splash(), .6); e.put(B["burst"] + k * .24, pop(300 + 90 * k), .8)
for k in range(4): e.put(at["f4"] + .15 + k * .5, splash(), .35); e.put(at["f4"] + .15 + k * .5, pop(360 + 90 * k), .5)
e.put(at["f5"], pour(.8), .35); e.put(B["fish"], squeak(1500), .4)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], splash(), .6); e.put(B["last"], pop(420), .8)
g, a, b, d, E_, G, A, B_ = 196, 220, 246.9, 293.7, 329.6, 392, 440, 493.9
# A made-up porch tune for plucked strings.
e.finish([g, 0, d, 0, b, d, 0, E_, d, 0, b, 0, a, 0, g, 0, d, 0, G, 0, E_, G, 0, A, G, 0, E_, d, b, a, g, 0], 250, [(B["swirl"], at["a4"] - .1), (end["d2"] - .2, at["m3"] - .1), (B["burst"] - .2, at["a8"] - .1)], sound=lambda x: pluck(x) * .8, hat=.05)
