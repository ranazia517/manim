import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(o1=.1, a1=.45, o2=.55, a2=.6, o3=.45, a3=.45, o4=.55, a4=.8, o5=.5, p1=1.1, o6=.45, a5=.6, o7=.8, o8=.55, a6=.7, o9=.5, g1=1.0, a7=.65, k1=1.6), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(top=W["o1"][5] - .1, foam=W["o3"][-2] - .1, foot=W["o4"][-1] - .05, ring=end["o5"] + .35, climb=W["a5"][1], one=W["a5"][-1] + .05, open=W["o7"][4] - .1, ding=end["o8"] + .15, dj=end["o9"] + .1, stamp=W["a7"][4] - .05, cluck=at["k1"] - .6, last=end["k1"] + .1); B = e.EV
def cluck(f=520): s = T(.13); return np.sign(np.sin(2 * np.pi * np.cumsum(f + 500 * s / .13 * np.exp(-s * 9)) / SR)) * np.exp(-s * 22) * .22
def ring(): s = T(.5); return np.sin(2 * np.pi * (900 + 180 * np.sign(np.sin(2 * np.pi * 22 * s))) * s) * .22 * np.minimum(1, (.5 - s) * 30)
e.put(.02, pop(480), .5); e.put(B["top"], ding(1175), .3); e.put(B["top"] + .12, ding(1568), .3)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["o2"] - .25, creak(), .6); e.put(B["foam"], sizzle(.8), .35); e.put(B["foam"] + .1, squeak(), .3)
e.put(B["foot"], splat(), .7); e.put(B["foot"] + .15, squeak(), .5)
for i in range(5): e.put(at["o5"] + .1 + i * .16, ding(880 * 2 ** (i / 6)), .25)
for d in (0, .62): e.put(B["ring"] + d, ring(), .5)
e.put(at["o6"] - .15, pop(420), .5)
for i in range(9): e.put(B["climb"] + i * (B["one"] - B["climb"]) / 9, tick(), .5)
e.put(B["one"], brass(523), .3); e.put(B["one"] + .15, brass(784), .35); e.put(B["one"], crowd(1.0, .5), .3)
e.put(B["open"], creak(), .7); e.put(at["o8"] - .1, motor(1.6), .12)
for d in (0,): e.put(B["ding"] + d, ding(2093), .6)
for i in range(4): e.put(B["dj"] + i * .17, ding([2093, 1760, 2093, 2637][i]), .5)
e.put(at["g1"] - .1, crowd(1.1, .5), .25); e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
for d in (0, .18, .34): e.put(B["cluck"] + d, cluck(480 + 300 * d), .7)
e.put(B["cluck"], flap(), .4); e.put(B["last"], cluck(700), .7); e.put(B["last"] + .2, flap(), .4); e.put(B["last"] + 1.3, rustle(), .4)
def play(x): return pluck(x) if x < 260 else vibes(x) * .75
D3, G3, A3, E3 = 146.8, 196, 220, 164.8
# A smooth little restaurant tune, made up.
e.finish([D3, 587.3, 740, A3, 659.3, 587.3, G3, 784, 740, E3, 659.3, 554.4, A3, 659.3, 784, D3, 740, 587.3], 268, [(B["ring"], at["o6"]), (B["ding"] - .1, at["a6"]), (B["dj"], at["g1"]), (B["stamp"] - .2, B["stamp"] + .8), (B["cluck"] - .1, at["k1"])], sound=play, hat=.16)
