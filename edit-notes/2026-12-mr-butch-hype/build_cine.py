#!/usr/bin/env python3
"""Mr. Butch, cinematic cut: fast intro, black-screen text, quick-cut montage, moody grade. 24 fps."""
import subprocess, numpy as np, wave, os, sys

W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
os.makedirs("cine", exist_ok=True)
BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SFX = "/home/user/PW-Edits/.claude/skills/ghost-editor/library/sfx"
FPS = 24
CUT = 10 / FPS            # 0.417 s per montage shot = 144 BPM
SP = " "             # thin space for letter-spacing

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); sys.exit(1)

TONEMAP = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
# Moody grade: crushed blacks, muted colour, cool shadows, warm highlights, vignette, light grain
GRADE = ("eq=contrast=1.18:brightness=-0.06:saturation=0.62:gamma=0.92,"
         "colorbalance=rs=-0.05:gs=-0.01:bs=0.07:rh=0.05:gh=0.01:bh=-0.05,"
         "vignette=angle=PI/4.5,noise=alls=7:allf=t")

def esc(t): return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")
def spaced(t): return SP.join(t)

def dtext(text, size, font, start=None, end=None, y="(h-text_h)/2"):
    en = f":enable='between(t,{start},{end})'" if start is not None else ""
    return (f"drawtext=fontfile={font}:text='{esc(text)}':fontsize={size}:fontcolor=white:"
            f"x=(w-text_w)/2:y={y}{en}")

# (source, source_in, out_dur, slowmo_factor, crop_x_frac)
INTRO = [
    ("IMG_7509.MOV", 0.3, CUT, 1, 0.42),
    ("IMG_7511.MOV", 3.0, CUT, 1, 0.52),
    ("IMG_7508.MOV", 6.0, CUT, 1, 0.45),
    ("IMG_7510.MOV", 10.0, CUT + 0.2, 1, 0.45),  # sprint interval, real speed
]
MONTAGE = [
    ("IMG_7509.MOV", 0.5, CUT, 1, 0.42),
    ("IMG_7509.MOV", 1.5, CUT, 1, 0.42),
    ("IMG_7511.MOV", 0.6, CUT, 1, 0.50),
    ("IMG_7511.MOV", 4.2, CUT, 1, 0.55),
    ("IMG_7508.MOV", 0.4, CUT, 1, 0.42),
    ("IMG_7508.MOV", 2.6, CUT, 1, 0.48),
    ("IMG_7510.MOV", 10.6, CUT * 2, 1, 0.45),    # sprint, real speed
    ("IMG_7511.MOV", 7.6, CUT, 1, 0.45),
    ("IMG_7508.MOV", 7.2, CUT, 1, 0.45),
    ("IMG_7510.MOV", 12.1, CUT * 2, 1, 0.48),    # sprint, real speed
    ("IMG_7509.MOV", 2.6, CUT, 1, 0.45),
    ("IMG_7511.MOV", 9.9, CUT, 1, 0.55),
    ("IMG_7508.MOV", 8.9, CUT, 1, 0.45),
    ("IMG_7509.MOV", 7.3, CUT * 1.5, 1, 0.45),   # fist up
    ("IMG_7509.MOV", 8.2, CUT * 2.5, 1, 0.45),   # fist bump, hold
]
BLACK_DUR = 3.0
END_DUR = 2.2

def shot(i, src, ss, dur, slow, cx, overlay=""):
    out = f"cine/s{i:02d}.mp4"
    crop = f"crop=ih*9/16:ih:max(0\\,min(iw-ih*9/16\\,iw*{cx}-ih*9/32)):0"
    pts = f"setpts={slow}*PTS," if slow != 1 else ""
    vf = f"{pts}{TONEMAP},{crop},scale=1080:1920:flags=lanczos,fps={FPS},{GRADE}"
    if overlay: vf += "," + overlay
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", str(dur / slow + 0.05), "-i", src,
         "-vf", vf, "-t", f"{dur:.4f}", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out])
    return out

parts, i = [], 0
for s in INTRO:
    parts.append(shot(i, *s)); i += 1

# Black-screen text sequence (mirrors "WINNING... / has always been in his / DNA")
blk = "cine/black.mp4"
seq = ",".join([
    dtext("SEVENTY...", 84, BLACK, 0.15, 0.95),
    dtext("two new knees", 48, BOLD, 1.15, 1.75),
    dtext("and still setting", 48, BOLD, 1.75, 2.3),
    dtext("PRs.", 120, BLACK, 2.3, BLACK_DUR),
])
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=black:s=1080x1920:r={FPS}:d={BLACK_DUR}",
     "-vf", seq, "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", blk])
parts.append(blk)

# Montage with small persistent letter-spaced line
TAG = dtext(spaced("205 LB. NEW PR."), 36, BLACK, y="(h-text_h)/2")
for s in MONTAGE:
    parts.append(shot(i, *s, overlay=TAG)); i += 1

# End card
end = "cine/end.mp4"
run(["ffmpeg", "-y", "-loglevel", "error",
     "-f", "lavfi", "-i", f"color=black:s=1080x1920:r={FPS}:d={END_DUR}",
     "-loop", "1", "-t", str(END_DUR), "-i", "logo.png",
     "-filter_complex",
     f"[1:v]scale=760:-1,format=rgba,fade=t=in:st=0:d=0.4:alpha=1[lg];[0:v][lg]overlay=(W-w)/2:(H-h)/2-60[v0];"
     f"[v0]{dtext(spaced('STAFFORD, TX'), 30, BOLD, 0.5, END_DUR, y='(h)/2+300')}[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", end])
parts.append(end)

with open("cine/list.txt", "w") as f:
    f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "cine/list.txt",
     "-c", "copy", "cine/video.mp4"])

# ---------- Audio: dark 144 BPM half-time beat, drops out on the black screen ----------
SR = 48000
intro_end = sum(s[2] for s in INTRO)
black_end = intro_end + BLACK_DUR
mont_end = black_end + sum(s[2] for s in MONTAGE)
total = mont_end + END_DUR
n = int(total * SR); mix = np.zeros(n)
tt = lambda d: np.arange(int(d * SR)) / SR
def add(sig, at, g=1.0):
    a = int(at * SR)
    if a >= n: return
    b = min(n, a + len(sig)); mix[a:b] += g * sig[: b - a]
def kick():
    x = tt(0.5); f = 45 + 120 * np.exp(-x * 30)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x*6)
def clap():
    x = tt(0.3); r = np.random.default_rng(3).standard_normal(len(x))
    env = sum(np.exp(-np.maximum(0, x - d) * 40) * (x >= d) for d in (0, 0.012, 0.024))
    return r * env * 0.6
def hat():
    x = tt(0.04); r = np.diff(np.random.default_rng(4).standard_normal(len(x)), prepend=0)
    return r * np.exp(-x * 90)
def sub(freq, d):
    x = tt(d); return np.tanh(1.8*np.sin(2*np.pi*freq*x)) * np.exp(-x*0.9) * np.minimum(1, x*300)
def drone(d):
    x = tt(d); return (np.sin(2*np.pi*55*x) + 0.5*np.sin(2*np.pi*82.4*x)) * np.minimum(1, x*2) * np.minimum(1, (d-x)*4)

B = CUT
# intro: kicks on each cut
for k in range(len(INTRO)):
    add(kick(), k * B, 0.8)
# black screen: low drone, hit on "PRs."
add(drone(BLACK_DUR), intro_end, 0.18)
def load_wav(p):
    with wave.open(p) as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        d = np.frombuffer(w.readframes(w.getnframes()), dtype={2: np.int16, 4: np.int32}[sw]).astype(float)
        d /= float(2 ** (8*sw - 1))
        if ch > 1: d = d.reshape(-1, ch).mean(1)
        if sr != SR: d = np.interp(np.arange(0, len(d), sr/SR), np.arange(len(d)), d)
        return d
boom = load_wav(f"{SFX}/cc0-deep-boom.wav")
riser = load_wav(f"{SFX}/cc0-riser-short.wav")
add(boom, intro_end + 2.3, 0.9)                      # "PRs."
add(riser[-int(0.7*SR):], black_end - 0.7, 0.35)     # lift into montage
# montage: half-time trap groove on the 144 grid
steps = int((mont_end - black_end) / (B / 2))
roots = [41.2, 41.2, 49.0, 36.7]
for s in range(steps):
    at = black_end + s * B / 2
    bar_pos = s % 16
    if bar_pos in (0, 6, 10): add(kick(), at, 0.95)
    if bar_pos == 8: add(clap(), at, 0.55)
    add(hat(), at, 0.10 if s % 2 else 0.16)
    if s % 2 and bar_pos in (13, 15): add(hat(), at + B/4, 0.08)
    if bar_pos == 0: add(sub(roots[(s // 16) % 4], B * 8), at, 0.40)
add(boom, mont_end, 0.8); add(kick(), mont_end, 0.9)

mix /= np.max(np.abs(mix)) / 0.89
f = int(0.8 * SR); mix[-f:] *= np.linspace(1, 0, f)
with wave.open("cine/beat.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())

run(["ffmpeg", "-y", "-loglevel", "error", "-i", "cine/video.mp4", "-i", "cine/beat.wav",
     "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1:LRA=11,aformat=channel_layouts=stereo[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", "-shortest", "MrButch_Cinematic.mp4"])
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "cine/video.mp4", "-c", "copy",
     "-movflags", "+faststart", "MrButch_Cinematic_NoMusic.mp4"])
print(f"done {total:.2f}s  intro {intro_end:.2f}  black {black_end:.2f}  montage {mont_end:.2f}")
