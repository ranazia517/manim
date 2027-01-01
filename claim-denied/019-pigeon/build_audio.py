import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.35, a1=.45, p2=.4, a2=.4, p3=.35, s1=.9, a3=.4, p4=.35, a4=.45, p5=.35, a5=.7, g1=.9, s2=.4, g2=.55, p6=.5, a6=1.0, p7=.95), tail=3.0)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(peck=end["p3"] + .1, count=at["p4"], vote=W["p5"][5], stare=at["g1"] - .7, map=W["p6"][4] - .1, stamp=W["a6"][5] - .05, land=at["p7"] - .4, last=end["p7"] + .6); B = e.EV
def coo(g=1): s = T(.5); f = 330 + 60 * np.sin(np.pi * s / .5); return g * np.sin(2 * np.pi * np.cumsum(f) / SR + 1.5 * np.sin(2 * np.pi * 24 * s)) * np.sin(np.pi * s / .5) ** 1.5 * .5
e.put(.0, flap(), .5); e.put(.12, flap(), .5); e.put(end["p1"] + .05, coo(), .5)
for i in ("a1", "a2", "a3", "a4", "a5", "a6"): e.put(at[i] - .14, rustle(), .35)
e.put(at["p2"] + 1.0, whoosh(.7), .35)
for k in range(4): e.put(B["peck"] + k * .17, tick(), .9); e.put(B["peck"] + k * .17, click(), .6)
for k in range(5): e.put(W["s1"][5] + k * .2, tick(), .5)
e.put(W["s1"][9], whoosh(.8), .4)
k = B["count"]
while k < end["p4"] + .2: e.put(k, tick(), .4); k += .125
for k in range(3): e.put(B["vote"] + k * .2, pop(420 + 120 * k), .7)
e.put(end["p5"] + .15, squeak(1300), .4)
e.put(B["stare"], creak(.5), .4); e.put(B["stare"] + .35, coo(), .4)
e.put(at["g2"] - .3, coo(), .4)
e.put(B["map"], rustle(.4), .6); e.put(end["p6"] + .25, tick(), .5); e.put(end["p6"] + .55, tick(), .5)
e.put(B["stamp"], thump(95, .35), .9)
for k in range(4): e.put(B["land"] - .1 + k * .11, flap(), .6)
e.put(B["last"], whistle(.3), .3); e.put(B["last"] + .32, gulp(), .8); e.put(B["last"] + .8, coo(), .5)
C, E_, G, A, F, D, B_ = 261.6, 329.6, 392, 220, 174.6, 293.7, 246.9
# A made-up strutting walk for pizzicato and flute.
def play(x): return pizz(x, .3) if x < 125 else flute(x * 2, .2) * .55
e.finish([98, 0, G, 0, 73.4, B_, D, 0, 98, 0, G, E_, 110, 0, D, C, 65.4, 0, E_, 0, 98, D, B_, 0, 73.4, A, C, F, 98, 0, B_, 0], 222, [(B["stare"] - .1, at["s2"] - .1), (at["g2"] - .4, at["p6"] - .1), (end["p6"], at["a6"] - .1)], sound=play, hat=.07)
