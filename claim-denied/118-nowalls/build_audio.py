import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.1, a1=.6, h2=.5, c1=.8, a2=.8, h3=.5, c2=.8, a3=.8, h4=.5, c3=.8, a4=.8, h5=.5, c4=.8, a5=1.8, c5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(walls=W["h1"][4] - .1, roof=W["h1"][-1] - .1, bed=W["h2"][-5] - .1, butler=W["h3"][-1] - .1, price=W["h4"][2] - .1, rain=W["a4"][-1] - .1, cancel=W["h5"][-1] - .1, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def moo(f=150, d=.8): s = T(d); u = s / d; ph = 2 * np.pi * np.cumsum(f * (1 + .22 * np.sin(np.pi * u))) / SR; return (np.sin(ph) + .6 * np.sin(2 * ph) + .35 * np.sin(3 * ph)) * .24 * np.minimum(1, np.minimum(s / .12, (d - s) / .2))
def bell(): return ding(880) * .6
e.put(.02, whistle(.3), .15); e.put(B["walls"], whoosh(.35), .5); e.put(B["roof"], whoosh(.35), .5); e.put(B["roof"] + .25, thump(110, .2), .5)
e.put(B["bed"], pop(320), .5); e.put(B["bed"] + .15, squeak(260), .2)
e.put(at["c1"] - .45, bell(), .4); e.put(end["c1"] + .05, moo(), .6)
for k in range(5): e.put(at["h3"] + .2 + k * .17, crunch(), .16)
e.put(B["butler"], ding(1568), .5)
e.put(end["c2"] + .05, munch(), .45); e.put(end["c2"] + .25, munch(), .4)
for k in range(4): e.put(B["price"] + k * .11, ding(1200 + 90 * k), .22)
e.put(at["c3"] - .35, bell(), .35); e.put(end["c3"] + .05, moo(130, .5), .4)
e.put(B["rain"], boom(), .45)
for k in range(18): e.put(B["rain"] + .1 + k * .1, drip(), .22)
e.put(B["cancel"], thump(80, .3), .8)
for k in range(5): e.put(at["c4"] - .4 + k * .13, munch(), .3)
for k in range(4): e.put(end["c4"] - .35 + k * .1, ding(1000 + 160 * k), .25)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1047), .35)
e.put(at["c5"] - .35, bell(), .35)
e.put(B["last"] + .8, slide(.3), .3); e.put(B["last"] + 1.3, creak(.4), .5); e.put(B["last"] + 1.6, thump(60, .4), .9); e.put(B["last"] + 2.0, moo(120, .7), .4); e.put(B["last"] + 3.4, bell(), .4); e.put(B["last"] + 3.6, ding(1568), .35)
# Morning in the Alps.
e.finish([130.8, 659.3, 784, 1046.5, 98, 587.3, 784, 987.8, 130.8, 659.3, 784, 1046.5, 87.3, 523.3, 698.5, 880, 98, 587.3, 698.5, 784, 130.8, 523.3, 659.3, 784], 208, [(at["c1"] - .4, end["c1"] + .7), (at["c2"] - .3, end["c2"] + .5), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .4, end["c4"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=flute, hat=.1)
