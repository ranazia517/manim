import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.1, a1=.45, g2=.55, a2=.5, g3=.55, g4=.55, g5=.8, s1=.7, a3=.6, g6=.5, g7=.75, a4=.45, g8=.5, g9=.6, h1=1.0, a5=.9, g10=.5, a6=.75, s2=1.4), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(ban=W["g1"][2] - .1, open=W["g2"][1], case=W["g3"][3] - .1, forty=W["g5"][4] - .15, throw=end["g6"] + .02, out=W["g7"][3], wrap=W["g8"][1], dark=W["g9"][7], oh=W["h1"][-1] - .1, year=at["g10"], pound=W["g10"][4] - .05, stamp=W["a6"][-1] - .05, ring=end["a6"] + .55, last=end["s2"] + .1); B = e.EV
def gull(f=1.0): s = T(.34); return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f * (1150 - 900 * s + 60 * np.sin(2 * np.pi * 28 * s))) / SR)) * np.minimum(1, s * 40) * np.minimum(1, (.34 - s) * 9) * .22
e.put(.02, pop(480), .5); e.put(B["ban"], thump(110, .25), .8)
for c in ("a1", "a2", "a3", "a4", "a5"): e.put(at[c] - .1, tick(), .4)
e.put(B["open"], creak(), .5); e.put(B["open"] + .4, gull(.8), .25); e.put(B["case"], pop(420), .5); e.put(B["case"] + .1, sizzle(.5), .2)
for i in range(6): e.put(at["g4"] + .1 + i * .28, thump(140, .06), .4)
e.put(at["g5"] - .4, creak(), .6)
for i, f in enumerate((1, .85, 1.2, .95, 1.1)): e.put(B["forty"] + i * .19, gull(f), .5); e.put(B["forty"] + i * .16, flap(), .5)
e.put(at["s1"] - .12, gull(.7), .4); e.put(end["s1"] + .05, munch(), .4)
e.put(B["throw"], whoosh(), .8); e.put(B["throw"] + .28, gull(1.3), .5); e.put(B["throw"] + .36, flap(), .7); e.put(B["out"] + .7, splat(), .6)
e.put(B["wrap"], rustle(), .7); e.put(B["wrap"] + .5, gull(1.0), .2)
e.put(at["g9"] + .3, motor(1.2), .16); e.put(B["dark"], boom() if False else thump(60, .4), .9); e.put(B["dark"] + .02, noise(.12), .25)
for d in (0, .2, .4): e.put(at["h1"] - .62 + d, thump(200, .08), .6)
e.put(B["oh"], splat(), .4); e.put(B["oh"] + .35, drip(), .5); e.put(B["oh"] + .6, gull(.9), .3)
for i in range(8): e.put(B["year"] + i * .13, tick(), .4)
e.put(B["pound"], ding(1319), .35); e.put(at["a6"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, gull(.8), .35)
e.put(B["ring"], ding(1760), .4); e.put(B["ring"] + .15, ding(1397), .4); e.put(B["last"], gull(1.1), .5); e.put(B["last"] + .25, gull(.85), .4); e.put(B["last"] + 1.2, rustle(), .4)
def play(x): return tuba(x) * .8 if x < 200 else pizz(x)
# A sneaky hotel-lobby tune, made up.
e.finish([98, 587.3, 146.8, 622.3, 98, 698.5, 146.8, 587.3, 110, 523.3, 146.8, 440, 98, 466.2, 146.8, 392], 244, [(B["forty"], at["s1"]), (B["throw"], at["g7"]), (B["dark"], at["a5"]), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.18)
