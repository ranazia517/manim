import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(c1=.1, a1=.45, c2=.5, a2=1.0, c3=.4, a3=.95, c4=.55, j1=.9, a4=.6, t1=.55, c5=.75, a5=1.55, c6=1.35, a6=.75), tail=4.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(first=W["c1"][3] - .1, up=W["c2"][-1] - .1, drip=end["c2"] + .15, cam=W["c3"][-3] - .1, full=W["c4"][0] - .05, none=W["c4"][2] - .05, half=W["c4"][-1] - .1, light=end["j1"] + .15, point=W["t1"][3], sold=end["c5"] + .05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .55, last=end["a6"] + .1); B = e.EV
e.put(.02, pop(480), .5); e.put(B["first"], thump(110, .25), .8); e.put(B["first"] + .1, ding(1319), .25)
for c in ("a1", "a2", "a3", "a4"): e.put(at[c] - .1, tick(), .4)
e.put(at["c2"] - .1, feet(max(.5, B["up"] - at["c2"])), .4)
e.put(B["drip"], creak(.3), .3); e.put(B["drip"] + .4, drip(), .9)
e.put(B["cam"] - .25, whoosh(.3), .4); e.put(B["cam"] + .05, thump(140, .2), .7); e.put(B["cam"] + .5, motor(.5), .25); e.put(end["c3"] + .15, beep(880, .1), .3); e.put(end["c3"] + .4, beep(1175, .15), .3)
e.put(at["c4"] - .15, beep(660, .08), .25)
e.put(B["full"], pour(.5), .45); e.put(B["full"] + .1, ding(1047), .3)
e.put(B["none"] + .1, brass(147, .4), .35)
e.put(B["half"] - .05, thump(90, .35), .9); e.put(B["half"], crowd(1.5, 1), .8); e.put(B["half"] + .05, ding(1568), .4)
e.put(at["j1"] - .1, munch(), .3)
e.put(B["light"], click(), .9); e.put(B["light"] + .05, shimmer(.5), .35)
e.put(at["t1"] - .1, crowd(end["t1"] - at["t1"] + .3, .2), .25); e.put(end["t1"] + .1, pop(600), .4); e.put(end["t1"] + .22, pop(700), .4); e.put(end["t1"] + .34, pop(800), .4)
e.put(at["c5"], shimmer(.6), .3); e.put(B["sold"], thump(180, .15), 1); e.put(B["sold"] + .22, thump(180, .15), .8); e.put(B["sold"] + .3, crowd(1, .8), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1568), .3)
e.put(at["c6"] - .2, slide(.3), .3)
e.put(B["last"] + .2, gulp(), .9); e.put(B["last"] + .75, gulp(), .9); e.put(B["last"] + 1.25, ding(1319), .3); e.put(B["last"] + 1.6, rustle(), .4)
def play(x): return tuba(x) * .7 if x < 200 else marimba(x)
# A lazy coffee-break swing.
e.finish([116.5, 466.2, 587.3, 698.5, 98, 466.2, 587.3, 784, 130.8, 523.3, 622.3, 784, 87.3, 440, 622.3, 698.5], 188, [(B["drip"] - .1, at["a2"] - .1), (B["half"] - .4, B["half"]), (B["sold"] - .1, B["sold"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .5, B["last"] + 1.4)], sound=play, hat=.14)
