import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(s1=.75, l1=.45, s2=.35, l2=.4, a1=.9, s3=.45, k1=.75, s4=.6, a2=.7, l3=.45, s5=.5, l4=.5, s6=.45, a3=1.25, l5=1.0), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(night=end["l2"] - .15, lost=W["s3"][7] - .1, sign=W["k1"][1] - .05, turn=W["s4"][2] - .1, box=at["s5"] - .15, years=W["l4"][3] - .1, hit=end["s6"] + .1, stamp=W["a3"][3] - .05, chair=end["l5"] + .25, last=end["l5"] + .25); B = e.EV
def ring(d=.55): s = T(d); return (np.sin(2 * np.pi * 1320 * s) + np.sin(2 * np.pi * 1660 * s)) * (np.sin(2 * np.pi * 18 * s) > 0) * np.minimum(1, s * 60) * np.minimum(1, (d - s) * 20) * .28
def cow(): s = T(.7); return sum(np.sin(2 * np.pi * f * s) * a for f, a in ((610, 1), (870, .7), (1490, .3))) * np.exp(-s * 6) * .35
def rain(d): x = noise(d); return (x - lp(x, 4)) * .1
def march(d, step=.3):
    y = np.zeros(int(d * SR) + SR)
    for k in range(int(d / step)): i = int(k * step * SR); h = lp(noise(.09), 8) * np.exp(-T(.09) * 40) * 1.6; y[i:i + len(h)] += h
    return y
e.put(0, ring(), .8); e.put(.62, click(), .6)
e.put(end["s1"] + .1, gulp(), .35)
e.put(B["night"], march(1.0), .6); e.put(B["night"], rain(1.0), .8)
for i in ("a1", "a2", "a3"): e.put(at[i] - .14, rustle(), .35)
e.put(at["s3"] - .1, rain(end["s3"] - at["s3"] + .3), .8); e.put(at["s3"] - .1, march(end["s3"] - at["s3"] + .2), .6)
e.put(B["sign"], ding(1100), .4); e.put(end["k1"] + .05, cow(), .6)
e.put(B["turn"], squeak(900), .5); e.put(B["turn"] + .2, march(1.6, .24), .7)
e.put(at["l3"] - .1, creak(.5), .4)
e.put(B["box"] + .1, creak(.35), .5); e.put(end["s5"] + .02, squeak(700), .4)
for k in range(5): e.put(B["years"] + k * .16, pop(320 + 50 * k), .5)
e.put(B["hit"] - .35, whistle(.45), .5); e.put(B["hit"] + .1, boom(), .8)
for k in range(4): e.put(B["hit"] + .4 + k * .13, thump(200 + 30 * k, .1), .5)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["chair"], slide(.35), .8); e.put(B["chair"] + .35, thump(160, .15), .8); e.put(B["chair"] + .75, cow(), .6)
# A made-up oom-pah waltz step for tuba and marimba.
def play(x): return tuba(x, .26) if x < 150 else marimba(x, .3)
C, E_, G, A, F, D, B_ = 261.6, 329.6, 392, 440, 349.2, 293.7, 246.9
e.finish([130.8, G, G, 98, E_, G, 130.8, C, E_, 98, G, E_, 87.3, F, A, 98, F, D, 130.8, E_, C, 98, D, B_], 210, [(B["night"], at["a1"] - .1), (end["k1"], at["s4"] - .1), (B["hit"] - .35, at["a3"] - .2)], sound=play, hat=.07)
