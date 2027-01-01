import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, a1=.6, m2=.5, n1=.6, a2=.7, m3=.5, a3=.8, n2=.6, a4=.9, m4=.5, n3=.35, a5=1.8, n4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(tall=W["m1"][3] - .1, war=W["m1"][-1] - .15, cm=W["m2"][0] - .1, shiny=W["n1"][-1] - .15, ant=W["m3"][-1] - .1, pink=W["n2"][-1] - .1, tst=W["m4"][-1] - .1, pre=W["n3"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def moo(f=110, d=.8): s = T(d); ph = np.cumsum(f * (1 + .35 * np.sin(np.pi * s / d))) / SR; return lp(2 * (ph % 1) - 1, 9) * np.sin(np.pi * s / d) ** .5 * 1.6
e.put(.02, brass(196, .3), .25); e.put(B["tall"] - .1, slide(.6), .35); e.put(B["war"], thump(80, .5), 1); e.put(B["war"] + .02, brass(147, .5), .3); e.put(end["m1"] + .02, moo(), .35)
e.put(B["cm"], pop(620), .5); e.put(B["cm"] + .1, tick(), .5); e.put(end["m2"], tuba(98, .4), .3)
e.put(at["n1"] - .2, shimmer(1), .4); e.put(B["shiny"], ding(1760), .4); e.put(B["shiny"] + .15, ding(2093), .3)
e.put(at["m3"] - .1, motor(1.2), .25); e.put(B["ant"], thump(95, .3), .9); e.put(B["ant"] + .03, crunch(), .4); e.put(B["ant"] + .2, ding(1319), .35)
e.put(B["pink"], splat(), .7); e.put(B["pink"] + .1, splash(.7), .4); e.put(end["n2"] + .1, moo(140, .6), .35)
e.put(B["tst"], brass(392, .3), .25); e.put(B["pre"], brass(494, .4), .25); e.put(B["pre"] + .2, crowd(1.1, 1), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3); e.put(B["ring"] - .05, moo(120, .6), .25)
e.put(B["last"] + .6, slide(.4), .3); e.put(B["last"] + 1.0, thump(130, .2), .6); e.put(B["last"] + 1.1, ding(1319), .3); e.put(B["last"] + 1.5, rustle(), .4)
for k in range(3): e.put(B["last"] + 2.3 + k * .55, thump(170, .12), .55)
e.put(B["last"] + 4.0, moo(105, .8), .4)
# A very polite war march.
e.finish([98, 392, 493.9, 587.3, 73.4, 440, 587.3, 740, 98, 493.9, 587.3, 784, 82.4, 392, 493.9, 659.3, 130.8, 523.3, 659.3, 784, 73.4, 440, 587.3, 740], 232, [(at["n1"] - .3, end["n1"] + .5), (at["n2"] - .2, end["n2"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .9)], sound=pizz, hat=.12)
