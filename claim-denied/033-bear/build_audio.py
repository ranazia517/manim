import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(o1=.4, n1=.35, o2=.45, o3=1.75, n2=.45, o4=.45, n3=.45, a1=.5, n4=.4, a2=.5, n5=.4, n6=.45, a3=.5, n7=.45, a4=1.1, o5=1.8, n8=.4), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(roar=end["o2"] + .3, book=W["n3"][-2] - .1, sal=at["n5"] - .1, wres=W["n5"][2] - .1, shower=W["n5"][4] - .1, box=at["n6"] - .1, zoo=W["n7"][6] - .1, stamp=W["a4"][0] - .05, roar2=end["a4"] + .5, last=end["n8"] + .2); B = e.EV
def roar(d=1.1, f=74):
    s = T(d); k = np.sin(np.pi * np.minimum(1, s / d)) ** .6; ph = 2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * s / d))) / SR
    x = sum(np.sin(ph * n + n) / n ** .7 for n in range(1, 14)) * (.65 + .35 * np.sin(2 * np.pi * 27 * s))
    return (x * .28 + lp(noise(d), 8) * .9) * k
e.put(0, whistle(.35), .4); e.put(.1, horn(98, .5), .25)
e.put(B["roar"], roar(1.15), .75); e.put(B["roar2"], roar(.8, 88), .6)
e.put(end["n1"] + .02, thump(120, .15), .4)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .35)
e.put(B["book"], pop(), .6)
e.put(B["sal"] + .15, thump(140, .12), .5); e.put(B["wres"] + .1, thump(70, .3), .8); e.put(B["wres"] + .35, squeak(600), .3)
e.put(B["shower"], noise(1.5) * np.minimum(1, T(1.5) * 6) * np.minimum(1, (1.5 - T(1.5)) * 5) * .16, .7)
e.put(B["box"], thump(80, .3), .8); e.put(B["box"] + .8, feet(.8), .5)
e.put(B["zoo"], ding(1500), .4)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], creak(.3), .4); e.put(B["last"] + .1, whoosh(.3), .4)
def play(x): return tuba(x, .22) if x < 200 else brass(x, .2) * .55
# A made-up marching tune.
G, A, B_, C, D, E_, F = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5
e.finish([130.8, C, 98, C, 130.8, E_, 98, G, 87.3, F, 130.8, E_, 98, D, B_, G, 130.8, C, D, E_, 98, D, 130.8, C], 290, [(0, at["n2"]), (B["roar2"] - .2, end["n8"])], sound=play, hat=.09)
