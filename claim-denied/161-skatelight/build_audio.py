import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(fall=W["p2"][5]-.05, few=W["p2"][-6]-.05, ton=W["p3"][2]-.05, push=W["p3"][5]-.05, spd=W["p4"][0], tort=W["p4"][-3]-.05, sev=W["p5"][3]-.05, safe=W["p5"][-5]-.05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def gull1(t, g=.3): e.put(t, gull(), g)
e.put(.05, creak(), .6); e.put(.1, motor(.9), .3); bang(.9, .5); gull1(at["a1"], .15)
for i in range(4): e.put(B["fall"] + i * .22, crunch(), .4)
bang(B["few"], .6); e.put(at["c1"] - .2, creak(), .4); gull1(end["c1"], .3); bang(B["ton"], .9); e.put(B["push"], creak(), .5); e.put(B["push"], motor(1.2), .25); e.put(end["c2"], gulp(), .5)
e.put(B["spd"], motor(.9), .25); e.put(B["tort"], patter(.8) if True else 0, .4); magic(B["tort"], .25); e.put(at["c3"], whoosh(), .4); magic(B["sev"], .25); magic(B["safe"], .35); e.put(end["c4"], creak(), .35)
e.put(B["last"] + .5, motor(1.0), .35); e.put(B["last"] + 1.65, squeak(700), .4); bang(B["last"] + 1.9, .9); gull1(B["last"] + 2.8, .3)
e.finish([174.6, 220, 261.6, 349.2, 130.8, 196, 261.6, 329.6, 146.8, 220, 293.7, 349.2, 130.8, 233.1, 293.7, 329.6], 236, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.1)
