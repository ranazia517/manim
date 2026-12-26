import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.12, h1=.3, a2=.35, h2=.25, a3=.35, o1=.35, a4=.3, o2=.3, a5=1.05, o3=.75, a6=.7, o4=.9, h3=.4, a7=.45, h4=.35, o5=.35, a8=.6, o6=.4, a9=.8), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(run1=end["o2"] + .1, run2=at["a6"] - .15, cut=W["h3"][3] - .05, go=W["h3"][9] - .05, more=W["h3"][11] - .05, stamp=W["a9"][3] - .05, last=end["a9"] + .9); B = e.EV
e.put(at["h1"] - .1, squeak(2600), .35); e.put(at["h1"] + .5, squeak(3300), .3)
for i in ("a2", "a4", "a7", "a8"): e.put(at[i] - .14, rustle(), .4)
for k in range(5): e.put(W["o1"][2] + k * .12, ding(1500 + 130 * k), .3)
e.put(W["o2"][1], whoosh(.6), .4); e.put(W["o2"][6], pop(520), .5)
e.put(B["run1"], patter(1.7), .8); e.put(B["run1"] + .3, squeak(3000), .35)
e.put(B["run2"], patter(end["o4"] - B["run2"] + .2, 34), .8)
for k in range(5): e.put(B["run2"] + .2 + k * .33, squeak(2500 + 280 * (k % 4)), .25)
e.put(B["cut"], snip(), .9); e.put(B["go"], patter(.7), .7)
for k in range(5): e.put(B["more"] + k * .12, squeak(2800 + 200 * k), .28)
for k in range(8): e.put(at["h4"] + k * .13, ding(1300 + 90 * k), .22)
e.put(W["o5"][2], thump(100, .3), .8)
for k in range(9): e.put(at["o6"] - .1 + k * .2, squeak(2400 + 1100 * rng.random()), .26)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], patter(1.3), .8); e.put(B["last"] + .8, squeak(3200), .35)
c, d, eb, f, g, ab, b, C = 261.6, 293.7, 311.1, 349.2, 392, 415.3, 493.9, 523.3
# A made-up sneaky tune for plucked strings.
e.finish([c, 0, g, 0, eb, 0, g, ab, g, 0, f, eb, d, 0, b / 2, 0, c, 0, g, 0, C, 0, b, C, ab, g, f, d, eb, 0, c, 0], 264, [(B["run1"], at["a5"] - .1), (end["o3"], at["a6"] - .1), (end["o4"], at["h3"] - .1)], sound=lambda x: pizz(x) * .9, hat=.05)
