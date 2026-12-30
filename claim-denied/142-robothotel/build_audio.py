import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(snore=W["p2"][-5]-.1, copy=W["p3"][-5]-.1, stuck=W["p4"][-1]-.15, extra=W["p5"][-6]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

e.put(.1, beep(660), .4); e.put(.25, beep(440), .4); bang(.8, .7); e.put(at["p2"], beep(880), .3); e.put(B["snore"], horn(90, .7), .35); e.put(B["snore"] + 1.0, beep(990), .4); e.put(B["snore"] + 1.15, beep(1320), .4)
e.put(end["c1"], beep(500), .3); bang(at["p3"] + .1, .4); e.put(B["copy"], slide(), .4); e.put(end["c2"], creak(.4), .4); e.put(at["p4"], motor(1.8), .3); bang(B["stuck"], .7); e.put(end["c3"], beep(700), .3); e.put(end["c3"] + .14, beep(600), .3)
for i in range(4): e.put(at["p5"] + .5 + i * .3, tick(), .6)
bang(B["extra"], .5); e.put(end["c4"], ding(1047), .25)
for i in range(3): e.put(B["last"] + 1.0 + i * .45, creak(.3), .5)
e.put(B["last"] + 2.6, whistle(.35), .3); bang(B["last"] + 2.95, .9); e.put(B["last"] + 3.0, ding(1568), .5)
e.finish([130.8, 311.1, 392, 523.3, 130.8, 311.1, 392, 523.3, 103.8, 311.1, 415.3, 523.3, 98, 293.7, 392, 493.9], 230, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=synth, hat=.16)
