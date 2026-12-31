"""Change thumbnail settings in the module files and in thumbs.json. Usage: python thset.py < changes.json   { "2.6": { "scene": 0, "at": "end" }, ... }"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; T = json.loads((H / "thumbs.json").read_text())
js = lambda d: "{ " + ", ".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in d.items() if v is not False) + " }"
for i, ch in json.load(sys.stdin).items():
    f = H / f"modules/m{i.split('.')[0]}.mjs"; t = f.read_text(); a = t.index(f'id: "{i}"'); m = re.compile(r"thumb: (\{.*?\})").search(t, a)
    old = json.loads(re.sub(r"(\w+): ", r'"\1": ', m[1]) if False else re.sub(r'([{,] )(\w+): ', r'\1"\2": ', m[1])); old.update(ch); old = {k: v for k, v in old.items() if v is not False}
    f.write_text(t[:m.start(1)] + js(old) + t[m.end(1):]); k = next((k for k in T if k.startswith(i + "-")), None)
    if k: T[k] = old
order = sorted(T, key=lambda k: ([int(x) for x in k.split("-")[0].split(".")], k))
(H / "thumbs.json").write_text("{\n" + ",\n".join(f" {json.dumps(k)}: {json.dumps(T[k], ensure_ascii=False, separators=(',', ':'))}" for k in order) + "\n}\n")
