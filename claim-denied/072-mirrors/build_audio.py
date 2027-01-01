import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(n1=.1, a1=.45, n2=.5, m1=.55, n3=.7, a2=.55, n4=.5, a3=.55, n5=.6, a4=.8, n6=.5, n7=.6, a5=.6, n8=.5, a6=1.1, m2=1.4), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(nosun=W["n1"][3] - .1, block=W["n2"][3], idea=W["n3"][-2] - .15, cross=W["n4"][0] + .3, cable=W["n4"][6], top=W["n5"][3], heli=W["n6"][3], years=W["n6"][4], beam=W["n7"][7], shades=W["n8"][3], ball=W["n8"][5], stamp=W["a6"][-1] - .05, ring=end["a6"] + .6, last=end["m2"] + .1); B = e.EV
def rumble(d=.7): s = T(d); return lp(noise(d), 160) * np.sin(np.pi * s / d) * 1.6
e.put(.02, pop(480), .5); e.put(B["nosun"], thump(100, .25), .8)
for c in ("a1", "a2", "a3", "a4", "a5"): e.put(at[c] - .1, tick(), .4)
e.put(B["block"], thump(60, .4), .8); e.put(at["m1"] - .2, rumble(), .5); e.put(end["m1"], rumble(.4), .3)
e.put(at["n3"] - .1, whoosh(), .4); e.put(B["idea"], shimmer(.8), .4); e.put(B["idea"], ding(1568), .3)
e.put(B["cross"], thump(120, .15), .7); e.put(B["cross"] + .16, thump(110, .15), .7); e.put(B["cable"], creak(), .4); e.put(B["cable"] + .1, motor(1.0), .16)
e.put(at["n5"] - .1, motor(1.0), .14); e.put(B["top"], shimmer(1.0), .45); e.put(B["top"], ding(1760), .35)
for i in range(22): e.put(at["n6"] - .1 + i * .13, thump(90, .05), .35)
for i in range(8): e.put(B["years"] + i * .12, tick(), .4)
for i in range(4): e.put(at["n7"] + .2 + i * .3, beep(), .12)
e.put(B["beam"], shimmer(1.2), .5); e.put(B["beam"], brass(523.3) if False else ding(1047), .4)
e.put(B["shades"], pop(620), .5); e.put(at["n8"], crowd(end["n8"] - at["n8"] + .8, .2), .5)
for d in (0, .75, 1.5): e.put(B["ball"] + d, thump(230, .08), .7)
e.put(at["a6"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"] - .1, rumble(.6), .4); e.put(B["last"] + .1, slide(.4), .35); e.put(B["last"] + .5, pop(700), .5); e.put(B["last"] + .55, shimmer(.8), .35); e.put(B["last"] + 1.2, rustle(), .4)
def play(x): return tuba(x) * .8 if x < 200 else marimba(x)
# A bright walking tune, made up.
e.finish([130.8, 523.3, 98, 659.3, 130.8, 784, 98, 659.3, 174.6, 880, 130.8, 784, 98, 587.3, 98, 493.9], 236, [(at["m1"] - .2, end["m1"]), (B["top"], at["a4"]), (B["beam"], at["a5"]), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.16)
