import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, a1=.6, m2=.5, u1=.8, a2=.8, m3=.5, u2=.8, a3=.8, m4=.5, u3=.8, a4=.8, m5=.5, u4=.8, a5=1.8, u5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(ban=W["m1"][5] - .1, works=W["m2"][-1] - .1, year=W["m3"][1] - .1, swarm=W["m3"][-2] - .3, tow=W["m4"][-1] - .15, yes=W["m5"][0] - .05, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def hum(d, f=330, w=5): s = T(d); return .16 * np.sin(2 * np.pi * np.cumsum(f + 60 * np.sin(2 * np.pi * w * s)) / SR) * np.minimum(1, np.minimum(s / .1, (d - s) / .1))
e.put(.02, hum(1.6), .7); e.put(B["ban"], thump(80, .35), .9); e.put(B["ban"] + .15, slide(.4), .3)
e.put(B["works"], ding(1319), .35)
e.put(at["u1"] - .3, hum(.5, 420), .6); e.put(end["u1"] + .05, gulp(), .4)
e.put(B["year"], rustle(), .4)
for k in range(6): e.put(B["swarm"] + k * .12, hum(.3, 380 + 60 * k, 8), .5)
e.put(end["u2"] + .1, whistle(.3), .15)
e.put(B["tow"], motor(.9), .5); e.put(B["tow"] + .1, creak(.4), .5)
e.put(at["u3"] - .25, beep(900, .1), .25); e.put(at["u3"] - .1, beep(900, .1), .25); e.put(end["u3"] + .1, rustle(), .4)
e.put(B["yes"], ding(1047), .35); e.put(B["yes"] + .12, ding(1319), .3)
e.put(at["u4"] - .3, hum(.6, 300), .6); e.put(end["u4"] + .02, whoosh(.5), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(784), .35)
e.put(at["u5"] - .3, hum(.5, 350), .5)
for k in range(5): e.put(B["last"] + .5 + k * .09, tick(), .5)
e.put(B["last"] + 1.05, rustle(), .5); e.put(B["last"] + 1.4, thump(150, .15), .7); e.put(B["last"] + 2.9, hum(1.0, 500, 9), .7); e.put(B["last"] + 3.3, thump(70, .3), .6); e.put(B["last"] + 3.9, whoosh(.6), .5)
# A village waltz with visitors.
e.finish([130.8, 659.3, 784, 98, 587.3, 698.5, 130.8, 659.3, 784, 98, 587.3, 987.8, 110, 523.3, 659.3, 146.8, 587.3, 698.5, 98, 587.3, 784, 130.8, 659.3, 1046.5], 232, [(at["u1"] - .3, end["u1"] + .3), (at["u2"] - .3, end["u2"] + .3), (at["u3"] - .3, end["u3"] + .3), (at["u4"] - .3, end["u4"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi if "harpsi" in globals() else pluck, hat=.1)
