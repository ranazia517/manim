import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(o1=.1, a1=.6, d1=.6, a2=.7, o2=.5, d2=.7, a3=.7, o3=.5, a4=.7, o4=.5, d3=.8, p1=.7, a5=1.9, d4=1.6, a6=.6), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(back=W["o1"][-1] - .1, hit=W["o2"][5] - .1, dead=W["o3"][-2] - .1, mail=W["o4"][1] - .05, bins=W["o4"][-1] - .1, door=W["p1"][5] - .15, stamp=W["a5"][-3] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def rev(d, f=105):
    s = T(d); ph = np.cumsum(f * (1 + .12 * np.sin(2 * np.pi * .9 * s))) / SR
    return (lp(2 * (ph % 1) - 1, 14) * .8 + lp(noise(d), 20) * .5) * np.minimum(1, s * 5) * np.minimum(1, (d - s) * 5)
def bark(f=300):
    s = T(.2); fr = f * (1.35 - 2.2 * s); ph = np.cumsum(fr) / SR
    return (lp(2 * (ph % 1) - 1, 6) + lp(noise(.2), 8) * .4) * np.minimum(1, s * 60) * np.exp(-s * 13) * 1.6
e.put(.02, bark(), .5); e.put(.05, rev(end["o1"]), .22)
for i in range(3): e.put(B["back"] + i * .28, beep(980, .15), .3)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["d1"] - .2, rev(end["d1"] - at["d1"] + .4), .2)
e.put(B["hit"], thump(110, .3), .9); e.put(B["hit"] + .06, click(), .7); e.put(B["hit"] + .3, rev(1), .3)
e.put(at["d2"] - .2, rev(end["d2"] - at["d2"] + .5), .25)
for i in range(4): e.put(at["d2"] + .1 + i * .62, squeak(800), .12)
for i in range(3): e.put(at["o3"] + .1 + i * .22, click(), .5)
e.put(B["dead"], tuba(98, .5), .45)
e.put(B["mail"], thump(140, .3), .9); e.put(B["mail"] + .03, crunch(), .5); e.put(B["bins"], thump(200, .25), .8); e.put(B["bins"] + .05, ding(320), .5); e.put(B["bins"] + .25, ding(280), .35)
e.put(at["d3"] - .25, rev(end["d3"] - at["d3"] + .5, 80), .18)
for i in range(4): e.put(at["p1"] + .15 + i * .24, beep(1100 + 90 * i, .09), .3)
e.put(B["door"], thump(160, .2), .6); e.put(B["door"] + .12, whoosh(.4), .5); e.put(end["p1"] + .02, bark(), .55); e.put(end["p1"] + .28, bark(330), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(B["ring"], bark(), .45); e.put(B["ring"] + .25, bark(330), .4)
e.put(B["last"] + .5, rev(4.3, 95), .3)
for i in range(4): e.put(B["last"] + .8 + i * .5, beep(980, .16), .25)
e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 3.3, thump(140, .3), .8); e.put(B["last"] + 3.33, crunch(), .4); e.put(B["last"] + 3.7, bark(), .3)
def play(x): return pluck(x) * .8 if x > 220 else tuba(x, .3) * .7
# A round-and-round country waltz.
e.finish([98, 392, 493.9, 587.3, 493.9, 392, 73.4, 440, 523.3, 587.3, 523.3, 440, 98, 493.9, 587.3, 784, 587.3, 493.9, 73.4, 440, 587.3, 740, 587.3, 440], 252, [(B["dead"] - .2, B["dead"] + 1.2), (at["d3"] - .4, end["d3"] + .2), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 1)], sound=play, hat=.08)
