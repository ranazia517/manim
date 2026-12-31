import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(deep=W["p2"][4]-.05, far=W["p2"][8]-.05, span=W["p3"][4]-.05, din=W["p3"][-3]-.05, sch=W["p4"][-5]-.05 if len(W["p4"])<12 else W["p4"][6]-.05, sub=W["p4"][-2]-.05, km=W["p5"][2]-.05, phone=W["p5"][-6]-.05, bat=W["p5"][-1]-.05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def tone(a, b, d=.22):
    s = T(d); return np.sin(2 * np.pi * np.cumsum(a + (b - a) * s / d) / SR) * np.sin(np.pi * s / d) ** .5 * .5
def wh(t, seq, g=.12):
    for i, k in enumerate(seq): e.put(t + i * .24, tone(*{1: (1150, 1900), 2: (1900, 1350), 3: (1350, 2100)}[k]), g * .6)
wh(.05, [1, 2], .3); wh(1.2, [1, 2, 3], .22); e.put(B["deep"], whoosh(), .5); wh(B["far"] - .35, [1, 2], .25); wh(at["c1"] - .3, [1, 2], .22); magic(B["far"], .2)
[e.put(at["p3"] + .3 + i * .5, pop(), .4) for i in range(3)]; wh(B["din"] - .5, [1], .25); e.put(B["din"], ding(1319), .5); e.put(end["c2"], creak(), .2)
e.put(B["sch"], ding(1760), .5); e.put(B["sch"] + .15, ding(1760), .4); wh(at["c3"] - .25, [1], .2); wh(B["km"], [1, 2], .22); e.put(B["phone"] - .2, beep(), .3); e.put(B["phone"] + .1, beep(), .3); magic(B["bat"], .3)
wh(at["c4"] - .3, [1], .15); wh(end["c4"], [1, 2], .2); wh(B["last"] + .5, [1, 2, 3], .3); [e.put(B["last"] + 1.7 + i * .2, feet(.4), .35) for i in range(4)]; magic(B["last"] + 2.6, .3)
e.finish([220, 329.6, 440, 523.3, 196, 293.7, 392, 493.9, 174.6, 261.6, 349.2, 440, 164.8, 246.9, 329.6, 415.3], 250, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.12)
