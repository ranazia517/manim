import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(open=W["p2"][4]-.05, nobody=W["p2"][10]-.05, roll=W["p3"][4]-.05, fast=W["p3"][-1]-.05, twenty=W["p4"][0]-.05, fell=W["p4"][5]-.05, metres=W["p4"][7]-.05, lived=W["p5"][6]-.05, ten=W["p5"][-2]-.05, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def jump(t): e.put(t, motor(.8), .4); e.put(t + .5, whoosh(), .5); e.put(t + 1.1, crunch(), .5); e.put(t + 1.1, thump(80, .3), .9)
jump(.15); e.put(B["open"] - .2, creak(1.6), .5); bang(B["nobody"], .4); e.put(at["c1"] - .2, creak(.6), .3); e.put(B["roll"], slide(.8), .3); e.put(B["fast"] - .8, motor(1.4), .4); magic(B["fast"], .3)
e.put(at["c2"] - .2, whoosh(), .4); e.put(at["c2"] + .5, pop(300), .4); e.put(B["twenty"], horn(330, .25), .14); jump(B["fell"] - .5); bang(B["metres"] + .5, .3); [e.put(at["c3"] - .1 + i * .6, thump(120, .2), .6) for i in range(3)]
magic(B["lived"], .4); e.put(B["ten"], ding(1320), .4); e.put(B["ten"] + .15, ding(1760), .3); e.put(at["c4"] - .2, horn(392, .2), .1)
e.put(B["last"] + .6, feet(2), .4); e.put(B["last"] + 2, creak(1.8), .5); e.put(B["last"] + 2.4, pop(), .4)
e.finish([130.8, 164.8, 196, 261.6, 146.8, 174.6, 220, 293.7, 123.5, 146.8, 196, 246.9, 130.8, 164.8, 196, 261.6], 230, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=organ, hat=.08)
