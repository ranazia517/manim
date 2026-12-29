import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(w1=.1, a1=.6, w2=.5, d1=.7, w3=.5, a2=.7, p1=.6, w4=.6, a3=.7, w5=.5, a4=.7, w6=1.3, a5=1.7, w7=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(me=W["w1"][-1] - .1, swap=W["w2"][3] - .05, on=W["w2"][-3] - .05, miss=W["d1"][-1] - .1, yel=W["w3"][-1] - .1, dark=W["p1"][2] - .1, fifty=W["w5"][0], sun=W["w5"][-2] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def wind(d): s = T(d); return lp(noise(d), 90) * 3 * (.6 + .4 * np.sin(2 * np.pi * .5 * s)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
def heli(d): s = T(d); return lp(noise(d), 40) * 3 * (.5 + .5 * np.sign(np.sin(2 * np.pi * 11 * s))) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
e.put(.02, click(), .6); e.put(.05, wind(end["w1"]), .16); e.put(B["me"], pop(640), .6); e.put(B["me"] + .05, ding(1319), .3)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["w2"] - .2, motor(.8), .3); e.put(B["swap"], whoosh(.4), .5); e.put(B["swap"] + .15, pop(700), .5); e.put(B["on"], feet(.6), .5)
for i in range(4): e.put(at["d1"] - .3 + i * .17, tick(), .4)
e.put(B["miss"], beep(880, .16), .3); e.put(B["miss"] + .2, beep(880, .16), .3)
e.put(B["yel"], pop(560), .5)
e.put(at["p1"] - .25, rustle(), .5); e.put(B["dark"], thump(110, .25), .5); e.put(end["p1"] + .02, whistle(.35), .22)
e.put(at["w4"] - .25, click(), .6); e.put(at["w4"] - .2, wind(end["w4"] - at["w4"] + .5), .16)
e.put(at["w5"] - .2, heli(end["w5"] - at["w5"] + .4), .3); e.put(B["fifty"], thump(80, .3), .7); e.put(B["fifty"] + .5, motor(1.2), .25); e.put(B["sun"], ding(1047), .3)
e.put(at["w6"] - 1.1, rustle(), .4); e.put(at["w6"] - .45, pluck(330), .4); e.put(end["w6"] + .1, tuba(110, .5), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(at["w7"] - .3, pop(500), .4)
e.put(B["last"], whoosh(.5), .6); e.put(B["last"] + .1, feet(.6), .5); e.put(B["last"] + .7, click(), .5); e.put(B["last"] + .75, wind(3.2), .18); e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 3, pop(480), .3)
# A curious little mystery walk.
e.finish([123.5, 370, 440, 493.9, 440, 370, 98, 392, 493.9, 587.3, 493.9, 392, 110, 440, 554.4, 659.3, 554.4, 440], 208, [(B["miss"] - .1, end["d1"] + .3), (at["w6"] - 1.2, end["w6"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 2)], sound=vibes, hat=.1)
