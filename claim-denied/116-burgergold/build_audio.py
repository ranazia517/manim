import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(b1=.1, a1=.6, b2=.5, s1=.8, a2=.8, b3=.5, s2=.8, a3=.8, b4=.5, s3=.8, a4=.8, b5=.5, s4=.8, a5=1.8, s5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(gold=W["b1"][4] - .1, free=W["b1"][-2] - .1, n34=W["b2"][-2] - .1, home=W["b3"][-3] - .1, n83=W["b4"][0] - .1, out=W["b5"][0] - .05, empty=W["b5"][-3] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
for i, f in enumerate([392, 523, 659]): e.put(.02 + i * .14, brass(f, .2), .3)
e.put(B["gold"], ding(1319), .4); e.put(B["free"], pop(300), .6)
for k in range(4): e.put(B["n34"] - .1 + k * .09, ding(900 + 80 * k), .2)
e.put(at["s1"] - .3, crowd(1.2, .3), .4); e.put(end["s1"] + .05, munch(), .5)
e.put(B["home"], slide(.5), .35); e.put(B["home"] + .4, tuba(82, .5), .35)
for k in range(3): e.put(end["s2"] + .03 + k * .15, munch(), .5)
for k in range(10): e.put(B["n83"] + k * .07, ding(1000 + 70 * k), .2)
e.put(B["n83"], boom(), .5)
e.put(at["s3"] - .3, splash(.6), .5)
e.put(B["out"], thump(80, .3), .6)
for k in range(5): e.put(at["b5"] + .5 + k * .16, whoosh(.14), .35)
e.put(B["empty"], thump(70, .3), .7)
e.put(at["s4"] - .3, whistle(.2), .2); e.put(at["s4"] - .05, thump(180, .15), .7)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, sizzle(.5), .4)
e.put(at["s5"] - .3, crowd(.8, .2), .3)
for i, f in enumerate([392, 392, 392, 523]): e.put(B["last"] + .6 + i * .18, brass(f, .16 if i < 3 else .5), .35)
e.put(B["last"] + 1.3, ding(1175), .4); e.put(B["last"] + 2.7, squeak(260), .2); e.put(B["last"] + 3.3, thump(90, .4), .8); e.put(B["last"] + 3.4, rustle(), .5)
# A stadium march with extra onions.
e.finish([116.5, 466.2, 587.3, 698.5, 87.3, 440, 523.3, 698.5, 116.5, 466.2, 587.3, 698.5, 77.8, 466.2, 587.3, 784, 87.3, 440, 523.3, 698.5, 116.5, 587.3, 698.5, 932.3], 214, [(at["s1"] - .3, end["s1"] + .3), (at["s2"] - .3, end["s2"] + .5), (at["s3"] - .3, end["s3"] + .3), (at["s4"] - .3, end["s4"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=brass, hat=.15)
