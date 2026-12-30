"""Google Drive uploads of finished lessons, in two steps.
1. python3 drive.py list AM1.1 AM1.2 ...   prints one line per file: name|size|type|folder id. Give those lines to the action that
   starts private Drive uploads (a batch); it answers with an upload address for each file.
2. python3 drive.py put answer.txt AM   sends the files (the answer's lines: name|address; the last word is the course) and writes the
   video's Drive address to links.json.
Folder ids are in $OUT/drive/<course>.json: "course", "extras" and one entry per unit number. A unit's folder is made when its first lesson
is ready (named like "2 - Kinematics (AS)", inside the course folder), and its id is added there."""
import json, os, re, subprocess, sys
from pathlib import Path
HERE, OUT = Path(__file__).resolve().parent, Path(os.environ.get("OUT", "/mnt/project-files/exam-courses"))
L = {l["id"]: (c["code"], u["n"], l["title"]) for c in json.loads((HERE / "plan.json").read_text()) for u in c["units"] for l in u["lessons"]}
def files(n):
    course, unit, title = L[n]; d = next((HERE / "lessons").glob(n + "-*")); num = n[2:]; name = re.sub(r'[\\/|:*?"<>]', "", f"{num} {title}")
    y = json.loads((d / "youtube.json").read_text()); (d / "text.txt").write_text(f"TITLE\n{y['title']}\n\nDESCRIPTION\n{y['description']}\n\nTAGS\n{', '.join(y['tags'])}\n")
    return course, unit, d, [(name + ".mp4", d / f"{d.name}.mp4", "video/mp4", unit), (name + " - thumbnail.png", d / "thumbnail.png", "image/png", "extras"), (name + " - captions.srt", d / "captions.srt", "application/x-subrip", "extras"), (name + " - title, description, tags.txt", d / "text.txt", "text/plain", "extras")]
if sys.argv[1] == "list":
    for n in sys.argv[2:]:
        course, _, _, fs = files(n); F = json.loads((OUT / "drive" / f"{course}.json").read_text())
        for name, p, kind, where in fs: print(f"{name}|{p.stat().st_size}|{kind}|{F[where]}")
else:
    done = {(d, f[0]): f[1] for d in [n for n in L if list((HERE / "lessons").glob(n + "-*/*.mp4"))] for f in files(d)[3]}
    for line in Path(sys.argv[2]).read_text().splitlines():
        if "|" not in line: continue
        name, url = line.split("|", 1); key = next(k for k in done if k[1] == name and k[0].startswith(sys.argv[3])); p = done[key]
        r = subprocess.run(["curl", "-sS", "--retry", "3", "-X", "PUT", "--data-binary", f"@{p}", url], capture_output=True, text=True); a = json.loads(r.stdout or "{}")
        print(key[0], name, a.get("id", r.stdout[:200] + r.stderr[:200]))
        if a.get("id") and name.endswith(".mp4"): f = OUT / p.parent.name / "links.json"; f.write_text(json.dumps({"drive": f"https://drive.google.com/file/d/{a['id']}/view"}))
