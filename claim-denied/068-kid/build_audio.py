import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kit"))
from sound import *
e = Episode(__file__, dict(g1=.1, a1=.45, p1=.45, a2=.5, p2=.45, p3=.4, g2=.55, p4=.5, m1=.6, r1=.5, p5=1.0, g3=1.5, a3=.55, p6=.45, a4=.6, g4=1.0, g5=2.7), tail=3.2)
at, end = e.at, e.end; W = {c["id"]: c["words"] for c in e.cues}
e.EV = dict(book=at["p2"] - .1, mount=W["p2"][5] - .1, soot=W["p3"][2] - .05, honey=W["p3"][6] - .15, flash=at["r1"] + .4, lift=end["p5"] + .5, baa=end["p5"] + .75, stamp=W["a4"][-2] - .05, ring=end["a4"] + .4, cloth=end["g4"] + .15, poof=end["g4"] + 1.0, off=end["g4"] + 1.6, last=end["g5"] + .1); B = e.EV
def bleat(f0=420, d=.75):
    s = T(d); f = f0 * (1 - .12 * s / d) + 34 * np.sin(2 * np.pi * 13 * s); p = 2 * np.pi * np.cumsum(f) / SR
    return sum(np.sin(k * p) / k ** .8 * (1.7 if k in (3, 4, 5) else 1) for k in range(1, 10)) * np.clip(s / .05, 0, 1) * np.clip((d - s) / .2, 0, 1) * (.75 + .25 * np.sin(2 * np.pi * 13 * s)) * .13
def sparkle(): return shimmer()
e.put(.02, pop(480), .5); e.put(end["g1"] + .02, bleat(460, .4), .6)
for c in ("a1", "a2", "a3"): e.put(at[c] - .1, tick(), .4)
e.put(B["book"], thump(90, .25), .7); e.put(B["book"] + .1, rustle(), .5); e.put(B["mount"], whoosh(), .4)
e.put(B["soot"], rustle(), .7); e.put(B["honey"], gulp(), .7); e.put(B["honey"] + .3, slide(.4), .3)
e.put(at["g2"] - .3, splat(), .6); e.put(at["p4"] - .15, sparkle(), .3); e.put(at["m1"] - .35, whoosh(), .4)
e.put(at["r1"] - .1, crowd(2.4, .5), .3)
for i in range(6): e.put(B["flash"] + i * .33, click(), .8); e.put(B["flash"] + i * .33, pop(900), .2)
e.put(at["p5"] - .7, sparkle(), .5); e.put(at["p5"] - .3, whoosh(), .4)
e.put(B["lift"], whoosh(), .7); e.put(B["baa"], bleat(440, .85), 1)
e.put(at["a4"] - .14, rustle(), .3); e.put(B["stamp"], thump(95, .35), .9)
e.put(B["cloth"], whoosh(), .6); e.put(B["poof"], thump(70, .4), .8); e.put(B["poof"], sparkle(), .6); e.put(B["off"], whoosh(), .6); e.put(B["off"] + .22, bleat(260, .8), 1)
e.put(B["last"] + .1, bleat(260, .5), .7); e.put(B["last"] + .55, bleat(460, .5), .7)
def play(x): return pizz(x) if x < 260 else (organ(x) * .5)
C, Db, Eb, E_, F, G, Ab, Bb, C2 = 523.3, 554.4, 622.3, 659.3, 698.5, 784, 830.6, 932.3, 1046.5
# A creaky little spook tune on two feet, made up.
e.finish([130.8, G, 155.6, Ab, 130.8, G, 155.6, Eb, 138.6, F, 174.6, Ab, 98, G, 123.5, F, 130.8, Eb, 155.6, G, 98, F, 123.5, Db], 250, [(at["p5"] - .8, B["baa"] + .9), (B["stamp"] - .2, B["stamp"] + .8), (B["cloth"], at["g5"])], sound=play, hat=.12)
