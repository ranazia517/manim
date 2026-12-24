import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(o1=.12, a1=.3, o2=.25, a2=.4, a3=.55, o3=.35, a4=.4, o4=.3, a5=.35, o5=.35, r1=1.0, r2=.6, r3=1.7, r4=1.0, a6=1.5, o6=.35, a7=.5, o7=.35, a8=.5), tail=4.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(stop=W["r1"][2] - .05, cross=W["r2"][2], halt=at["r3"] - .1, go=end["r4"] + .1, fall=end["a8"] + .1, stamp=end["a8"] + 1.1, last=end["a8"] + 2.5); B = e.EV
for i in ("a1", "a3", "a4", "a7"): e.put(at[i] - .14, rustle(), .4)
e.put(at["o1"], whoosh(.5), .3)
for k in range(6): e.put(at["a2"] - .1 + k * .14, thump(150 + 14 * k, .1), .4)
e.put(W["o3"][3], thump(80, .35), .8)
e.put(W["o4"][5], pop(520), .5); e.put(W["o4"][7], pop(380), .6); e.put(at["o5"], flap(), .5); e.put(at["o5"] + .5, flap(), .4)
for k in range(8): e.put(at["r1"] - .8 + k * .5, tick(), .45)
e.put(at["r1"] - .8, motor(B["stop"] - at["r1"] + .8), .5); e.put(B["stop"], squeak(1300), .5)
e.put(B["cross"], motor(B["halt"] - B["cross"]), .4)
for k in range(5): e.put(B["cross"] + .1 + k * .4, tick(), .5)
e.put(B["halt"], squeak(1500), .45)
for k in range(3): e.put(at["r4"] - .75 + k * .25, ding(900), .25)
e.put(B["go"], motor(1.2), .6); e.put(B["go"] + .1, horn(330), .5); e.put(B["go"] + .45, horn(415), .4); e.put(B["go"] + .8, horn(370), .4)
e.put(W["o6"][3] - .05, crunch(), .35); e.put(W["o6"][3] + .1, ding(1900), .25)
e.put(B["fall"], creak(), .4)
for k in range(12): e.put(B["fall"] + .25 + k * .07, flap(), .4)
e.put(B["stamp"], thump(95, .35), .9); e.put(B["last"], horn(330), .4); e.put(B["last"] + .28, horn(330), .4)
c, d, e_, g, a, C, D = 261.6, 293.7, 329.6, 392, 440, 523.3, 587.3
# A made-up late-night lounge tune for vibraphone.
e.finish([c, 0, 0, e_, g, 0, a, 0, 0, g, 0, e_, d, 0, 0, 0, d, 0, 0, g, a, 0, C, 0, 0, a, 0, g, e_, 0, 0, 0], 232, [(at["r1"] - .9, at["a6"] - .1), (B["fall"], B["stamp"])], sound=lambda x: vibes(x) * .55, hat=.05)
