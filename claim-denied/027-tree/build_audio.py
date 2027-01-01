import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.4, d1=.55, a2=.45, d2=.35, t1=.6, a3=.45, d3=.4, c1=.5, t2=.5, a4=.45, d4=.35, t3=.5, a5=.5, t4=.45, a6=1.1, d5=.95, a7=.3), tail=2.5)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(hit=at["a2"] - .1, zoom=at["d3"] - .1, pin=W["t2"][5] - .05, first=W["t3"][3] - .3, stamp=W["a6"][5] - .05, brake=at["a7"] + .25, halt=at["a7"] + 1.0, last=at["a7"] + 1.0); B = e.EV
def engine(d, f=44, a=.22):
    s = T(d); x = sum(np.sin(2 * np.pi * f * k * s) / k for k in range(1, 8)) * (.6 + .4 * np.sin(2 * np.pi * 9 * s)); return x * a * np.minimum(1, s * 8) * np.minimum(1, (d - s) * 5)
def screech(d): s = T(d); f = 1500 - 500 * s / d; return np.sin(2 * np.pi * np.cumsum(f) / SR + 2 * np.sin(2 * np.pi * 60 * s)) * .16 * np.minimum(1, s * 30) * np.minimum(1, (d - s) * 12)
for a, b in ((0, at["t1"] - .15), (at["a3"] - .1, at["d3"] - .1), (at["a4"] - .1, at["t3"] - .15)): e.put(a, engine(b - a), .4)
e.put(at["d1"] - .15, ding(900), .3)
e.put(B["hit"], thump(75, .4), .9); e.put(B["hit"] + .05, crunch(), .6)
e.put(at["t1"] - .1, shimmer(), .3)
e.put(B["zoom"], whoosh(.6), .5)
for k in range(5): e.put(at["c1"] + .2 + k * .5, thump(210, .08), .3)
e.put(B["pin"], pop(620), .6)
e.put(B["first"], horn(220, .3), .4); e.put(B["first"] + .4, thump(110, .2), .7)
e.put(at["t4"] - .15, ding(1100), .35)
e.put(B["stamp"], thump(95, .35), .9)
e.put(at["d5"] - .3, engine(B["brake"] - at["d5"] + .35, 52), .45)
e.put(B["brake"], screech(.75), .6); e.put(B["halt"], squeak(600), .4); e.put(B["halt"] + .3, ding(1900), .5)
def play(x): return pluck(x, .3) if x < 200 else marimba(x, .24)
D, Eb, Fs, G, A, Bb, C = 293.7, 311.1, 370, 392, 440, 466.2, 523.3
# A made-up slow desert shuffle.
e.finish([146.8, A, Bb, A, 146.8, Fs, G, A, 98, Bb, A, G, 146.8, Fs, Eb, D], 210, [(B["hit"], B["hit"] + .4), (B["brake"], B["halt"] + .4)], sound=play, hat=.07)
