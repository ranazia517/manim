import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.7, a1=.4, g2=.4, a2=.4, g3=.4, a3=.5, g4=.4, a4=.5, g5=.45, a5=.45, g6=.45, a6=.45, g7=.4, a7=.45, g8=.45, a8=.5, g9=1.5, g10=1.0), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(burn1=W["g4"][2] - .05, burn2=W["g4"][-1] - .1, rest=W["g5"][3] - .1, gone=end["g5"] - .5, santa=W["g6"][2] - .1, ginger=W["g6"][-2] - .1, hack=W["g7"][1] - .1, birds=W["g8"][1] - .1, stamp=W["a8"][-1] - .05, peck=end["g9"] + .25, last=end["g10"] + .2); B = e.EV
def bleat(d=.55, f=300): s = T(d); return np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 - .15 * s / d) * (1 + .06 * np.sin(2 * np.pi * 9 * s))) / SR)) * (.55 + .45 * np.sin(2 * np.pi * 9 * s)) * np.sin(np.pi * s / d) ** .5 * .22
def crackle(d): s = T(d); return (sizzle(d) + (rng.random(len(s)) > .9993) * 1.2) * np.minimum(1, s * 5) * np.minimum(1, (d - s) * 5)
def caw(): s = T(.18); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(900 - 1500 * s) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 60 * s)), 4) * np.sin(np.pi * s / .18) * .3
e.put(.05, bleat(), .8); e.put(.3, crackle(.6), .4)
for i in ("a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"): e.put(at[i] - .14, rustle(), .3)
e.put(end["g2"] - .1, crackle(.5), .5); e.put(end["g2"] + .05, pop(260), .4)
e.put(at["g3"] - .1, thump(60, .35), .7)
for k in ("a3", "a4", "a5", "a6", "a7"): e.put(at[k] - .05, thump(120, .15), .5); e.put(at[k] - .02, ding(1300), .2)
for k in ("burn1", "burn2"): e.put(B[k], whoosh(.5), .8); e.put(B[k] + .1, crackle(.9), .7)
e.put(at["g5"], creak(.3), .3); e.put(B["rest"], ding(1700), .4); e.put(B["gone"], whoosh(.5), .7); e.put(B["gone"] + .1, crackle(.7), .6)
for k in range(4): e.put(B["santa"] + k * .16, ding(2400 + 150 * (k % 2)), .2)
e.put(B["ginger"], pop(500), .5); e.put(B["ginger"] + .2, patter(.7), .5)
for k in range(6): e.put(B["hack"] + k * .08, beep(500 + 170 * (k * 5 % 4), .06), .4)
for k in (0, .3, .75): e.put(B["birds"] + k, caw(), .6); e.put(B["birds"] + k + .15, munch(), .5)
e.put(B["stamp"], thump(95, .35), .9); e.put(end["a8"] + .7, bleat(.4, 340), .5)
for k in (0, .2, .4): e.put(B["peck"] + k, munch(), .8)
e.put(B["last"], caw(), .6); e.put(B["last"] + .3, munch(), .7)
def play(x): return tuba(x, .2) * .8 if x < 200 else vibes(x, .3) * .8 + ding(x * 4)[:int(.3 * SR)] * .06
# A made-up winter waltz.
G, A, B_, C, D, E_, F, G2 = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
e.finish([130.8, E_, G2, 98, D, G2, 110, C, E_, 87.3, C, A, 146.8, F, D, 98, B_, D, 130.8, E_, C, 98, G, 0], 200, [(B["stamp"] - .2, end["g10"])], sound=play, hat=.05)
