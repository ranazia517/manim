import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(we=W["p2"][-4]-.1, again=W["p3"][-3]-.1, name=W["p4"][-4]-.1, paw=W["p5"][-3]-.1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

for i in range(6): e.put(.1 + i * .13, click(), .5)
bang(.85, .5); magic(.9, .35); e.put(at["p2"], rustle(), .4)
for i in range(5): e.put(B["we"] + i * .1, pop(), .5)
e.put(end["c1"], squeak(700), .2); bang(at["p3"] + .1, .4)
for i in range(16): e.put(B["again"] - .4 + i * .1, click(), .5)
e.put(end["c2"], ding(1319), .2); bang(B["name"], .6); magic(B["name"], .4); e.put(end["c3"], tuba(82, .5), .3); e.put(at["p5"], rustle(), .4); e.put(B["paw"], splat(), .8); e.put(end["c4"], crunch(), .4); e.put(end["c4"] + .2, crunch(), .4)
e.put(B["last"] + 1.2, slide(.4), .4); e.put(B["last"] + 1.9, slide(.4), .4); e.put(B["last"] + 2.45, whistle(.4), .3); e.put(B["last"] + 2.85, crunch(), .9); bang(B["last"] + 2.85, .6)
e.finish([146.8, 349.2, 440, 587.3, 146.8, 349.2, 440, 587.3, 196, 392, 466.2, 587.3, 110, 329.6, 440, 554.4], 222, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.12)
