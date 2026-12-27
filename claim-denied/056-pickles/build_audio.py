import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, a1=.45, p2=.45, a2=.4, g1=.4, a3=.4, p3=.4, c1=.55, o1=.35, c2=.35, p4=.55, a4=.55, p5=.35, a5=.6, p6=1.0, p7=.8), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(cup=W["p1"][3], show=W["p1"][-3], hat=at["p2"] - .1, gone=W["g1"][-1], sniff=at["p3"] - .25, pull=W["p3"][2], lamp=at["c2"] - .1, food=at["p5"] + .1, lick=W["p5"][-3], stamp=W["a5"][-2] - .05, close=at["p6"] + .1, ball=at["p7"] + .05, last=end["p7"] + .12); B = e.EV
def sniff(t, n=3, g=.35):
    for i in range(n): e.put(t + i * .13, whoosh(.09), g)
e.put(B["cup"], shimmer(), .4); e.put(B["show"], ding(1320), .5); e.put(at["a1"] - .1, tick(), .4)
e.put(B["hat"], pop(420), .5); e.put(B["hat"] + .05, thump(150, .15), .4); e.put(at["a2"] - .1, tick(), .4)
e.put(at["g1"] - .15, feet(.3), .4); e.put(B["gone"], pop(240), .6); e.put(at["a3"] - .1, tick(), .4)
sniff(B["sniff"], 4); e.put(at["p3"] - .02, rustle(), .4); e.put(B["pull"], rustle(), .5); e.put(B["pull"] + .2, ding(1568), .4)
e.put(at["c1"] - .2, thump(110, .2), .7); e.put(at["o1"] - .08, pop(500), .4)
e.put(B["lamp"], click(), .8); e.put(B["lamp"] + .02, thump(80, .3), .6)
for i in range(5): e.put(at["p4"] - .4 + i * .22, tick() if i % 2 else click(), .35)
e.put(at["a4"] - .1, tick(), .4)
for i in range(6): e.put(B["food"] + i * .1, pop(300 + 40 * i), .4)
for i in range(3): e.put(B["lick"] + i * .22, slide(.16), .35)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["close"], thump(130, .2), .6); e.put(end["p6"] + .1, squeak(), .6); e.put(end["p6"] + .3, squeak(), .5)
sniff(B["ball"] + .3, 2); sniff(B["last"] + .25, 4, .3); e.put(B["last"] + 1.0, squeak(), .5)
def play(x): return pizz(x) * 1.0 if x < 200 else vibes(x) * .6
C, Eb, F, Fs, G, Bb, C2 = 523.3, 622.3, 698.5, 740, 784, 932.3, 1046.5
# A sneaky detective walk, made up.
e.finish([130.8, 0, G, 155.6, Fs, F, 174.6, Eb, 0, 185, C, 0, 196, 0, Bb, 185, G, 0, 174.6, F, Eb, 155.6, 0, C], 265, [(B["stamp"] - .2, B["stamp"] + .8), (at["p4"] - .1, end["p4"] + .1)], sound=play, hat=.16)
