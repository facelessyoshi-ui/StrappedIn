# Render every Ep12 shot to a 1920x1080/30 segment. Usage: python3 render12.py [shot numbers...]
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter, ImageEnhance
R = "/home/user/skylab2_video/render"; SRC = "/home/user/skylab2_video/src"; PH = "/home/user/skylab2_video/photos"
SEG = f"{R}/seg"; TMP = f"{R}/tmp"; os.makedirs(SEG, exist_ok=True); os.makedirs(TMP, exist_ok=True)
E = json.load(open(f"{R}/edl.json")); only = set(int(x) for x in sys.argv[1:])
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-an"]
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-800:])
def plate(pid):
    out = f"{TMP}/plate_{pid}.png"
    if os.path.exists(out): return out
    im = Image.open(f"{PH}/{pid}.jpg").convert("RGB"); W, H = 3840, 2160
    s = max(W / im.width, H / im.height); bg = im.resize((int(im.width * s) + 2, int(im.height * s) + 2))
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(60))).enhance(0.45)
    s2 = min(W / im.width, H / im.height); fg = im.resize((int(im.width * s2), int(im.height * s2)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2)); bg.save(out); return out
def photo_cmd(pid, d, ov, out, z0=1.0, z1=1.07, spin=False, png=None):
    N = max(1, round(d * 30)); p = png or plate(pid)
    zp = f"zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1920x1080:fps=30"
    if spin: zp += ",rotate=a='0.22*t':fillcolor=black,scale=2600:1463,crop=1920:1080"
    fc = f"[0:v]{zp},setsar=1[b];[1:v]format=rgba,fade=in:st=0:d=0.25:alpha=1[o];[b][o]overlay=0:0,format=yuv420p[v]"
    return ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "1", "-i", p, "-loop", "1", "-framerate", "30", "-t", f"{d:.3f}", "-i", ov,
            "-filter_complex", fc, "-map", "[v]", "-frames:v", str(N), *ENC, out]
def film_cmd(f, t, d, avail, ov, out):
    sp = min(d / avail, 1.5) if avail and d > avail else 1.0; read = d / sp + 0.2; N = round(d * 30)
    fc = (f"[0:v]setpts={sp:.4f}*(PTS-STARTPTS),fps=30,setsar=1,split[a][b];[a]scale=1920:1440,crop=1920:1080,boxblur=30:2,eq=brightness=-0.22:saturation=0.7[bg];"
          f"[b]scale=1440:1080[fg];[bg][fg]overlay=240:0[base];[1:v]format=rgba,fade=in:st=0:d=0.25:alpha=1[o];[base][o]overlay=0:0,format=yuv420p[v]")
    return ["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-t", f"{read:.3f}", "-i", f"{SRC}/{f}", "-loop", "1", "-framerate", "30", "-t", f"{d:.3f}", "-i", ov,
            "-filter_complex", fc, "-map", "[v]", "-frames:v", str(N), *ENC, out]
def card_cmd(png, d, out):
    N = max(1, round(d * 30))
    zp = f"scale=3840:2160,zoompan=z='1+0.035*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1920x1080:fps=30,setsar=1,format=yuv420p"
    return ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "1", "-i", png, "-vf", zp, "-frames:v", str(N), *ENC, out]
def do(s):
    n, d = s["n"], s["dur"]; out = f"{SEG}/s{n:03d}.mp4"; ov = f"{R}/ov/ov_{n}.png"
    if s["kind"] == "photo": run(photo_cmd(s["id"], d, ov, out, spin=s.get("spin", False)))
    elif s["kind"] == "film": run(film_cmd(s["file"], s["t"], d, s.get("avail"), ov, out))
    elif s["kind"] == "card": run(card_cmd(f"{R}/ov/card_{n}.png", d, out))
    elif s["kind"] == "recap":
        parts = s["parts"]; pd = d / len(parts); subs = []
        for i, p in enumerate(parts):
            o = f"{TMP}/r{n}_{i}.mp4"; ovi = f"{R}/ov/ov_{n}_{i}.png"
            if p["k"] == "photo": run(photo_cmd(p["id"], pd, ovi, o, 1.04, 1.1))
            elif p["k"] == "film": run(film_cmd(p["file"], p["t"], pd, None, ovi, o))
            else:
                c = f"{TMP}/rc{n}_{i}.png"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/ov/card_{n}_{i}.png", "-i", ovi, "-filter_complex", "overlay", c]); run(card_cmd(c, pd, o))
            subs.append(o)
        open(f"{TMP}/r{n}.txt", "w").write("".join(f"file '{x}'\n" for x in subs))
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/r{n}.txt", "-frames:v", str(round(d * 30)), *ENC, out])
    return n
todo = [s for s in E["segs"] if not only or s["n"] in only]
with ThreadPoolExecutor(4) as ex:
    for n in ex.map(do, todo): print(n, end=" ", flush=True)
print("\nrendered", len(todo))
