#!/usr/bin/env python3
"""Garage swap reel: silent cut, 1080x1920 30 fps. Song added in Instagram."""
import subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("segs", exist_ok=True)
# (source, in, out, note)
SEGS = [
    ("IMG_7559.mov", 0.3, 5.3, "Camaro rolls out"),
    ("IMG_7560.mov", 0.0, 4.0, "Garage door reveal"),
    ("IMG_7561.mov", 2.2, 4.6, "Lights on"),
    ("IMG_7561.mov", 11.2, 17.6, "Cadillac pulls out"),
    ("IMG_7562.mov", 0.0, 4.5, "Low roll-by, exhaust"),
    ("IMG_7563.mov", 1.0, 6.0, "Camaro backs into garage"),
    ("IMG_7563.mov", 11.8, 15.8, "Camaro lights on, hold (end)"),
]
VF = ("scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,"
      "eq=contrast=1.06:saturation=1.10:brightness=-0.01,vignette=angle=PI/6")
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
parts = []
for i, (src, a, b, _) in enumerate(SEGS):
    out = f"segs/{i:02d}.mp4"
    vf = VF + (f",fade=t=out:st={b-a-0.6:.3f}:d=0.6" if i == len(SEGS) - 1 else "")
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", f"{b-a:.3f}", "-i", src,
         "-vf", vf, "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out])
    parts.append(out)
with open("segs/list.txt", "w") as f:
    f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "segs/list.txt",
     "-c", "copy", "-movflags", "+faststart", "GarageSwap_NoMusic.mp4"])
print("total", sum(b - a for _, a, b, _ in SEGS), "s")
