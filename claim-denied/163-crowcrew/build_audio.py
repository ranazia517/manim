import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(pick=W["p2"][2]-.05, drop=W["p2"][-5]-.05, inn=W["p3"][5]-.05, snack=W["p3"][-3]-.05, rose=W["p4"][7]-.05, oops=W["p4"][-1]-.05, clean=W["p5"][3]-.05, too=W["p5"][-4]-.05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def caw(t, g=.35, n=2): [e.put(t + i * .2, creak(), g) for i in range(n)]
def flaps(t, n=4, g=.3): [e.put(t + i * .16, flap(), g) for i in range(n)]
flaps(.05, 6); caw(.5, .3); magic(.95, .25); e.put(B["pick"] + .3, tick(), .6); flaps(B["drop"] - .4); e.put(B["drop"] + .45, thump(150, .12), .6); caw(at["c1"] - .2, .25, 1)
e.put(B["inn"] + .1, thump(150, .12), .6); e.put(B["inn"] + .3, creak(), .3); e.put(B["snack"], ding(1319), .5); [e.put(end["c2"] + i * .13, munch(), .5) for i in range(2)]
flaps(at["p4"]); magic(B["rose"], .3); e.put(B["oops"], brass(196, .35), .35); caw(end["c3"], .25, 1); magic(B["clean"], .25); e.put(B["too"], ding(1047), .4); caw(end["c4"], .2, 1)
flaps(B["last"] + .5, 7); [e.put(B["last"] + .9 + i * .12, ding(2400 + 200 * (i % 2)), .15) for i in range(4)]; e.put(B["last"] + 2.05, thump(150, .12), .6); magic(B["last"] + 2.2, .35); caw(B["last"] + 3, .3)
e.finish([146.8, 220, 293.7, 349.2, 174.6, 261.6, 349.2, 440, 196, 246.9, 293.7, 392, 220, 277.2, 329.6, 440], 244, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=harpsi, hat=.1)
