import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.55, k1=.3, h2=.55, k2=.25, h3=.45, k3=.3, h4=.4, k4=.3, h5=.4, k5=.6, a1=.55, k6=.4, a2=.45, k7=.35, a3=.4, k8=.4, a4=.55, h6=1.4, k9=.4, a5=.35, k10=.6), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
w3, w4 = W["h3"], W["h4"]
e.EV = dict(fish=W["h2"][-1] - .45, i1=w3[1] - .1, i2=w3[3] - .1, i3=w3[6] - .1, j1=w4[1] - .1, j2=w4[3] - .1, j3=w4[5] - .1, star=W["h5"][-2] - .1, globe=W["k5"][-2] - .1, actor=W["k6"][3] - .1, movie=W["k7"][-1] - .1, house=W["k8"][-1] - .1, stamp=W["a4"][-1] - .05, clip=W["h6"][-1] - .1, swap=at["k10"], last=end["k10"] + .2); B = e.EV
def drum(d): s = T(d); return lp(noise(d), 3) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 24 * s))) * np.minimum(1, s * 2) * .35
def tada(): return sum(np.pad(brass(f, .7) * 1.0, (int(i * .1 * SR), int((2 - i) * .1 * SR))) for i, f in enumerate((392, 523, 659)))
e.put(.05, tada(), .4); e.put(.1, crowd(1.4, 1.2), .35)
for k in ("k1", "k2", "k3", "k4"): e.put(at[k] - .03, ding(1568), .4); e.put(end[k] - .1, crowd(.7), .3)
for k in ("fish", "i1", "i2", "i3", "j1", "j2", "j3", "star", "globe", "movie", "house"): e.put(B[k], whoosh(.3), .45); e.put(B[k] + .12, pop(330), .5)
e.put(B["i3"] + .3, motor(.7), .3); e.put(B["j1"] + .3, motor(.5), .35); e.put(B["j2"] + .2, horn(280, .2), .3)
e.put(B["star"] + .2, sum(synth(f, .6) for f in (196, 294, 392)), .45); e.put(B["globe"] + .2, shimmer(.8), .5)
e.put(end["k5"] - .05, crowd(.8), .35); e.put(at["a1"] - .15, slide(.4), .6)
for i in ("a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .3)
e.put(B["house"] + .25, thump(80, .3), .7); e.put(B["house"] + .4, tada(), .35)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .3, crowd(1.2, 1.2), .35)
e.put(at["h6"] - .3, drum(B["clip"] - at["h6"] + .3), .4); e.put(B["clip"], ding(2093), .5)
e.put(at["k10"] - .02, ding(1568), .4); e.put(B["last"], tada(), .35); e.put(B["last"] + .1, crowd(1.4, 1.3), .4)
def play(x): return synth(x, .22) * .9 if x < 200 else organ(x, .16) * .55
G, A, B_, C, D, E_, F, G2 = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
# A made-up quiz show theme.
e.finish([98, G2, 0, G2, 146.8, E_, D, 0, 130.8, C, E_, G2, 110, E_, C, 0, 87.3, F, 0, F, 98, D, B_, G, 130.8, E_, G2, 0, 98, D, F, 0], 285, [(at["a1"] - .3, end["k6"]), (B["stamp"] - .2, end["k10"])], sound=play, hat=.11)
