"""Cut the quiet start of finished episodes so that the first word comes at 0.12 s.
Usage: python3 faststart.py 034-marathon ...   Writes NNN-name/fast.mp4 and fast.srt; the originals stay."""
import re, subprocess, sys
LEAD = .12
def sec(s): h, m, r = s.split(":"); return int(h) * 3600 + int(m) * 60 + float(r.replace(",", "."))
def fmt(x): x = max(0, x); ms = round(x * 1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
for d in sys.argv[1:]:
    d = d.rstrip("/"); srt = open(f"{d}/captions.srt").read(); cut = sec(re.search(r"(\S+) -->", srt)[1]) - LEAD
    cut = round(cut * 24) / 24
    open(f"{d}/fast.srt", "w").write(re.sub(r"\d\d:\d\d:\d\d,\d{3}", lambda m: fmt(sec(m[0]) - cut), srt))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cut), "-i", f"{d}/{d}.mp4", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-af", "afade=t=in:d=0.03", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{d}/fast.mp4"], check=True)
    print(d, "cut", round(cut, 2), "s", flush=True)
