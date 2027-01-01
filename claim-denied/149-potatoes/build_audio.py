import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(name=W["p1"][7]-.05, pot=W["p3"][2]-.05, os=W["p3"][9]-.1, kept=W["p4"][-2]-.05, won=W["p5"][1]-.05, derby=W["p5"][-1]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

for i in range(4): e.put(.15 + i * .2, tick(), .5)
bang(B["name"], .6); e.put(at["p2"] + .2, thump(70, .3), .5); e.put(at["p2"] + 1.8, rustle(), .4); e.put(end["c1"], squeak(500), .3); e.put(B["pot"], pop(), .6)
for i in range(8): e.put(B["os"] + i * .13, pop(), .5)
e.put(end["c2"], rustle(), .3); e.put(at["p4"] + .4, crowd(.8, .3), .3); bang(B["kept"], .6); e.put(end["c3"], squeak(450), .3)
for i in range(12): e.put(at["p5"] + .1 + i * .14, tick(), .4)
magic(B["won"], .4); e.put(B["derby"], crowd(1.0, .3), .4); e.put(end["c4"], crunch(), .4)
for i in range(8): e.put(B["last"] + .8 + i * .22, pop(), .5)
e.put(B["last"] + 2.6, slide(.4), .4); bang(B["last"] + 2.9, .7); e.put(B["last"] + 3.4, squeak(520), .3)
e.finish([196, 392, 493.9, 587.3, 196, 392, 493.9, 587.3, 261.6, 392, 523.3, 659.3, 146.8, 370, 440, 587.3], 250, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=brass, hat=.18)
