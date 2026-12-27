import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.1, a1=.4, b1=.4, p1=.4, a2=.45, b2=.4, e1=.5, a3=.6, b3=.4, p2=.75, b4=.45, p3=.75, d1=1.0, a4=.45, b5=.4, f2=.5, a5=.6, p4=1.45, e2=1.0), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(pop=at["b1"] - .15, bee=W["b2"][7], ele=W["b2"][-1] - .1, open1=at["p2"] - .4, open2=at["p3"] - .4, open3=at["d1"] - .45, three=at["b5"] + .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .55, open4=at["p4"] - .3, step=end["p4"] + .1, last=end["e2"] + .1); B = e.EV
def bell(): return np.concatenate([ding(1319)[: int(.26 * SR)], ding(1047)])
def buzz(d=.7): s = T(d); return np.sign(np.sin(2 * np.pi * (190 + 25 * np.sin(2 * np.pi * 7 * s)) * s)) * np.sin(np.pi * s / d) * .14
def bark(d=.16): s = T(d); f = 520 - 1500 * s; p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .6 * np.sin(2 * p) + .4 * noise(d)[: len(s)]) * np.sin(np.pi * s / d) ** .5 * .4
def trumpet(d=.7): s = T(d); f = 420 + 260 * np.sin(np.pi * s / d) + 22 * np.sin(2 * np.pi * 28 * s); p = 2 * np.pi * np.cumsum(f) / SR; return sum(np.sin(k * p) / k for k in range(1, 7)) * np.sin(np.pi * s / d) * .25
e.put(.04, pop(500), .5); e.put(B["pop"], pop(620), .6); e.put(B["pop"] + .12, thump(140, .15), .5)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["p1"] - .1, rustle(), .35); e.put(end["p1"] - .1, click(), .4)
e.put(B["bee"], buzz(), .5); e.put(B["ele"], trumpet(.5), .35); e.put(at["e1"] - .15, thump(70, .3), .6)
for k in ("open1", "open2", "open3"): e.put(B[k] - .32, bell(), .4); e.put(B[k], creak(.3), .5); e.put(B[k] + .25, pop(420), .4)
e.put(B["open3"] + .1, bark(), .6); e.put(end["d1"] + .08, bark(), .5)
for i in range(3): e.put(B["three"] + .12 + i * .22, thump(130 + 20 * i, .16), .6)
e.put(at["f2"] - .1, ding(1568), .2); e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], bell(), .55); e.put(B["open4"], creak(.3), .5); e.put(B["step"], feet(.5), .4); e.put(B["step"] + .3, thump(60, .4), .9); e.put(B["step"] + .32, crunch(), .4)
e.put(B["last"] + .2, creak(.5), .6); e.put(B["last"] + .8, crunch(), .6); e.put(B["last"] + .82, boom(), .5); e.put(B["last"] + 1.5, trumpet(), .35)
def play(x): return tuba(x) * .8 if x < 260 else pizz(x) * 1.0
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A brisk little postman's march, made up.
e.finish([130.8, E_, G, 98, E_, G, 146.8, F, A, 98, G, B_, 130.8, C2, 0, 174.6, A, F, 196, G, D, 130.8, E_, C], 270, [(B["stamp"] - .2, B["stamp"] + .8), (B["ring"] - .1, B["ring"] + .8)], sound=play, hat=.17)
