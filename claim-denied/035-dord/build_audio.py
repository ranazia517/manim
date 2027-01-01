import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(j1=.6, k1=.35, j2=.7, k2=.4, j3=.4, d1=.7, a1=.45, e1=.45, e2=.5, d2=.45, a2=.45, e3=.4, a3=.4, e4=.4, a4=.5, d3=1.5, k3=.45, j4=.35), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(pop=at["d1"] - .35, slip=at["e1"] - .1, big=W["e1"][3] - .05, small=W["e1"][6] - .05, dens=W["e1"][10] - .05, join=W["e2"][-2] - .1, say=W["d2"][-1] - .3, glass=at["e3"] - .1, out=W["e4"][1] - .1, y47=W["e4"][2] - .05, stamp=W["a4"][-1] - .1, spell=at["k3"], bell=at["j4"] - .1, last=end["j4"] + .25); B = e.EV
def key(): return click() * 1.2 + np.pad(thump(260, .05)[:len(click())], (0, max(0, len(click()) - len(thump(260, .05)[:len(click())]))))
e.put(.05, ding(1250), .6); e.put(.15, crowd(1.0), .15)
e.put(end["k1"] + .15, tick(), .5); e.put(end["k1"] + .4, tick(), .5)
e.put(at["j3"] - .1, rustle(.4), .5)
e.put(B["pop"], pop(300), .8); e.put(B["pop"] + .05, whoosh(.4), .5); e.put(B["pop"] + .3, thump(110, .2), .6)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .3)
for k in ("big", "small"): e.put(B[k], key(), .9)
for k in range(7): e.put(B["dens"] + k * .07, key(), .6)
e.put(B["dens"] + .6, ding(2100), .35)
e.put(B["join"], slide(.3), .6); e.put(B["join"] + .22, thump(150, .15), .8)
e.put(B["say"], squeak(900), .4); e.put(B["say"] + .12, squeak(1200), .4)
e.put(B["glass"], whoosh(.35), .4)
e.put(B["out"], creak(.5), .5); e.put(B["out"] + .5, pop(240), .7); e.put(B["y47"], thump(100, .2), .5)
e.put(B["stamp"], thump(95, .35), .9)
for i, w in enumerate(W["k3"]): e.put(w, vibes([523, 587, 659, 784][i], .3), .35)
e.put(B["bell"], ding(1250), .6); e.put(end["j4"], crowd(1.2, 1.3), .45); e.put(B["last"], creak(.3), .3)
def play(x): return pizz(x, .22) * 1.2 if x < 200 else marimba(x, .24)
G, A, B_, C, D, E_, F, G2 = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
# A made-up tiptoe tune.
e.finish([130.8, G, 0, C, 98, E_, D, 0, 146.8, F, 0, D, 98, B_, G, 0, 110, A, C, E_, 146.8, D, 0, A, 98, G, B_, D, 130.8, C, 0, 0], 235, [(at["j2"] - .6, end["j2"] + .2), (B["stamp"] - .2, end["j4"])], sound=play, hat=.06)
