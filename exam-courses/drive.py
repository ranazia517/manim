"""Google Drive uploads of finished lessons, in two steps.
1. python3 drive.py list AM1.1 AM1.2 ...   prints one line per file: name|size|type|folder id. Give those lines to the action that
   starts private Drive uploads (a batch); it answers with an upload address for each file.
2. python3 drive.py put ids.txt AM1.1 AM1.2 ...   sends the files. ids.txt has one upload_id per line, copied from the answer's addresses, in the
   order of the list (the same lessons). Checks each name and size, and writes the video's Drive address to links.json.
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
if sys.argv[1] == "thumbs":  # python3 drive.py thumbs ids.txt AM1.1 ...: new thumbnails over the old ones (same link); ids.txt as below, from the action that starts private Drive replacements
    for n, i in zip(sys.argv[3:], [re.sub(r"^.*upload_id=|&.*$", "", x.strip()) for x in Path(sys.argv[2]).read_text().split("\n") if x.strip()], strict=True):
        p = files(n)[2] / "thumbnail.png"; r = subprocess.run(["curl", "-sS", "--retry", "3", "-X", "PUT", "--data-binary", f"@{p}", "https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&fields=id,name,size&upload_id=" + i], capture_output=True, text=True); a = json.loads(r.stdout or "{}")
        print(n, a.get("name"), "ok" if int(a.get("size", 0)) == p.stat().st_size else "FAILED " + r.stdout[:200])
elif sys.argv[1] == "list":
    for n in sys.argv[2:]:
        course, _, _, fs = files(n); F = json.loads((OUT / "drive" / f"{course}.json").read_text())
        for name, p, kind, where in fs: print(f"{name}|{p.stat().st_size}|{kind}|{F[where]}")
else:
    want = [(n, name, p) for n in sys.argv[3:] for name, p, _, _ in files(n)[3]]; ids = [re.sub(r"^.*upload_id=|&.*$", "", x.strip()) for x in Path(sys.argv[2]).read_text().split("\n") if x.strip()]
    if len(want) != len(ids): sys.exit(f"{len(want)} files but {len(ids)} upload ids")
    for (n, name, p), i in zip(want, ids):
        r = subprocess.run(["curl", "-sS", "--retry", "3", "-X", "PUT", "--data-binary", f"@{p}", "https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&fields=id,name,size&upload_id=" + i], capture_output=True, text=True); a = json.loads(r.stdout or "{}")
        ok = a.get("id") and a.get("name") == name and int(a.get("size", 0)) == p.stat().st_size
        print(n, name, a.get("id") if ok else "FAILED " + r.stdout[:200] + r.stderr[:200])
        if ok and name.endswith(".mp4"): (OUT / p.parent.name / "links.json").write_text(json.dumps({"drive": f"https://drive.google.com/file/d/{a['id']}/view"}))
