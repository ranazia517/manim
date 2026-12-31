import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(door=W["p2"][5]-.05, turn=W["p2"][8]-.05, kept=W["p2"][-2]-.05, fif=W["p3"][3]-.05, onl=W["p3"][9]-.05, drink=W["p3"][-1]-.05, find=W["p4"][5]-.05, hedge=W["p4"][-1]-.05, clean=W["p5"][2]-.05, shelf=W["p5"][11]-.05, fam=W["p5"][-1]-.05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def hum(t, d, g=.05): e.put(t, lp(motor(d), 8), g)
hum(0, 2.2, .12); e.put(1.1, whoosh(), .4); e.put(1.5, ding(1568), .3); hum(at["p2"] - .1, 2.2); e.put(B["door"], beep(660), .35); e.put(B["turn"], beep(990), .35); hum(B["kept"] - .3, 1.2, .1); e.put(B["kept"], whoosh(), .5)
e.put(at["c1"] - .2, gull(), .12); [e.put(at["p3"] + i * .25, tick(), .5) for i in range(5)]; e.put(B["fif"], ding(1320), .4); e.put(B["onl"] - .5, pop(), .5); magic(B["drink"] - .4, .3); e.put(at["c2"] - .2, gulp(), .4)
e.put(at["p4"], ding(1175), .3); e.put(B["find"], rustle(.5), .6); magic(B["find"] + .1, .3); e.put(at["c3"] - .2, rustle(), .4); e.put(B["clean"], squeak(), .3); e.put(B["clean"] + .25, squeak(2700), .3); bang(B["shelf"] - .2, .5); magic(B["fam"], .35); e.put(at["c4"] - .2, beep(520), .2)
[hum(B["last"] + .7 + i * .35, 1.2, .07) for i in range(4)]; e.put(B["last"] + 1.4, ding(1760), .4); e.put(B["last"] + 1.9, pop(), .5)
e.finish([196, 246.9, 293.7, 392, 174.6, 220, 261.6, 349.2, 164.8, 207.7, 246.9, 329.6, 196, 233.1, 293.7, 392], 240, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.14)
