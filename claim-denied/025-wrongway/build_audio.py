import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=1.15, i1=.45, p2=.45, a1=.6, p3=.5, a2=.6, p4=.6, o1=.6, o2=.4, a3=.75, p5=.4, o3=.6, p6=.6, a4=.6, p7=.7, a5=1.2, p8=.9), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(spring=end["p2"] - .1, map=at["p4"] - .3, no1=W["o1"][7] - .05, no2=W["o2"][3] - .05, roll=at["o3"] - .3, horn=at["p6"] - .35, stamp=W["a5"][0] + .05, walk=end["p8"] + .15, bump=end["p8"] + .85, last=end["p8"] + .85); B = e.EV
def engine(d, f=52, a=.3):
    s = T(d); x = sum(np.sin(2 * np.pi * f * k * s) / k for k in range(1, 7)) * (.6 + .4 * np.sin(2 * np.pi * 13 * s)); return x * a * np.minimum(1, s * 12) * np.minimum(1, (d - s) * 5)
e.put(0, engine(.95), .8); e.put(.62, squeak(620), .4); e.put(.8, thump(120, .15), .6)
e.put(at["i1"] - .05, ding(900), .3)
e.put(B["spring"], squeak(1000), .5); e.put(B["spring"] + .12, pop(500), .5)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .35)
e.put(at["p3"] - .1, engine(end["p3"] - at["p3"] + .25, 60, .2), .6)
e.put(B["map"], whoosh(.4), .5)
for k in range(5): e.put(at["p4"] + k * .18, pop(280 + 45 * k), .3)
e.put(B["no1"], thump(105, .25), .9)
for k in range(4): e.put(B["no2"] + k * .16, thump(110 + 8 * k, .2), .75)
e.put(at["p5"] - .1, rustle(), .4)
e.put(B["roll"], slide(.4), .4); e.put(B["roll"] + .35, rustle(), .6)
e.put(B["horn"], horn(), .45)
e.put(at["p7"] - .3, crowd(1.8), .5)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["walk"], feet(.65), .6); e.put(B["bump"], thump(140, .25), .9); e.put(B["bump"] + .2, ding(1200), .4)
def play(x): return tuba(x, .24) if x < 150 else flute(x, .22)
G, A, B_, D, E_, Fs, C = 392, 440, 493.9, 587.3, 659.3, 370, 523.3
# A made-up jig in G.
e.finish([98, B_, D, G, A, B_, 98, D, B_, A, G, A, 130.8, E_, C, B_, A, G, 73.4, A, Fs, G, A, B_], 250, [(0, .9), (B["horn"], at["p6"]), (B["bump"], B["bump"] + .5)], sound=play, hat=.06)
