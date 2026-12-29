import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(b1=.1, a1=.6, b2=.5, g1=.8, a2=.8, b3=.5, g2=.8, a3=.8, b4=.5, a4=1.0, b5=.4, g3=.8, a5=1.8, g4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(one=W["b1"][-2] - .1, isl=W["b2"][2] - .1, short=W["b2"][-4] - .1, sat=W["g1"][-1] - .1, rec=W["b3"][0] - .05, tea=W["g2"][1] - .1, title=W["b4"][0] - .05, cert=W["b5"][-1] - .1, ten=W["g3"][2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def prop(d, f=92): s = T(d); return lp(np.sign(np.sin(2 * np.pi * f * s)) * (.6 + .4 * np.sin(2 * np.pi * f / 2 * s)), 14) * .5 * np.minimum(1, s * 5) * np.minimum(1, (d - s) * 5)
def bong(): return np.concatenate([ding(784)[:int(.25 * SR)], ding(622)])
e.put(.02, bong(), .4); e.put(.05, prop(2.4), .28); e.put(B["one"], tick(), .7); e.put(B["one"] + .25, tick(), .7)
e.put(at["b2"] - .1, prop(end["b2"] - at["b2"], 104), .2); e.put(B["short"], pop(520), .4)
e.put(at["g1"] - .3, prop(end["g1"] - at["g1"] + .5), .12); e.put(B["sat"], click(), .7); e.put(end["g1"] + .1, bong(), .3)
for k in range(5): e.put(B["rec"] + k * .2, tick(), .7)
e.put(end["b3"], ding(1319), .4)
e.put(B["tea"], pour(.7), .35); e.put(end["g2"] + .1, sizzle(.4), .15)
e.put(B["title"], brass(392, .2), .25); e.put(B["title"] + .25, brass(523, .4), .25); e.put(end["b4"] + .15, tuba(98, .4), .35)
e.put(B["cert"], rustle(), .35); e.put(B["cert"] + .05, shimmer(.6), .25)
for k in range(9): e.put(B["ten"] + k * .1, rustle(.1), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1047), .35)
e.put(at["g4"] - .2, bong(), .25)
e.put(B["last"] + .4, prop(1.0), .3); e.put(B["last"] + .8, click(), .6); e.put(B["last"] + 1.35, thump(80, .3), .8); e.put(B["last"] + 1.4, squeak(800), .3); e.put(B["last"] + 1.7, bong(), .4); e.put(B["last"] + 3.0, prop(2.0, 98), .25); e.put(B["last"] + 3.4, bong(), .25)
# In-flight music, about one minute of it.
e.finish([116.5, 466.2, 587.3, 698.5, 587.3, 466.2, 98, 466.2, 587.3, 784, 587.3, 466.2, 77.8, 392, 466.2, 622.3, 466.2, 392, 87.3, 440, 523.3, 622.3, 523.3, 440], 244, [(at["g1"] - .3, end["g1"] + .3), (at["g2"] - .3, end["g2"] + .4), (B["title"] - .1, end["b4"] + .6), (at["g3"] - .3, end["g3"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .5)], sound=vibes, hat=.13)
