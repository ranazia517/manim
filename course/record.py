"""Builds the Excel record of every lesson in the course.

Usage: python course/record.py <folder of finished lessons> <record.xlsx>

plan.json lists the lessons. A finished lesson has a folder named like
2.4-dot-product that holds its video, youtube.json and links.json, which says
where the files are: {"video": url, "thumbnail": url, "captions": url,
"made": "2026-12-22", "youtube": url or missing, "drive_copy": "reduced" if the
video in Drive is a smaller copy}.
"""
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

COLS = [("Lesson", 9), ("Module", 30), ("Title", 38), ("Status", 11), ("Length", 9), ("Video", 9),
        ("Thumbnail", 11), ("Captions", 10), ("Date made", 12), ("Drive video", 13), ("On YouTube", 13),
        ("What it covers", 48), ("YouTube title", 48), ("YouTube description", 60), ("YouTube tags", 40)]
FONT, HEAD = "Arial", PatternFill("solid", fgColor="22252B")


def seconds(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                         capture_output=True, text=True, check=True)
    return float(out.stdout)


def head(ws, row, names):
    for i, name in enumerate(names, 1):
        c = ws.cell(row, i, name)
        c.font, c.fill = Font(name=FONT, bold=True, color="FFFFFF"), HEAD
        c.alignment = Alignment(vertical="center")


def main(made, out):
    home = Path(os.environ.get("COURSE", Path(__file__).parent))
    plan = json.loads((home / "plan.json").read_text())
    course = json.loads((home / "course.json").read_text())["name"] if (home / "course.json").exists() else "Visual math for machine learning"
    done = {p.parent.name.split("-")[0]: p.parent for p in Path(made).glob("*/links.json")}
    wb = Workbook()
    top, ws = wb.active, wb.create_sheet("Lessons")
    top.title = "Progress"
    head(ws, 1, [c for c, _ in COLS])
    for i, (_, width) in enumerate(COLS, 1):
        ws.column_dimensions[get_column_letter(i)].width = width
    for r, item in enumerate(plan, 2):
        row = {"Lesson": item["lesson"], "Module": item["module"], "Title": item["title"],
               "What it covers": item["covers"], "Status": "Not made"}
        folder = done.get(item["lesson"])
        if folder:
            links, tube = json.loads((folder / "links.json").read_text()), json.loads((folder / "youtube.json").read_text())
            row |= {"Status": "Made", "Length": seconds(folder / f"{folder.name}.mp4") / 86400,
                    "Video": links["video"], "Thumbnail": links["thumbnail"], "Captions": links["captions"],
                    "Date made": date.fromisoformat(links["made"]), "Drive video": "Smaller copy" if links.get("drive_copy") == "reduced" else "Full quality",
                    "On YouTube": links.get("youtube", "Not yet"),
                    "YouTube title": tube["title"], "YouTube description": tube["description"],
                    "YouTube tags": ", ".join(tube["tags"])}
        for i, (name, _) in enumerate(COLS, 1):
            c = ws.cell(r, i, row.get(name))
            c.font = Font(name=FONT, size=10)
            c.alignment = Alignment(vertical="top")
            if isinstance(c.value, str) and c.value.startswith("https://"):
                c.hyperlink, c.value = c.value, "Open"
                c.font = Font(name=FONT, size=10, color="1F5FA8", underline="single")
        ws.cell(r, 5).number_format = "[m]:ss"
        ws.cell(r, 9).number_format = "d mmm yyyy"
    last = len(plan) + 1
    ws.freeze_panes, ws.auto_filter.ref = "D2", f"A1:{get_column_letter(len(COLS))}{last}"
    ws.conditional_formatting.add(f"D2:D{last}", FormulaRule(formula=['$D2="Made"'], fill=PatternFill("solid", bgColor="CFE8D5")))

    top["A1"], top["A1"].font = f"{course}: video record", Font(name=FONT, bold=True, size=14)
    top["A2"], top["A2"].font = f"Updated {date.today():%d %B %Y}. The Lessons sheet has every lesson, with links to its files.", Font(name=FONT, color="5C5A55")
    head(top, 4, ["Stage", "Module", "Lessons", "Made", "Still to make", "Done"])
    modules = list(dict.fromkeys((p["stage"], p["module"]) for p in plan))
    for r, (stage, module) in enumerate(modules, 5):
        for i, v in enumerate([stage, module, f"=COUNTIF(Lessons!$B$2:$B${last},B{r})",
                               f'=COUNTIFS(Lessons!$B$2:$B${last},B{r},Lessons!$D$2:$D${last},"Made")', f"=C{r}-D{r}", f"=D{r}/C{r}"], 1):
            top.cell(r, i, v).font = Font(name=FONT)
        top.cell(r, 6).number_format = "0%"
    end = 4 + len(modules)
    for i, v in enumerate(["Whole course", None] + [f"=SUM({c}5:{c}{end})" for c in "CDE"] + [f"=D{end + 1}/C{end + 1}"], 1):
        top.cell(end + 1, i, v).font = Font(name=FONT, bold=True)
    top.cell(end + 1, 6).number_format = "0%"
    for c, w in zip("ABCDEF", (36, 50, 10, 9, 14, 9)):
        top.column_dimensions[c].width = w
    top.freeze_panes = "A5"
    wb.save(out)
    print(f"{len(done)} of {len(plan)} lessons made")


main(*sys.argv[1:])
