import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(v1=.1, a1=.6, m1=.6, a2=.8, m2=.5, a3=.7, m3=.5, v2=1, m4=.6, a4=.7, m5=.5, a5=1.8, v3=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(back=W["v1"][-1] - .1, turn=W["m2"][6] - .1, mir=W["m3"][-2] - .1, fur=W["v2"][-1] - .1, gift=W["m4"][-1] - .1, bore=W["m5"][-2] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def tock(i): return tick() if i % 2 else click()
i = 0; t = .05
while t < at["a5"] - .4: e.put(t, tock(i), .3); i += 1; t += .5
e.put(B["back"], whoosh(.4), .5); e.put(B["back"] + .1, slide(.5), .3)
e.put(at["m1"] - .2, pop(520), .4); e.put(end["m1"] + .02, ding(1319), .3)
e.put(B["turn"], whoosh(.5), .5); e.put(B["turn"] + .3, ding(880), .3); e.put(B["turn"] + .6, ding(1175), .3)
e.put(B["mir"], shimmer(.7), .4); e.put(B["mir"] + .15, pop(700), .5)
e.put(at["v2"] - .2, crowd(end["v2"] - at["v2"] + .5, 1), .5); e.put(B["fur"], horn(233, .4), .25)
e.put(B["gift"] - .1, rustle(), .5); e.put(B["gift"], pop(660), .6); e.put(B["gift"] + .05, ding(1568), .35)
e.put(B["bore"], tuba(98, .4), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(at["v3"] - .2, pop(560), .4)
x = np.concatenate([thump(95, .35), np.zeros(int(.2 * SR))])[::-1]; e.put(B["last"] + 1.05, x, .8); e.put(B["last"] + .4, whoosh(1.2)[::-1], .5)
for k in range(12): e.put(B["last"] + .5 + k * .09, tick(), .35)
e.put(B["last"] + 1.5, rustle(), .4)
for k in range(5): e.put(B["last"] + 2.2 + k * .5, tock(k), .4)
e.put(B["last"] + 4.4, ding(523), .4)
# A charango tune that keeps walking down the stairs.
e.finish([880, 784, 659.3, 587.3, 523.3, 440, 110, 659.3, 587.3, 523.3, 440, 392, 98, 587.3, 523.3, 440, 392, 329.6, 110, 440, 523.3, 440, 392, 440], 240, [(at["m1"] - .2, end["m1"] + .6), (at["v2"] - .2, end["v2"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 2)], sound=pizz, hat=.1)
