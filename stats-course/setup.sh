#!/bin/sh
# Downloads what the pages need: KaTeX, GSAP and the fonts (all under open licences). Run once.
set -e; cd "$(dirname "$0")"; mkdir -p shared/vendor/fonts; cd shared/vendor
K=https://cdn.jsdelivr.net/npm/katex@0.16.22/dist
curl -sfO $K/katex.min.js; curl -sfO $K/katex.min.css; curl -sf https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js -o gsap.min.js
for f in $(grep -o 'fonts/[A-Za-z0-9_-]*\.woff2' katex.min.css | sort -u); do curl -sf --retry 5 -o $f $K/$f; test -s $f; done
curl -sf -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36" "https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400..700;1,400..600&family=IBM+Plex+Mono:wght@400;500&display=block" -o g.css
python3 - <<'P'
import re, subprocess
s, out = open("g.css").read(), ""
for m in re.finditer(r"/\* (\S+) \*/\s*(@font-face \{.*?\})", s, re.S):
    if m[1] in ("latin", "latin-ext", "greek"):
        u = re.search(r"url\((.*?)\)", m[2])[1]; n = "fonts/" + u.split("/")[-1]
        subprocess.run(["curl", "-sf", "-o", n, u], check=True); out += m[2].replace(u, n) + "\n"
open("text.css", "w").write(out)
P
rm g.css
