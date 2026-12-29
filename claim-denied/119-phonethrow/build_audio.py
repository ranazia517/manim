import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(t1=.1, a1=.6, t2=.5, p1=.8, a2=.8, t3=.5, p2=.8, a3=.8, t4=.5, p3=.8, a4=.8, t5=.5, p4=.8, a5=1.8, p5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(throw=W["t1"][4] - .1, fin=W["t2"][-1] - .15, far=W["t3"][-3] - .1, land=end["t3"] - .1, recycle=W["t4"][-4] - .1, style=W["t5"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def buzz(d=.4): s = T(d); return np.sign(np.sin(2 * np.pi * 95 * s)) * .16 * (np.sin(2 * np.pi * 11 * s) > -.3)
def tune(t, g=.3):
    for i, f in enumerate([1319, 1175, 740, 830, 1109, 988, 587, 659]): e.put(t + i * .1, beep(f, .09), g)
e.put(.02, crowd(1.4, .35), .4); e.put(B["throw"], whoosh(.5), .8); e.put(B["throw"] + .1, slide(.6), .3)
e.put(B["fin"], brass(523, .3), .25); e.put(B["fin"] + .2, brass(698, .3), .25)
e.put(at["p1"] - .35, buzz(), .5); e.put(end["p1"] + .05, tuba(82, .5), .3)
e.put(at["t3"], whoosh(.8), .5); e.put(B["far"], ding(1319), .4); e.put(B["land"], thump(90, .25), .8); e.put(B["land"] + .03, crunch(), .4)
e.put(at["p2"] - .3, buzz(.25), .4); e.put(end["p2"] + .04, click(), .8); e.put(end["p2"] + .14, tick(), .7)
e.put(B["recycle"], ding(988), .3)
for k in range(4): e.put(B["recycle"] + .2 + k * .15, click(), .5)
e.put(at["p3"] - .6, tick(), .2); e.put(end["p3"] + .05, beep(1047, .1), .25); e.put(end["p3"] + .18, beep(1319, .1), .25)
for k in range(3): e.put(B["style"] - .1 + k * .12, ding(1200 + 130 * k), .25)
for k in range(3): e.put(at["p4"] - .35 + k * .17, whoosh(.16), .45)
e.put(end["p4"] + .05, crowd(.7, .3), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
for k in range(3): e.put(B["stamp"] + .25 + k * .22, beep(480, .12), .25)
tune(at["p5"] - .85, .22)
tune(B["last"] + .5, .3); e.put(B["last"] + 1.6, whoosh(.5), .8); e.put(B["last"] + 1.7, slide(.8), .35); e.put(B["last"] + 3.1, thump(80, .2), .5); e.put(B["last"] + 3.15, pluck(300, .3), .3); tune(B["last"] + 3.6, .14)
# A Finnish run-up.
e.finish([110, 440, 523.3, 659.3, 146.8, 440, 587.3, 698.5, 82.4, 415.3, 493.9, 659.3, 110, 440, 659.3, 880, 87.3, 440, 523.3, 698.5, 82.4, 493.9, 587.3, 659.3], 206, [(at["p1"] - .3, end["p1"] + .3), (at["p2"] - .3, end["p2"] + .3), (at["p3"] - .3, end["p3"] + .3), (at["p4"] - .4, end["p4"] + .3), (B["stamp"] - .2, B["stamp"] + .9), (at["p5"] - .9, at["p5"]), (at["a6"] - .3, B["last"] + .5)], sound=synth, hat=.15)
