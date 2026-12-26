import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(h1=.55, a1=.8, h2=.4, w1=.45, a2=.45, w2=.4, w3=.7, h3=.45, a3=.5, w4=.4, a4=.45, w5=.4, a5=.5, h4=.4, a6=.5, h5=1.6, w6=.4, h6=.5), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(dog=W["h1"][-1] - .1, bark=end["h1"] + .15, dollar=W["w1"][6] - .1, vote=W["w1"][8] - .1, count=at["w2"], slogan=W["w3"][3] - .1, ears=W["h3"][2] - .1, d1=W["w4"][1] - .1, d2=W["w4"][5] - .1, d3=W["w4"][9] - .1, runs=at["h4"] - .05, stamp=W["a6"][-2] - .05, bark2=end["a6"] + .5, belly=at["w6"], last=end["h6"] + .2); B = e.EV
def bark(f=430): s = T(.15); x = f - f * 2 * s; return (np.sign(np.sin(2 * np.pi * np.cumsum(x) / SR)) * .3 + noise(.15) * .16) * np.sin(np.pi * s / .15)
def bray(): 
    a = T(.3); b = T(.45); h = lambda s, f: np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .22
    return np.concatenate([h(a, 620 + 300 * a / .3) * np.sin(np.pi * a / .3), h(b, 230 - 60 * b / .45) * np.sin(np.pi * b / .45) * (.7 + .3 * np.sin(2 * np.pi * 26 * b))])
def coin(): return ding(1975)[:int(.4 * SR)] * .5 + np.pad(ding(2637)[:int(.32 * SR)], (int(.4 * SR) - int(.32 * SR), 0)) * .6
def pant(d): s = T(d); return lp(noise(d), 5) * np.maximum(0, np.sin(2 * np.pi * 4.2 * s)) ** 2 * .5
e.put(.02, bray(), .55); e.put(.1, crowd(1.2), .2)
e.put(B["dog"], pop(420), .5); e.put(B["bark"], bark(), .7); e.put(B["bark"] + .22, bark(480), .7)
for i in ("a1", "a2", "a3", "a4", "a5", "a6"): e.put(at[i] - .14, rustle(), .3)
e.put(at["h2"] - .1, thump(130, .15), .4)
e.put(B["dollar"], coin(), .5); e.put(B["vote"], thump(160, .12), .6); e.put(B["vote"] + .05, rustle(.2), .4)
for k in range(12): e.put(B["count"] + k * .1, tick(), .5)
e.put(end["w2"] - .1, ding(1760), .4); e.put(end["w2"] + .05, crowd(.8), .35)
e.put(B["slogan"], pop(520), .5); e.put(B["ears"], slide(.3), .4); e.put(B["ears"] + .1, whoosh(.3), .5)
for i, k in enumerate(("d1", "d2", "d3")): e.put(B[k], thump(140, .12), .6); e.put(B[k] + .08, bark(360 + 90 * i), .4)
for k in range(5): e.put(B["runs"] + k * .16, pop(300 + 40 * k), .45)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["bark2"], bark(), .6); e.put(B["bark2"] + .2, bark(480), .6)
e.put(at["w6"], pant(1.3), .35); e.put(B["last"], bray()[:int(.3 * SR)], .35); e.put(B["last"] + .3, bark(500), .4)
def play(x): return tuba(x, .18) * .9 if x < 200 else brass(x, .3) * .35 + pluck(x, .3) * .8
G, A, B_, C, D, E_, F, G2 = 392, 440, 493.9, 523.3, 587.3, 659.3, 698.5, 784
# A made-up small-town parade tune.
e.finish([98, G, B_, D, 146.8, C, A, 0, 98, B_, D, G2, 146.8, F, D, 0, 130.8, E_, C, E_, 98, D, B_, G, 146.8, A, C, F, 98, G, 0, 0], 230, [(B["stamp"] - .2, end["h6"])], sound=play, hat=.08)
