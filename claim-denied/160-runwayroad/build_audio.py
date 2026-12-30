import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(close=W["p2"][5]-.05, rock=W["p3"][8]-.05, sea=W["p3"][-1]-.05, tun=W["p4"][-5]-.1, walk=W["p5"][4]-.05, bikes=W["p5"][-1]-.05, right=W["c4"][2]-.05, up=W["c4"][-2]-.05, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)


def jetp(t, g=.5): e.put(t, whoosh(), g); e.put(t + .1, motor(1.4), g * .7); e.put(t + .5, whoosh(), g * .8)
jetp(.1, .45); bang(.95, .5); [e.put(B["close"] + i * .24, beep(780), .22) for i in range(4)]; e.put(B["close"], creak(), .4); jetp(B["close"] + .3, .4); e.put(end["c1"], horn(.4), .25)
bang(B["rock"], .6); e.put(B["sea"], splash(), .4); e.put(at["p4"] + .5, horn(.3), .25); e.put(at["p4"] + 1.1, horn(.25), .2); jetp(at["p4"] + .2, .25)
e.put(B["tun"], motor(1.3), .5); magic(B["tun"] + .2, .25); e.put(B["walk"], feet(1.2), .5); e.put(B["bikes"], ding(1760), .4); e.put(B["bikes"] + .14, ding(1760), .4); e.put(B["up"], pop(), .4)
jetp(B["last"] + .9, 1.0); e.put(B["last"] + 1.3, flap(), .5)
e.finish([164.8, 246.9, 329.6, 415.3, 220, 277.2, 329.6, 440, 185, 277.2, 370, 440, 123.5, 246.9, 311.1, 370], 238, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=synth, hat=.12)
