import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(e1=.1, a1=.35, e2=.35, p1=.4, e3=.45, p2=.4, e4=.4, a2=.45, e5=.35, w1=.35, c1=.5, e6=.4, k1=.5, e7=.4, k2=.45, e8=.5, p3=.5, a3=.5, e9=.85), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(paper=at["p1"] - .2, shut=W["e3"][-1], opn=W["p2"][-1], note=W["e5"][1], angry=W["c1"][5], salute=W["c1"][-1], write=at["e7"] + .15, point=W["e8"][5], bridge=W["p3"][2], old=W["p3"][-3], stamp=W["a3"][-2] - .05, last=end["e9"] + .12); B = e.EV
def fan(t, g=.3):
    for i, f in enumerate((523, 659, 784)): e.put(t + i * .09, brass(f, .12), g)
    e.put(t + .27, brass(1046, .3), g)
fan(0, .16); e.put(at["a1"] - .1, tick(), .4); e.put(at["e2"] - .1, rustle(), .35)
for k in ("p1", "p2", "p3"):
    for i in range(3): e.put(at[k] - .35 + i * .13, ding(1568), .28)
    e.put(at[k] - .15, whoosh(.25), .35); e.put(at[k] + .1, rustle(), .35)
e.put(B["shut"], thump(95, .3), .9); e.put(B["opn"], ding(1175), .4); e.put(B["opn"] + .05, pop(500), .5)
e.put(at["e4"] - .1, thump(170, .2), .45); e.put(at["a2"] - .1, tick(), .4)
e.put(B["note"], rustle(), .5); e.put(B["note"] + .1, shimmer(), .25); e.put(at["w1"] - .12, ding(988), .35); e.put(end["w1"] + .02, pop(620), .4)
e.put(at["c1"] - .15, whistle(.35), .25); e.put(B["angry"], crowd(1.1, .5), .5)
for i in range(3): e.put(B["salute"] + i * .07, thump(210, .1), .75)
e.put(at["k1"] - .3, thump(230, .1), .6); e.put(at["k1"] - .15, thump(230, .1), .6)
for i in range(7): e.put(B["write"] + i * .07, patter(.05), .5)
e.put(B["point"], whoosh(.25), .45)
for i in range(6): e.put(B["point"] + .1 + i * .06, tick(), .3)
fan(B["bridge"] - .1, .14); e.put(B["old"], squeak(), .4); e.put(B["old"] + .5, horn(330, .2), .16)
e.put(at["a3"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["e9"] - .3, ding(1175), .35)
for i in range(12): e.put(B["last"] + .1 + i * .07, rustle(), .16); 
for i in range(6): e.put(B["last"] + .15 + i * .11, pop(420 + 70 * (i % 3)), .3)
def play(x): return tuba(x, .17) * .75 if x < 200 else flute(x, .17) * .8
C, D, E_, F, G, A, B_, C2, D2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5, 1174.7
# A pompous little parade, made up.
e.finish([130.8, G, 98, E_, 130.8, G, C2, 0, 87.3, A, 130.8, G, 98, F, D, 0, 130.8, E_, 98, G, 110, C2, B_, A, 98, G, F, D, 130.8, C, 98, 0], 226, [(B["stamp"] - .2, B["stamp"] + .8), (B["shut"] - .1, B["shut"] + .4)], sound=play, hat=.14)
