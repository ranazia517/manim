import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(dust=W["p2"][2]-.05, ball=W["p2"][-2]-.05, run=W["p3"][1]-.05, pull=W["p3"][9]-.05, dia=W["p4"][-1]-.1, f1=W["p5"][0], f2=W["p5"][1], f3=W["p5"][3], stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.2, synth(110, 1.2), .3); e.put(.5, feet(.7), .5); magic(1.3, .3); bang(at["p1"] + 1.0, .4); e.put(B["dust"], tick(), .7); e.put(B["dust"] + .15, tick(), .6); e.put(B["dust"] + .3, tick(), .5); e.put(B["ball"], pop(), .6); e.put(end["c1"], squeak(1300), .3)
e.put(B["run"], feet(1.0), .7); e.put(B["pull"], slide(.7), .5); e.put(end["c2"], squeak(1400), .3); e.put(B["dia"], pop(), .7); magic(B["dia"] + .1, .3); e.put(end["c3"], squeak(700), .3)
for k in ("f1", "f2", "f3"): e.put(B[k], pop(), .5)
e.put(at["p5"] + 2.0, munch(), .6); e.put(end["c4"], squeak(1500), .3)
for i in range(4): e.put(B["last"] + .8 + i * .5, feet(.4), .6)
e.put(B["last"] + 1.0, slide(1.6), .3); bang(B["last"] + 2.9, .5); e.put(B["last"] + 3.3, squeak(1500), .4)
e.finish([164.8, 392, 493.9, 587.3, 164.8, 392, 493.9, 587.3, 220, 392, 493.9, 554.4, 123.5, 370, 440, 587.3], 244, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=synth, hat=.1)
