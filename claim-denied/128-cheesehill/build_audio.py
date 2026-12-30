import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(p1=.1, p2=.5, p3=.5, p4=.5, p5=.5, c1=.8, c2=.8, c3=.8, c4=.8, c5=1.6, a1=.6, a2=.8, a3=.8, a4=.8, a5=1.4, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(eng=W["p2"][5] - .1, win=W["p2"][7] - .1, fast=W["p3"][0], nope=W["p4"][2], up=W["p5"][3] - .1, phone=W["p5"][-1] - .1, stamp=W["a5"][-2] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def magic(t, g=.3):
    for i, f in enumerate([1047, 1319, 1568, 2093]): e.put(t + i * .06, ding(f), g * .6)
def bang(t, g=.7): e.put(t, thump(90, .25), g)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); magic(B["stamp"] + .25, .4)

def roll(t, d, g=.4):
    for k in range(int(d / .13)): e.put(t + k * .13, thump(70 + 20 * (k % 2), .1), g)
roll(.02, 1.5, .5); e.put(.1, whoosh(.8), .3); e.put(at["p2"], crowd(1.4, .5), .3); bang(B["eng"], .5); magic(B["win"], .4); e.put(B["win"], crowd(1.0, .6), .4)
roll(at["c1"] - .3, .5, .4); e.put(at["p3"] - .1, whoosh(1.4), .5); roll(at["p3"] - .1, 1.6, .5); bang(B["fast"], .6); e.put(at["c2"] - .2, whoosh(1.6), .3); e.put(end["c2"], squeak(600), .3)
bang(B["nope"], .6); e.put(B["nope"] + .3, tuba(82, .5), .3); e.put(end["c3"] + .1, drip(), .5)
e.put(B["up"], feet(1.2), .5); e.put(B["phone"] - .3, beep(988, .12), .3); e.put(B["phone"] - .1, beep(1319, .14), .3); bang(B["phone"], .5); e.put(end["c4"] + .1, vibes(262, .5), .3)
e.put(B["last"] + .5, whoosh(.3), .5); bang(B["last"] + .6, .6); roll(B["last"] + 1.0, 3.7, .35); e.put(B["last"] + 1.0, squeak(700), .3); e.put(B["last"] + 4.7, munch(), .4)
e.finish([130.8, 523.3, 659.3, 784, 174.6, 523.3, 698.5, 880, 196, 493.9, 587.3, 784, 130.8, 392, 523.3, 659.3, 110, 440, 523.3, 659.3, 196, 587.3, 698.5, 784], 220, [(at["c1"] - .3, end["c1"] + .4), (at["c2"] - .3, end["c2"] + .4), (at["c3"] - .3, end["c3"] + .4), (at["c4"] - .3, end["c4"] + .4), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=flute, hat=.14)
