import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(quick=W["p2"][2]-.05, cm=W["p2"][-3]-.05, wet=W["p3"][8]-.05, ready=W["p3"][-3]-.05, steady=W["p3"][-2]-.05, slow=W["p3"][-1]-.05, arc=W["p4"][0]-.05, two=W["p4"][5]-.05, off=W["p5"][-1]-.05, rides=W["p5"][-8]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


b0=at["p5"]; e.put(.1, crowd(2), .4); e.put(.1, brass(392, .2), .12); e.put(.35, brass(523, .35), .12); e.put(B["quick"], ding(1320), .35); e.put(B["cm"] - .3, slide(.4), .3); [e.put(at["c1"] + .1 + i * .6, drip(), .4) for i in range(3)]
e.put(B["wet"], splat(), .4); e.put(B["ready"], beep(440, .15), .16); e.put(B["steady"], beep(440, .15), .16); e.put(B["slow"], beep(880, .4), .16); e.put(B["slow"] + .2, crowd(1), .3); e.put(at["c2"] - .1, creak(1), .2)
magic(B["arc"], .5); e.put(B["arc"], brass(523, .4), .12); bang(B["two"], .4); bang(b0 + .8, .4); e.put(B["rides"], squeak(), .2); e.put(B["off"] - .1, pop(300), .6); e.put(at["c4"] - .2, horn(392, .25), .12)
e.put(B["last"] + .6, squeak(400), .1); e.put(B["last"] + 2.6, creak(1), .15)
e.finish([196, 246.9, 293.7, 246.9, 174.6, 220, 261.6, 220, 164.8, 196, 246.9, 196, 146.8, 185, 220, 293.7], 300, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=tuba, hat=.12)
