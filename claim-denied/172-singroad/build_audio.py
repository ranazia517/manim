import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(no=W["p2"][2]-.05, lines=W["p2"][6]-.05, wheels=W["p2"][12]-.05, tell=W["p3"][4]-.05, but=W["p3"][6]-.05, wrong=W["p3"][-1]-.05, city=W["p4"][10]-.05, days=W["p4"][-2]-.05, want=W["p5"][3]-.05, built=W["p5"][9]-.05, far=W["p5"][11]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def tellit(t, g=.13, bad=0):
    G, C, D, E4 = 392, 523.3, 587.3, 659.3
    seq = [(0, G), (.1, G), (.2, G), (.4, G), (.5, G), (.6, G), (.8, G), (.9, G), (1.0, C), (1.2, D), (1.4, E4)]
    for i, (d, f) in enumerate(seq): e.put(t + d, horn(f * (1.0 if not bad or i % 3 else 1.09), .1), g)
tellit(.3, .1); e.put(.05, motor(2.4), .25); bang(B["no"], .4); e.put(B["lines"] - .2, motor(3), .25); tellit(B["wheels"], .08); tellit(at["c1"] - .2, .08); magic(B["tell"], .3); e.put(B["tell"] - .05, whistle(.15), .1); e.put(B["tell"] + .05, thump(180, .1), .6); tellit(B["but"], .1, 1); bang(B["wrong"], .4)
tellit(at["p4"], .08, 1); tellit(at["p4"] + 1.7, .06, 1); e.put(B["city"] - .2, motor(1.6), .35); bang(B["days"], .5); e.put(at["p5"], crowd(2), .35); magic(B["built"], .4); e.put(B["built"], motor(2.5), .25); tellit(B["far"] + .2, .07); tellit(at["c4"] - .1, .1)
e.put(B["last"] + .6, motor(4.5), .3); tellit(B["last"] + 1, .1, 1); tellit(B["last"] + 2.8, .1, 1)
e.finish([196, 246.9, 293.7, 392, 174.6, 220, 261.6, 349.2, 196, 246.9, 293.7, 392, 146.8, 185, 220, 293.7], 232, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.1)
