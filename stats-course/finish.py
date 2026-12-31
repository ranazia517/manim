"""Checks rendered lessons and copies them to the project folder; big ones also get a smaller copy for Drive.
Usage: python finish.py <folder> <lesson slug> ..."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE, out = Path(__file__).resolve().parent, Path(sys.argv[1])
run = lambda *a: subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True).stdout
for slug in sys.argv[2:]:
    here, there = HERE / "lessons" / slug, out / slug
    v = here / f"{slug}.mp4"
    want = float(re.search(r"TOTAL = ([\d.]+)", (here / "assets/cues.js").read_text())[1])
    got = float(run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", v))
    assert abs(got - want) < 0.2, (slug, got, want)
    there.mkdir(parents=True, exist_ok=True)
    for a, b in [(v, v.name), (here / "captions.srt", f"{slug}.srt"), (here / "youtube.json", "youtube.json"), (here / "thumbnail.png", "thumbnail.png")]:
        shutil.copyfile(a, there / b)
    size, small = v.stat().st_size, there / "drive" / v.name
    small.unlink(missing_ok=True)
    if size > 6_500_000:
        small.parent.mkdir(exist_ok=True)
        for crf in (30, 33, 36):
            tmp = Path("/tmp") / v.name
            run("ffmpeg", "-v", "error", "-y", "-i", v, "-c:v", "libx264", "-preset", "fast", "-crf", crf, "-tune", "animation", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "80k", tmp)
            if tmp.stat().st_size < 6_500_000:
                break
        if tmp.stat().st_size > 7_400_000:  # over the connector's limit: only as much smaller as the limit needs
            for target in (7_250_000, 7_100_000, 6_900_000):
                rate = f"{int(target * 8 / got / 1000 - 84)}k"
                for p in (1, 2):
                    run("ffmpeg", "-v", "error", "-y", "-i", v, "-c:v", "libx264", "-preset", "slow", "-b:v", rate, "-tune", "animation", "-pix_fmt", "yuv420p", "-pass", p, "-passlogfile", f"/tmp/{slug}-pass",
                        *(["-an", "-f", "null", "/dev/null"] if p == 1 else ["-movflags", "+faststart", "-c:a", "aac", "-b:a", "80k", tmp]))
                if tmp.stat().st_size < 7_450_000:
                    break
            assert tmp.stat().st_size < 7_500_000, (slug, "Drive copy too big", tmp.stat().st_size)
            with open(HERE / "smaller.txt", "a") as f:
                f.write(f"{slug}\n")
        shutil.copyfile(tmp, small)
    print(slug, f"{got:.0f} s, {size / 1e6:.1f} MB", f"(Drive copy {small.stat().st_size / 1e6:.1f} MB)" if small.exists() else "")
