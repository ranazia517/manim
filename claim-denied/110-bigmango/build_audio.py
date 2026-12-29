import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(t1=.1, a1=.6, t2=.5, g1=.8, a2=.8, t3=.5, g2=.8, a3=.8, t4=.5, g3=.8, a4=.8, t5=.5, g4=.8, a5=1.8, g5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gone=W["t1"][1] - .1, tall=W["t2"][0] - .1, heavy=W["t2"][-2] - .1, crane=W["t3"][2] - .1, night=W["t3"][-1] - .1, hen=W["t4"][1] - .1, ad=W["t4"][-1] - .1, bush=W["t5"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, tuba(65, .5), .45); e.put(B["gone"], slide(.4), .4); e.put(B["gone"] + .3, pop(160), .7)
e.put(B["tall"], whistle(.4), .2); e.put(B["heavy"], thump(55, .5), 1.0); e.put(B["heavy"] + .04, crunch(), .4)
e.put(at["g1"] - .3, vibes(659, .5), .4); e.put(end["g1"] + .05, vibes(523, .5), .3)
e.put(at["t3"], motor(1.6), .5); e.put(B["crane"] + .2, creak(.6), .5); e.put(B["night"], ding(494), .3)
for k in range(4): e.put(at["g2"] - .3 + k * .22, squeak(240 + 20 * (k % 2)), .16)
e.put(B["hen"], pop(500), .5)
for k in range(5): e.put(B["hen"] + .1 + k * .12, squeak(900 + 120 * (k % 2)), .2)
e.put(B["ad"], ding(1319), .4)
e.put(end["g3"] + .1, tuba(73, .5), .35)
e.put(B["bush"], rustle(), .7); e.put(B["bush"] + .15, rustle(), .5)
e.put(at["g4"] - .3, rustle(), .5); e.put(end["g4"] + .05, crunch(), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, splat(), .4)
e.put(at["g5"] - .3, thump(60, .3), .6)
e.put(B["last"] + .5, motor(3.2), .4); e.put(B["last"] + 1.2, click(), .8); e.put(B["last"] + 1.5, creak(.6), .6); e.put(B["last"] + 1.9, squeak(300), .3); e.put(B["last"] + 3.8, rustle(), .6)
# A sneaky tropical night.
e.finish([82.4, 392, 493.9, 659.3, 82.4, 392, 523.3, 659.3, 87.3, 440, 523.3, 698.5, 82.4, 493.9, 587.3, 659.3, 110, 440, 523.3, 659.3, 123.5, 466.2, 493.9, 587.3], 240, [(at["g1"] - .3, end["g1"] + .3), (at["g2"] - .3, end["g2"] + .3), (at["g3"] - .3, end["g3"] + .4), (at["g4"] - .3, end["g4"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=marimba, hat=.14)
