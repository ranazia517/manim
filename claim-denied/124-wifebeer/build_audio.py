import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.1, a1=.6, h2=.5, w1=.8, a2=.8, h3=.5, w2=.8, a3=.8, h4=.5, w3=.8, a4=.8, h5=.5, w4=.8, a5=1.8, w5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(beer=W["h1"][-1] - .1, carry=W["h2"][1] - .1, far=W["h3"][0] - .05, pool=W["h3"][-1] - .1, bag=W["h4"][-1] - .15, no=W["h5"][0] - .05, borrow=W["h5"][-2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, crowd(1.2, .4), .5)
for k in range(4): e.put(B["beer"] + k * .08, ding(1100 + 170 * k), .25)
e.put(B["carry"], whoosh(.25), .5); e.put(B["carry"] + .2, feet(.9), .6)
e.put(at["w1"] - .4, feet(.4), .4); e.put(end["w1"] + .05, slide(.4), .25)
e.put(B["far"], ding(988), .35); e.put(B["pool"], splash(.8), .8)
for k in range(5): e.put(at["w2"] - .4 + k * .09, drip(), .4)
e.put(end["w2"] + .05, splash(.4), .5)
e.put(B["bag"], thump(65, .4), .9); e.put(end["w3"] - .1, click(), .6); e.put(end["w3"] + .12, ding(1760), .45)
e.put(B["no"], pop(300), .5); e.put(B["borrow"], ding(1175), .35); e.put(end["w4"] + .1, tuba(82, .5), .35)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .2, crowd(.9, .4), .5)
e.put(at["w5"] - .4, feet(.4), .4)
e.put(B["last"] + .4, feet(1.2), .6); e.put(B["last"] + .5, horn(294, .25), .4); e.put(B["last"] + .85, horn(294, .25), .4); e.put(B["last"] + 1.6, squeak(300), .35); e.put(B["last"] + 2.4, ding(1319), .4); e.put(B["last"] + 3.2, feet(1.4), .6); e.put(B["last"] + 3.5, horn(294, .2), .3)
e.finish([110, 440, 554.4, 659.3, 146.8, 440, 587.3, 740, 82.4, 415.3, 493.9, 659.3, 110, 440, 554.4, 880, 146.8, 587.3, 740, 880, 82.4, 493.9, 587.3, 659.3], 216, [(at[i] - .35, end[i] + .35) for i in ("w1", "w2", "w3", "w4")] + [(B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .3)], sound=flute, hat=.18)
