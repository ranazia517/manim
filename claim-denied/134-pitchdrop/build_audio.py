import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(fell=W["p1"][-3] - .3, year=W["p2"][-3] - .1, hund=W["p3"][-2] - .1, drink=W["p4"][-7] if len(W["p4"]) > 12 else W["p4"][6], cam=W["p4"][-3] - .3, ten=W["p5"][-7] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


e.put(B["fell"] + .2, drip(), .7); e.put(B["fell"] + .22, splat(), .3); bang(B["year"], .5)
for i in range(9): e.put(at["p3"] - .15 + (i + 1) / 6, pop(), .4)
bang(B["hund"], .5); e.put(end["c1"] + .05, creak(), .4); e.put(end["c2"] + .1, vibes(262, .5), .3)
e.put(B["drink"], gulp(), .5); e.put(B["drink"] + .3, drip(), .6); e.put(B["cam"] + .5, click(), .8); e.put(B["cam"] + .9, drip(), .6); e.put(end["c3"] + .1, tuba(82, .5), .3)
for i in range(4): e.put(at["p5"] + i * .7, beep(988, .08), .12)
bang(B["ten"], .5); e.put(end["c4"] + .05, creak(), .4)
for i in range(6): e.put(B["last"] + .8 + i * .5, tick(), .4)
e.put(B["last"] + 4.05, drip(), .8); e.put(B["last"] + 4.1, splat(), .3); e.put(B["last"] + 4.4, tuba(98, .4), .3)
e.finish([98, 392, 466.2, 587.3, 98, 392, 466.2, 587.3, 130.8, 392, 523.3, 622.3, 146.8, 370, 440, 587.3], 216, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.14)
