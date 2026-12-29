import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.1, a1=.6, r2=.5, g1=.8, a2=.8, r3=.5, g2=.8, a3=.8, r4=.5, g3=.8, a4=.8, r5=.5, g4=.8, a5=1.8, g5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(goat=W["r1"][-1] - .1, vote=W["r2"][-3] - .1, own=W["r3"][0] - .05, map=W["r4"][2] - .1, no=W["r4"][-4] - .1, poodle=W["r5"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def baa(f=300, d=.5): s = T(d); return (np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 9 * s))) / SR)) * .5 + .5 * np.sin(2 * np.pi * f * 2 * s)) * .16 * np.minimum(1, np.minimum(s / .04, (d - s) / .12))
for i, f in enumerate([392, 392, 523]): e.put(.03 + i * .16, brass(f, .18), .3)
e.put(B["goat"], pop(260), .5); e.put(end["r1"] + .02, baa(), .6)
for k in range(3): e.put(B["vote"] + k * .2, thump(140, .12), .6); e.put(B["vote"] + k * .2, rustle(), .2)
e.put(at["g1"] - .3, baa(320, .3), .5)
for k in range(4): e.put(end["g1"] + .05 + k * .1, thump(210, .08), .4)
e.put(B["own"], whoosh(.3), .4); e.put(B["own"] + .1, brass(523, .4), .25)
e.put(at["g2"] - .3, thump(110, .2), .9); e.put(end["g2"] + .1, baa(280, .35), .45)
e.put(B["map"], slide(.4), .35); e.put(B["no"], tuba(82, .5), .4)
for k in range(5): e.put(at["g3"] - .4 + k * .13, munch(), .35)
e.put(end["g3"] + .05, gulp(), .5)
e.put(B["poodle"], pop(600), .5); e.put(B["poodle"] + .15, squeak(1100), .25); e.put(B["poodle"] + .35, squeak(1200), .25)
e.put(end["g4"] + .05, splat(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, baa(330, .4), .45)
e.put(at["g5"] - .3, baa(300, .25), .4)
for k in range(12): e.put(B["last"] + .5 + k * .15, munch(), .35)
e.put(B["last"] + 2.4, gulp(), .6); e.put(B["last"] + 3.3, baa(260, .6), .6)
# A very small parade.
e.finish([98, 392, 493.9, 587.3, 73.4, 440, 98, 392, 493.9, 587.3, 73.4, 587.3, 130.8, 523.3, 659.3, 784, 98, 493.9, 110, 440, 523.3, 659.3, 73.4, 370], 226, [(at["g1"] - .3, end["g1"] + .4), (at["g2"] - .3, end["g2"] + .4), (at["g3"] - .4, end["g3"] + .3), (at["g4"] - .3, end["g4"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=brass, hat=.14)
