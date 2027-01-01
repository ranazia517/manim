import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(s1=.35, a1=.4, s2=.35, n1=.55, a2=.45, s3=.35, s4=.35, a3=.45, s5=.3, s6=.4, n2=.45, a4=.5, n3=.4, s7=.4, a5=.45, s8=.45, n4=.5, a6=.6, s9=.5, a7=.75, n5=.95, s10=.6), tail=3.0)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(show=W["s2"][1] - .1, adopt=W["s4"][-2] - .1, r1=W["s5"][3] - .05, r2=W["s5"][4] - .05, r3=W["s5"][5] - .05, tap=W["s6"][-1] - .25, rows=W["s7"][6] - .1, stamp=W["a7"][-1] - .05, fish=W["n5"][-1], last=end["s10"] + .15); B = e.EV
e.put(.02, thump(150, .15), .7); e.put(at["a1"] - .1, tick(), .5)
e.put(B["show"], slide(.25), .4) if False else e.put(B["show"], pop(), .7); e.put(B["show"] + .12, ding(784), .3)
e.put(at["n1"] - .2, squeak(), .5)
for i in range(9): e.put(at["s3"] + .1 + i * .36, patter(.12), .6)
e.put(B["adopt"], thump(130, .25), .9); e.put(B["adopt"] + .06, ding(880), .3)
for i, k in enumerate(("r1", "r2", "r3")): e.put(B[k], thump(150 + 40 * i, .12), .7); e.put(B[k] + .04, brass([392, 494, 587][i], .28), .45)
e.put(B["tap"], ding(1318), .5); e.put(B["tap"] + .1, shimmer(), .4)
e.put(at["n2"] - .1, whoosh(.3), .35); e.put(at["n3"] - .1, rustle(), .4)
for i in range(6): e.put(B["rows"] + i * .16, thump(110, .1), .7)
e.put(B["rows"] + 1.1, crowd(1.4, .5), .4)
e.put(at["s8"] - .1, ding(988), .4)
e.put(end["n4"] + .1, tick(), .5); e.put(end["n4"] + .35, tick(), .5)
e.put(end["s9"] + .05, tuba(110, .4), .45)
e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["n5"] - .25, squeak(), .4); e.put(B["last"], whoosh(.3), .45); e.put(B["last"] + .45, gulp(), .9)
def play(x): return tuba(x, .16) * .8 if x < 200 else flute(x, .16) * .7
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A small toy march, made up.
e.finish([130.8, G, 98, G, 130.8, E_, G, C2, 174.6, A, 130.8, F, 98, D, G, 0, 130.8, C2, 98, B_, 110, A, G, E_, 146.8, F, 98, D, 130.8, C, 98, 0], 236, [(B["stamp"] - .2, B["stamp"] + .8), (end["n4"], end["n4"] + .5)], sound=play, hat=.1)
