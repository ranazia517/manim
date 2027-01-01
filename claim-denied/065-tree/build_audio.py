import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(t1=.1, m1=.45, t2=.45, a1=.5, t3=.45, a2=.45, t4=.5, q1=.6, m2=.5, a3=.5, t5=.5, a4=.6, t6=.7, s1=1.95, a5=.65, m3=1.7, s2=.5), tail=3.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(own=W["t1"][5] - .05, deed=at["t3"] - .3, land=W["t3"][5] - .1, tape=at["t4"] - .1, storm=at["a4"] + .5, fall=end["t6"] + .05, sprout=at["s1"] - .45, stamp=W["a5"][-2] - .05, ring=end["a5"] + .55, back=at["m3"] - .7, last=end["s2"] + .1); B = e.EV
def wind(d=1.6): s = T(d); return lp(noise(d), 500)[: len(s)] * np.sin(np.pi * s / d) * (1 + .4 * np.sin(9 * s)) * 1.1
def leaves(): return rustle()
e.put(.02, pop(420), .5); e.put(.1, leaves(), .35); e.put(B["own"], ding(1175), .3)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
e.put(at["m1"] - .2, feet(.5), .4); e.put(at["t2"] - .12, creak(), .5)
e.put(B["deed"], rustle(), .5); e.put(B["land"], shimmer(), .4)
for i in range(8): e.put(B["tape"] + i * .1, tick(), .4)
e.put(B["tape"] + .85, ding(1568), .3)
e.put(at["q1"] - .35, squeak(), .5); e.put(end["q1"] + .02, munch(), .5)
e.put(at["m2"] - .1, thump(100, .2), .7); e.put(at["t5"] - .2, crowd(1.6, .5), .35)
e.put(B["storm"] - .3, wind(2.4), .7); e.put(B["storm"] + .35, thump(60, .7), .8); e.put(B["fall"], creak(), .8); e.put(B["fall"] + .3, whoosh(), .6); e.put(B["fall"] + .72, crunch(), .7); e.put(B["fall"] + .72, thump(55, .5), 1)
e.put(B["sprout"], pop(620), .6); e.put(B["sprout"] + .1, pop(820), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], shimmer(), .35); e.put(B["back"], feet(.6), .5); e.put(B["last"], leaves(), .8); e.put(B["last"] + .15, whoosh(), .5); e.put(B["last"] + .5, thump(130, .15), .5)
def play(x): return pizz(x) if x < 260 else flute(x) * .55
C, D_, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A leafy little stroll, made up.
e.finish([130.8, E_, G, 0, 196, A, G, E_, 146.8, F, A, 0, 196, B_, A, G, 130.8, C2, 0, G, 174.6, A, F, D_], 260, [(B["storm"] - .3, B["fall"] + 1), (B["stamp"] - .2, B["stamp"] + .8), (B["ring"], at["m3"])], sound=play, hat=.15)
