import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(l1=.1, a1=.6, l2=.6, a2=.7, l3=.5, b1=.6, a3=.7, b2=.5, l4=.7, a4=.7, b3=.6, a5=1.8, l5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(one=W["l1"][6] - .1, three=W["l1"][-1] - .1, door=W["l2"][3] - .1, n61=W["l3"][0] - .05, n2=W["b2"][1] - .1, n3=W["b2"][-2] - .1, kar=W["l4"][2] - .1, quiz=W["l4"][3] - .1, pud=W["l4"][-2] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def wind(d): s = T(d); return lp(noise(d), 70) * 3 * (.55 + .45 * np.sin(2 * np.pi * .6 * s)) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 3)
def strum(f=196, g=.5):
    o = np.zeros(int(1.2 * SR))
    for i, m in enumerate((1, 1.25, 1.5, 2, 2.5)):
        x = pluck(f * m); k = int(i * .018 * SR); n = min(len(x), len(o) - k); o[k:k + n] += x[:n]
    return o * g
e.put(.02, wind(end["l1"]), .3); e.put(B["one"], pop(480), .5); e.put(B["three"], pop(680), .6); e.put(B["three"] + .03, thump(80, .3), .6)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(B["door"] - .3, creak(.4), .5); e.put(B["door"], thump(70, .4), .9); e.put(B["door"] + .05, rustle(.6), .7); e.put(B["door"] + .1, wind(1.6), .35)
e.put(B["n61"], crowd(2, .8), .5); e.put(B["n61"] + .3, ding(1568), .3); e.put(B["n61"] + .42, ding(1760), .25)
e.put(at["b1"] - .35, strum(), .6); e.put(at["b2"] - .3, strum(), .55); e.put(B["n2"], strum(174.6), .5); e.put(B["n3"], strum(146.8), .4); e.put(end["b2"] + .02, pluck(98), .5)
e.put(at["l4"] - .2, crowd(1.4, .6), .3); e.put(B["kar"], beep(700, .1), .25); e.put(B["quiz"], ding(1047), .35)
for i in range(4): e.put(B["pud"] + i * .12, pop(500 + 70 * i), .4)
def snore(): s = T(.9); return lp(noise(.9), 22) * 2.2 * np.sin(np.pi * s / .9) ** 2 * (.6 + .4 * np.sign(np.sin(2 * np.pi * 26 * s)))
e.put(at["b3"] - .4, snore(), .35); e.put(end["b3"] - .2, snore(), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(at["l5"] - .2, pop(560), .4)
e.put(B["last"] + .45, wind(1.6), .3); e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 2.1, creak(.4), .5)
for i in range(7): e.put(B["last"] + 2.5 + i * .13, pop(420 + 60 * i), .45)
e.put(B["last"] + 2.6, crowd(2.2, .9), .5); e.put(B["last"] + 3.5, strum(), .5)
# A pub singalong on an acoustic guitar.
e.finish([98, 392, 493.9, 392, 587.3, 392, 146.8, 440, 587.3, 440, 740, 440, 164.8, 392, 493.9, 392, 659.3, 392, 130.8, 392, 523.3, 392, 659.3, 392], 216, [(B["n3"] - .1, end["b2"] + .5), (at["b3"] - .5, end["b3"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 2.4)], sound=pluck, hat=.12)
