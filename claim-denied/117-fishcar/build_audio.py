import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.1, a1=.6, d2=.5, f1=.8, a2=.8, d3=.5, f2=.8, a3=.8, d4=.5, f3=.8, a4=.8, d5=.5, f4=.8, a5=1.8, f5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(fish=W["d1"][3] - .1, wheels=W["d2"][-1] - .1, left=W["d3"][2] - .1, left2=W["d3"][-1] - .15, pink=W["d4"][2] - .1, food=W["d4"][-1] - .15, ten=W["d5"][-1] - .1, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def blub(n=3, t=0, g=.35):
    for k in range(n): e.put(t + k * .11, pop(500 + 140 * k), g)
e.put(.02, motor(1.6), .5); blub(3, .1); e.put(B["fish"], horn(520, .15), .3); e.put(B["fish"] + .22, horn(520, .2), .3)
e.put(B["wheels"], click(), .6); e.put(B["wheels"] + .1, squeak(500), .2)
blub(3, at["f1"] - .35); e.put(end["f1"] + .05, gulp(), .4)
e.put(B["left"], splash(.4), .4); e.put(B["left2"], motor(.6), .5); e.put(B["left2"] + .1, whoosh(.4), .4)
e.put(at["f2"] - .3, motor(1.8), .4); e.put(end["f2"] - .1, thump(75, .35), .9); e.put(end["f2"] - .05, splash(.5), .5)
e.put(B["pink"], ding(1319), .35); e.put(B["food"], pop(700), .4); e.put(B["food"] + .12, munch(), .4)
e.put(at["f3"] - .35, motor(.6), .4); blub(2, end["f3"] + .05)
for k in range(5): e.put(B["ten"] - .3 + k * .08, tick(), .5)
e.put(at["f4"] - .3, crunch(), .5); e.put(at["f4"] - .28, thump(90, .2), .7); e.put(end["f4"] + .05, tuba(82, .5), .35)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, horn(440, .3), .3)
e.put(at["f5"] - .4, motor(.5), .4); blub(2, at["f5"] - .2)
e.put(B["last"] + .5, splash(.6), .5); e.put(B["last"] + 1.2, click(), .5); e.put(B["last"] + 1.4, motor(3.2), .5); e.put(B["last"] + 1.5, horn(520, .15), .3); blub(4, B["last"] + 2.4); blub(4, B["last"] + 3.6)
# A bubbly test drive.
e.finish([130.8, 523.3, 659.3, 784, 98, 587.3, 698.5, 784, 110, 523.3, 659.3, 880, 87.3, 523.3, 698.5, 880, 130.8, 659.3, 784, 1046.5, 98, 587.3, 784, 987.8], 242, [(at["f1"] - .3, end["f1"] + .3), (at["f2"] - .3, end["f2"] + .4), (at["f3"] - .3, end["f3"] + .3), (at["f4"] - .3, end["f4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.13)
