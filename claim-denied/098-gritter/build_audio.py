import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.1, a1=.6, l1=.5, a2=.7, d2=.5, l2=.5, a3=.7, d3=.5, l3=.5, a4=.7, d4=.5, a5=1.8, l4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gritty=W["d1"][5] - .1, bang=W["d1"][-2] - .05, bang2=W["d1"][-1] - .05, con=W["l1"][-1] - .1, two=W["d2"][1] - .1, sp=W["l2"][-2] - .1, slip=W["d3"][-1] - .1, map=W["l3"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def grit(d): x = noise(d); m = (np.random.default_rng(4).random(len(x)) > .985).astype(float); return lp(x * m * 6, 2) * .8 + lp(x, 3) * .12
e.put(.02, motor(end["d1"]), .22); e.put(B["bang"], thump(80, .3), 1); e.put(B["bang2"], thump(70, .4), 1); e.put(B["bang2"] + .05, horn(220, .5), .25)
for k in range(5): e.put(at["l1"] - .1 + k * .13, pop(480 + 60 * k), .35)
e.put(B["con"], ding(1568), .35); e.put(B["con"] + .1, crowd(1, 1), .3)
for k in range(6): e.put(B["two"] + k * .22, horn([196, 247, 294][k % 3], .16), .16)
e.put(at["d2"], motor(end["d2"] - at["d2"]), .2)
for k in range(6): e.put(B["sp"] + k * .1, ding(1400 + 160 * k), .2)
e.put(at["d3"] - .1, grit(end["d3"] - at["d3"]), .5); e.put(B["slip"], squeak(420), .2)
for k in range(4): e.put(at["l3"] + k * .4, beep(1500, .06), .18)
e.put(B["map"], ding(1319), .35)
e.put(at["d4"] - .2, crowd(1, 1), .25)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .05, splat(), .3); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["last"] + .45, whoosh(1), .35)
for k in range(5): e.put(B["last"] + .6 + k * .3, motor(.2), .3)
e.put(B["last"] + 1.5, rustle(), .35); e.put(B["last"] + 2.4, motor(1.6), .35); e.put(B["last"] + 2.7, grit(1.2), .8); e.put(B["last"] + 3.0, horn(220, .3), .25); e.put(B["last"] + 4.2, ding(1319), .3)
# A small reel for a heavy lorry.
e.finish([220, 880, 987.8, 1108.7, 880, 659.3, 196, 784, 880, 987.8, 784, 587.3, 146.8, 740, 880, 1174.7, 880, 740, 164.8, 830.6, 987.8, 1318.5, 987.8, 830.6], 282, [(B["bang"] - .1, B["bang2"] + .6), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=pluck, hat=.13)
