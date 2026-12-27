"""python3 fix.py modules/m3.mjs < pairs: blocks 'old\n=>\nnew\n---\n'; each old text must occur once (or 'old\n=*>\nnew' for all)."""
import sys
p = sys.argv[1]; s = open(p).read(); bad = 0
for b in sys.stdin.read().split("\n---"):
    b = b.strip("\n")
    if not b.strip(): continue
    every = "\n=*>\n" in b; a, c = b.split("\n=*>\n" if every else "\n=>\n") if ("\n=>\n" in b or every) else (b.removesuffix("\n=>"), "")
    n = s.count(a)
    if n == 1 or (every and n): s = s.replace(a, c)
    else: bad += 1; print(n, "times:", a)
open(p, "w").write(s); sys.exit(bool(bad))
