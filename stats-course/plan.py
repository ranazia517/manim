"""Turns lessons.txt into plan.json."""
import json
from pathlib import Path

HERE, plan, stage, module, n = Path(__file__).parent, [], "", "", 0
for row in (HERE / "lessons.txt").read_text().splitlines():
    if row.startswith("## "):
        module, n = row[3:], 0
    elif row.startswith("# "):
        stage = row[2:]
    elif row.strip():
        title, covers = row.split(" | ")
        n += 1
        plan.append({"lesson": f"{module.split('.')[0]}.{n}", "stage": stage, "module": module, "title": title, "covers": covers})
(HERE / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
print(len(plan), "lessons")
