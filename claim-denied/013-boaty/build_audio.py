import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(a1=.5, s1=.35, a2=.4, s2=.35, s3=.3, s4=.25, a3=.45, s5=.55, a4=.3, s6=.95, a5=1.2, s8=.4, s7=.4, b1=.5, a6=.35, b2=.3, b3=.3, a7=.6, a8=.45), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(show=W["s6"][0] - .05, dive=at["b2"] - .12, dark=W["b3"][3] - .1, stamp=W["a8"][1] - .05, last=end["a8"] + .9); B = e.EV
e.put(.05, horn(95, .7), .8)
for i in ("a2", "a3", "a4", "a5", "a6"): e.put(at[i] - .14, rustle(), .35)
for k in range(9): e.put(at["s4"] + .5 + k * .22, pop(), .35)
e.put(end["s5"] + .02, creak(), .3); e.put(end["a4"] + .25, gull(), .35)
e.put(B["show"], ding(900), .5); e.put(end["s6"] + .25, gull(), .3); e.put(end["s6"] + .6, gull(), .25)
e.put(at["s8"] + .1, pop(), .4); e.put(at["b1"] - .35, splash(), .8); e.put(end["b1"], squeak(1500), .3)
e.put(B["dive"], splash(), .7); e.put(B["dive"] + .5, beep(), .3); e.put(B["dive"] + 1.3, beep(), .3); e.put(B["dark"] + .1, click(), .7)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], whistle(.35), .3); e.put(B["last"] + .35, splash(), .6)
G, B_, D, C_, E_, A, Fs = 196, 246.9, 146.8, 130.8, 164.8, 220, 185
# A made-up hornpipe for flute over plucked bass.
def play(x): return tuba(x) * .8 if x < 125 else flute(x * 2, .17) * .7
e.finish([98, G, B_, D * 2, 73.4, A, Fs, D, 98, B_, G, B_, 65.4, E_, G, E_ * 2, 73.4, Fs, A, D * 2, 98, D * 2, G, 0], 214, [(end["a4"] + .05, B["show"]), (end["s6"], at["a5"] - .1), (end["a7"], at["a8"] - .1)], sound=play, hat=.05)
