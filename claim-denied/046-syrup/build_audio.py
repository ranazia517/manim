import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.9, w1=.4, a2=.4, w2=.35, a3=.5, w3=.35, p1=.4, a4=.5, w4=.35, a5=.4, w5=.35, w6=.35, w7=.6, a6=.45, w8=.55, a7=.6, w9=.35, t1=.4, a8=.7, p2=.9), tail=2.9)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(tons=W["w2"][1] - .1, swap=W["w4"][5] - .1, tip=W["w6"][-3] - .1, empty=W["w7"][-1] - .05, stamp=W["a8"][-1] - .05, last=end["p2"] + .2); B = e.EV
for i in range(7): e.put(.1 + i * .09, drip(), .5)
e.put(at["a1"] - .1, tick(), .5); e.put(at["w1"] - .1, tuba(146, .25), .4); e.put(at["w1"] + .1, tuba(110, .35), .4)
for i in range(8): e.put(B["tons"] + i * .13, thump(120 - 4 * i, .12), .6)
e.put(at["w3"] - .1, brass(523, .3), .35); e.put(at["p1"] - .1, squeak(), .4)
e.put(at["w4"] - .1, whoosh(.3), .4)
for i in range(5): e.put(at["w4"] + .2 + i * .25, gulp(), .5)
e.put(B["swap"], splash(1.0), .5)
e.put(end["a5"] + .02, tick(), .5); e.put(at["w5"], tick(), .5); e.put(at["w5"] + .4, tick(), .5); e.put(at["w5"] + .8, tick(), .5)
for i in range(4): e.put(at["w6"] + .2 + i * .22, thump(160 + 20 * i, .1), .6)
e.put(B["tip"], creak(.6), .8); e.put(B["empty"], thump(210, .5), .9); e.put(B["empty"] + .12, ding(262), .3)
e.put(end["w8"], creak(.35), .6); e.put(end["w8"] + .35, thump(80, .3), .9)
e.put(at["w9"] - .12, thump(300, .15), .7); e.put(at["w9"], thump(290, .15), .6)
e.put(end["t1"], tuba(98, .35), .4); e.put(at["a8"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .1, splat(), .5)
e.put(at["p2"] - .2, squeak(), .4); e.put(B["last"] + .2, splat(), .8)
def play(x): return tuba(x, .18) * .7 if x < 200 else pluck(x, .18) * 1.0
D, E_, Fs, G, A, B_, D2 = 587.3, 659.3, 740, 784, 880, 987.8, 1174.7
# A sneaky banjo tune, made up.
e.finish([98, G, B_, D2, 146.8, B_, G, 0, 130.8, E_, G, A, 98, B_, 0, G, 110, A, Fs, D, 146.8, Fs, A, 0, 98, D2, B_, G, 146.8, A, 98, G], 270, [(B["empty"] - .5, B["empty"] + .8), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.09)
