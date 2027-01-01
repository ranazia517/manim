import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.1, a1=.6, k2=.5, c1=.8, a2=.8, k3=.5, c2=.8, a3=.8, k4=.5, c3=.8, a4=.8, k5=.5, c4=.8, a5=1.8, c5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(big=W["k1"][-3] - .1, barn=W["k2"][-1] - .15, tons=W["k3"][0] - .05, grow=W["k3"][-1] - .1, party=W["k4"][-4] - .1, other=W["k5"][1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def meow(f=620, d=.4): s = T(d); u = s / d; return (np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.sin(np.pi * u))) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f * (1 + .5 * np.sin(np.pi * u))) / SR)) * .22 * np.sin(np.pi * u) ** .6
e.put(.02, creak(.7), .4); e.put(.3, thump(60, .5), .8); e.put(B["big"], pop(180), .7)
for k in range(5): e.put(at["k2"] + .5 + k * .18, rustle(), .22)
e.put(B["barn"], ding(1319), .3)
e.put(at["c1"] - .35, meow(), .5); e.put(end["c1"] + .05, vibes(440, .6), .3)
e.put(B["tons"], thump(48, .6), 1.0); e.put(B["grow"], slide(.4), .35)
e.put(at["c2"] - .3, squeak(300), .2); e.put(at["c2"] + .4, creak(.3), .35); e.put(end["c2"] + .05, meow(420, .3), .35)
for k in range(4): e.put(B["party"] + k * .12, pop(400 + 80 * k), .4)
e.put(B["party"] + .1, brass(523, .3), .25); e.put(B["party"] + .4, brass(659, .3), .25)
e.put(end["c3"] + .1, meow(380, .5), .4)
e.put(B["other"], thump(70, .4), .8); e.put(at["c4"] - .15, meow(900, .25), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, pluck(392, .4), .5)
e.put(at["c5"] - .3, meow(), .35)
e.put(B["last"] + .7, snip(), .4)
for k in range(10): e.put(B["last"] + .9 + k * .22, squeak(420 + 30 * (k % 3)), .1)
e.put(B["last"] + 3.2, thump(80, .3), .7); e.put(B["last"] + 3.5, meow(700, .5), .5)
# A slow roll through Kansas.
e.finish([98, 392, 493.9, 587.3, 98, 440, 493.9, 587.3, 130.8, 392, 523.3, 659.3, 98, 392, 493.9, 587.3, 146.8, 440, 554.4, 587.3, 98, 493.9, 587.3, 784], 228, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .5), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pluck, hat=.13)
