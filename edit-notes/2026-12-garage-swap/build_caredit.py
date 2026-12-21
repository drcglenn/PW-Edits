#!/usr/bin/env python3
"""Garage swap, styled car edit. Speed ramps, interpolated slow-mo, white flash + punch-in on
each headlights-on, letterbox bars, moody grade. ORIGINAL SOUND KEPT (song added in Instagram on top).
The Cadillac pull-out is one continuous match cut from the garage angle (IMG_7561) to the
driveway angle (IMG_7562), both real speed, matched on the car's position."""
import subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("ce", exist_ok=True)

SR = 48000
BASE = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
GRADE = ("eq=contrast=1.14:brightness=-0.035:saturation=0.92:gamma=0.94,"
         "colorbalance=rs=-0.04:gs=-0.01:bs=0.06:rh=0.05:gh=0.01:bh=-0.04,"
         "unsharp=5:5:0.5,vignette=angle=PI/5,noise=alls=5:allf=t")
BARS = "drawbox=x=0:y=0:w=iw:h=250:color=black:t=fill,drawbox=x=0:y=ih-250:w=iw:h=250:color=black:t=fill"
SLOWMO = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
PUNCH = ("zoompan=z='if(lt(it,0.5),1.12-0.12*(1-pow(1-it/0.5,3)),1)':"
         "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")  # smooth zoom, no shake
FLASH = "fade=t=in:st=0:d=0.28:color=white"
ENC_V = ["-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p"]
ENC_A = ["-c:a", "pcm_s16le"]

def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); sys.exit(1)

def vchain(spd, fx, dur):
    c = [BASE]
    if spd != 1.0:
        c += [f"setpts=PTS/{spd}", SLOWMO if spd < 1 else "fps=30"]
    else:
        c += ["fps=30"]
    if "punch" in fx: c.append(PUNCH)
    c.append(GRADE)
    if "flash" in fx: c.append(FLASH)
    if "fadeout" in fx: c.append(f"fade=t=out:st={dur-0.7:.3f}:d=0.7")
    c.append(BARS)
    return ",".join(c)

def achain(spd, fx, dur):
    c = [f"aresample={SR}", "aformat=sample_fmts=fltp:channel_layouts=stereo"]
    if spd < 1:   # slow-mo: pitch the engine down into a rumble
        c += [f"asetrate={SR}*{spd}", f"aresample={SR}"]
    elif spd > 1: # sped up: keep pitch
        c += [f"atempo={spd}"]
    c += ["apad", f"atrim=0:{dur:.4f}", "afade=t=in:d=0.02", f"afade=t=out:st={dur-0.03:.4f}:d=0.03"]
    if "fadeout" in fx: c.append(f"afade=t=out:st={dur-0.9:.3f}:d=0.9")
    return ",".join(c)

def piece(out, src, a, b, spd=1.0, fx=(), astart=None):
    """astart: play the source's sound at REAL speed from this time instead of speed-changing it
    (keeps the engine natural under slow-mo and makes the sound continuous across pieces)."""
    dur = (b - a) / spd
    if astart is None:
        ain, ach = ["-ss", str(a), "-t", f"{b-a:.3f}", "-i", src], achain(spd, fx, dur)
    else:
        ain, ach = ["-ss", str(astart), "-t", f"{dur:.3f}", "-i", src], achain(1.0, fx, dur)
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", f"{b-a:.3f}", "-i", src, *ain,
         "-filter_complex", f"[0:v]{vchain(spd, fx, dur)},trim=0:{dur:.4f},setpts=PTS-STARTPTS[v];"
                            f"[1:a]{ach}[a]",
         "-map", "[v]", "-map", "[a]", *ENC_V, *ENC_A, out])
    return dur

def match_cut(out, srcA, a0, a1, srcB, b0, b1, x=0.17):
    """Two real-speed angles joined on the car's motion, short blend, sound carried across."""
    da, db = a1 - a0, b1 - b0
    v = f"{BASE},fps=30,{GRADE},{BARS}"
    au = f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-ss", str(a0), "-t", f"{da:.3f}", "-i", srcA, "-ss", str(b0), "-t", f"{db:.3f}", "-i", srcB,
         "-filter_complex",
         f"[0:v]{v},setpts=PTS-STARTPTS[va];[1:v]{v},setpts=PTS-STARTPTS[vb];"
         f"[va][vb]xfade=transition=fade:duration={x}:offset={da-x:.3f}[v];"
         f"[0:a]{au},asetpts=PTS-STARTPTS[aa];[1:a]{au},asetpts=PTS-STARTPTS[ab];"
         f"[aa][ab]acrossfade=d={x}:c1=tri:c2=tri[a]",
         "-map", "[v]", "-map", "[a]", *ENC_V, *ENC_A, out])
    return da + db - x

# (kind, args)
PLAN = [
    # intro, calm under the spoken intro
    ("p", ("IMG_7559.mov", 0.3, 4.6)),                       # Camaro rolls out
    # garage door: quick open, slow-mo reveal
    ("p", ("IMG_7560.mov", 0.0, 1.2, 1.6, (), 0.0)),
    ("p", ("IMG_7560.mov", 1.2, 2.8, 0.45, (), 0.75)),
    ("p", ("IMG_7560.mov", 2.8, 3.6, 1.0, (), 4.31)),
    # Cadillac lights snap on
    ("p", ("IMG_7561.mov", 2.2, 2.7)),
    ("p", ("IMG_7561.mov", 2.7, 4.0, 1.0, ("flash", "punch"))),
    # pull-out: roll, slow-mo on the wheel, then real speed through the angle change
    ("p", ("IMG_7561.mov", 11.2, 13.1, 1.6, (), 10.08)),
    ("p", ("IMG_7561.mov", 13.1, 14.6, 0.45, (), 11.27)),
    ("m", ("IMG_7561.mov", 14.6, 15.8, "IMG_7562.mov", 0.8, 4.5)),   # continuous, exhaust at real speed
    # Camaro back in
    ("p", ("IMG_7563.mov", 1.0, 6.0, 1.7)),
    # Camaro lights, end
    ("p", ("IMG_7563.mov", 11.8, 12.6)),
    ("p", ("IMG_7563.mov", 12.6, 15.8, 1.0, ("flash", "punch", "fadeout"))),
]

parts, t = [], 0.0
for i, (kind, args) in enumerate(PLAN):
    out = f"ce/p{i:02d}.mkv"
    d = piece(out, *args) if kind == "p" else match_cut(out, *args)
    print(f"{out}  at {t:5.2f}s  len {d:.2f}s  {args}"); t += d
    parts.append(out)

with open("ce/list.txt", "w") as f:
    f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "ce/list.txt",
     "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-movflags", "+faststart", "GarageSwap_CarEdit.mp4"])
print(f"total {t:.2f}s")
