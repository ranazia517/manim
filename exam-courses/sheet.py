"""The tracking workbook of all five courses: python3 sheet.py -> $OUT/O and A Level courses.xlsx (one sheet per course, links to Drive).
Reads plan.json, each lesson's links.json and youtube.json in $OUT, and $OUT/drive/<course>-files.txt."""
import json, os, re
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
HERE, OUT = Path(__file__).resolve().parent, Path(os.environ.get("OUT", "/mnt/project-files/exam-courses"))
MAIN = "https://drive.google.com/drive/folders/1iHC5SvwXvqDikco_AtwKThHy06FXUXf4"
head, link = PatternFill("solid", fgColor="1D4E89"), Font(name="Arial", size=10, color="1155CC", underline="single")
plain, bold, white = Font(name="Arial", size=10), Font(name="Arial", size=10, bold=True), Font(name="Arial", size=10, bold=True, color="FFFFFF")
wb = Workbook(); over = wb.active; over.title = "Overview"
def row(ws, n, values, font=plain, fill=None):
    for i, v in enumerate(values, 1):
        c = ws.cell(n, i, v); c.font = font; c.alignment = Alignment(vertical="top", wrap_text=True)
        if fill: c.fill = fill
def to(cell, url, text):
    if url: cell.value, cell.hyperlink, cell.font = text, url, link
def view(i): return f"https://drive.google.com/file/d/{i}/view"
def read(p):
    try: return json.loads(p.read_text())
    except (OSError, ValueError): return {}
over["A1"], over["A1"].font = "O Level and A Level courses", Font(name="Arial", size=14, bold=True)
to(over["A2"], MAIN, "Google Drive folder of all five courses")
row(over, 4, ["Course", "Syllabus", "Lessons planned", "Videos in Drive", "Still to come", "Folder"], white, head)
n = 4
for c in json.loads((HERE / "plan.json").read_text()):
    code = c["code"]; files, done = {}, 0; F = read(OUT / "drive" / f"{code}.json"); extras = F.get("extras") and "https://drive.google.com/drive/folders/" + F["extras"]; p = OUT / "drive" / f"{code}-files.txt"
    for l in p.read_text().split("\n") if p.exists() else []:
        m = re.match(r"(\w+\.\d+) (.+) ([\w-]{25,})$", l)
        if m and "FAILED" not in l:
            kind = next((k for k in ("thumbnail.png", "captions.srt", "tags.txt", ".mp4") if m[2].endswith(k)), None); files[m[1], kind] = m[3]
    ws = wb.create_sheet(c["name"].replace("Additional Mathematics", "Add Maths")[:31])
    row(ws, 1, ["Lesson", "Unit", "Title", "What it covers", "Syllabus point", "Status", "Video", "Thumbnail", "Captions", "Title, description, tags", "YouTube title"], white, head); r = 1
    for u in c["units"]:
        for l in u["lessons"]:
            r += 1; i = l["id"]; d = next(OUT.glob(i + "-*"), Path("/none")); v = files.get((i, ".mp4")); url = view(v) if v else read(d / "links.json").get("drive")
            done += bool(url); row(ws, r, [i[2:], f"{u['n']} {u['name']}", l["title"], l.get("covers"), l.get("ref"), "In Drive" if url else "In work", None, None, None, None, read(HERE / "lessons" / d.name / "youtube.json").get("title") or read(d / "youtube.json").get("title")])
            to(ws.cell(r, 7), url, "Video")
            for col, k, w in ((8, "thumbnail.png", "Thumbnail"), (9, "captions.srt", "Captions"), (10, "tags.txt", "Texts")): to(ws.cell(r, col), view(files[i, k]) if (i, k) in files else url and extras, w if (i, k) in files else "Folder")
            ws.cell(r, 1).number_format = "@"
    for i, w in enumerate((8, 30, 42, 60, 16, 11, 9, 12, 10, 14, 60), 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "D2"; ws.auto_filter.ref = f"A1:K{r}"
    n += 1; row(over, n, [c["name"], c["syllabus"], r - 1, done, r - 1 - done, None]); f = F.get("course")  # numbers, not formulas: phone previews do not calculate
    to(over.cell(n, 6), f and "https://drive.google.com/drive/folders/" + f, "Open")
row(over, n + 1, ["All"] + [None] + [sum(over[f"{x}{k}"].value for k in range(5, n + 1)) for x in "CDE"], bold)
for x, w in zip("ABCDEF", (34, 62, 16, 16, 14, 10)): over.column_dimensions[x].width = w
p = OUT / "O and A Level courses.xlsx"; wb.save(p); print(p)
