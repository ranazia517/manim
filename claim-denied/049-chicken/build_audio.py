import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.1, e1=.4, h2=.4, e2=.3, a1=.45, e3=.4, h3=.35, e4=.4, h4=.45, e5=.35, h5=.4, e6=.65, a2=.85, r1=.45, a3=.45, e7=.45, a4=.6, h6=.9), tail=3.1)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(knock=W["e2"][3] - .02, bury=W["e3"][1], cold=W["e3"][5], legs=W["e4"][-1], food=W["e5"][3], up=end["e6"] + .08, april=W["r1"][9], real=W["r1"][13], ten=W["e7"][5], cancel=W["e7"][8], stamp=W["a4"][-3] - .05, last=end["h6"] + .12); B = e.EV
def cluck(t, g=.5, n=3):
    for i in range(n): e.put(t + i * .1, squeak(), g * .5); e.put(t + i * .1, pop(700 + 160 * (i == n - 1)), g * .6)
e.put(0, thump(90, .3), .5); e.put(at["e1"] - .3, creak(.4), .45); e.put(at["e1"] + .1, ding(1175), .25)
cluck(at["h2"] - .3, .4, 2)
for i in range(3): e.put(B["knock"] + i * .17, thump(230, .12), .9); e.put(B["knock"] + i * .17, ding(520), .15)
e.put(at["a1"] - .1, tick(), .4)
e.put(B["bury"], slide(.4), .5); e.put(B["bury"] + .4, thump(80, .3), .7); e.put(B["cold"] - .1, whistle(.7), .16); e.put(B["cold"] + .3, shimmer(), .3)
cluck(at["h3"] - .25, .45, 2); e.put(at["e4"] - .1, sizzle(.5), .16); e.put(B["legs"], pop(500), .5); e.put(B["legs"] + .1, pop(620), .5)
for i in range(8): e.put(at["h4"] + i * .22, tick() if i % 2 else click(), .35)
for i in range(14): e.put(B["food"] + i * .05, patter(.05), .5)
e.put(at["h5"] - .12, squeak(), .3)
e.put(B["up"], boom(), .55); e.put(B["up"] + .05, whistle(.7), .3); e.put(B["up"] + .1, flap(), .6)
e.put(at["r1"] - .15, rustle(), .5); e.put(B["april"], rustle(), .45); e.put(B["real"], thump(110, .25), .7)
e.put(at["a3"] - .1, tick(), .4)
for i in range(10): e.put(B["ten"] + i * .045, pop(380 + 40 * i), .35)
e.put(B["cancel"], thump(95, .3), .8); e.put(B["cancel"] + .05, slide(.4), .35)
e.put(at["a4"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["h6"] - .4, flute(1318, .12), .25); e.put(at["h6"] - .25, flute(1568, .14), .25); cluck(B["last"] + .15, .6, 4); e.put(B["last"] + .8, pop(300), .7); e.put(B["last"] + .85, ding(1568), .3)
def play(x): return tuba(x, .16) * .75 if x < 200 else pizz(x, .16) * .9
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A strutting farmyard march, made up.
e.finish([130.8, E_, E_, G, 98, E_, C, 0, 110, F, F, A, 98, F, D, 0, 130.8, G, C2, G, 146.8, A, F, D, 98, B_, G, F, 130.8, E_, C, 0], 236, [(B["stamp"] - .2, B["stamp"] + .8), (B["up"] - .1, B["up"] + .9)], sound=play, hat=.12)
