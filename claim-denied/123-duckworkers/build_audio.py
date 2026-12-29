import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.1, a1=.6, f2=.5, d1=.8, a2=.8, f3=.5, d2=.8, a3=.8, f4=.5, d3=.8, a4=.8, f5=.5, d4=.8, a5=1.8, d5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(thou=W["f1"][2] - .1, duck=W["f1"][-1] - .1, eat=W["f2"][1] - .1, march=W["f3"][1] - .1, five=W["f4"][0] - .05, week=W["f4"][-4] - .05, flag=W["f5"][-2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def quack(f=300, d=.16): s = T(d); u = s / d; ph = 2 * np.pi * np.cumsum(f * (1.15 - .3 * u)) / SR; return np.tanh(3 * sum(np.sin(k * ph) / k ** .5 for k in (1, 2, 3, 4, 5))) * .16 * np.sin(np.pi * u) ** .5
def army(t, n=8, g=.4):
    for k in range(n): e.put(t + k * .11 + .03 * (k % 3), quack(260 + 47 * (k * 5 % 7)), g)
e.put(.02, quack(320), .4); e.put(B["thou"], ding(1319), .35); army(B["duck"] - .05, 9, .5)
e.put(B["eat"], munch(), .5); e.put(at["d1"] - .35, quack(360), .5); e.put(end["d1"] + .05, gulp(), .6)
for k in range(8): e.put(B["march"] + k * .16, thump(140, .06), .45)
army(B["march"] + .2, 5, .3); e.put(at["d2"] - .35, quack(340), .5); e.put(end["d2"] + .08, quack(230, .3), .45)
e.put(B["five"], ding(988), .35); e.put(B["week"], ding(1175), .35)
e.put(at["d3"] - .35, quack(360), .5); e.put(end["d3"] + .05, splash(.4), .4)
for k in range(3): e.put(B["flag"] + k * .22, whoosh(.18), .4)
e.put(at["d4"] - .35, brass(523, .2), .25); e.put(end["d4"] + .05, quack(420), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); army(B["stamp"] + .2, 4, .4)
e.put(at["d5"] - .35, quack(360), .5)
army(B["last"] + .5, 7, .35); e.put(B["last"] + 1.5, gulp(), .7); e.put(B["last"] + 1.9, gulp(), .7); e.put(B["last"] + 3.0, quack(420), .5); e.put(B["last"] + 3.6, ding(1568), .3)
e.finish([98, 392, 493.9, 587.3, 146.8, 440, 587.3, 740, 98, 493.9, 587.3, 784, 130.8, 392, 523.3, 659.3, 146.8, 440, 587.3, 740, 98, 392, 493.9, 784], 214, [(at[i] - .3, end[i] + .35) for i in ("d1", "d2", "d3", "d4")] + [(B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=pizz, hat=.18)
