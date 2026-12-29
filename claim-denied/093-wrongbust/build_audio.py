import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(t1=.1, a1=.6, t2=.5, a2=.8, t3=.5, s1=.9, a3=.8, s2=.7, a4=.7, t4=.5, s3=.9, a5=1.8, s4=1.6, a6=.8), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(wrong=W["t1"][-2] - .1, same=W["t2"][-2] - .1, match=W["t3"][-1] - .1, actor=W["s1"][-1] - .1, forty=W["t4"][1] - .1, show=W["s3"][-2] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
e.put(.02, brass(392, .25), .25); e.put(.22, brass(523, .4), .25); e.put(.45, whoosh(.5), .4); e.put(B["wrong"], tuba(98, .6), .5); e.put(B["wrong"] + .1, thump(120, .3), .6)
e.put(B["same"] - .3, pop(520), .5); e.put(B["same"], pop(520), .5); e.put(B["same"] + .3, ding(1175), .3)
e.put(B["match"] - .1, noise(.3) * np.linspace(1, .1, int(.3 * SR)) * .5, .5); e.put(B["match"] + .1, whoosh(.5), .6); e.put(B["match"] + .2, sizzle(1), .25)
e.put(at["s1"] - .35, creak(.4), .35); e.put(B["actor"], crowd(1, 1), .3); e.put(B["actor"] + .1, ding(988), .3)
e.put(at["s2"] - .3, flap(), .4); e.put(end["s2"] + .1, pop(380), .3)
for k in range(8): e.put(at["t4"] - .1 + k * .17, tick(), .35)
e.put(B["forty"], ding(784), .35); e.put(end["t4"] - .1, whistle(.5), .15)
e.put(at["s3"] - .3, thump(150, .2), .6); e.put(B["show"], crowd(1.6, 1), .5)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
e.put(at["s4"] - .3, creak(.4), .3)
e.put(B["last"] + .5, whoosh(.3), .4); e.put(B["last"] + 1.2, pop(560), .5); e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 1.9, pop(620), .5); e.put(B["last"] + 2.8, creak(.5), .35); e.put(B["last"] + 3.6, flap(), .5); e.put(B["last"] + 4.1, ding(1319), .3)
# A pompous unveiling march that has lost its hero.
e.finish([130.8, 523.3, 493.9, 523.3, 98, 392, 440, 493.9, 130.8, 659.3, 587.3, 523.3, 110, 440, 415.3, 440, 87.3, 349.2, 440, 523.3, 98, 493.9, 440, 392], 226, [(at["s1"] - .3, end["s1"] + .5), (at["s2"] - .3, end["s2"] + .3), (at["s3"] - .3, end["s3"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .8)], sound=organ, hat=.08)
