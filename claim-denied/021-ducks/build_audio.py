import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.75, a1=.45, c2=.35, a2=.45, c3=.4, d1=.85, b1=.75, f1=.75, t1=.75, a3=.55, s1=.45, s2=.4, c4=.75, a4=1.0, d2=1.15), tail=2.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(fall=.12, splash=.95, fan=W["c3"][2] - .1, card1=at["d1"] - .55, card2=at["b1"] - .5, card3=at["f1"] - .5, card4=at["t1"] - .5, laps=W["f1"][7] - .1, draw=W["s1"][3], poster=W["s2"][2] - .1, sad=end["c4"] + .1, stamp=W["a4"][7] - .05, bob=at["d2"] - .7, soap=end["d2"] + .5, last=end["d2"] + .5); B = e.EV
def quack(f=520): s = T(.16); return np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 - 1.2 * s)) / SR)) * np.sin(np.pi * s / .16) * .25
e.put(B["fall"], whistle(.6), .4); e.put(B["splash"], splat(), .8); e.put(B["splash"] + .05, whoosh(.6), .5)
for k in range(6): e.put(B["splash"] + .35 + k * .13, pop(420 + 60 * k), .45)
for i in ("a1", "a2", "a3"): e.put(at[i] - .14, rustle(), .35)
for k in range(3): e.put(end["c2"] - .5 + k * .16, squeak(1200 + 120 * k), .35)
e.put(B["fan"], rustle(.4), .6)
for k in range(1, 5): e.put(B[f"card{k}"], whoosh(.35), .4); e.put(B[f"card{k}"] + .22, pop(300), .6); e.put(B[f"card{k}"] + .34, squeak([1300, 900, 1100, 760][k - 1]), .4)
e.put(end["d1"] + .1, quack(), .5); e.put(end["d1"] + .28, quack(480), .5)
for k in range(3): e.put(B["laps"] + k * .2, ding(), .35)
e.put(end["t1"] + .05, tick(), .5); e.put(end["t1"] + .15, tick(), .5); e.put(end["t1"] + .25, tick(), .5)
e.put(B["draw"], rustle(.6), .4); e.put(B["poster"], thump(130, .2), .7); e.put(B["poster"] + .1, ding(), .4)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["bob"], gulp(), .5); e.put(B["bob"] + .3, squeak(1300), .5)
e.put(B["soap"], whistle(.3), .3); e.put(B["soap"] + .32, pop(300), .7); e.put(B["soap"] + .5, quack(), .5); e.put(B["soap"] + .68, quack(600), .5)
# A made-up lazy island tune for marimba and vibes.
def play(x): return marimba(x, .3) if x < 210 else vibes(x, .4) * .7
C, E_, G, A, F, D, B_ = 261.6, 329.6, 392, 440, 349.2, 293.7, 246.9
e.finish([130.8, 0, G, E_, 196, 0, A, G, 174.6, 0, A, F, 130.8, G, 0, E_, 146.8, 0, F, D, 196, 0, G, F, 130.8, 0, E_, G, 196, D, B_, 0], 200, [(B["sad"] - .1, at["a4"] - .1)], sound=play, hat=.08)
