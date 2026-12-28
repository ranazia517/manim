import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(r1=.1, a1=.7, r2=.45, a2=.7, i1=.45, a3=.75, i2=.45, a4=.85, i3=.45, r3=.6, s1=.6, a5=1.5, n1=1.5, m1=.9), tail=4.0)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(patent=W["r1"][3] - .1, lift=W["r2"][-2] - .1, better=W["i1"][3] - .05, zoom=W["i1"][-2] - .1, fusion=W["i2"][0], laser=W["i2"][-2], drew=W["r3"][1], grab=W["r3"][-1] - .1, no=W["s1"][-2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .55, board=W["n1"][-2] - .1, last=end["m1"] + .1); B = e.EV
R = np.random.default_rng(78)
def ufo(d, f=440): s = T(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .09 * np.sin(2 * np.pi * 6 * s))) / SR) * np.minimum(1, s * 6) * np.minimum(1, (d - s) * 6) * .22
def zap(d=.35): s = T(d); return np.sin(2 * np.pi * np.cumsum(1800 * np.exp(-s * 9) + 160) / SR) * np.exp(-s * 6) * .5
def chime(t, g=.4):
    for i, f in enumerate((784, 988, 1175)): e.put(t + i * .2, vibes(f, .7), g)
e.put(0, ufo(2.2, 380), .5); e.put(.02, pop(480), .5); e.put(B["patent"], thump(110, .25), .8)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(end["r1"] + .1, horn(330, .35), .3)
e.put(B["lift"] - .5, motor(.9), .35); e.put(B["lift"] + .4, thump(120, .2), .6)
for i in range(4): e.put(B["better"] + i * .22, pop(500 + 120 * i), .55)
e.put(B["zoom"], ufo(1.1, 560), .55); e.put(B["zoom"], whoosh(.7), .4)
e.put(B["fusion"], thump(70, .4), .9); e.put(B["fusion"] + .1, shimmer(.8), .35)
for i in range(4): e.put(B["laser"] + i * .16, zap(), .4)
e.put(at["i3"] - .1, rustle(.2), .3)
e.put(B["drew"], squeak(700), .25); e.put(B["grab"], rustle(.3), .6); e.put(B["grab"] + .05, whoosh(.25), .4)
e.put(at["s1"] - .1, tick(), .3); e.put(B["no"], thump(100, .3), .8); e.put(end["s1"] + .1, slide(.6), .4); e.put(end["s1"] + .7, thump(80, .3), .9); e.put(end["s1"] + .75, crunch(), .35)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
chime(B["ring"], .45)
for i in range(6): e.put(B["board"] + i * .06, click(), .4)
e.put(B["last"] + .3, ufo(.5, 300), .3); e.put(B["last"] + 1.1, rustle(), .4)
def play(x): return tuba(x) * .7 if x < 200 else pizz(x)
# A chuffing little train tune.
e.finish([98, 392, 493.9, 392, 98, 440, 523.3, 440, 82.4, 392, 493.9, 659.3, 73.4, 370, 440, 587.3], 208, [(B["patent"] - .1, B["patent"] + .5), (end["r1"], at["a1"] + .3), (B["laser"] - .1, at["a4"] - .1), (end["s1"], at["a5"] - .2), (B["stamp"] - .2, B["stamp"] + .8), (B["ring"] - .1, at["n1"]), (at["m1"] - .4, B["last"] + .6)], sound=play, hat=.16)
