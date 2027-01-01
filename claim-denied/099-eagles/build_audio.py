import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, a1=.6, p2=.5, g1=.8, a2=.7, p3=.5, g2=.7, a3=.8, p4=.5, a4=.7, p5=.5, g3=.8, a5=1.8, g4=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(eag=W["p1"][3] - .1, catch=W["p1"][-2] - .05, food=W["p2"][-1] - .1, toast=W["g1"][-1] - .1, no=W["p3"][0] - .05, rats=W["p4"][0] - .05, smell=W["p4"][4] - .1, also=W["p5"][-1] - .1, band=W["g3"][3] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def drone(d): s = T(d); ph = np.cumsum(190 + 12 * np.sin(2 * np.pi * 3 * s)) / SR; return lp(2 * (ph % 1) - 1, 5) * .5 * np.minimum(1, s * 6) * np.minimum(1, (d - s) * 12)
def scream(): s = T(.7); return np.sin(2 * np.pi * np.cumsum(2300 - 900 * s + 120 * np.sin(2 * np.pi * 22 * s)) / SR) * np.sin(np.pi * s / .7) ** .7 * .5
e.put(.02, drone(B["catch"]), .3); e.put(B["eag"], scream(), .35); e.put(B["catch"] - .1, whoosh(.3), .5); e.put(B["catch"], crunch(), .7); e.put(B["catch"] + .1, flap(), .6)
e.put(at["p2"], drone(1), .2); e.put(B["food"], ding(1319), .35)
e.put(at["g1"] - .35, munch(), .5); e.put(B["toast"], boing() if "boing" in globals() else pop(300), .4); e.put(end["g1"] + .05, tick(), .5)
e.put(B["no"], pop(260), .5); e.put(at["p3"] + .6, whistle(.5), .2)
e.put(at["g2"] - .2, creak(.4), .3); e.put(end["g2"], gulp(), .4)
for k in range(8): e.put(B["rats"] + k * .16, patter(.15), .5)
for k in range(4): e.put(B["smell"] + k * .22, noise(.09) * .5, .4)
e.put(B["also"], tuba(87, .6), .4)
for k, f in enumerate([392, 392, 523, 659, 587, 523, 784]): e.put(at["g3"] - .3 + k * .22, brass(f, .2), .2); e.put(at["g3"] - .3 + k * .22, tick() if k % 2 else thump(110, .1), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
for k in range(5): e.put(B["last"] + .6 + k * .5, thump(110, .2), .6); e.put(B["last"] + .85 + k * .5, rustle(), .15)
e.put(B["last"] + 1.5, rustle(), .35); e.put(B["last"] + 3.1, scream(), .3); e.put(B["last"] + 3.4, flap(), .7); e.put(B["last"] + 3.75, flap(), .7); e.put(B["last"] + 4.1, flap(), .6)
# A police theme that keeps losing altitude.
e.finish([110, 440, 523.3, 659.3, 622.3, 523.3, 98, 392, 493.9, 587.3, 554.4, 493.9, 87.3, 349.2, 440, 523.3, 493.9, 440, 82.4, 329.6, 415.3, 493.9, 466.2, 415.3], 238, [(at["g1"] - .35, end["g1"] + .3), (at["g2"] - .3, end["g2"] + .3), (at["g3"] - .4, end["g3"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=vibes, hat=.13)
