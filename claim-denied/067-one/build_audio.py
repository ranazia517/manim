import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(m1=.1, a1=.45, m2=.5, a2=.45, m3=.5, a3=.5, m4=.45, a4=.55, m5=.5, m6=.25, m7=.25, a5=.6, m8=.45, b1=.6, m9=.45, a6=.65, m10=1.5, x1=1.0), tail=3.7)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(one=W["m1"][3] - .1, coin=at["m4"] + .3, sig=W["m6"][2], thanks=W["m7"][4], win=W["m8"][4] - .05, two=W["b1"][3] - .05, stamp=W["a6"][-4] - .05, ring=end["a6"] + .5, hand=end["m10"] + .1, last=end["x1"] + .1); B = e.EV
def boing(): s = T(.5); return np.sin(2 * np.pi * np.cumsum(260 + 160 * np.sin(2 * np.pi * 9 * s) * np.exp(-s * 6)) / SR) * np.exp(-s * 6) * .4
e.put(.02, pop(480), .5); e.put(B["one"], ding(1175), .3)
for c in ("a1", "a2", "a3", "a4", "a5"): e.put(at[c] - .1, tick(), .4)
e.put(at["m2"] - .3, whoosh(), .5); e.put(at["m2"] - .05, brass(392), .25); e.put(at["m2"] + .12, brass(523), .3)
e.put(at["m3"] - .2, thump(120, .15), .5); e.put(B["coin"], ding(1568), .3); e.put(B["coin"] + .45, ding(2093), .3); e.put(B["coin"] + .9, ding(1568), .3)
e.put(at["m5"] - .1, rustle(), .6); e.put(at["m6"] - .15, whoosh(), .35); e.put(B["sig"], rustle(), .5); e.put(at["m7"] - .15, whoosh(), .35); e.put(B["thanks"], ding(1047), .3)
e.put(B["win"], crowd(.9, .5), .3); e.put(B["win"], brass(523), .3); e.put(B["win"] + .16, brass(659), .3)
e.put(B["two"], pop(520), .5); e.put(B["two"] + .14, pop(660), .5); e.put(at["m9"] - .1, boing(), .4)
e.put(at["a6"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["ring"], thump(180, .1), .7); e.put(B["ring"] + .2, thump(180, .1), .7); e.put(B["hand"], whoosh(), .4)
e.put(at["x1"] - .25, shimmer(), .5); e.put(B["last"], squeak(), .6); e.put(B["last"] + .1, boing(), .5)
def play(x): return pluck(x) if x < 260 else vibes(x) * .8
C, D_, E_, F, G, A, B_, C2 = 523.3, 587.3, 659.3, 698.5, 784, 880, 987.8, 1046.5
# A lazy prairie two-step, made up.
e.finish([130.8, G, 196, E_, 130.8, A, 196, G, 174.6, A, 130.8, C2, 196, B_, 146.8, G, 130.8, E_, 196, G, 174.6, F, 196, D_], 250, [(B["stamp"] - .2, B["stamp"] + .8), (B["ring"], at["m10"]), (B["hand"], at["x1"])], sound=play, hat=.18)
