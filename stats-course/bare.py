"""Lists stretches of a finished video, longer than 1 s, where the screen is nearly empty: python3 bare.py 1.1 ..."""
import subprocess, sys
from pathlib import Path
import numpy as np
W, H = 300, 150
for n in sys.argv[1:]:
    f = next(Path(__file__).resolve().parent.glob(f"lessons/{n}-*/{n}-*.mp4"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-skip_frame", "noref", "-i", f, "-vf", f"fps=2,crop=1800:900:60:80,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    ink = [(np.abs(np.diff(a, axis=1)) > 12).mean() for a in np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(int)]
    start, found = None, []
    for i, v in enumerate(ink + [1]):
        if v < 0.004: start = i if start is None else start
        elif start is not None:
            if i - start > 2: found.append(f"{start / 2:.0f} to {i / 2:.0f} s")
            start = None
    print(n, "nearly empty: " + ", ".join(found) if found else "no empty stretch")
