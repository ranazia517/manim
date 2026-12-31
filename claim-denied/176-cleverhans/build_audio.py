import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(foot=W["p2"][6]-.05, plus=W["p2"][7]-.05, minus=W["p2"][8]-.05, date=W["p2"][-1]-.05, nothing=W["p3"][-1]-.05, eyes=W["p4"][4]-.05, wrong=W["p4"][-1]-.05, moved=W["p5"][9]-.05, nobody=W["p5"][13]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def tok(t, g=.7): e.put(t, thump(240, .1), g); e.put(t, tick(), g * .5)
[tok(.3 + i * .4) for i in range(4)]; [tok(at["p2"] + .55 + i * .5, .5) for i in range(5)]; e.put(B["date"], ding(1320), .35); [tok(W["c1"][3 + i], .6) for i in range(4)]
bang(B["nothing"], .4); e.put(at["c2"] - .2, brass(392, .2), .1); e.put(at["c2"] + .05, brass(494, .25), .1); e.put(B["eyes"], whoosh(), .4); [tok(B["eyes"] + .6 + i * .45, .5) for i in range(5)]; e.put(B["wrong"], beep(180, .4), .2); e.put(at["c3"] - .2, slide(.5), .2)
e.put(B["moved"] - .3, squeak(), .15); magic(B["moved"], .3); bang(B["nobody"], .4); e.put(at["c4"] - .2, pop(500), .4); [tok(B["last"] + .75 + i * .34, .6) for i in range(5)]; magic(B["last"] + 2.6, .5); e.put(B["last"] + 2.6, ding(1320), .4)
e.finish([174.6, 220, 261.6, 220, 146.8, 174.6, 220, 174.6, 196, 246.9, 293.7, 246.9, 130.8, 164.8, 196, 261.6], 244, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.11)
