import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(hund=W["p2"][-4]-.1, rnd=W["p3"][-3]-.1, stiff=W["p4"][-5]-.1, roll=W["p5"][-7]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

for i in range(3): e.put(.35 + i * .17, thump(150 + 30 * i, .12), .5)
magic(.9, .35)
for i in range(12): e.put(at["p2"] + .2 + i * .14, pop(), .4)
bang(B["hund"], .5); e.put(end["c1"], squeak(500), .25); e.put(B["rnd"], ding(1319), .4); e.put(end["c2"], tuba(82, .5), .3); e.put(at["p4"], gulp(), .5); e.put(B["stiff"], creak(), .5); e.put(end["c3"], thump(170, .12), .6)
bang(at["p5"] + .2, .4); e.put(B["roll"], slide(1.0), .4); e.put(end["c4"], rustle(), .3)
for i in range(8): e.put(B["last"] + .9 + i * .18, thump(130 + 14 * i, .12), .5)
e.put(B["last"] + 2.9, pop(), .5); e.put(B["last"] + 3.2, tick(), .5); e.put(B["last"] + 3.35, tick(), .4)
e.finish([174.6, 349.2, 440, 523.3, 174.6, 349.2, 440, 523.3, 233.1, 349.2, 466.2, 587.3, 130.8, 329.6, 392, 523.3], 238, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.13)
