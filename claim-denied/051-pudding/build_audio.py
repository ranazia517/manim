import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, c1=.45, m2=.35, c2=.4, m3=.35, c3=.4, m4=.35, c4=.45, a1=.5, m5=.35, a2=.75, m6=.4, h1=.45, a3=.45, m7=.55, a4=.55, f1=1.0, m8=.55), tail=3.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(ten=W["m3"][2], miles=W["m3"][-1], price=at["m4"] + .1, room=W["m5"][5], door=W["m5"][8], burst=end["m5"] + .12, hands=W["h1"][3], swap=W["h1"][4], labels=W["h1"][-1], mail=at["a3"] + .2, m=at["m7"] + .1, stamp=W["a4"][-2] - .05, last=end["m8"] + .12); B = e.EV
for i in range(9): e.put(.06 + i * .24, beep(), .2); 
e.put(0, motor(2.2), .08); e.put(at["c1"] - .1, ding(1175), .3); e.put(at["m2"] - .1, whoosh(.4), .35)
e.put(at["c2"] - .1, thump(170, .2), .45); e.put(at["m3"] - .1, rustle(), .4)
for i in range(10): e.put(B["ten"] + i * .05, pop(420 + 50 * i), .32)
e.put(B["miles"] - .1, shimmer(), .35); e.put(B["miles"], ding(1318), .35)
e.put(B["price"], ding(988), .4); e.put(B["price"] + .08, ding(1318), .4); e.put(at["c4"] - .1, squeak(), .3)
for i in range(12): e.put(at["c4"] + .05 + i * .07, beep(), .13)
e.put(at["m5"] - .1, creak(.5), .5); e.put(B["room"], thump(120, .25), .6); e.put(B["door"], creak(.4), .5)
e.put(B["burst"], slide(.5), .6); e.put(B["burst"] + .02, thump(80, .35), .8)
for i in range(10): e.put(B["burst"] + .08 + i * .05, pop(300 + 40 * (i * 3 % 7)), .4)
e.put(at["m6"] - .1, rustle(), .35)
for i in range(3): e.put(at["m6"] + .4 + i * .55, slide(.12), .35)
for i in range(6): e.put(B["hands"] - .1 + i * .06, pop(500 + 60 * i), .4)
e.put(B["swap"], whoosh(.3), .4)
for i in range(12): e.put(B["labels"] - .3 + i * .08, rustle(), .2)
for i in range(3): e.put(B["mail"] + i * .2, thump(200, .12), .6)
for i in range(16): e.put(B["m"] + i * .07, tick(), .4)
e.put(B["m"] + 1.15, ding(1568), .45); e.put(B["m"] + 1.2, shimmer(), .4)
e.put(at["a4"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(at["f1"] - .6, motor(4), .06); e.put(at["f1"] - .35, ding(784), .4); e.put(at["f1"] - .1, ding(659), .4)
e.put(at["m8"] - .1, squeak(), .3); e.put(B["last"] + .1, whoosh(.5), .35); e.put(B["last"] + .6, ding(1046), .3)
def play(x): return tuba(x, .15) * .7 if x < 200 else vibes(x, .15) * .9
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# Easy shop music, made up.
e.finish([130.8, E_, G, B_, 110, C2, A, G, 146.8, F, A, C2, 98, B_, G, F, 130.8, G, E_, D, 110, E_, A, 0, 146.8, D, F, A, 98, G, D, 0], 224, [(B["stamp"] - .2, B["stamp"] + .8), (B["burst"] - .1, B["burst"] + .5)], sound=play, hat=.12)
