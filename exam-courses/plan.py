"""plan.txt -> plan.json; prints the size of each course."""
import json
from pathlib import Path
here, courses = Path(__file__).parent, []
for line in (here / "plan.txt").read_text().splitlines():
    if not line.strip() or line[0] == "#": continue
    p = [x.strip() for x in line.lstrip("=- ").split(" | ")]
    if line[0] == "=": courses.append({"code": p[0], "name": p[1], "syllabus": p[2], "units": []})
    elif line[0] == "-": courses[-1]["units"].append({"n": p[0], "name": p[1], "lessons": []})
    else:
        assert len(p) == 4 and p[0].split(".")[0] == courses[-1]["units"][-1]["n"], line
        L = courses[-1]["units"][-1]["lessons"]; assert p[0].split(".")[1] == str(len(L) + 1), line
        L.append({"id": courses[-1]["code"] + p[0], "title": p[1], "covers": p[2], "ref": p[3]})
(here / "plan.json").write_text(json.dumps(courses, indent=1, ensure_ascii=False) + "\n")
n = [sum(len(u["lessons"]) for u in c["units"]) for c in courses]
for c, k in zip(courses, n): print(c["code"], c["name"], len(c["units"]), "units", k, "lessons")
print(sum(n))
