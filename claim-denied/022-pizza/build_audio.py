import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.7, a1=.5, m1=.55, a2=.45, o1=.4, a3=.45, m2=.5, g2=1.1, l1=.55, a4=.7, m3=.8, o2=.6, m4=.9, a5=.7, n1=1.2), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(died=W["o1"][8] - .05, bad=W["o1"][9] - .1, tip=W["m2"][3] - .1, land=end["m2"] + .25, chew=end["a4"] + .05, run=at["o2"] - .3, paper=W["o2"][4] - .1, pat=at["m4"] - .6, stamp=W["a5"][6] - .05, grow=at["n1"] - .5, last=end["n1"] + .5); B = e.EV
def bell(f=196): s = T(2.2); return sum(np.sin(2 * np.pi * f * k * s) * a for k, a in ((1, 1), (2.0, .6), (2.76, .5), (5.4, .2))) * np.exp(-s * 1.7) * .35
e.put(0, bell(), .9)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .35)
e.put(end["m1"] + .02, squeak(700), .35)
for k in range(4): e.put(at["o1"] + .15 + k * .22, munch(), .4)
e.put(B["died"], slide(.4), .5); e.put(B["died"] + .1, thump(150, .15), .6); e.put(B["died"] + .24, thump(170, .15), .6); e.put(B["bad"], splat(), .5)
e.put(at["m2"] - .1, motor(1.4), .5); e.put(B["tip"], creak(.6), .5)
for k in range(9): e.put(B["tip"] + .35 + k * .12, thump(110 + 12 * (k % 3), .16), .5)
e.put(end["g2"] + .1, creak(.35), .25)
e.put(end["l1"] + .05, horn(240, .35), .28); e.put(end["l1"] + .1, shimmer(.6), .3)
for k in range(5): e.put(B["chew"] + k * .17, munch(), .6)
for k in range(5): e.put(at["m3"] + .9 + k * .17, munch(), .3)
e.put(B["run"], feet(.7, 7), .7); e.put(B["paper"], rustle(.35), .6); e.put(B["paper"] + .1, ding(), .35)
e.put(B["pat"], thump(100, .2), .7); e.put(B["pat"] + .25, thump(100, .2), .7)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .1, bell(), .6)
e.put(B["grow"], pop(300), .8); e.put(B["grow"] + .05, rustle(.4), .4)
e.put(B["last"], squeak(1500), .4)
# A made-up slow march in a minor key for organ, with a tarantella hop in the middle.
def play(x): return tuba(x, .28) if x < 125 else organ(x, .3) * .8
A, B_, C, D, E_, F, G = 220, 246.9, 261.6, 293.7, 329.6, 349.2, 392
e.finish([110, 0, A, C, 82.4, 0, E_, 0, 73.4, 0, D, F, 82.4, 0, E_, 0, 110, 0, C, E_, 87.3, 0, F, A, 82.4, 0, B_, D, 110, 0, A, 0], 176, [(end["g2"], at["l1"]), (B["chew"] - .05, at["m3"] - .05), (B["pat"] - .1, at["a5"] - .1)], sound=play, hat=.05)
