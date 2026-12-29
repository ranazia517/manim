import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(f1=.1, a1=.6, f2=.45, a2=.7, h1=.5, b1=.55, x1=.5, a3=.6, b2=.5, f3=1.1, a5=1.7, f4=1.35, a6=.45), tail=4.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(move=W["f1"][1] - .1, two=W["f2"][1], bump=W["f2"][5] - .1, date=W["h1"][3] - .1, border=W["h1"][-1] - .1, big=W["b1"][-5] - .1, small=W["x1"][6] - .1, sleep=W["b2"][6], wake=end["b2"] + .35, back=end["f3"] - .3, fit=end["f3"] + .75, stamp=W["a5"][-1] - .05, ring=end["a5"] + .55, tree=W["f4"][2], last=end["a6"] + .1); B = e.EV
def putt(d, f=11):
    out = np.zeros(int(SR * (d + .2)))
    for i in range(int(d * f)):
        x = thump(75, .07) * .8; k = int(i / f * SR); out[k:k + len(x)] += x[:len(out) - k]
    return out
e.put(0, putt(end["f1"]), .5); e.put(B["move"], creak(1.2), .4); e.put(B["move"] + .9, thump(95, .3), .6)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
e.put(B["two"], ding(1047), .3); e.put(at["f2"] + .9, putt(B["bump"] - at["f2"] - .9), .45); e.put(B["bump"], thump(85, .35), 1); e.put(B["bump"] + .05, crunch(), .35)
e.put(at["h1"] - .1, patter(.5), .3); e.put(B["date"], rustle(.3), .4); e.put(B["border"], thump(110, .25), .7); e.put(B["border"] + .1, ding(1319), .3)
e.put(B["big"], whistle(.3), .35); e.put(B["big"] + .3, pop(700), .5); e.put(end["b1"] - .3, crowd(.8, .5), .35)
e.put(B["small"], slide(.4), .45); e.put(B["small"] + .4, pop(300), .5)
e.put(at["b2"] - .1, creak(.6), .4)
for i in range(2): e.put(B["sleep"] + .3 + i * .9, lp(noise(.6), 60) * np.hanning(len(T(.6))) * 3, .35)
e.put(B["wake"], ding(880), .5); e.put(B["wake"] + .12, squeak(500), .4)
e.put(at["f3"] - .1, putt(1.9), .45); e.put(B["fit"], thump(80, .35), 1); e.put(B["fit"] + .12, ding(1568), .4)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], putt(at["f4"] - B["ring"] + 1.2, 9), .4)
e.put(B["last"] + .3, putt(.5, 7), .3); e.put(B["last"] + .8, horn(294, .3), .3); e.put(B["last"] + 1.35, rustle(), .4)
def play(x): return tuba(x) * .7 if x < 200 else flute(x, .24) * .8
# A country lane tune.
e.finish([98, 392, 493.9, 587.3, 98, 493.9, 587.3, 659.3, 130.8, 523.3, 659.3, 523.3, 73.4, 440, 587.3, 370], 192, [(B["bump"] - .15, B["bump"] + .6), (at["a2"], at["h1"]), (B["wake"] - .1, at["f3"]), (B["fit"] - .1, B["fit"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .2, B["last"] + 1)], sound=play, hat=.12)
