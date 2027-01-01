import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(e1=.1, a1=.6, e2=.5, n1=.8, a2=.8, e3=.5, n2=.8, a3=.8, e4=.5, n3=.8, a4=.8, e5=.5, n4=.8, a5=1.8, n5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(one=W["e1"][-2] - .1, police=W["e2"][2] - .1, shop=W["e2"][5] - .1, tun=W["e3"][-1] - .1, km=W["e4"][-2] - .1, never=W["e5"][-3] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def snore(f=70, d=.8): s = T(d); return lp(noise(d), 9) * (.5 + .5 * np.sign(np.sin(2 * np.pi * f * .5 * s))) * np.sin(np.pi * s / d) * 1.2
e.put(.02, thump(80, .3), .6)
for k in range(6): e.put(.15 + k * .16, click(), .4)
e.put(B["one"], ding(1047), .4)
e.put(B["police"], pop(420), .5); e.put(B["police"] + .1, beep(880, .1), .2); e.put(B["shop"], pop(520), .5); e.put(B["shop"] + .1, ding(1568), .35)
e.put(at["n1"] - .35, snore(), .5); e.put(end["n1"] + .02, snore(90, .7), .5)
for k in range(8): e.put(at["e3"] + k * .15, tick(), .4)
e.put(B["tun"], whoosh(.5), .4)
for k in range(5): e.put(at["n2"] - .3 + k * .22, rustle(), .22)
e.put(at["e4"], motor(1.8), .45); e.put(B["km"], horn(330, .3), .25)
e.put(at["n3"] - .35, creak(.4), .5); e.put(end["n3"] + .05, thump(70, .4), .9)
e.put(at["e5"] - .1, whoosh(.9), .3); e.put(at["e5"] + .8, whoosh(1.0), .3)
e.put(end["n4"] + .1, tuba(82, .5), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(784), .35)
for k in range(3): e.put(at["n5"] - .4 + k * .13, thump(180, .1), .6)
for k in range(3): e.put(B["last"] + .5 + k * .18, thump(180, .1), .7)
e.put(B["last"] + 1.25, creak(.5), .6)
for k in range(7): e.put(B["last"] + 1.7 + k * .09, pop(300 + 40 * k), .3)
e.put(B["last"] + 3.5, thump(85, .3), .9)
for k in range(3): e.put(B["last"] + 4.1 + k * .16, thump(180, .1), .6)
# Music through the wall.
e.finish([73.4, 370, 440, 554.4, 110, 440, 554.4, 659.3, 98, 392, 493.9, 587.3, 110, 440, 493.9, 554.4, 92.5, 370, 440, 554.4, 98, 493.9, 110, 554.4], 236, [(at["n1"] - .3, end["n1"] + .5), (at["n2"] - .3, end["n2"] + .3), (at["n3"] - .3, end["n3"] + .4), (at["n4"] - .3, end["n4"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.13)
