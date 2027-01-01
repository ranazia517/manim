import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(may=W["p2"][5]-.05, joke=W["p2"][11]-.05, run=W["p3"][2]-.05, mim=W["p3"][7]-.05, copy=W["p3"][12]-.05, twe=W["p4"][5]-.05, four=W["p4"][13]-.05, safe=W["p5"][7]-.05, part=W["p5"][12]-.05, stamp=W["a5"][4] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


e.put(.1, horn(330, .2), .14); e.put(.35, horn(392, .25), .12); e.put(.75, pop(), .6); e.put(B["may"], ding(1320), .35); e.put(B["joke"], slide(.4), .3); e.put(at["c1"] - .2, squeak(), .15); e.put(B["run"], feet(.8), .5); e.put(B["mim"] - .2, slide(.3), .3); e.put(B["mim"] + .2, feet(1.4), .4); e.put(B["copy"], pop(600), .5)
[e.put(at["c2"] - .2 + i * .45, squeak(2400), .15) for i in range(4)]; [e.put(B["twe"] + i * .1, pop(500 + 80 * i), .4) for i in range(3)]; [e.put(B["four"] - .3 + i * .05, pop(420 + 40 * i), .3) for i in range(15)]; magic(B["safe"], .4); bang(B["part"] - .4, .5)
[e.put(at["c4"] - .1 + i * .4, thump(180, .1), .5) for i in range(5)]; e.put(B["last"] + .6, feet(1.4), .45); e.put(B["last"] + 2.2, pop(300), .6)
e.finish([220, 261.6, 329.6, 440, 196, 246.9, 293.7, 392, 174.6, 220, 261.6, 349.2, 164.8, 207.7, 246.9, 329.6], 252, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.1)
