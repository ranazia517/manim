import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.7, t1=.45, a2=.4, t2=.35, a3=.45, t3=.4, a4=.4, t4=.6, a5=.45, t5=.35, s1=.5, t6=.2, a6=.45, t7=.35, j1=.7, t8=.7, j2=.35, t9=.4, c1=.35, a7=.55, a8=1.3, k1=.6, a9=.5, k2=.45), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(seeds=W["t2"][-1] - .25, tag=W["s1"][-1] - .1, gavel=at["j1"] - .45, dess=W["j1"][-1] - .15, veg=at["j2"] - .05, stamp=W["a7"][-1] - .05, jam=at["k2"] - .1, last=end["k2"] + .2); B = e.EV
e.put(.05, tick(), 1.0); e.put(.08, sum(synth(f, .9) for f in (110, 130.8, 164.8)), .3); e.put(.3, creak(.4), .3)
for i in ("a1", "a2", "a3", "a4", "a7"): e.put(at[i] - .12, rustle(), .3)
e.put(B["seeds"], squeak(), .5); e.put(B["seeds"] + .1, pop(500), .4)
e.put(at["t4"] - .45, gulp(), .7); e.put(at["a5"] - .15, slide(.3), .4)
e.put(at["s1"] - .2, shimmer(.6), .4); e.put(B["tag"], pop(420), .5); e.put(at["t6"], ding(1568), .35)
e.put(at["a6"] - .1, brass(262, .35), .3); e.put(B["gavel"], thump(210, .1), .9); e.put(B["gavel"] + .2, thump(210, .1), .9)
e.put(B["dess"], ding(2093), .45); e.put(B["dess"] + .1, splat(), .35)
e.put(B["veg"], thump(200, .12), .9); e.put(B["veg"] + .02, tuba(82, .5), .5); e.put(at["c1"] - .1, creak(.25), .35)
e.put(B["stamp"], thump(95, .35), .9); e.put(at["a8"] - .25, ding(1318), .5); e.put(at["k1"] - .35, whoosh(.3), .4); e.put(at["k1"] - .1, pop(360), .5)
e.put(B["jam"], pop(520), .5); e.put(B["last"], ding(1568), .4)
def play(x): return pluck(x, .3) * 1.0 if x < 200 else vibes(x, .3) * .7
A, B_, C, D, Eb, E_, G = 440, 493.9, 523.3, 587.3, 622.3, 659.3, 784
# A slow detective tune, made up.
e.finish([110, 0, 123.5, E_, 130.8, 0, 123.5, Eb, 110, 0, 98, D, 87.3, C, 82.4, 0, 110, A, 123.5, 0, 130.8, C, 146.8, 0, 164.8, G, 146.8, E_, 123.5, 0, 82.4, 0], 215, [(at["j1"] - .5, end["t8"] + .2), (B["stamp"] - .2, end["k2"])], sound=play, hat=.12)
