import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.45, s1=.4, f1=.5, a2=.5, s2=.4, d1=.55, a3=.6, s3=.45, f2=.7, a4=.5, s4=.6, a5=.6, l1=1.7, c2=.75), tail=3.3)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(turn=W["c1"][3] - .1, white=W["s2"][3], black=W["s2"][7], half=at["s3"], crash=end["f2"] + .02, paint=at["s4"] - .4, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, peek=at["l1"] - .55, last=end["c2"] + .1); B = e.EV
def buzz(d=.7, f0=210): s = T(d); p = 2 * np.pi * np.cumsum(f0 + 40 * np.sin(2 * np.pi * 5 * s) + 12 * np.sin(2 * np.pi * 31 * s)) / SR; return (np.sin(p) + .6 * np.sin(2 * p) + .4 * np.sin(3 * p)) * np.sin(np.pi * s / d) ** .6 * .2
def moo(d=.9): s = T(d); f = 150 + 45 * np.sin(np.pi * s / d) - 25 * s; p = 2 * np.pi * np.cumsum(f) / SR; return sum(np.sin(k * p) / k * (1.6 if k in (3, 4) else 1) for k in range(1, 9)) * np.sin(np.pi * s / d) ** .5 * .22
def growl(d=.8): s = T(d); return lp(noise(d), 420)[: len(s)] * (1 + np.sin(2 * np.pi * 27 * s)) * np.sin(np.pi * s / d) * .9
def brush(): return noise(.22)[: int(.22 * SR)] * np.sin(np.pi * T(.22) / .22) * .25
e.put(.02, pop(480), .5); e.put(B["turn"], shimmer(), .45); e.put(end["c1"] + .02, moo(.5), .4)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["s1"] + .9, buzz(1.1), .5); e.put(at["f1"] - .4, buzz(.45, 260), .7)
e.put(B["white"], brush(), .7); e.put(B["white"] + .2, brush(), .6); e.put(B["black"], brush(), .7); e.put(B["black"] + .2, brush(), .6)
e.put(at["d1"] - .12, thump(80, .25), .6); e.put(B["half"], ding(1175), .3); e.put(B["half"] + .15, ding(1568), .3)
for i in range(4): e.put(at["s3"] + .35 + i * .3, pop(700 - 60 * i), .35)
e.put(at["f2"] - .5, buzz(.5, 300), .7); e.put(B["crash"], slide(.35), .5); e.put(B["crash"] + .32, splat(), .6)
for i in range(6): e.put(B["paint"] + i * .16, brush(), .7)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], moo(.7), .55); e.put(B["peek"], rustle(), .5); e.put(B["peek"] + .05, growl(.6), .55)
e.put(at["c2"] - .3, squeak(), .5); e.put(B["last"], feet(.9), .6); e.put(B["last"] + .1, whoosh(), .5); e.put(B["last"] + .5, splash(), .6)
def play(x): return brass(x) * .4 if x < 260 else marimba(x) * .9
C, D, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A strutting catwalk tune, made up.
e.finish([130.8, 0, G, A, 130.8, C2, A, G, 146.8, 0, A, F, 98, B_, G, 0, 130.8, E_, G, C2, 98, A, G, D], 300, [(B["stamp"] - .2, B["stamp"] + .8), (B["ring"], at["c2"])], sound=play, hat=.2)
