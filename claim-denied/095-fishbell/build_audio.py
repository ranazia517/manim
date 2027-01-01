import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(k1=.1, a1=.6, k2=.6, a2=.7, k3=.5, f1=.7, a3=.8, k4=.5, a4=.7, k5=.6, f2=.9, a5=1.8, f3=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(bell=W["k1"][4] - .1, press=W["k2"][2] - .1, web=W["k2"][-1] - .15, shut=W["k3"][3] - .1, up=W["k3"][-3] - .1, world=W["k4"][2] - .1, num=W["k4"][3] - .1, none=W["k5"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def dd(g=1): a = ding(1318.5) ; b = ding(1046.5); n = int(.35 * SR); x = np.zeros(n + len(b)); x[:len(a)] += a[:len(x)]; x[n:] += b; return x * g
def blub(n=4): return np.concatenate([np.concatenate([pop(300 + 90 * (i % 3)) * .7, np.zeros(int(.05 * SR))]) for i in range(n)])
e.put(.02, blub(5), .25); e.put(B["bell"], dd(), .5)
e.put(B["press"], click(), .6); e.put(B["press"] + .05, dd(), .45); e.put(B["web"], pop(660), .4)
e.put(at["k3"] - .1, blub(8), .2); e.put(B["shut"], thump(90, .4), .9); e.put(B["shut"] + .02, creak(.4), .3); e.put(B["up"], whoosh(.6), .35)
e.put(at["f1"] - .3, shimmer(.9), .4); e.put(end["f1"] + .02, blub(3), .35)
for k in range(5): e.put(at["k4"] + .05 + k * .33, dd(.7), .35)
e.put(B["num"], thump(140, .2), .5)
e.put(at["k5"] - .1, dd(), .35); e.put(B["none"], pop(240), .5); e.put(B["none"] + .4, blub(2), .3)
e.put(at["f2"] - .35, thump(420, .06), .5); e.put(at["f2"] - .2, thump(420, .06), .5); e.put(end["f2"] + .05, blub(3), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .1, dd(), .4)
e.put(at["f3"] - .3, splash(.5), .35)
e.put(B["last"] + .9, dd(), .6); e.put(B["last"] + 1.5, rustle(), .4); e.put(B["last"] + 1.9, creak(.6), .4); e.put(B["last"] + 2.5, pop(620), .5); e.put(B["last"] + 2.6, splash(.6), .3); e.put(B["last"] + 3.7, dd(), .5); e.put(B["last"] + 4.2, blub(3), .35)
# A barrel organ tune drifting over the canal.
e.finish([130.8, 523.3, 659.3, 784, 659.3, 523.3, 98, 493.9, 587.3, 784, 587.3, 493.9, 110, 523.3, 659.3, 880, 659.3, 523.3, 87.3, 523.3, 698.5, 880, 784, 698.5], 236, [(at["f1"] - .3, end["f1"] + .5), (at["f2"] - .4, end["f2"] + .5), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + 1)], sound=organ, hat=.08)
