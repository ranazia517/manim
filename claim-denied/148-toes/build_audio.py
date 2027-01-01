import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(push=W["p2"][6]-.05, shoes=W["p3"][0]-.05, floor=W["p3"][5]-.1, nurse=W["p3"][8]-.05, win=W["p4"][-1]-.1, four=W["p5"][3]-.05, ice=W["p5"][9]-.05, won=W["p5"][13]-.05, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.1, crowd(1.4, .3), .4); magic(1.2, .4); e.put(at["p2"] + .2, creak(), .4); bang(B["push"] + .3, .8); e.put(end["c1"], rustle(), .4); bang(B["shoes"], .6); e.put(B["floor"], thump(60, .3), .6); e.put(B["nurse"], ding(1319), .4)
e.put(end["c2"], squeak(1200), .25); e.put(at["p4"] + .2, pour(.6), .3); e.put(B["win"], crowd(1.0, .3), .4); e.put(end["c3"], crowd(.5, .1), .2)
for i in range(4): e.put(B["four"] + i * .1, crunch(), .4)
e.put(B["ice"], splash(), .6); e.put(B["won"], ding(1568), .5); e.put(B["won"], crowd(1.0, .3), .4); e.put(end["c4"], drip(), .3)
e.put(B["last"] + .9, rustle(), .5); e.put(B["last"] + 1.4, pop(), .8); e.put(B["last"] + 1.8, slide(.8), .4); e.put(B["last"] + 2.9, thump(55, .5), 1.0)
e.finish([164.8, 329.6, 415.3, 493.9, 164.8, 329.6, 415.3, 493.9, 220, 440, 554.4, 659.3, 246.9, 440, 493.9, 622.3], 236, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=brass, hat=.2)
