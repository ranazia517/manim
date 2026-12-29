import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(w1=.1, a1=.6, w2=.5, e1=.8, a2=.8, w3=.5, e2=.8, a3=.8, w4=.5, e3=.8, a4=.8, w5=.5, e4=.8, a5=1.8, e5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(bury=W["w1"][3] - .1, broken=W["w1"][-1] - .1, elf=W["w2"][1] - .1, flood=W["w3"][2] - .1, stop=W["w3"][-1] - .1, mud=W["w4"][-1] - .15, dig=W["w5"][1] - .05, wash=W["w5"][-2] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
e.put(.02, motor(.8), .4); e.put(B["bury"], crunch(), .6); e.put(B["bury"] + .1, thump(70, .4), .7); e.put(B["broken"], thump(100, .3), .9); e.put(B["broken"] + .05, creak(.4), .5)
magic(B["elf"], .4); e.put(at["e1"] - .35, creak(.3), .4); e.put(end["e1"] + .05, tuba(82, .5), .3)
e.put(B["flood"], splash(.9), .7); e.put(B["stop"] - .7, motor(.5), .5); e.put(B["stop"], slide(.5), .3); e.put(B["stop"] + .25, thump(90, .25), .7)
e.put(end["e2"] + .04, click(), .7); magic(end["e2"] + .1, .3); e.put(end["e2"] + .3, thump(60, .4), .4)
e.put(B["mud"] - .3, slide(.35), .4); e.put(B["mud"] + .08, splat(), .9)
e.put(at["e3"] - .3, horn(330, .12), .3); e.put(end["e3"] + .05, creak(.3), .3)
for k in range(2): e.put(B["dig"] + k * .22, crunch(), .5)
e.put(B["wash"], noise(.9) * .18, 1); e.put(B["wash"] + .9, ding(1568), .3)
e.put(end["e4"] + .05, squeak(500), .4); e.put(end["e4"] + .2, squeak(620), .35)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)
e.put(B["last"] + .6, thump(70, .3), .7); magic(B["last"] + .65, .4); e.put(B["last"] + 1.5, creak(.4), .5); e.put(B["last"] + 3.3, ding(1319), .4); e.put(B["last"] + 3.6, ding(1047), .4)
e.finish([146.8, 440, 587.3, 698.5, 130.8, 440, 523.3, 659.3, 116.5, 440, 587.3, 698.5, 110, 440, 554.4, 659.3, 146.8, 587.3, 698.5, 880, 110, 554.4, 659.3, 784], 202, [(at["e1"] - .3, end["e1"] + .4), (at["e2"] - .3, end["e2"] + .5), (at["e3"] - .3, end["e3"] + .3), (at["e4"] - .3, end["e4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.12)
