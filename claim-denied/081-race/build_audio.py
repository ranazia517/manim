import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(d1=.1, a1=.6, d2=.5, r1=.7, a2=.75, r2=.5, f1=1.15, a3=1.0, r3=.5, a5=1.8, d3=1.4, a6=.6), tail=4.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(stop=W["d1"][2] - .1, line=W["d2"][-4] - .1, point=W["r1"][-1] - .3, halt=W["r2"][1] - .1, five=W["f1"][-4] - .1, bye=W["f1"][-1] - .1, still=W["r3"][2] - .1, twenty=W["r3"][-3] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, medal=end["a6"] + .1, last=end["a6"] + .3); B = e.EV
def quack(f=330, d=.17):
    s = T(d); fr = f * (1.12 - .35 * s / d); ph = np.cumsum(fr) / SR; x = 2 * (ph % 1) - 1
    y = lp(x, 6) - lp(x, 40); return y * np.minimum(1, s * 160) * np.minimum(1, (d - s) * 40) * 1.5
def peep(): return squeak(1500) * .5
def row(t0, t1, gain, step=.62):
    while t0 < t1: e.put(t0, creak(.18), gain * .5); e.put(t0 + .14, splash(.3), gain); t0 += step
e.put(.02, quack(), .3); e.put(B["stop"], quack(380), .25); e.put(B["stop"] + .1, splash(.5), .5); e.put(end["d1"] + .1, peep(), .3); e.put(end["d1"] + .3, peep(), .3)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
for i in range(4): e.put(B["line"] + i * .2, pop(500 + 100 * i), .35)
e.put(end["d2"] + .05, quack(300), .35); e.put(end["d2"] + .3, peep(), .3); e.put(end["d2"] + .45, peep(), .3)
row(at["r1"] - .3, B["point"] - .2, .4); e.put(B["point"] - .3, crowd(1.7, .7), .5); e.put(B["point"], whistle(.25), .3)
e.put(B["halt"], splash(.7), .6); e.put(B["halt"], creak(.4), .4)
for i in range(4): e.put(end["r2"] + .1 + i * .2, quack(330) if i == 0 else peep(), .35)
row(at["f1"] - .4, B["bye"], .45, .42); e.put(B["five"], pop(700), .4); e.put(B["bye"] + .1, whoosh(.7), .6)
e.put(B["still"], brass(392, .16), .4); e.put(B["still"] + .18, brass(523, .4), .4); row(at["r3"] - .2, B["twenty"], .35, .34)
e.put(B["twenty"], ding(1319), .4); e.put(B["twenty"], crowd(2.0, .8), .55); e.put(end["r3"] + .15, whistle(.3), .25)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, quack(360), .35)
e.put(B["ring"], quack(320), .4); e.put(B["ring"] + .25, peep(), .3); e.put(B["ring"] + .4, peep(), .3); e.put(end["d3"] + .1, quack(400, .2), .35)
for i in range(5): e.put(B["medal"] + .1 + i * .1, ding(1047 + 131 * i), .28)
e.put(B["last"] + 1.35, rustle(), .4); e.put(B["last"] + .8, crowd(1.4, .6), .35); e.put(B["last"] + 2.3, quack(), .3); e.put(B["last"] + 2.6, peep(), .3)
def play(x): return pizz(x) if x < 230 else vibes(x, .3) * .7
# A rowing tune in three: low string, two bells.
e.finish([130.8, 523.3, 659.3, 98, 587.3, 698.5, 110, 523.3, 659.3, 87.3, 440, 698.5], 200, [(at["a2"], at["r2"]), (B["halt"] - .1, B["halt"] + .5), (B["bye"], at["a3"] + 1), (B["stamp"] - .2, B["stamp"] + .8), (end["d3"], B["medal"])], sound=play, hat=.1)
