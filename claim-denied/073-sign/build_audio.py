import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(s1=.1, a1=.5, s2=.45, a2=.55, s3=.5, a3=.55, o1=.55, a4=.5, o2=.5, s4=.6, s5=.4, a5=.65, o3=.5, d1=.9, a6=.6, o4=.5, a7=.8, s6=1.3), tail=3.6)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(office=W["s1"][5] - .1, trucks=W["s3"][2], welsh=W["s3"][-1], send=W["o1"][1], reply=W["o1"][4], perfect=W["o2"][-1] - .1, auto=W["s4"][3], quote=W["s5"][2], work=W["s5"][8], big=W["o3"][2] - .1, tell=W["o4"][-2], stamp=W["a7"][-1] - .05, ring=end["a7"] + .55, last=end["s6"] + .1); B = e.EV
def truck(d): s = T(d); return motor(d) * np.minimum(1, s * 3) * np.minimum(1, (d - s) * 4)
e.put(.02, pop(480), .5); e.put(B["office"], thump(110, .25), .8)
for c in ("a1", "a2", "a3", "a4", "a5", "a6"): e.put(at[c] - .1, tick(), .4)
e.put(B["trucks"], horn(220, .35), .3); e.put(B["trucks"] + .3, thump(90, .2), .6); e.put(B["welsh"], pop(560), .5)
for i in range(6): e.put(at["o1"] + .05 + i * .11, click(), .35)
e.put(B["send"] + .5, whoosh(), .5); e.put(B["reply"], ding(1319), .4); e.put(B["reply"] + .12, ding(1760), .4)
e.put(B["perfect"], thump(130, .2), .7); e.put(B["auto"], slide(.4), .3); e.put(B["auto"] + .1, ding(988), .3)
e.put(B["quote"], pop(620), .4); e.put(B["work"], pop(520), .4)
for d in (0, .3): e.put(at["o3"] - .15 + d, thump(180, .08), .6)
e.put(B["big"], thump(80, .35), .9); e.put(at["d1"] - .55, truck(1.1), .2); e.put(at["d1"] - .1, squeak(1700), .2); e.put(end["d1"] + .08, horn(294, .16), .25); e.put(end["d1"] + .3, horn(294, .16), .25)
for i in range(4): e.put(at["o4"] + .2 + i * .33, beep(988, .12), .2)
e.put(at["a7"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9); e.put(B["stamp"] + .25, slide(.4), .3)
e.put(B["ring"], pop(480), .4); e.put(B["last"], whoosh(), .4); e.put(B["last"] + .3, pop(700), .5); e.put(B["last"] + 1.2, rustle(), .4)
def play(x): return tuba(x) * .8 if x < 200 else vibes(x, .3)
# An unhurried office tune, made up.
e.finish([116.5, 466.2, 87.3, 587.3, 116.5, 698.5, 87.3, 587.3, 130.8, 622.3, 87.3, 523.3, 116.5, 466.2, 87.3, 440], 228, [(B["trucks"], B["trucks"] + .6), (B["big"], B["big"] + .6), (B["stamp"] - .2, B["stamp"] + .8)], sound=play, hat=.18)
