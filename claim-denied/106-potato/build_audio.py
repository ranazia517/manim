import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.6, c2=.5, d1=.8, a2=.8, c3=.5, d2=.8, a3=.8, c4=.5, d3=.8, a4=.7, c5=.6, d4=1.0, a5=1.8, d5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(up=W["c1"][2] - .1, big=W["c1"][4] - .1, kilo=W["c2"][1] - .1, doug=W["c2"][-1] - .1, cart=W["c3"][3] - .1, dna=W["c4"][-2] - .1, nope=W["c5"][2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, crunch(), .5); e.put(B["up"], slide(.4), .35); e.put(B["up"] + .2, pop(160), .8); e.put(B["big"], thump(70, .4), .9)
e.put(B["kilo"], creak(.4), .4); e.put(B["kilo"] + .3, thump(90, .3), .7); e.put(B["doug"], ding(1047), .35)
e.put(end["d1"] + .1, squeak(300), .2)
for k in range(5): e.put(B["cart"] + k * .22, squeak(700 + 60 * (k % 2)), .16); e.put(B["cart"] + k * .22, thump(130, .1), .4)
e.put(at["d2"] - .25, pop(520), .5)
e.put(at["c4"], rustle(), .3); e.put(B["dna"], shimmer(.6), .3); e.put(B["dna"] + .1, click(), .5)
for k in range(6): e.put(at["d3"] - .3 + k * .14, tick(), .4)
e.put(end["d3"] + .05, gulp(), .4)
e.put(at["c5"] - .2, rustle(), .5); e.put(B["nope"], tuba(87, .6), .5); e.put(B["nope"] + .05, thump(80, .3), .6)
for k in range(3): e.put(at["d4"] - .4 + k * .5, drip(), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
e.put(B["last"] + .5, click(), .6)
for k in range(6): e.put(B["last"] + .7 + k * .13, beep(700 + 60 * (k % 3), .06), .18)
e.put(B["last"] + 1.5, ding(784), .4); e.put(B["last"] + 1.55, rustle(), .4); e.put(B["last"] + 3.3, squeak(400), .25); e.put(B["last"] + 3.8, pop(300), .4)
# A proud farm stroll.
e.finish([98, 392, 493.9, 587.3, 73.4, 493.9, 98, 440, 523.3, 659.3, 73.4, 587.3, 130.8, 523.3, 659.3, 784, 98, 659.3, 110, 440, 554.4, 659.3, 73.4, 370], 236, [(at["d1"] - .3, end["d1"] + .3), (at["d2"] - .3, end["d2"] + .3), (at["d3"] - .3, end["d3"] + .3), (at["c5"] - .1, end["d4"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck if "pluck" in globals() else pizz, hat=.14)
