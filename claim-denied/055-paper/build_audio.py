import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.1, a1=.4, h2=.4, a2=.35, h3=.4, s1=.75, k1=.35, a3=.45, s2=.35, a4=.4, s3=.6, h4=.7, s4=.4, a5=.6, a6=1.0, h5=.35, s5=.45), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gone=W["h1"][5], laugh=end["h2"] + .02, yet=W["h3"][-1], run=end["h3"] + .1, grab=at["s1"] + .1, two=at["k1"] + .05, fall=at["s3"] + .35, plenty=W["h4"][2], stamp=W["a5"][-2] - .05, soap=W["h5"][-1], dash=at["s5"] + .1, last=end["s5"] + .12); B = e.EV
e.put(0, crowd(.8, .3), .2); e.put(B["gone"], slide(.6), .5); e.put(B["gone"] + .5, pop(300), .5)
e.put(at["a1"] - .1, tick(), .4)
e.put(at["h2"] - .3, thump(150, .1), .6); e.put(at["h2"] - .18, thump(190, .1), .6); e.put(B["laugh"], ding(2100), .25)
e.put(at["a2"] - .1, tick(), .4); e.put(B["yet"], ding(880), .4)
for i in range(4): e.put(B["run"] + i * .16, feet(.25), .45)
e.put(B["run"], crowd(1.0, .4), .35)
for i in range(8): e.put(B["grab"] + i * .13, pop(420 + 40 * i), .4)
e.put(B["two"], thump(120, .2), .8); e.put(B["two"] + .45, pop(500), .4); e.put(B["two"] + .6, pop(560), .4)
e.put(at["a3"] - .1, tick(), .4); e.put(at["s2"] - .05, creak(.25), .4); e.put(at["a4"] - .1, tick(), .4)
for i in range(9): e.put(B["fall"] + i * .06, pop(300 + 30 * (i * 4 % 7)), .4)
e.put(at["h4"] - .1, squeak(), .3); e.put(B["plenty"], ding(1320), .4); e.put(at["s4"] - .1, rustle(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["a6"] - .1, tick(), .4); e.put(B["soap"], ding(1568), .4)
e.put(B["dash"], whoosh(.5), .8); e.put(B["dash"] + .1, crowd(1.2, .5), .4)
for i in range(6): e.put(B["dash"] + .1 + i * .15, feet(.25), .45)
for i in range(5): e.put(B["last"] + .4 + i * .2, drip(), .4)
def play(x): return brass(x, .13) * .5 if x > 200 else pizz(x) * 1.0
Bb, C, D, Eb, F, G, A = 466.2, 523.3, 587.3, 622.3, 698.5, 784, 880
# A late-night band tune, made up.
e.finish([116.5, 0, F, G, 146.8, Bb, 0, 0, 155.6, G, 0, A, 174.6, 0, F, D, 116.5, D, Eb, 0, 98, F, 0, 0, 130.8, Eb, 0, C, 174.6, 0, 0, 0], 290, [(B["stamp"] - .2, B["stamp"] + .8), (B["laugh"] - .1, B["laugh"] + .4)], sound=play, hat=.18)
