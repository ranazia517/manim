import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.45, c2=.5, a2=.6, c3=.5, a3=.6, c4=.6, a4=.6, c5=.75, a5=.55, c6=.5, r1=.75, k1=.7, c7=1.5, a6=.5, c8=.5, a7=.75, m1=1.3, m2=.55), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(dry=W["c1"][4], num=W["c3"][4], half=W["a4"][2], quiet=at["c5"] - .3, race=W["r1"][1] - .1, land=end["k1"] + .3, stop=at["c7"] - .2, fly=at["c8"] - .1, stamp=W["a7"][2] - .05, van=end["a7"] + .45, last=end["m2"] + .1); B = e.EV
def hum(d, f=70): s = T(d); return (np.sign(np.sin(2 * np.pi * f * s)) * .1 + lp(noise(d), 12) * .5) * np.minimum(1, s * 5) * np.minimum(1, (d - s) * 5)
def down(): s = T(.9); return np.sin(2 * np.pi * np.cumsum(420 * np.exp(-s * 2.2)) / SR) * np.minimum(1, (.9 - s) * 5) * .3
def cough(): return np.concatenate([motor(.28), np.zeros(int(.08 * SR)), motor(.2), np.zeros(int(.12 * SR)), motor(.12)])
e.put(.02, pop(480), .5); e.put(B["dry"], down(), .6)
for c in ("a1", "a2", "a3", "a5", "a6"): e.put(at[c] - .1, tick(), .4)
e.put(at["c2"] - .2, whoosh(), .5); e.put(B["num"], ding(1319), .35); e.put(at["c4"] + .1, pop(380), .4)
e.put(B["half"], splash(), .35); e.put(B["half"] + .1, slide(), .3); e.put(B["quiet"], whistle(1.0), .25)
e.put(at["c6"] - .1, whoosh(), .3); e.put(B["race"], motor(1.4), .35); e.put(B["race"] + .1, horn(392, .3), .3); e.put(B["race"], crowd(1.0, .5), .25)
for i in range(3): e.put(at["k1"] - .05 + i * .4, ding(2093), .25)
e.put(at["k1"] - .3, whoosh(), .5); e.put(B["land"], squeak(), .7); e.put(B["land"] + .1, hum(1.0, 55), .5); e.put(B["land"] + .25, crunch(), .7); e.put(B["stop"], thump(80, .4), .8)
e.put(at["c7"] + .9, crowd(1.1, .5), .3); e.put(B["fly"], hum(1.5, 90), .3); e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["van"], motor(.5), .4); e.put(at["m2"] - .45, cough(), .5); e.put(B["last"], creak(), .5); e.put(B["last"] + .5, down(), .4); e.put(B["last"] + 1.2, rustle(), .4)
def play(x): return pluck(x) if x < 260 else marimba(x) * .8
# A jaunty little flying tune, made up.
C_, F_, G_, A_ = 130.8, 174.6, 196, 220
e.finish([C_, 659.3, G_, 784, F_, 880, C_, 784, A_, 1046.5, F_, 880, G_, 987.8, C_, 784, 659.3, G_, 587.3], 236, [(B["dry"], at["a1"]), (B["quiet"], at["c5"] + .1), (B["land"], at["c7"]), (B["stamp"] - .2, B["stamp"] + .8), (at["m2"] - .5, at["m2"])], sound=play, hat=.18)
