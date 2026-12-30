import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.1, r2=.5, r3=.5, r4=.5, r5=.5, h1=.8, h2=.8, h3=.8, h4=.8, h5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(won=W["r1"][-1] - .1, pub=W["r2"][4] - .1, wales=W["r2"][-1] - .1, hill=W["r3"][2] - .1, mud=W["r3"][-1] - .1, ban=W["h2"][-1] - .15, race=W["r4"][-1] - .1, money=W["r5"][-2] - .05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

def gallop(t, d, g=.4):
    k = 0
    while k * .1 < d:
        if k % 4 != 3: e.put(t + k * .1, thump(150, .08), g)
        k += 1
def neigh(t, g=.3):
    for i in range(5): e.put(t + i * .07, squeak(700 - i * 60), g)
gallop(.02, 1.3, .45); magic(B["won"], .4); e.put(B["won"], crowd(1.2, .5), .4)
e.put(at["r2"] - .1, crowd(1.4, .3), .3); bang(B["pub"], .6); bang(B["wales"], .5); neigh(end["h1"] + .05, .16)
e.put(at["r3"], feet(1.6), .4); e.put(B["hill"], creak(.3), .3); e.put(B["mud"], splat(), .8); e.put(B["ban"], pop(420), .5)
for k in range(6): e.put(at["r4"] + k * .16, tick(), .4)
bang(B["race"], .8); magic(B["race"] + .1, .3); e.put(end["h3"] - .05, munch(), .5)
e.put(at["r5"] + .1, whoosh(.3), .4); e.put(B["money"], crowd(1.0, .5), .4); magic(B["money"], .3); e.put(at["h4"] - .3, slide(.4), .25)
gallop(B["last"] + .6, 4.0, .35); neigh(B["last"] + .9, .16); e.put(B["last"] + 4.6, ding(1319), .4)
e.finish([98, 392, 493.9, 587.3, 98, 493.9, 587.3, 784, 130.8, 523.3, 659.3, 784, 146.8, 440, 587.3, 740, 98, 587.3, 493.9, 392, 146.8, 440, 587.3, 880], 216, [(at["h1"] - .3, end["h1"] + .4), (at["h2"] - .3, end["h2"] + .4), (at["h3"] - .3, end["h3"] + .4), (at["h4"] - .3, end["h4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.14)
