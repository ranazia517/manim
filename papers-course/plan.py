"""Makes plan.json from lessons.txt."""
import json
from pathlib import Path
here = Path(__file__).parent
out, stage, module, n = [], "", "", 0
for line in (here / "lessons.txt").read_text().splitlines():
    if line.startswith("# "): stage = line[2:]
    elif line.startswith("## "): module, n = line[3:], 0
    elif line.strip():
        n += 1; title, covers = [x.strip() for x in line.split(" | ", 1)]
        out.append({"lesson": f"{module.split('.')[0]}.{n}", "stage": stage, "module": module, "title": title, "covers": covers})
(here / "plan.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
from collections import Counter
print(len(out), Counter(p["stage"] for p in out), list(Counter(p["module"] for p in out).values()))
