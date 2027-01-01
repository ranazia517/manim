import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.7, l1=.4, a1=.45, s1=.5, a2=.5, s2=.35, a3=.45, s3=1.6, p2=.7, l2=.45, a4=.5, s4=.6, a5=.7, l3=1.1), tail=2.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(weld=W["s2"][2] - .1, popoff=W["s2"][10] - .1, blast=end["a3"] + .35, strip=at["s3"] - .3, one=W["s3"][12] - .1, radar=at["p2"] - .15, burn=W["s4"][2] - .1, stamp=W["a5"][6] - .05, drift=at["l3"] - .8, last=end["l3"] + .4); B = e.EV
def siren(d): s = T(d); f = 760 + 190 * np.sign(np.sin(2 * np.pi * 3.2 * s)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, s * 20) * np.minimum(1, (d - s) * 12) * .3
def crackle(d): s = T(d); x = noise(d); return (x - lp(x, 3)) * (rng.random(len(s)) > .985).astype(float) * 1.6 + sizzle(d) * .7
e.put(0, siren(.62), .8); e.put(.05, motor(.6), .4)
for i in ("a1", "a2", "a3", "a4"): e.put(at[i] - .14, rustle(), .35)
e.put(end["l1"] + .05, creak(.3), .3)
e.put(end["s1"] - .1, tick(), .5); e.put(end["s1"] + .08, tick(), .5); e.put(end["s1"] + .26, tick(), .5)
e.put(B["weld"], crackle(1.0), .7); e.put(B["popoff"], pop(260), .8)
e.put(B["blast"] - .28, tick(), .7); e.put(B["blast"], boom(), .95); e.put(B["blast"] + .05, whistle(.5), .4)
for k in range(8): e.put(B["strip"] + k * .06, click(), .5)
e.put(B["one"], ding(), .5)
for k in range(3): e.put(B["radar"] + k * .11, beep(1100), .4)
e.put(at["s4"] - .3, whoosh(.9), .5); e.put(B["burn"], sizzle(1.2), .6)
e.put(B["stamp"], thump(95, .35), .9)
e.put(B["drift"], whoosh(.8), .5); e.put(B["last"], creak(.35), .35); e.put(B["last"] + .5, whistle(.6), .3)
# A made-up twangy surf tune for pluck and brass.
def play(x): return pluck(x, .3) if x < 200 else brass(x, .2) * .45
E_, G, A, B_, D = 329.6, 392, 440, 246.9, 293.7
e.finish([82.4, 0, E_, 82.4, 0, G, 98, E_, 110, 0, A, 110, 0, G, 98, D, 82.4, 0, E_, B_, 0, D, 98, E_, 123.5, 0, D, 110, 0, B_, 98, 0], 200, [(end["s1"] - .1, at["a2"] - .1), (end["a3"], at["s3"] - .3), (at["s4"] + 1.2, at["a5"] - .4)], sound=play, hat=.09)
