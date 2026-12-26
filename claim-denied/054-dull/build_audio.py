import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.1, b1=.35, a1=.5, d2=.4, b2=.35, a2=.55, d3=.45, a3=.4, b3=.45, a4=.45, l1=.6, a5=.4, l2=.35, d4=.4, a6=.45, b4=.4, a7=.35, b5=.55, a8=.6, d5=1.0, b6=.55), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(dull=W["d1"][3], bike=at["d2"] + .1, idea=W["b2"][-1], ringa=at["d3"] + .1, ringb=at["b3"] + .1, door=at["l1"] - .3, hop=at["d4"] + .1, volc=W["b4"][1], zzz=at["b5"] + .05, stamp=W["a8"][-2] - .05, party=at["d5"] + .1, last=end["b6"] + .12); B = e.EV
e.put(B["dull"], thump(140, .2), .8); e.put(at["b1"] - .15, whoosh(.25), .5); e.put(at["b1"] + .55, thump(140, .2), .8)
for i, f in enumerate((523, 659, 784)): e.put(at["a1"] - .3 + i * .12, organ(f, .5), .2)
for i in range(3): e.put(B["bike"] + i * .5, ding(1760), .35); e.put(B["bike"] + .1 + i * .5, squeak(), .15)
e.put(B["idea"], ding(1320), .5); e.put(B["idea"] + .02, shimmer(), .35)
e.put(at["a2"] - .15, rustle(), .3); e.put(B["ringa"], ding(1568), .5); e.put(B["ringb"], ding(1865), .5)
e.put(at["a4"] - .1, tick(), .5); e.put(B["door"], thump(90, .3), .9); e.put(B["door"] + .02, creak(.3), .5); e.put(B["door"] + .15, feet(.5), .5)
e.put(at["a5"] - .1, tick(), .4); e.put(at["l2"] - .08, pop(520), .45)
for i in range(3): e.put(B["hop"] + i * .28, pop(480 + 90 * i), .45)
e.put(at["a6"] - .1, tick(), .4); e.put(B["volc"], boom(), .7)
for i in range(6): e.put(B["volc"] + .1 + i * .12, pop(260 + 50 * i), .35)
e.put(at["a7"] - .1, squeak(), .3)
for i in range(3): e.put(B["zzz"] + .1 + i * .45, whoosh(.4), .3)
e.put(at["a8"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["party"], horn(440, .5), .3); e.put(B["party"] + .1, pop(700), .6); e.put(B["party"] + .25, crowd(.7, .3), .3)
e.put(B["last"] + .3, pop(300), .3); e.put(B["last"] + .9, tick(), .4)
def play(x): return tuba(x, .18) * .65 if x < 200 else organ(x, .22) * .5
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A slow wedding tune on a small organ, made up.
e.finish([130.8, E_, G, C2, 0, G, 87.3, A, F, A, 0, 0, 98, B_, G, D, F, 0, 130.8, G, E_, C, 0, 0], 190, [(B["stamp"] - .2, B["stamp"] + .8), (B["volc"] - .1, B["volc"] + .8)], sound=play, hat=.05)
