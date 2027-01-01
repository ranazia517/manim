import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(q1=.1, a1=.6, q2=.5, h1=.8, a2=.8, q3=.5, h2=.8, a3=.8, q4=.5, h3=.9, a4=.8, q5=.5, h4=.8, a5=1.8, h5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(goose=W["q1"][-2] - .1, loose=W["q2"][2] - .1, corner=W["q3"][-1] - .1, sur=W["h2"][-1] - .1, fly=W["q4"][1] - .1, no=W["q5"][0] - .05, alone=W["h4"][-1] - .1, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def honk(f=300, d=.22): s = T(d); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * s / d))) / SR)), 5) * .45 * np.sin(np.pi * s / d) ** .5
def siren(d): s = T(d); return np.sin(2 * np.pi * np.cumsum(700 + 180 * np.sign(np.sin(2 * np.pi * 1.6 * s))) / SR) * .3 * np.minimum(1, s * 8) * np.minimum(1, (d - s) * 5)
e.put(.02, honk(), .4); e.put(.35, honk(340), .35); e.put(.1, siren(1.8), .12); e.put(B["goose"], honk(280, .3), .4)
for k in range(10): e.put(.1 + k * .17, feet(.12), .4)
e.put(at["q2"] - .1, squeak(600), .3); e.put(B["loose"], horn(392, .25), .2); e.put(B["loose"] + .3, horn(392, .3), .2)
for k in range(5): e.put(at["h1"] - .3 + k * .28, splat() if k % 2 else pop(200), .18)
e.put(end["h1"] + .05, honk(320), .3)
for k in range(8): e.put(at["q3"] + k * .15, feet(.12), .45)
e.put(B["corner"], thump(90, .3), .7); e.put(B["corner"] + .05, honk(380), .35)
e.put(at["h2"] - .3, siren(1.2), .1); e.put(end["h2"] + .05, gulp(), .4)
for k in range(6): e.put(B["fly"] + k * .2, flap(), .8)
e.put(B["fly"] + .1, honk(330, .3), .4); e.put(B["fly"] + .5, whoosh(.6), .4)
for k in range(5): e.put(at["h3"] - .4 + k * .42, flap(), .45)
e.put(B["no"], pop(260), .5); e.put(end["q5"] + .1, crickets(.6) if "crickets" in globals() else shimmer(.5), .15)
e.put(at["h4"] - .3, creak(.4), .3); e.put(end["h4"] + .15, honk(240, .3), .25)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(392), .3)
e.put(B["last"] + .6, rustle(), .4); e.put(B["last"] + .8, honk(340), .4); e.put(B["last"] + 1.6, feet(.3), .5); e.put(B["last"] + 1.9, feet(.3), .5); e.put(B["last"] + 2.0, rustle(), .4); e.put(B["last"] + 3.5, rustle(), .35); e.put(B["last"] + 3.7, honk(300), .35); e.put(B["last"] + 4.2, honk(400, .35), .35)
# Tiptoe chase music in the dark.
e.finish([82.4, 329.6, 392, 493.9, 466.2, 392, 87.3, 349.2, 415.3, 523.3, 493.9, 415.3, 98, 392, 493.9, 587.3, 554.4, 493.9, 77.8, 311.1, 370, 466.2, 440, 370], 262, [(at["h1"] - .3, end["h1"] + .3), (at["h2"] - .3, end["h2"] + .3), (at["h3"] - .3, end["h3"] + .3), (B["no"] - .1, end["q5"] + .6), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .5)], sound=pizz, hat=.16)
