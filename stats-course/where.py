"""What is being said in nearly empty stretches: node empty.mjs 9.1 | python3 where.py"""
import glob, re, sys
for row in sys.stdin:
    n = row.split(" ")[0]; f = glob.glob(f"lessons/{n}-*/assets/cues.js")
    if not f: continue
    L = [(int(a), int(b), eval(w)) for a, b, w in re.findall(r"s(\d+)l(\d+): \[[\d.]+, [\d.]+, (\[\[.*?\]\])\]", open(f[0]).read())]
    for a, z in re.findall(r"(\d+) to (\d+) s", row):
        a, z = int(a), int(z); print(f"\n{n}  {a} to {z}")
        for s, l, w in L:
            t0 = min(t for q, k, v in L if q == s for _, t in v[:1]); x = [(c, round(t - t0, 1)) for c, t in w if a - 2 <= t <= z + 1]
            if x: print(f"  scene {s} line {l}, {x[0][1]} to {x[-1][1]} s:", " ".join(c for c, _ in x))
