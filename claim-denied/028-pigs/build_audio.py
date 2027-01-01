import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.45, p1=.35, r2=.45, s1=.55, a1=.45, p2=.45, c1=.5, s2=.4, r3=.5, s3=.4, a2=.5, p3=.4, r4=.75, p4=.5, a3=1.15, s4=.85, p5=.45), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(run=at["p1"] - .1, fence=W["r2"][2], swim=W["r2"][6] - .1, heli=at["r3"] - .1, caught=at["r4"] - .45, stamp=W["a3"][0] - .05, plate=end["p5"] + .2, last=end["p5"] + .2); B = e.EV
def jingle(): return np.concatenate([horn(f, .11) for f in (523, 523, 784)])
def oink(f=190, d=.22): s = T(d); return (np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.sin(np.pi * s / d))) / SR)) * .25 + noise(d) * .2) * (np.sin(2 * np.pi * 34 * s) > -.3) * np.sin(np.pi * s / d) ** .5 * .6
def chop(d):
    s = T(d); x = lp(noise(d), 6); return x * (np.sin(2 * np.pi * 11 * s) > .1) * .8 * np.minimum(1, s * 4) * np.minimum(1, (d - s) * 4)
e.put(0, jingle(), .5); e.put(at["r4"] - .35, jingle(), .45)
e.put(B["run"], feet(1.0), .6); e.put(B["run"], oink(210), .6)
e.put(B["fence"], creak(.3), .4); e.put(B["swim"], splash(), .7); e.put(B["swim"] + .5, splash(), .4)
e.put(end["s1"] + .02, oink(170), .5)
for i in ("a1", "a2", "a3"): e.put(at[i] - .14, rustle(), .35)
e.put(at["c1"] - .1, whistle(.3), .35)
e.put(end["s2"], oink(160, .18), .4)
e.put(B["heli"], chop(at["a2"] - B["heli"] - .1), .5)
e.put(at["s3"] - .05, rustle(), .5); e.put(at["p3"] - .1, rustle(), .4)
e.put(at["p4"] - .1, oink(230), .5); e.put(end["p4"], oink(250), .5)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["plate"], ding(1500), .5); e.put(B["plate"] + .25, gulp(), .5)
def play(x): return tuba(x, .24) if x < 190 else pluck(x, .28)
G, A, B_, C, D, E_ = 392, 440, 493.9, 523.3, 587.3, 659.3
# A made-up getaway hoedown.
e.finish([98, D, B_, D, 146.8, E_, D, B_, 98, G, A, B_, 130.8, C, E_, C, 98, D, B_, G, 146.8, A, B_, A], 280, [(0, .4), (B["heli"], at["a2"] - .2), (B["caught"], at["r4"])], sound=play, hat=.08)
