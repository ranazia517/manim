import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.1, a1=.6, f2=.5, s1=.7, a2=.7, f3=.5, s2=.6, a3=.8, f4=.5, f5=.75, s3=.8, a5=1.8, s4=1.6, a6=.6), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(six=W["f1"][-2] - .1, year=W["f2"][3] - .1, kilos=W["f3"][0] - .1, suits=W["f3"][-2] - .1, pm=W["f4"][3] - .1, ice=W["f5"][-1] - .15, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, clip=at["s4"] - .55, last=end["a6"] + .1); B = e.EV
def baa(f=230, d=.7):
    s = T(d); fr = f * (1 + .035 * np.sin(2 * np.pi * 9 * s)); ph = np.cumsum(fr) / SR; x = 2 * (ph % 1) - 1
    return (lp(x, 8) - lp(x, 60)) * (.75 + .25 * np.sin(2 * np.pi * 9 * s)) * np.minimum(1, s * 14) * np.minimum(1, (d - s) * 8) * 1.3
def clippers(d): s = T(d); return (np.sign(np.sin(2 * np.pi * 118 * s)) * .25 + noise(d) * .12) * np.minimum(1, s * 20) * np.minimum(1, (d - s) * 20)
def wind(d): s = T(d); return lp(noise(d), 90) * 3 * (.6 + .4 * np.sin(2 * np.pi * .5 * s)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
e.put(.02, pop(400), .4); e.put(B["six"], pop(640), .5); e.put(end["f1"] + .02, baa(), .28)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
for i in range(6): e.put(B["year"] + i * .22, click(), .5); e.put(B["year"] + i * .22, pop(420 + 60 * i), .3)
e.put(at["f2"] - .2, wind(end["f2"] - at["f2"] + .5), .2)
for i in range(4): e.put(at["s1"] - .3 + i * .8, drip(), .35)
e.put(B["kilos"], thump(70, .4), 1); e.put(B["kilos"] + .05, creak(.4), .4)
for i in range(10): e.put(B["suits"] + i * .055, tick(), .4)
e.put(at["s2"] - .3, wind(end["s2"] - at["s2"] + .9), .3)
for i in range(6): e.put(at["f4"] + .1 + i * .19, click(), .45)
e.put(B["pm"], ding(1319), .35); e.put(B["pm"], crowd(1.4, .7), .4)
e.put(at["f5"] - .2, wind(end["f5"] - at["f5"] + .4), .2); e.put(B["ice"], splash(.8), .5); e.put(B["ice"] + .1, thump(60, .4), .6)
e.put(at["s3"] - .35, wind(end["s3"] - at["s3"] + .9), .35)
for i in range(8): e.put(at["s3"] - .3 + i * .22, tick(), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], baa(210, .6), .3); e.put(B["clip"], clippers(.5), .3); e.put(end["s4"] + .05, clippers(.4), .3)
e.put(B["last"], whoosh(.5), .6); e.put(B["last"], feet(.6), .5); e.put(B["last"] + .75, drip(), .4); e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 1.9, drip(), .35); e.put(B["last"] + 3.2, baa(200, .8), .16)
def play(x): return pluck(x) * .75 if x > 220 else pizz(x) * .9
# A hill-farm jig.
e.finish([146.8, 440, 587.3, 740, 587.3, 440, 98, 493.9, 587.3, 784, 587.3, 493.9, 110, 440, 554.4, 659.3, 554.4, 440], 236, [(at["s1"] - .3, end["s1"] + .2), (at["s2"] - .3, at["a3"]), (at["s3"] - .3, end["s3"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 2)], sound=play, hat=.1)
