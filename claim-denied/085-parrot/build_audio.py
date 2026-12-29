import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(o1=.1, a1=.5, r1=.5, s1=.5, a2=.6, r2=.45, a3=.7, r3=.4, o2=.7, r4=.7, s2=.7, o3=.8, a4=.6, a5=2.7, r6=1.6, a6=.6), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(shop=W["o1"][3] - .1, i1=W["r1"][0] - .05, i2=W["r1"][2] - .05, i3=W["r1"][5] - .05, i4=W["r2"][1] - .05, i5=W["r2"][-1] - .05, cup=at["r3"], love=W["r4"][1], sad=W["s2"][1], swear=W["o3"][-3] - .1, bleep=end["a4"] + .35, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def squawk(f=900, d=.35):
    s = T(d); fr = f * (1 + .25 * np.sin(2 * np.pi * 5 * s)) * (1 + .06 * np.sign(np.sin(2 * np.pi * 70 * s))); ph = np.cumsum(fr) / SR
    return lp(2 * (ph % 1) - 1, 5) * np.minimum(1, s * 40) * np.minimum(1, (d - s) * 12)
def chime(): return np.concatenate([ding(1047)[:int(.12 * SR)], ding(1568)])
e.put(.02, squawk(1000, .25), .16); e.put(B["shop"], ding(1319), .35); e.put(B["shop"] + .1, pop(600), .5)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
for i, k in enumerate(("i1", "i2", "i3", "i4", "i5")): e.put(B[k], pop(480 + 70 * i), .6)
e.put(at["s1"] - .3, chime(), .35); e.put(at["s2"] - .3, chime(), .35)
e.put(end["r1"] + .02, squawk(1100, .2), .12); e.put(B["i5"] + .15, whistle(.5), .2)
e.put(B["cup"] - .1, pour(.8), .35); e.put(end["r3"] + .02, gulp(), .4)
e.put(B["love"], shimmer(.8), .4); e.put(B["sad"] + .5, tuba(98, .5), .45)
e.put(B["swear"], squawk(700, .4), .18)
for i, d in enumerate((.3, .22, .5, .3)): t = B["bleep"] + (0, .4, .72, 1.32)[i]; e.put(t, beep(1000, d), .4); e.put(t, flap(), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], squawk(1000, .25), .15)
e.put(B["last"] + .55, chime(), .4)
for i in range(14): e.put(B["last"] + .95 + i * .14, thump(150 + 40 * (i % 3), .12), .4)
e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 3.4, squawk(900, .35), .14)
# A supermarket bossa.
e.finish([130.8, 392, 493.9, 587.3, 659.3, 493.9, 110, 392, 440, 523.3, 659.3, 523.3, 146.8, 440, 523.3, 698.5, 659.3, 440, 98, 392, 493.9, 587.3, 698.5, 493.9], 226, [(at["r4"] - .3, end["r4"] + .3), (at["s2"] - .4, end["s2"] + .7), (B["bleep"] - .2, B["bleep"] + 1.8), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 2.8)], sound=marimba, hat=.12)
