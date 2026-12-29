import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.1, a1=.6, r2=.5, o1=.8, a2=.8, r3=.5, o2=.8, a3=.8, r4=.5, o3=.8, a4=.8, r5=.5, o4=.8, a5=1.8, o5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(eyes=W["r1"][-3] - .1, small=W["r2"][-2] - .1, km=W["r3"][0] - .05, mice=W["r4"][-1] - .15, forest=W["r5"][0] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def hoot(f=520, d=.22): s = T(d); return (np.sin(2 * np.pi * f * (1 - .06 * s / d) * s) + .3 * np.sin(4 * np.pi * f * s)) * .3 * np.sin(np.pi * s / d) ** .7
for k in range(4): e.put(.05 + k * .22, ding([1047, 1175, 1319, 1568][k]), .22)
e.put(B["eyes"], pop(420), .5); e.put(B["eyes"] + .15, hoot(), .5); e.put(B["eyes"] + .45, hoot(), .4)
e.put(B["small"], whistle(.3), .2)
e.put(at["o1"] - .35, rustle(), .4); e.put(end["o1"] + .05, hoot(470, .35), .4)
e.put(at["r3"], motor(2.2), .5); e.put(B["km"] + .8, thump(80, .2), .6)
e.put(at["o2"] - .3, motor(1.4), .3); e.put(at["o2"] + .5, thump(70, .3), .9)
for k in range(5): e.put(B["mice"] + k * .1, squeak(1100 + 90 * k), .15)
e.put(end["o3"] + .1, ding(2093), .5); e.put(end["o3"] + .3, ding(2093), .4)
for k in range(5): e.put(B["forest"] + .2 + k * .16, flap(), .35)
e.put(end["o4"] + .05, creak(.4), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, hoot(660), .4); e.put(B["stamp"] + .5, hoot(660), .35)
e.put(at["o5"] - .3, hoot(), .35)
e.put(end["a6"] + .05, hoot(560), .5); e.put(end["a6"] + .3, hoot(560), .4)
e.put(B["last"] + 1.2, hoot(440), .45); e.put(B["last"] + 1.45, hoot(440), .4); e.put(B["last"] + 2.9, rustle(), .4); e.put(B["last"] + 3.7, hoot(620), .45)
# A small winter song.
e.finish([130.8, 659.3, 784, 1046.5, 98, 587.3, 784, 987.8, 110, 659.3, 880, 1046.5, 82.4, 587.3, 659.3, 784, 87.3, 523.3, 698.5, 880, 98, 587.3, 784, 987.8], 244, [(at["o1"] - .3, end["o1"] + .5), (at["o2"] - .3, end["o2"] + .3), (at["o3"] - .3, end["o3"] + .5), (at["o4"] - .3, end["o4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.12)
