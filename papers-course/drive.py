"""What goes to Google Drive, and the links that came back.
  python3 drive.py list 1.1 1.2 ...            title, type and file reference of each file to upload
  python3 drive.py links 1.1 VIDEO CAPTIONS THUMBNAIL   ids of the uploaded files, kept in links.json"""
import datetime, hashlib, json, shutil, sys
from pathlib import Path
HERE, OUT = Path(__file__).resolve().parent, Path("/mnt/project-files/papers-course")
slug = lambda n: next(p.name for p in (HERE / "lessons").iterdir() if p.name.startswith(n + "-"))
if sys.argv[1] == "list":
    for n in sys.argv[2:]:
        s = slug(n); d = HERE / "lessons" / s; v = d / f"{s}.mp4"; small = OUT / s / "drive" / v.name
        if small.exists():
            v = d / f"{s}-small.mp4"; shutil.copyfile(small, v)
        for f, t, m in [(v, f"{s}.mp4", "video/mp4"), (d / "captions.srt", f"{s}.srt", "application/x-subrip"), (d / "thumbnail.png", f"{s}-thumbnail.png", "image/png")]:
            print(t, m, f"sha256:{hashlib.sha256(f.read_bytes()).hexdigest()}:{f}")
else:
    for i in range(2, len(sys.argv), 4):
        n, *ids = sys.argv[i:i + 4]; s = slug(n)
        L = dict(zip(["video", "captions", "thumbnail"], [f"https://drive.google.com/file/d/{x}/view" for x in ids])); L["made"] = datetime.date.today().isoformat()
        if (OUT / s / "drive").exists(): L["drive_copy"] = "reduced"
        t = json.dumps(L, indent=1)
        (OUT / s / "links.json").write_text(t); (HERE / "lessons" / s / "links.json").write_text(t); print(s, "ok")
