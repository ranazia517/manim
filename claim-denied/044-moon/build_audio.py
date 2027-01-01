import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.45, r1=.4, a2=.45, r2=.3, r3=.35, a3=.4, r4=.3, b1=.5, a4=.45, r5=.7, a5=.45, r6=.35, y1=.45, r7=.25, y2=.55, a6=.45, r8=.4, h1=.45, a7=.45, r9=.5, a8=.6, b2=1.1, c1=.45), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(horn=W["r1"][-2] - .1, wings=W["r4"][-3] - .1, burn=end["a4"] + .25, stamp=W["a8"][-1] - .05, last=end["c1"] + .2); B = e.EV
def bleat(t, f=330): e.put(t, creak(.28), .45); e.put(t + .02, horn(f, .28), .28)
e.put(.08, shimmer(.8), .5); e.put(at["r1"] - .1, whoosh(.25), .45); e.put(at["r1"] + .1, pop(380), .5); bleat(end["r1"] - .05); e.put(B["horn"], ding(1568), .45)
for k in ("a2", "a3"): e.put(at[k] - .12, slide(.3), .4)
for i in range(3): e.put(at["r2"] + .75 + i * .16, pop(300 + 50 * i), .5)
for i in range(6): e.put(at["r3"] + .1 + i * .24, thump(150, .08), .45)
e.put(B["wings"], shimmer(.6), .5)
for i in range(6): e.put(B["wings"] + .1 + i * .16, flap(), .5)
e.put(at["b1"] - .2, whoosh(.3), .5); e.put(at["b1"] - .05, brass(262, .35), .35)
e.put(B["burn"], whoosh(.35), .8); e.put(B["burn"] + .1, sizzle(1.4), .5); e.put(end["r5"], thump(90, .3), .9)
e.put(at["r6"] - .1, rustle(), .4)
e.put(at["y1"] - .1, patter(.7), .5); e.put(end["r7"], patter(.6), .6); e.put(end["y2"] - .05, patter(.6), .6)
e.put(end["a6"], tick(), .6); e.put(at["r8"] + 1.6, gulp(), .45); e.put(at["h1"] - .15, rustle(), .5); e.put(at["h1"] - .05, ding(784), .35)
e.put(at["r9"] - .2, rustle(), .5); e.put(at["r9"], brass(523, .35), .35); e.put(at["a8"] - .14, rustle(), .3)
e.put(B["stamp"], thump(95, .35), .9); e.put(at["b2"] - .3, slide(.4), .5)
for i in range(3): e.put(at["b2"] - .2 + i * .16, flap(), .35)
bleat(B["last"] + .25, 300)
def play(x): return tuba(x, .18) * .6 if x < 200 else vibes(x, .18) * .8
C, D, Eb, F, G, A, Bb, C2 = 523.3, 587.3, 622.3, 698.5, 784, 830.6, 932.3, 1046.5
# A sneaky night-time tune, made up.
e.finish([130.8, G, Eb, 0, 98, F, D, 0, 130.8, Eb, G, C2, 116.5, Bb, G, 0, 103.8, A, F, 0, 98, G, D, F, 130.8, Eb, D, C, 98, D, 130.8, 0], 250, [(at["b1"] - .2, end["b1"] + .1), (B["burn"], B["burn"] + .7), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.08)
