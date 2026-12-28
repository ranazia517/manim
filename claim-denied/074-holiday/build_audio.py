import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(l1=.1, a1=.45, l2=.45, e1=.6, a2=.7, l3=.5, a3=.55, l4=.5, a4=.6, l5=.5, a5=.55, l6=.5, a6=.65, l7=.5, t1=.7, l8=.5, a7=.8, t2=1.3), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(beach=W["l1"][6] - .1, art=W["l2"][-1] - .1, front=W["e1"][4], sea=W["l3"][1], sand=W["l3"][3], eng=W["l4"][-1] - .1, bed=W["l5"][10], fake=W["l6"][6], pig=W["l7"][2] - .1, fib=W["l8"][3], stamp=W["a7"][-1] - .1, ring=end["a7"] + .55, last=end["t2"] + .1); B = e.EV
def wave(d=1.4): s = T(d); return lp(noise(d), 8) * np.sin(np.pi * s / d) ** 2 * .7
e.put(.02, pop(480), .5); e.put(.1, wave(1.6), .35); e.put(B["beach"], thump(110, .25), .8); e.put(B["beach"] + .1, gull(), .2)
for c in ("a1", "a2", "a3", "a4", "a5", "a6"): e.put(at[c] - .1, tick(), .4)
e.put(at["l2"], wave(2.2), .3); e.put(B["art"], ding(1319), .35)
for i in range(10): e.put(at["e1"] - .15 + i * .1, thump(210, .04), .3)
e.put(B["front"], thump(85, .3), .9); e.put(B["front"] + .05, rustle(), .5)
e.put(at["l3"] - .1, click(), .5); e.put(B["sea"], wave(1.0), .4); e.put(B["sand"], pop(560), .4)
for i in range(7): e.put(at["l4"] - .15 + i * .07, tick(), .25)
e.put(B["eng"], thump(90, .3), .8); e.put(B["eng"] + .1, gull(), .25); e.put(B["eng"] + .2, wave(1.2), .4)
e.put(at["l5"] - .1, creak(), .35); e.put(B["bed"], beep(660, .5), .15); e.put(B["bed"] + .1, sizzle(1.0), .25)
for i in range(16): e.put(B["fake"] - .5 + i * .06, click(), .3)
e.put(B["fake"] + .5, ding(880), .3); e.put(B["fake"] + .75, ding(698), .3)
e.put(B["pig"], pop(420), .5); e.put(B["pig"] + .15, ding(1760), .4); e.put(B["pig"] + .3, ding(2093), .3)
e.put(B["fib"], whoosh(), .5); e.put(B["fib"] + .25, crowd(.9, .25), .5)
e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], pop(480), .4); e.put(B["last"] + .1, slide(.4), .3); e.put(B["last"] + .35, squeak(), .3); e.put(B["last"] + 1.2, rustle(), .4)
def play(x): return tuba(x) * .8 if x < 200 else pluck(x, .3)
# A holiday-brochure strum, made up.
e.finish([110, 659.3, 82.4, 698.5, 110, 659.3, 82.4, 587.3, 98, 587.3, 73.4, 523.3, 87.3, 493.9, 82.4, 415.3], 240, [(B["front"], B["front"] + .8), (B["eng"], at["a4"]), (B["bed"], at["a5"]), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.2)
