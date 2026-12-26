import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.5, m1=.35, a2=.3, m2=.35, a3=.5, m3=.35, a4=.45, m4=.45, a5=.4, m5=.35, a6=.35, m6=.3, a7=.35, m7=.25, a8=.5, m8=.4, a9=.5, m9=.5, a10=.4, m10=.4, a11=.6, a12=.7, m11=.4), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gun1=W["m3"][3] + .1, gun2=end["m3"] - .1, goats=W["m7"][-2] - .15, isle1=W["m11"][0] - .05, isle2=W["m11"][-1] - .1, stamp=W["a11"][-1] - .05, last=end["m11"] + .2); B = e.EV
def goat(t, f=300): e.put(t, creak(.3), .5); e.put(t + .02, horn(f, .3), .3)
def bell(t): e.put(t, ding(1568), .5); e.put(t + .16, ding(1568), .4)
bell(.08); e.put(at["m1"] - .1, brass(392, .25), .35); e.put(at["m1"] + .1, brass(523, .4), .35)
e.put(at["m2"] - .12, whoosh(.3), .5); e.put(at["m2"] + .2, thump(80, .25), .9)
e.put(at["a3"] - .35, thump(120, .12), .8); e.put(at["a3"] - .15, thump(120, .12), .8)
for k in ("gun1", "gun2"): e.put(B[k], boom(), .55)
e.put(at["a4"] - .15, pop(380), .5)
for i in range(4): e.put(end["a4"] + .02 + i * .11, tick(), .7)
e.put(end["m4"] + .02, tuba(98, .3), .45)
e.put(at["a5"] - .2, splash(.5), .5); e.put(at["m5"] - .05, pop(300), .4); e.put(end["a6"], ding(1318), .4)
for i in range(6): e.put(at["m7"] + .1 + i * .16, pop(330 + 40 * i), .45)
goat(B["goats"]); goat(end["m7"] + .05, 250)
e.put(at["a8"] - .15, slide(.4), .5); e.put(end["m8"] - .1, drip(), .8)
e.put(at["a9"] - .2, splash(.6), .4); e.put(end["a9"] + .1, splash(.5), .35)
e.put(at["m9"] - .3, thump(210, .1), .9); e.put(at["m9"] - .1, thump(210, .1), .9)
e.put(at["m10"] - .15, whoosh(.25), .5); e.put(at["m10"] + .3, ding(1046), .4)
for i in ("a10", "a11"): e.put(at[i] - .14, rustle(), .3)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .1, crowd(.6), .3); goat(B["stamp"] + .55)
e.put(B["isle1"], pop(300), .7); e.put(B["isle1"] + .02, splash(.4), .4); e.put(B["isle2"], pop(400), .7); e.put(B["isle2"] + .02, splash(.4), .4)
goat(B["last"] + .2, 330)
def play(x): return tuba(x, .16) * .8 if x < 200 else flute(x, .16) * .8
D, E_, F, G, A, B_, C, D2 = 587.3, 659.3, 740, 784, 880, 987.8, 1046.5, 1174.7
# A little sailor's jig, made up.
e.finish([98, G, B_, G, 146.8, A, F, D, 98, G, A, B_, 130.8, C, A, 0, 98, D2, B_, G, 130.8, E_, G, E_, 146.8, D, F, A, 98, G, 98, 0], 290, [(at["m9"] - .4, end["a10"]), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.08)
