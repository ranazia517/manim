"""What goes to Google Drive, and the links that came back.
  python3 drive.py list 1.1 1.2 ...            title, type and file reference of each file to upload
  python3 drive.py links 1.1 VIDEO CAPTIONS THUMBNAIL   ids of the uploaded files, kept in links.json"""
import datetime, hashlib, io, json, shutil, sys, zipfile
from pathlib import Path
from PIL import Image
HERE, OUT = Path(__file__).resolve().parent, Path("/mnt/project-files/stats-course")
slug = lambda n: next(p.name for p in (HERE / "lessons").iterdir() if p.name.startswith(n + "-"))
def words(p):  # the texts for YouTube, ready to paste
    y = json.loads((p / "youtube.json").read_text()); return f"TITLE\n{y['title']}\n\nDESCRIPTION\n{y['description']}\n\nTAGS\n{', '.join(y['tags'])}\n"
if sys.argv[1] == "list":
    for n in sys.argv[2:]:
        s = slug(n); d = HERE / "lessons" / s; v = d / f"{s}.mp4"; small = OUT / s / "drive" / v.name
        if small.exists():
            v = d / f"{s}-small.mp4"; shutil.copyfile(small, v)
        for f, t, m in [(v, f"{s}.mp4", "video/mp4"), (d / "captions.srt", f"{s}.srt", "application/x-subrip"), (d / "thumbnail.png", f"{s}-thumbnail.png", "image/png")]:
            print(t, m, f"sha256:{hashlib.sha256(f.read_bytes()).hexdigest()}:{f}")
elif sys.argv[1] == "videos":  # one line per video, for modules whose captions and thumbnails travel in one zip
    for n in sys.argv[2:]:
        s = slug(n); d = HERE / "lessons" / s; v = d / f"{s}.mp4"; small = OUT / s / "drive" / v.name
        if small.exists():
            if small.stat().st_mtime < v.stat().st_mtime: sys.exit(f"{s}: the Drive copy is older than the video, finish.py is not done")
            v = d / f"{s}-small.mp4"; shutil.copyfile(small, v)
        print(f"sha256:{hashlib.sha256(v.read_bytes()).hexdigest()}:{v}")
elif sys.argv[1] == "zip":  # captions and thumbnails of a module in one file
    m = sys.argv[2]; (HERE / "zips").mkdir(exist_ok=True)
    L = sorted((p for p in (HERE / "lessons").iterdir() if p.name.startswith(m + ".")), key=lambda p: int(p.name.split("-")[0].split(".")[1]))
    z = HERE / "zips" / f"Module {int(m):02d} - captions, thumbnails and YouTube text.zip"
    for jpg in (False, True):  # always one zip: if the PNG pictures are too big for the connector, high quality JPEG instead
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
            for p in L:
                f.write(p / "captions.srt", f"{p.name}.srt"); f.writestr(f"{p.name}.txt", words(p))
                if jpg:
                    b = io.BytesIO(); Image.open(p / "thumbnail.png").convert("RGB").save(b, "JPEG", quality=95, subsampling=0); f.writestr(f"{p.name}.jpg", b.getvalue())
                else: f.write(p / "thumbnail.png", f"{p.name}.png")
        if z.stat().st_size < 7_300_000: break
    print(f"sha256:{hashlib.sha256(z.read_bytes()).hexdigest()}:{z}", round(z.stat().st_size / 1e6, 1), "MB", len(L), "lessons")
elif sys.argv[1] == "ziplinks":  # ziplinks ZIP_ID 2.1 VIDEO_ID 2.2 VIDEO_ID ...
    zid = sys.argv[2]
    for n, vid in zip(sys.argv[3::2], sys.argv[4::2]):
        s = slug(n); u = lambda x: f"https://drive.google.com/file/d/{x}/view"
        L = {"video": u(vid), "captions": u(zid), "thumbnail": u(zid), "made": datetime.date.today().isoformat()}
        if (OUT / s / "drive").exists(): L["drive_copy"] = "reduced"
        t = json.dumps(L, indent=1); (OUT / s / "links.json").write_text(t); (HERE / "lessons" / s / "links.json").write_text(t); print(s, "ok")
else:
    for i in range(2, len(sys.argv), 4):
        n, *ids = sys.argv[i:i + 4]; s = slug(n)
        L = dict(zip(["video", "captions", "thumbnail"], [f"https://drive.google.com/file/d/{x}/view" for x in ids])); L["made"] = datetime.date.today().isoformat()
        if (OUT / s / "drive").exists(): L["drive_copy"] = "reduced"
        t = json.dumps(L, indent=1)
        (OUT / s / "links.json").write_text(t); (HERE / "lessons" / s / "links.json").write_text(t); print(s, "ok")
