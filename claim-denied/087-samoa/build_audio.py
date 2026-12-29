import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(i1=.1, a1=.6, g1=.7, a2=.8, g2=.5, a3=.8, g3=.5, k1=.8, a4=.9, i2=.5, a5=1.8, i3=1.6, a6=.6), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(thu=W["i1"][5] - .1, sat=W["i1"][-1] - .1, tear=at["g1"] - .3, jump=W["g2"][6] - .1, work=W["g3"][-3] - .1, bday=W["k1"][-1] - .1, paid=W["i2"][2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def rip(d=.45): s = T(d); return noise(d) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 34 * s))) * np.minimum(1, s * 30) * np.minimum(1, (d - s) * 8) * .8
def sea(d): s = T(d); return lp(noise(d), 40) * 2.4 * (.55 + .45 * np.sin(2 * np.pi * .35 * s - 1.2)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
e.put(.02, ding(880), .3); e.put(.05, sea(end["i1"]), .16); e.put(B["thu"], pop(420), .5); e.put(B["sat"], pop(680), .6); e.put(B["sat"] + .02, ding(1319), .3)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(B["tear"], rip(), .6); e.put(B["tear"] + .5, rustle(), .4)
e.put(at["g2"] - .2, sea(end["g2"] - at["g2"] + .5), .16); e.put(B["jump"], whoosh(.6), .6); e.put(B["jump"] + .5, thump(90, .3), .8); e.put(B["jump"] + .52, pluck(220), .5)
for i in range(3): e.put(at["g3"] + .05 + i * .5, ding(523), .35)
for i in range(9): e.put(B["work"] + i * .09, tick(), .4)
e.put(B["work"] + .85, ding(1047), .3)
e.put(at["k1"] - .3, pop(520), .4); e.put(end["k1"] + .03, whistle(.4), .2); e.put(end["k1"] + .35, tuba(98, .4), .4)
for i in range(6): e.put(B["paid"] + i * .07, ding(1700 + 140 * (i % 3)), .16)
e.put(B["paid"], pop(640), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(at["i3"] - .2, pop(560), .4)
for i in range(6): e.put(B["last"] + .55 + i * .5, rip(.3), .45)
e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 3.8, crowd(1.2, .5), .25)
# Island ukulele, unhurried.
e.finish([130.8, 392, 523.3, 659.3, 523.3, 392, 174.6, 440, 523.3, 698.5, 523.3, 440, 98, 392, 493.9, 587.3, 493.9, 392, 130.8, 392, 523.3, 659.3, 784, 659.3], 222, [(B["tear"] - .2, end["g1"] + .4), (end["k1"] - .1, at["a4"]), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=pluck, hat=.1)
