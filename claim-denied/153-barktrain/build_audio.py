import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(woof=W["p1"][5]-.05, lick=W["p2"][7]-.05, iron=W["p2"][-1]-.05, ropes=W["p3"][3]-.05, lights=W["p3"][5]-.05, poo=W["p3"][-2]-.05, danger=W["p4"][3]-.05, barks=W["p4"][9]-.05, half=W["p5"][-4]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def woof(t, g=.6): e.put(t, brass(150, .16), g); e.put(t, thump(170, .12), g * .8); e.put(t + .02, horn(.1) if False else pop(), g * .3)
e.put(.05, whoosh(), .4); e.put(.2, motor(1.6), .25)
for k in (0, .3, .75, 1.05): woof(B["woof"] + .5 + k, .4)
e.put(B["lick"], slide(.3), .4); e.put(B["lick"] + .4, slide(.3), .35); e.put(B["iron"], ding(700), .3)
e.put(B["ropes"], creak(), .4); e.put(B["lights"], ding(1200), .3); e.put(B["poo"], splat(), .6); e.put(at["c2"], shimmer(), .3)
e.put(B["danger"], squeak(500), .4)
for k in (.6, .9, 1.4, 1.7): woof(B["barks"] + k, .4)
e.put(B["half"], feet(.7), .6); e.put(end["c4"], rustle(), .4)
for i in range(16): e.put(B["last"] + .9 + i * .16, ding(1500 if i % 2 else 1750), .22)
e.put(B["last"] + 1.3, feet(.7), .6); bang(B["last"] + 3.0, .4)
e.finish([146.8, 220, 293.7, 370, 146.8, 220, 293.7, 370, 196, 246.9, 293.7, 392, 220, 277.2, 329.6, 440], 236, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.12)
