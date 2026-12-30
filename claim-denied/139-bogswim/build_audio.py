import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(back=W["p2"][-3]-.1, face=W["p3"][-8]-.1, five=W["p4"][-7]-.1, toad=W["p5"][-8]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.1, splash(), .5); magic(.6, .35); bang(at["p2"] + .2, .5); e.put(B["back"], whoosh(.6), .4); e.put(end["c1"], drip(), .5)
bang(at["p3"] + .15, .6); e.put(B["face"], splash(), .5); e.put(end["c2"], drip(), .4)
for i in range(6): e.put(at["p4"] + i * .22, tick(), .4)
magic(B["five"], .5); e.put(at["p4"], crowd(2.6, .4), .3); e.put(end["c3"], gulp(), .4); bang(at["p5"] + .3, .4); e.put(B["toad"], squeak(420), .4); e.put(end["c4"], tuba(82, .5), .3)
e.put(B["last"] + 1.0, boom(), .3); e.put(B["last"] + 1.5, splash(), .8); e.put(B["last"] + 1.65, splat(), .7); e.put(B["last"] + 3, drip(), .5)
e.finish([196, 392, 493.9, 587.3, 196, 392, 493.9, 587.3, 261.6, 392, 523.3, 659.3, 146.8, 370, 440, 587.3], 240, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.13)
