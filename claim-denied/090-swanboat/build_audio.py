import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(b1=.1, a1=.6, s1=.8, b2=.6, a2=.6, b3=.5, s2=.7, a3=.8, b4=.5, a4=.8, s3=.8, a5=1.8, s4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(boat=W["b1"][-1] - .1, plas=W["b2"][2] - .1, ped=W["b2"][-1] - .15, chase=W["b3"][3] - .1, zoo=W["b4"][5] - .15, tog=W["b4"][-1] - .1, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def water(d): s = T(d); return lp(noise(d), 16) * 1.3 * (.5 + .5 * np.sin(2 * np.pi * .7 * s)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
def honk(f=420, d=.3): s = T(d); ph = np.cumsum(f * (1 + .2 * np.sin(np.pi * s / d))) / SR; return lp(2 * (ph % 1) - 1, 7) * np.sin(np.pi * s / d) ** .6 * 1.2
e.put(.02, honk(), .25); e.put(.05, water(end["b1"]), .3); e.put(B["boat"], pop(640), .5); e.put(B["boat"] + .04, shimmer(.8), .4)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["s1"] - .3, shimmer(1), .35); e.put(at["s1"] - .2, water(end["s1"] - at["s1"] + .5), .25)
e.put(B["plas"], thump(320, .12), .6); e.put(B["plas"] + .16, thump(340, .12), .6)
for i in range(6): e.put(B["ped"] + i * .14, squeak(620 + 40 * (i % 2)), .1); e.put(B["ped"] + i * .14, splash(.2), .15)
e.put(B["chase"], honk(), .35); e.put(B["chase"] + .35, honk(470), .35); e.put(B["chase"] + .1, flap(), .6); e.put(B["chase"] + .3, splash(.7), .5); e.put(B["chase"] + .7, flap(), .5)
e.put(at["s2"] - .25, flap(), .7); e.put(end["s2"] + .02, honk(360, .35), .3)
e.put(at["b4"] - .2, water(end["b4"] - at["b4"] + .4), .2); e.put(B["zoo"], ding(1175), .3); e.put(B["tog"], pop(660), .5); e.put(B["tog"] + .03, shimmer(.7), .35)
for i in range(4): e.put(at["s3"] - .5 + i * .7, drip(), .3)
e.put(end["s3"] + .1, squeak(300), .12)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], honk(), .2)
for i in range(16): e.put(B["last"] + .6 + i * .26, squeak(600 + 50 * (i % 2)), .08); e.put(B["last"] + .6 + i * .26, splash(.2), .16)
e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 2.9, honk(), .4); e.put(B["last"] + 3.3, honk(480), .4); e.put(B["last"] + 3.1, flap(), .6)
# A little lake waltz for a one-sided romance.
e.finish([110, 440, 523.3, 659.3, 523.3, 440, 82.4, 415.3, 493.9, 659.3, 493.9, 415.3, 87.3, 440, 523.3, 698.5, 659.3, 523.3, 82.4, 493.9, 587.3, 659.3, 587.3, 493.9], 196, [(at["s2"] - .3, end["s2"] + .4), (at["a4"] - .1, end["s3"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=harpsi, hat=.06)
