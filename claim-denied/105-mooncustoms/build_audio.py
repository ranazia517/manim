import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(n1=.1, a1=.6, n2=.5, o1=.8, a2=.8, n3=.5, o2=.8, a3=.8, n4=.5, o3=.8, a4=.8, n5=.5, o4=.8, a5=1.8, o5=1.6, a6=.7), tail=5.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(land=W["n1"][5] - .1, form=W["n1"][-1] - .1, moon=W["n2"][-1] - .1, rock=W["n3"][0] - .05, dust=W["n3"][-1] - .1, dis=W["n4"][4] - .1, sure=W["n4"][-3] - .1, three=W["n5"][0] - .05, stamp=W["a5"][-1] - .05, ring=end["a5"] + .5, last=end["a6"] + .1); B = e.EV
def wob(d, f=520): s = T(d); return np.sin(2 * np.pi * np.cumsum(f + 60 * np.sin(2 * np.pi * 6 * s)) / SR) * .3 * np.sin(np.pi * s / d)
e.put(.02, beep(880, .1), .3); e.put(.1, whistle(1.2), .12); e.put(B["land"], splash(.8), .5); e.put(B["form"], rustle(), .6); e.put(B["form"] + .05, ding(784), .3)
e.put(B["moon"], shimmer(.8), .35); e.put(at["n2"], rustle(), .3)
e.put(at["o1"] - .3, thump(120, .2), .6); e.put(end["o1"] + .1, beep(1046, .12), .2)
e.put(B["rock"], thump(80, .35), .9); e.put(B["dust"], noise(.5) * np.linspace(1, 0, int(.5 * SR)) * .3, .5)
e.put(at["o2"] - .3, click(), .6); e.put(end["o2"] + .1, squeak(700), .25)
e.put(B["dis"], beep(440, .2), .25); e.put(B["sure"], pop(300), .5); e.put(end["n4"] + .05, noise(.12) * .4, .4)
e.put(at["o3"] - .3, squeak(400), .35); e.put(end["o3"] + .05, feet(.4), .5)
for k in range(3): e.put(B["three"] + k * .3, noise(.18) * .4, .4); e.put(B["three"] + .2 + k * .3, tick(), .5)
e.put(at["o4"] - .3, click(), .7); e.put(end["o4"] + .05, tuba(87, .4), .3)
e.put(at["a5"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, ding(1047), .35)
e.put(B["last"] + .5, thump(100, .3), .7); e.put(B["last"] + 1.0, creak(.5), .4); e.put(B["last"] + 1.5, wob(.8), .35); e.put(B["last"] + 2.7, wob(.4, 700), .35); e.put(B["last"] + 3.2, wob(.5, 420), .35); e.put(B["last"] + 4.0, thump(140, .2), .6)
# Floating, then a form.
e.finish([65.4, 392, 523.3, 659.3, 784, 659.3, 73.4, 440, 587.3, 698.5, 880, 698.5, 58.3, 349.2, 466.2, 587.3, 698.5, 587.3, 49, 293.7, 392, 493.9, 587.3, 493.9], 216, [(at["o1"] - .3, end["o1"] + .3), (at["o2"] - .3, end["o2"] + .3), (at["o3"] - .3, end["o3"] + .3), (at["o4"] - .3, end["o4"] + .3), (B["stamp"] - .2, B["stamp"] + .8), (at["a6"] - .3, B["last"] + .4)], sound=vibes, hat=.1)
