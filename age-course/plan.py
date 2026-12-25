"""Turns the lesson lists (lessons-*.txt) into plan.json. Usage: python plan.py"""
import json
from pathlib import Path

HERE, STAGES = Path(__file__).parent, [(5, "Ages 3 to 5"), (8, "Ages 6 to 8"), (11, "Ages 9 to 11"), (14, "Ages 12 to 14"), (18, "Ages 15 to 18")]
plan = []
for part in ["3-to-10", "11-to-14", "15-to-18"]:
    for row in (HERE / f"lessons-{part}.txt").read_text().splitlines():
        if row.startswith("#"):
            age, name, _ = [x.strip() for x in row[1:].split("|")]
            n = 0
        elif row.strip():
            n += 1
            title, covers = row[2:].split(" | ")
            plan.append({"lesson": f"{age}.{n}", "stage": next(s for a, s in STAGES if int(age) <= a), "module": f"Age {age}: {name}",
                         "subject": {"M": "Math", "P": "Physics"}[row[0]], "title": title, "covers": covers})
(HERE / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
print(len(plan), "lessons")
