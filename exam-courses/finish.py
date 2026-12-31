"""Checks a rendered lesson (length, sound, decoding) and copies its files to the project folder.
Usage: python3 finish.py AM1.1 ...   to $OUT (default /mnt/project-files/exam-courses)"""
import os, re, shutil, subprocess, sys
from pathlib import Path
HERE, OUT = Path(__file__).resolve().parent, Path(os.environ.get("OUT", "/mnt/project-files/exam-courses"))
run = lambda *a: subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True)
for n in sys.argv[1:]:
    d = next((HERE / "lessons").glob(n + "-*")); v = d / f"{d.name}.mp4"
    want = float(re.search(r"TOTAL = ([\d.]+)", (d / "assets/cues.js").read_text())[1])
    got = float(run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", v).stdout)
    assert abs(got - want) < 0.2, (d.name, got, want)
    loud = re.findall(r"I:\s+(-?[\d.]+) LUFS", run("ffmpeg", "-hide_banner", "-nostats", "-i", v, "-af", "ebur128", "-f", "null", "-").stderr)[-1]
    to = OUT / d.name; to.mkdir(parents=True, exist_ok=True)
    for a, b in [(v, v.name), (d / "captions.srt", d.name + ".srt"), (d / "youtube.json", "youtube.json"), (d / "thumbnail.png", "thumbnail.png")]: shutil.copyfile(a, to / b)
    print(f"DONE {d.name}: {int(got // 60)}:{int(got % 60):02}, {v.stat().st_size / 1e6:.1f} MB, {loud} LUFS")
