import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.1, r1=.55, o1=.45, a1=.5, o2=.45, o3=.4, a2=.5, o4=.45, r2=.6, g2=.55, a3=.55, o5=.5, r3=.55, a4=.65, g3=1.3, r4=.5, g4=.45), tail=3.4)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(ban=W["g1"][3] - .1, full=at["o2"] + .7, no=end["o3"] - .5, two=W["o5"][0], stamp=W["a4"][-2] - .05, ring=end["a4"] + .5, slap=at["g3"] - .12, last=end["g4"] + .05); B = e.EV
def low(d=.9): s = T(d); return (np.sin(2 * np.pi * 98 * s) + .6 * np.sin(2 * np.pi * 116.5 * s) + .4 * np.sin(2 * np.pi * 147 * s)) * np.sin(np.pi * s / d) ** .7 * .3
def bell(): s = T(1.4); return sum(np.sin(2 * np.pi * f * s) * a * np.exp(-s * k) for f, a, k in ((392, .5, 3), (784, .3, 4), (1080, .2, 6))) * .5
e.put(.02, pop(480), .5); e.put(B["ban"], thump(95, .3), .8); e.put(B["ban"] + .04, ding(784), .25); e.put(at["r1"] - .35, low(), .8)
e.put(at["o1"] - .15, feet(.35), .4)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
e.put(at["o2"] - .15, creak(), .4); e.put(B["full"], horn(220, .35), .35); e.put(B["no"], horn(180, .4), .35)
for i in range(4): e.put(at["o4"] + .1 + i * .32, thump(160, .1), .5); e.put(at["o4"] + .1 + i * .32, click(), .5)
e.put(at["r2"] - .3, slide(.4), .3); e.put(end["r2"] + .05, squeak(), .4)
e.put(at["g2"] - .3, rustle(), .6); e.put(at["o5"] - .12, rustle(), .4); e.put(B["two"], pop(500), .5); e.put(B["two"] + .15, pop(600), .5)
e.put(at["r3"] - .15, low(.6), .6)
e.put(at["a4"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], bell(), .5); e.put(B["slap"], thump(140, .15), .8); e.put(B["slap"], rustle(), .6)
e.put(B["last"], whistle(.6), .45); e.put(B["last"] + .7, thump(170, .1), .7); e.put(B["last"] + .7, pop(360), .5)
def play(x): return pluck(x) if x > 260 else tuba(x) * .5
C, D_, Eb, F, G, Ab, B_, C2 = 523.3, 587.3, 622.3, 698.5, 784, 830.6, 987.8, 1046.5
# A tiptoeing village waltz in a minor key, made up.
e.finish([130.8, G, Eb, 98, G, D_, 130.8, C2, G, 174.6, Ab, F, 98, B_, G, 146.8, F, D_, 98, G, B_, 130.8, C2, 0], 250, [(B["stamp"] - .2, B["stamp"] + .8), (B["ring"], at["g3"])], sound=play, hat=.12)
