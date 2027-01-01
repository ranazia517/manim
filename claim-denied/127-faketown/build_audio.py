import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, m2=.5, m3=.5, m4=.5, m5=.5, t1=.8, t2=.8, t3=.8, t4=.8, t5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(town=W["m1"][3] - .1, real=W["m1"][-1] - .1, copy=W["m2"][4] - .1, had=W["m3"][6] - .1, shop=W["m4"][-1] - .15, mine=W["m5"][-2] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.02, rustle(.3), .4); e.put(B["town"], pop(600), .5); bang(B["real"], .8); magic(B["real"] + .05, .4)
e.put(B["copy"], click(), .6); e.put(B["copy"] + .05, rustle(.2), .3); bang(B["copy"] + .28, .7); e.put(end["t1"] + .1, vibes(330, .5), .3)
bang(at["m3"] + .5, .4); e.put(B["had"], rustle(.2), .4); magic(B["had"] + .2, .3); e.put(end["t2"] + .1, ding(1568), .3)
e.put(at["m4"], feet(1.2), .4); bang(B["shop"], .9); e.put(B["shop"] + .3, tuba(82, .6), .35); e.put(at["t3"], ding(1047), .4)
e.put(at["m5"], rustle(.3), .3); bang(B["mine"], .6); e.put(end["t4"] + .1, slide(.5), .2)
for k in range(14): e.put(B["last"] + .6 + k * .3, thump(120, .1), .35)
e.put(B["last"] + 1.6, creak(.4), .4); e.put(B["last"] + 3.3, ding(1319), .4); e.put(B["last"] + 3.6, ding(1047), .4)
e.finish([110, 440, 523.3, 659.3, 146.8, 440, 587.3, 698.5, 98, 392, 493.9, 698.5, 130.8, 392, 523.3, 659.3, 110, 523.3, 659.3, 880, 164.8, 415.3, 493.9, 659.3], 190, [(at["t1"] - .3, end["t1"] + .4), (at["t2"] - .3, end["t2"] + .4), (at["t3"] - .3, end["t3"] + .4), (at["t4"] - .3, end["t4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.12)
