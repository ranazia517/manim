import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(own=W["p1"][4]-.05, purp=W["p1"][-1]-.05, two=W["p2"][10]-.05, one=W["p2"][15]-.05, dr=W["p3"][4]-.05, ext=W["p3"][8]-.05, dbl=W["p3"][-1]-.05, any=W["p4"][7]-.05, both=W["p4"][-2]-.05, sc=W["p5"][2]-.05, four=W["p5"][9]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def cheer(t, d=1.2, g=.35): e.put(t, crowd(d), g)
def ref(t, g=.16): e.put(t, whistle(.35), g)
e.put(.35, thump(120, .15), .9); cheer(.9, 1.6, .5); e.put(B["purp"], ding(1568), .3); ref(at["p2"] - .1); bang(B["two"], .5); e.put(B["one"], drip(), .5); e.put(at["c1"] - .2, slide(.3), .3)
e.put(B["dr"], ding(1175), .3); ref(B["ext"]); magic(B["dbl"], .4); e.put(at["c2"] - .2, creak(), .15); cheer(at["p4"], 3, .25); [e.put(at["p4"] + .3 + i * .7, thump(120, .12), .6) for i in range(5)]; bang(B["both"], .5)
[e.put(at["c3"] - .1 + i * .72, thump(130, .14), .8) for i in range(3)]; e.put(B["sc"] - .15, thump(120, .15), .9); cheer(B["sc"] + .3, 2, .55); magic(B["four"], .4); e.put(at["c4"] - .2, rustle(), .4)
e.put(B["last"] + .55, thump(130, .12), .5); e.put(B["last"] + 1.1, pop(), .7); e.put(B["last"] + 1.55, thump(120, .15), .8); cheer(B["last"] + 2.1, 1.8, .5); ref(B["last"] + 2.1)
e.finish([261.6, 329.6, 392, 523.3, 220, 261.6, 329.6, 440, 174.6, 220, 261.6, 349.2, 196, 246.9, 293.7, 392], 232, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.2)
