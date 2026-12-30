"""Short captions, at most two lines of 42 characters, timed by the spoken words. Usage: python captions.py <lesson> ...
Reads script.json (the text) and assets/cues.js (when each word is spoken); writes captions.srt."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE, MAX, GAP = 42, 84, 0.08


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def two(words):
    """One line, or the most even pair of lines, preferring a break after a comma."""
    s = " ".join(words)
    if len(s) <= LINE:
        return s
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        if max(len(a), len(b)) <= LINE:
            c = abs(len(a) - len(b)) - (12 if a[-1] in ",;:.?!" else 0)
            if best is None or c < best[0]:
                best = (c, a + "\n" + b)
    return best and best[1]


def pieces(words):
    """Cut a line of narration: whole sentences where they fit, else at commas, else before small words."""
    n, INF = len(words), 1e9
    cost = [INF] * n + [0]
    cut = [n] * (n + 1)
    small = {"and", "but", "or", "so", "because", "that", "which", "who", "when", "if", "then", "with", "for", "of", "in", "to", "from", "on", "at", "by", "as", "than"}
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n + 1):
            s = " ".join(words[i:j])
            if len(s) > MAX:
                break
            if not two(words[i:j]):
                continue
            end = words[j - 1].rstrip("”\"')")[-1:]
            c = 0 if j == n or end in ".?!" else 6 if end in ",;:" else 14 if words[j].lower() in small else 26
            c += 8 + (max(0, 28 - len(s)) * 0.7) + sum(3 for w in words[i:j - 1] if w[-1] in ".?!")
            if c + cost[j] < cost[i]:
                cost[i], cut[i] = c + cost[j], j
    out, i = [], 0
    while i < n:
        out.append((i, cut[i]))
        i = cut[i]
    return out


def main(lesson):
    script = json.loads((lesson / "script.json").read_text())
    cues = {k: json.loads(v) for k, v in re.findall(r"^\s*(\w+): (\[.*\]),$", (lesson / "assets/cues.js").read_text(), re.M)}
    caps = []
    for line in script["lines"]:
        start, end, spoken = cues[line["id"]]
        words = line["text"].split()
        said = line.get("say", line["text"]).split()
        same = len(said) == len(words) == len(spoken)
        length = [len(w) + 1 for w in words]
        def when(i):
            if i == 0:
                return start
            if same:
                return max(start, spoken[i][1] - 0.05)
            return start + (end - start) * sum(length[:i]) / sum(length)
        for i, j in pieces(words):
            caps.append([when(i), when(j) - GAP if j < len(words) else end, two(words[i:j])])
    for a, b in zip(caps, caps[1:]):  # stay a little after the last word, never over the next caption
        a[1] = min(max(a[1], min(a[0] + 1.2, a[1] + 0.6)), b[0] - 0.04)
    (lesson / "captions.srt").write_text("\n".join(f"{k}\n{stamp(a)} --> {stamp(b)}\n{t}\n" for k, (a, b, t) in enumerate(caps, 1)))
    return caps


if __name__ == "__main__":
    for name in sys.argv[1:]:
        L = HERE / "lessons" / name
        if not L.exists():
            L = next(p for p in (HERE / "lessons").iterdir() if p.name.startswith(name + "-"))
        c = main(L)
        cps = [len(t) / (b - a) for a, b, t in c]
        bad = [(round(a, 1), t) for a, b, t in c if b - a < 0.7 or t is None or max(map(len, t.split("\n"))) > LINE]
        print(L.name, len(c), "captions, fastest", round(max(cps)), "characters a second", bad or "")
