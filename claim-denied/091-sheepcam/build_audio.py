import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(w1=.1, a1=.6, w2=.6, h1=.7, a2=.8, w3=.6, h2=.8, a3=.8, w4=.5, h3=.8, w5=.7, a5=1.8, h4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(sheep=W["w1"][-1] - .1, cams=W["w2"][2] - .1, other=W["w3"][-2] - .1, own=W["w4"][-2] - .1, real=W["w5"][-2] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def baa(f=330, d=.55): s = T(d); ph = np.cumsum(f * (1 + .06 * np.sign(np.sin(2 * np.pi * 9 * s)) - .1 * s / d)) / SR; return lp(2 * (ph % 1) - 1, 5) * (.55 + .45 * np.sin(2 * np.pi * 9 * s)) * np.minimum(1, s * 25) * np.minimum(1, (d - s) * 12) * 1.1
def shut(): return np.concatenate([click(), np.zeros(int(.05 * SR)), click()])
e.put(.02, noise(end["w1"]) * .12 * np.minimum(1, T(end["w1"]) * 2), .25); e.put(B["sheep"], pop(600), .5); e.put(end["w1"] + .03, baa(), .4)
e.put(at["w2"] - .1, gull(), .2); e.put(B["cams"], ding(1319), .3); e.put(end["w2"] - .1, squeak(900), .15)
e.put(end["h1"] + .05, shut(), .6); e.put(at["h1"] - .3, feet(.4), .4)
for k in range(3): e.put(B["other"] - .9 + k * .45, shut(), .6)
e.put(end["w3"] + .04, baa(390, .4), .3); e.put(end["w3"] + .3, baa(290, .4), .25)
e.put(at["h2"] - .3, shimmer(.9), .35)
e.put(B["own"] - .1, shut(), .8); e.put(B["own"], whoosh(.3), .4)
e.put(at["h3"] - .35, ding(988), .3); e.put(end["h3"] + .02, baa(240, .5), .35)
e.put(B["real"] - .5, motor(1.1), .3); e.put(B["real"], crunch(), .4); e.put(B["real"] + .1, ding(1568), .35)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], baa(330, .4), .3)
e.put(B["last"] + .45, shut(), .9); e.put(B["last"] + .5, whoosh(.3), .4); e.put(B["last"] + 1.5, rustle(), .4)
for k in range(2): e.put(B["last"] + 2.5 + k * 1.1, shut(), .7)
e.put(B["last"] + 3.1, pop(620), .4); e.put(B["last"] + 3.9, baa(), .45)
# A windy little island reel for wood flute.
e.finish([146.8, 587.3, 659.3, 698.5, 880, 698.5, 130.8, 523.3, 659.3, 784, 659.3, 523.3, 116.5, 587.3, 698.5, 932.3, 880, 698.5, 146.8, 440, 587.3, 698.5, 659.3, 587.3], 216, [(at["h1"] - .3, end["h1"] + .4), (at["h2"] - .3, end["h2"] + .3), (at["h3"] - .3, end["h3"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=flute, hat=.1)
