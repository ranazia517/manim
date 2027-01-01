import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.1, v1=.95, s1=.75, a2=.35, s2=.35, a3=.4, s3=.45, e1=.85, a4=.5, p1=1.25, a5=.45, p2=.45, a6=.45, p3=.4, a7=.6, v2=1.5, e2=.9), tail=3.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(dial=end["a1"] + .15, up1=at["s1"] - .22, peek=at["a3"] + .4, run=end["s3"] + .05, next=end["a4"] + .1, up2=at["p1"] - .22, vols=W["p3"][0], stamp=W["a7"][-2] - .05, ring=end["a7"] + .5, up3=at["e2"] - .25, last=end["e2"] + .1); B = e.EV
def key(a, b, d=.09): s = T(d); return (np.sin(2 * np.pi * a * s) + np.sin(2 * np.pi * b * s)) * .25 * np.minimum(1, (d - s) * 60)
def ring(d=.6): s = T(d); return np.sin(2 * np.pi * 425 * s) * np.minimum(1, s * 60) * np.minimum(1, (d - s) * 30) * .22
K = [(770, 1209), (852, 1336), (697, 1477), (941, 1336), (770, 1477), (852, 1209)]
def dial(t, n=6):
    for i in range(n): e.put(t + i * .115, key(*K[i % 6]), .6)
e.put(.02, pop(520), .5); dial(B["dial"]); e.put(end["v1"] + .1, ring(.42), .7)
for k in ("up1", "up2", "up3"): e.put(B[k], click(), .7)
for c in ("a2", "a3", "a5", "a6"): e.put(at[c] - .1, tick(), .35)
e.put(B["peek"], creak(.3), .4); e.put(B["run"], feet(.6), .6); e.put(B["run"] + .05, whoosh(), .5); e.put(B["run"] + .35, thump(80, .25), .6)
e.put(B["next"], click(), .5); dial(B["next"] + .12, 5); e.put(B["next"] + .75, ring(.3), .7)
for i in range(5): e.put(B["vols"] + i * .13, pop(420 + 60 * i), .4)
e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
dial(B["ring"]); e.put(end["v2"] + .1, ring(.5), .7); e.put(B["up3"] + .1, thump(80, .25), .5)
e.put(B["last"] + .2, thump(140, .2), .5); e.put(B["last"] + .75, click(), .7); e.put(B["last"] + 1.0, creak(.35), .4)
def play(x): return pluck(x) * 1.1 if x < 260 else flute(x) * .55
C, D, E_, F, G, A, Bb, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 932.3, 1046.5
# A light folk tune in three, made up.
e.finish([146.8, A, 0, 146.8, F, D, 130.8, G, E_, 174.6, A, C2, 116.5, Bb, 0, 130.8, G, E_, 146.8, F, A, 110, E_, 0], 265, [(B["dial"], end["v1"] + .6), (B["run"], at["e1"]), (B["next"], B["up2"]), (B["stamp"] - .2, B["stamp"] + .8), (B["ring"] - .1, at["e2"])], sound=play, hat=.12)
