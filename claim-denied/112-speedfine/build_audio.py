import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.1, a1=.6, d2=.5, p1=.8, a2=.8, d3=.5, p2=.8, a3=.8, d4=.5, p3=.8, a4=.8, d5=.5, p4=.8, a5=1.8, p5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sum=W["d1"][4] - .1, fast=W["d2"][-3] - .1, inc=W["d3"][-1] - .15, third=W["d4"][-1] - .1, sorry=W["d5"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, rustle(), .5); e.put(B["sum"], slide(.9), .35); e.put(B["sum"] + 1.0, thump(70, .35), .9)
e.put(at["d2"], motor(1.8), .6); e.put(B["fast"], whoosh(.6), .5); e.put(B["fast"] + .3, click(), .7)
e.put(at["p1"] - .3, whistle(.25), .2)
e.put(B["inc"], ding(1047), .3); e.put(B["inc"] + .2, ding(1319), .3); e.put(B["inc"] + .4, ding(1568), .3)
for k in range(8): e.put(at["p2"] - .3 + k * .16, beep(800 + 70 * (k % 4), .05), .18)
e.put(end["p2"] + .05, ding(1760), .35)
for k in range(3): e.put(B["third"] - .45 + k * .22, thump(110, .15), .7)
e.put(at["p3"] - .25, brass(392, .15), .2); e.put(at["p3"] - .1, brass(523, .2), .2)
e.put(B["sorry"], drip(), .4); e.put(B["sorry"] + .3, tuba(82, .5), .35)
e.put(end["p4"] + .02, rustle(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
for t in (.7, 1.1, 1.5): e.put(B["last"] + t, beep(700, .06), .2)
e.put(B["last"] + 2.0, rustle(), .4); e.put(B["last"] + 3.0, ding(1568), .4); e.put(B["last"] + 3.1, tick(), .5); e.put(B["last"] + 3.6, thump(150, .12), .5)
# A chase with a calculator.
e.finish([110, 440, 523.3, 659.3, 110, 523.3, 587.3, 659.3, 98, 392, 493.9, 587.3, 87.3, 440, 523.3, 698.5, 82.4, 415.3, 493.9, 659.3, 82.4, 493.9, 587.3, 830.6], 222, [(at["p1"] - .3, end["p1"] + .3), (at["p2"] - .3, end["p2"] + .3), (at["p3"] - .3, end["p3"] + .3), (at["p4"] - .3, end["p4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.14)
