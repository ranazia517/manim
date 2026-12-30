import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(irish=W["p2"][5]-.05, s1=W["p3"][8]-.05, nw=W["p3"][9]-.05, s2=W["p3"][-1]-.05, year=W["p4"][4]-.05, turn=W["p4"][-5]-.05, statue=W["p5"][3]-.05, point=W["p5"][-4]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def smash(t, g=.8): e.put(t - .4, whoosh(), .4 * g); e.put(t, crunch(), g); [e.put(t + .05 + i * .07, ding(1800 + 350 * (i % 3)), .2 * g) for i in range(5)]
e.put(.55, creak(), .5); e.put(1.0, click(), .6); magic(B["irish"], .3); e.put(end["c1"], ding(988), .3)
smash(B["s1"]); e.put(B["nw"], click(), .6); smash(B["s2"], .7); e.put(at["c2"] + .1, tick(), .5)
e.put(B["year"], pop(), .4); e.put(B["turn"], creak(), .6); e.put(B["turn"] + .7, click(), .7); magic(B["turn"] + .8, .25)
bang(B["statue"], .8); e.put(B["point"], pop(), .5); e.put(end["c4"], squeak(700), .3)
for i in range(4): e.put(B["last"] + .5 + i * .75, click(), .7); e.put(B["last"] + .8 + i * .6, feet(.35), .5)
e.finish([196, 293.7, 392, 493.9, 196, 293.7, 392, 440, 220, 293.7, 370, 440, 196, 246.9, 293.7, 392], 252, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=flute, hat=.12)
