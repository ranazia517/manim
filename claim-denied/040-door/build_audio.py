import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
K = .85
e = Episode(__file__, dict(s1=.95, m1=.25, s2=K, m2=.2, b1=K, m3=.25, u1=K, m4=.25, o1=K, m5=.25, a1=K, m6=.4, a2=.35, m7=.45, l1=1.1, m8=.4, a3=.55, h1=.5, a4=.6, p1=1.6, m9=.75), tail=2.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
callers = ["s1", "s2", "b1", "u1", "o1", "a1", "l1", "p1"]
e.EV = {**{"k_" + c: at[c] - .72 for c in callers}, **dict(rain=W["m7"][3] - .2, count=W["m7"][7] - .1, bet=W["h1"][4] - .1, stamp=W["a4"][-1] - .05, last=end["m9"] + .15)}; B = e.EV
for c in callers:
    n = {"s1": 2, "s2": 3, "l1": 2, "p1": 2}.get(c, 3)
    for i in range(n): e.put(B["k_" + c] + i * .16, thump(230, .09), 1.0)
    e.put(at[c] - .16, creak(.2), .4)
for m in ("m1", "m2", "m3", "m4", "m5"): e.put(end[m] + .02, thump(75, .2), .9)
for i in range(6): e.put(at["s2"] + .1 + i * .1, pop(300 + 40 * i), .3)
e.put(at["b1"], ding(1568), .35); e.put(at["u1"] - .05, tuba(65, .5), .5)
for i, f in enumerate((262, 330, 311, 392)): e.put(at["o1"] + .9 + i * .1, marimba(f, .2), .4)
e.put(at["a1"] - .05, slide(.3), .4); e.put(at["a2"] - .1, rustle(), .3)
for i in range(8): e.put(B["rain"] + i * .16, flap(), .35)
e.put(B["count"], pop(330), .5); e.put(at["l1"] - .1, brass(523, .25), .35); e.put(at["l1"] + .12, brass(784, .4), .35)
e.put(at["a3"] - .14, rustle(), .3); e.put(at["h1"] - .3, crowd(.6), .35); e.put(B["bet"], ding(2093), .5)
e.put(at["a4"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .3, crowd(.9), .25)
e.put(B["last"], ding(1318), .4); e.put(B["last"] + .1, thump(75, .2), .7)
def play(x): return pluck(x, .2) * .9 if x < 200 else harpsi(x, .16) * .5
D, E_, Fs, G, A, B_, C = 587.3, 659.3, 740, 784, 880, 987.8, 1046.5
# A fussy little minuet that never gets to finish.
e.finish([98, B_, G, D, 98, C, A, 0, 123.5, D, G, B_, 146.8, A, Fs, 0, 130.8, E_, G, C, 98, B_, G, 0, 146.8, C, A, Fs, 98, G, 0, 0], 265, [(at["m7"] - .2, end["m7"]), (at["h1"] - .2, end["h1"]), (B["stamp"] - .2, end["m9"])], sound=play, hat=.07)
