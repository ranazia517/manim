import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cold=W["p2"][-6]-.1, bump=W["p3"][-1]-.1, coat=W["p4"][-1]-.1, aug=W["p5"][-6]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.05, motor(1.2), .3); bang(.7, .5); magic(.8, .35); e.put(at["p2"], whoosh(.8), .3); e.put(B["cold"], slide(), .5); e.put(end["c1"], tuba(82, .5), .3)
e.put(at["p3"], motor(2.4), .35); e.put(B["bump"], horn(), .4); e.put(end["c2"], tick(), .4); e.put(at["p4"], patter(2.6), .4); e.put(B["coat"], flap(), .5); e.put(end["c3"], drip(), .5); e.put(end["c3"] + .25, drip(), .4)
bang(at["p5"], .5); e.put(B["aug"], rustle(), .5); bang(B["aug"] + .05, .5); e.put(end["c4"], ding(1319), .2)
e.put(B["last"] + 1.0, squeak(900), .3); e.put(B["last"] + 1.3, whoosh(1.6), .6); e.put(B["last"] + 3, horn(), .3)
e.finish([164.8, 329.6, 493.9, 659.3, 164.8, 329.6, 493.9, 659.3, 146.8, 293.7, 440, 587.3, 123.5, 311.1, 493.9, 622.3], 236, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=synth, hat=.16)
