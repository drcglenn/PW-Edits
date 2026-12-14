#!/usr/bin/env python3
"""Mr. Butch hype reel: 1080x1920, 30 fps, HDR->SDR, beat-synced cuts."""
import subprocess, numpy as np, wave, os, sys

W = os.path.dirname(os.path.abspath(__file__))
os.chdir(W)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT2 = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SFX = "/home/user/PW-Edits/.claude/skills/ghost-editor/library/sfx"
BPM = 100
BEAT = 60 / BPM  # 0.6 s
GREEN = "0x2FBF5A"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)

# HLG (iPhone HDR) -> SDR bt709
TONEMAP = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")

def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")

def txt(text, start, end, y, size=110, color="white", font=FONT):
    # pop-in: slight fade over 0.12s
    a = f"if(lt(t,{start}+0.12),(t-{start})/0.12,1)"
    return (f"drawtext=fontfile={font}:text='{esc(text)}':fontsize={size}:fontcolor={color}:"
            f"borderw=6:bordercolor=black@0.85:shadowx=0:shadowy=8:shadowcolor=black@0.5:"
            f"x=(w-text_w)/2:y={y}:alpha='{a}':enable='between(t,{start},{end})'")

# (source, in, dur, speed, crop_x_frac, overlays)
# crop_x_frac: horizontal centre of the 9:16 crop as a fraction of source width
SEGS = [
    ("IMG_7509.MOV", 0.0, 3.6, 1.0, 0.42, [
        ("70 YEARS OLD.", 0.15, 3.6, 330, 112, "white"),
        ("TWO NEW KNEES.", 1.5, 3.6, 470, 100, GREEN),
    ]),
    ("IMG_7511.MOV", 1.6, 3.0, 1.0, 0.52, [
        ("JAMMER ROWS", 0.1, 3.0, 380, 100, "white"),
    ]),
    ("IMG_7508.MOV", 5.4, 3.0, 1.0, 0.45, [
        ("BANDED ROTATIONS", 0.1, 3.0, 380, 90, "white"),
    ]),
    ("IMG_7510.MOV", 3.6, 3.0, 1.0, 0.45, [
        ("ELLIPTICAL SPRINTS", 0.1, 3.0, 380, 86, "white"),
    ]),
    ("IMG_7509.MOV", 6.9, 2.4, 1.0, 0.45, [
        ("NEW PR.", 0.0, 2.4, 300, 150, GREEN),
        ("205 LB TRAP BAR", 0.3, 2.4, 480, 96, "white"),
    ]),
]
END_DUR = 3.0

parts = []
for i, (src, ss, dur, spd, cx, ovs) in enumerate(SEGS):
    out = f"seg{i}.mp4"
    # crop full height, 9:16 width, centred at cx
    crop = f"crop=ih*9/16:ih:max(0\\,min(iw-ih*9/16\\,iw*{cx}-ih*9/32)):0"
    draw = ",".join(txt(t, s, e, y, sz, c) for t, s, e, y, sz, c in ovs)
    vf = f"{TONEMAP},{crop},scale=1080:1920:flags=lanczos,fps=30,eq=contrast=1.06:saturation=1.12,{draw}"
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", str(dur), "-i", src,
         "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out])
    parts.append(out)
    print("built", out)

# End card: logo on black + location line
end = "seg_end.mp4"
fade = "fade=t=in:st=0:d=0.3:alpha=1"
run(["ffmpeg", "-y", "-loglevel", "error",
     "-f", "lavfi", "-i", f"color=black:s=1080x1920:r=30:d={END_DUR}",
     "-loop", "1", "-t", str(END_DUR), "-i", "logo.png",
     "-filter_complex",
     f"[1:v]scale=940:-1,format=rgba,{fade}[lg];[0:v][lg]overlay=(W-w)/2:620[v0];"
     f"[v0]{txt('STAFFORD, TX', 0.4, END_DUR, 1300, 64, 'white', FONT2)},"
     f"{txt('PUT IN THE WORK.', 0.8, END_DUR, 1420, 72, GREEN)}[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", end])
parts.append(end)

with open("list.txt", "w") as f:
    f.writelines(f"file '{p}'\n" for p in parts)
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt",
     "-c", "copy", "video_only.mp4"])

# ---------- Beat: 100 BPM hip-hop drums + 808, synthesized ----------
SR = 48000
total = sum(s[2] for s in SEGS) + END_DUR
n = int(total * SR)
mix = np.zeros(n)
t = lambda d: np.arange(int(d * SR)) / SR

def add(sig, at, gain=1.0):
    i = int(at * SR)
    if i >= n: return
    j = min(n, i + len(sig)); mix[i:j] += gain * sig[: j - i]

def kick():
    x = t(0.45); f = 50 + 110 * np.exp(-x * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7)
def snare():
    x = t(0.25); rng = np.random.default_rng(1)
    return (rng.standard_normal(len(x)) * 0.7 + np.sin(2*np.pi*190*x) * 0.5) * np.exp(-x * 18)
def hat(open_=False):
    x = t(0.18 if open_ else 0.05); rng = np.random.default_rng(2)
    s = rng.standard_normal(len(x)); s = np.diff(s, prepend=0)
    return s * np.exp(-x * (14 if open_ else 70))
def bass(freq, d):
    x = t(d); return np.tanh(2.2*np.sin(2*np.pi*freq*x)) * np.exp(-x*1.6) * np.minimum(1, x*200)

music_end = sum(s[2] for s in SEGS)  # drums stop at end card, then one hit
nb = int(music_end / BEAT)
roots = [43.65, 43.65, 51.91, 38.89]  # F1 F1 Ab1 Eb1 per bar
for b in range(nb):
    at = b * BEAT
    pos = b % 4
    bar = b // 4
    intro = b < 2
    if pos in (0,) or (pos == 2 and bar % 2 == 1) or (pos == 3 and not intro and bar % 2 == 0):
        add(kick(), at + (BEAT/2 if pos == 3 else 0), 0.95)
    if pos in (1, 3) and not intro:
        add(snare(), at, 0.45)
    for k in range(2):
        add(hat(open_=(pos == 3 and k == 1)), at + k * BEAT / 2, 0.12 if not intro else 0.07)
    if pos == 0 and not intro:
        add(bass(roots[bar % 4], BEAT * 4), at, 0.42)

def load_wav(p):
    import wave as wv
    with wv.open(p) as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        d = np.frombuffer(w.readframes(w.getnframes()), dtype={2: np.int16, 4: np.int32}[sw]).astype(float)
        d /= float(2 ** (8 * sw - 1))
        if ch > 1: d = d.reshape(-1, ch).mean(1)
        if sr != SR: d = np.interp(np.arange(0, len(d), sr / SR), np.arange(len(d)), d)
        return d

boom = load_wav(f"{SFX}/cc0-deep-boom.wav")
whoosh = load_wav(f"{SFX}/cc0-whoosh-reverse.wav")
cuts = np.cumsum([s[2] for s in SEGS])
add(boom, 0.0, 0.6)                       # hook
for c in cuts[:-1]:
    add(whoosh[-int(0.35*SR):], c - 0.35, 0.25)  # whoosh into each cut
add(boom, cuts[3], 0.9)                   # PR moment
add(boom, cuts[4], 0.7)                   # end card
add(kick(), cuts[4], 0.9)

mix /= np.max(np.abs(mix)) / 0.89
# fade last 0.6 s
f = int(0.6 * SR); mix[-f:] *= np.linspace(1, 0, f)
pcm = (mix * 32767).astype(np.int16)
with wave.open("beat.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

run(["ffmpeg", "-y", "-loglevel", "error", "-i", "video_only.mp4", "-i", "beat.wav",
     "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1:LRA=11,aformat=channel_layouts=stereo[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-movflags", "+faststart", "-shortest", "MrButch_Hype_Reel.mp4"])
# silent version for adding trending audio in Instagram
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "video_only.mp4", "-c", "copy",
     "-movflags", "+faststart", "MrButch_Hype_Reel_NoMusic.mp4"])
print("done", total, "s")
