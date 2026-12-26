import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(x1=.5, y1=.4, g1=.35, y2=.35, g2=.35, y3=.35, g3=.35, x2=.35, a1=.35, b1=.6, a2=.45, x3=.4, a3=.45, x4=.35, a4=.6, x5=1.5, y4=.3, g4=.25), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(shot=W["x1"][-2] - .1, y1b=W["y1"][-2] - .1, g1b=W["g1"][-2] - .1, can=W["y3"][-2] - .1, men=W["g3"][-3] - .1, share=W["x4"][1] - .1, crown=W["x4"][8] - .1, flag=W["x4"][-1] - .1, stamp=W["a4"][-1] - .05, last=end["g4"] + .2); B = e.EV
def gavel(t, g=.9): e.put(t, thump(210, .1), g); e.put(t + .01, tick(), .7)
def oink(t): e.put(t, creak(.16), .6); e.put(t + .02, tuba(140, .16), .5)
gavel(.12); gavel(.32); oink(at["x1"] + .95); e.put(B["shot"], shimmer(.7), .45)
for k in ("y1b", "g1b"): e.put(B[k], whoosh(.2), .4); e.put(B[k] + .08, ding(1318), .4)
for k in ("y2", "g2", "y3", "g3", "y4", "g4"): e.put(at[k] - .1, whoosh(.25), .5); e.put(at[k] - .02, pop(360), .5)
for i in range(6): e.put(at["y2"] + .1 + i * .13, tick(), .7)
e.put(at["g2"] + .2, horn(150, .6), .45); e.put(B["can"], thump(60, .4), 1.0); e.put(B["can"] + .2, thump(58, .4), .9)
e.put(at["g3"] + .15, horn(140, .6), .45); e.put(B["men"], crowd(.9), .4)
gavel(W["x2"][0] + .35, .7); gavel(W["x2"][2] + .35, .7)
e.put(at["a1"] - .15, slide(.4), .6); e.put(at["b1"] - .15, brass(392, .3), .35)
for i in ("a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .3)
oink(at["x3"] - .2); e.put(at["x3"] + .3, shimmer(.6), .4)
e.put(B["share"], ding(1046), .4); e.put(B["share"] + .5, gulp(), .4); e.put(B["crown"], brass(523, .3), .35); e.put(B["flag"], pop(420), .5); e.put(B["flag"] + .1, crowd(.7), .3)
e.put(B["stamp"], thump(95, .35), .9); gavel(at["x5"] - .4); gavel(at["x5"] - .2); e.put(at["x5"] + .7, pop(300), .5); oink(B["last"] + .25)
def play(x): return tuba(x, .16) * .8 if x < 200 else pizz(x, .16) * .9
G, A, B_, C, D, E_, F, G2 = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
# A little toy march, made up.
e.finish([130.8, G2, 98, E_, 130.8, C, 98, G, 87.3, A, 130.8, C, 98, D, 98, 0, 130.8, G2, 98, E_, 110, C, 82.4, A, 87.3, F, 98, D, 130.8, C, 98, 0], 250, [(at["b1"] - .2, end["a2"]), (B["stamp"] - .2, end["g4"])], sound=play, hat=.1)
