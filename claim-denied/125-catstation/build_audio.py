import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.1, r2=.5, r3=.5, r4=.5, r5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cat=W["r1"][-1] - .1, hat=W["r2"][3] - .05, office=W["r2"][-1] - .1, empty=W["r3"][0], many=W["r4"][1] - .05, pres=W["r5"][1] - .05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

def meow(t, g=.3): e.put(t, squeak(520), g); e.put(t + .12, squeak(430), g * .7)
e.put(.02, beep(523, .18), .25); e.put(.2, beep(659, .22), .25); bang(B["cat"]); meow(B["cat"] + .35)
e.put(B["hat"], thump(120, .15), .6); e.put(B["office"], ding(1319), .4); e.put(end["c1"] + .1, vibes(262, .5), .3)
e.put(at["r3"] - .1, motor(.6), .3); e.put(B["empty"] + .5, whistle(.8), .15); e.put(end["r3"] - .1, tuba(82, .5), .3); e.put(end["c2"] - .15, rustle(), .4)
e.put(B["many"], crowd(1.6, .5), .4); e.put(B["many"], patter(1.3), .4); bang(B["many"], .5); e.put(end["c3"], pop(500), .5)
e.put(B["pres"], brass(392, .2), .3); e.put(B["pres"] + .22, brass(523, .4), .3); bang(B["pres"], .5); e.put(end["c4"] + .1, slide(.4), .25)
e.put(B["last"] + .55, thump(70, .3), .6); meow(B["last"] + 1.3, .25); e.put(B["last"] + 2.6, creak(.4), .2); e.put(B["last"] + 3.3, ding(1047), .3)
e.finish([130.8, 392, 523.3, 659.3, 110, 392, 523.3, 587.3, 146.8, 440, 587.3, 698.5, 98, 392, 493.9, 587.3, 130.8, 523.3, 659.3, 784, 98, 493.9, 587.3, 784], 176, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.12)
