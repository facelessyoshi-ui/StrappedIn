# Ep12 Shorts v2: full-screen vertical NASA footage (re-framed from Ep12's own sources), our diagram cards as 16:9 panels,
# a hook line first, and one unbroken stretch of the final mix as the sound (music exactly as in the episode).
import json, subprocess, sys, os, numpy as np
V = "/home/user/skylab2_video"; R = f"{V}/render"; SRCV = f"{V}/src"; PH = f"{V}/photos"; OUT = f"{V}/shorts"; TMP = f"{OUT}/tmp"; os.makedirs(TMP, exist_ok=True)
FINAL = f"{V}/Strapped In - Ep12 - Skylab 2 (1080p).mp4"
W = json.load(open(f"{OUT}/words12.json")); E = json.load(open(f"{R}/edl.json"))
st = {}; t = 0
for s in E["segs"]: st[s["n"]] = t; t += s["dur"]
SEG = {s["n"]: s for s in E["segs"]}
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-an"]
# per Short: first/last words, headline, and how each shot is shown: ("film", file, t, avail, cx) | ("photo", id, cx, cy, zoom) | ("panel",) = the episode's 16:9 shot over a blur
SH = {
 1: dict(name="They Tried to Fix a Space Station With a Pole", first="You tried to fix", last="for maneuvering.",
         h1="AMERICA'S SPACE STATION WAS BROKEN", h2="THEIR FIX: A 10-FOOT POLE",
         show={45: ("photo", "sl2-04-248", 0.42, 0.5, 1.0), 46: ("film", "first40days.mp4", 548.0, 6.0, 0.5), 47: ("panel",), 48: ("panel",), 49: ("panel",),
               50: ("film", "first40days.mp4", 620.0, 4.0, 0.45), 51: ("film", "first40days.mp4", 624.0, 6.0, 0.5)}),
 2: dict(name="Saved by the World's Most Expensive Beach Umbrella", first="You put up a", last="beach umbrella.",
         h1="THE SPACE STATION WAS COOKING", h2="THE FIX: A BEACH UMBRELLA",
         show={58: ("photo", "7042380", 0.5, 0.5, 1.6), 59: ("panel",), 60: ("photo", "S69-38766", 0.7, 0.5, 1.0), 61: ("photo", "s73-26401", 0.55, 0.45, 1.0),
               62: ("photo", "sl2-01-111", 0.5, 0.5, 1.0), 63: ("photo", "0101902", 0.5, 0.5, 1.0), 64: ("photo", "7042380", 0.5, 0.5, 1.8),
               65: ("photo", "S73-26380", 0.5, 0.45, 1.0), 66: ("photo", "sl2-07-651", 0.5, 0.61, 2.2)}),
 3: dict(name="The Panel Broke Free and Threw Them Off the Station", first="You got flung off", last="proud of that.",
         h1="THEY FIXED THE SPACE STATION", h2="AND IT THREW THEM OFF",
         show={69: ("film", "first40days.mp4", 946.0, 4.0, 0.55), 70: ("film", "first40days.mp4", 812.0, 6.0, 0.5), 71: ("photo", "sl2-100-799", 0.42, 0.5, 1.0),
               72: ("film", "first40days.mp4", 924.0, 10.0, 0.5), 73: ("film", "first40days.mp4", 948.0, 8.0, 0.5), 74: ("photo", "s73-27562", 0.5, 0.5, 1.0),
               75: ("film", "first40days.mp4", 968.0, 8.0, 0.5), 76: ("film", "first40days.mp4", 976.0, 6.0, 0.5), 77: ("film", "spacestation1.mp4", 260.0, 6.0, 0.5)}),
}
FCROP = {"first40days.mp4": "crop=620:470:11:3", "spacestation1.mp4": "crop=700:478:17:1"}   # picture area inside each film
CREDIT = {"film": {"first40days.mp4": "NASA FILM · SKYLAB – THE FIRST 40 DAYS, 1973", "spacestation1.mp4": "NASA FILM · SKYLAB – SPACE STATION I, 1973"}}
VO = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{R}/vo_timeline.wav", "-ac", "1", "-ar", "1000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
EN = np.convolve(VO ** 2, np.ones(20) / 20, "same")
def quiet(a, b): i0, i1 = int(a * 1000), int(b * 1000); return (i0 + int(np.argmin(EN[i0:i1]))) / 1000
def find(phrase, after=0):
    p = phrase.split()
    for i in range(len(W) - len(p) + 1):
        if W[i]["s"] >= after and all(W[i + j]["w"].strip(",.?!\"").lower() == p[j].strip(",.?!\"").lower() for j in range(len(p))): return i
    raise SystemExit(f"not found: {phrase}")
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: raise SystemExit(" ".join(c)[-900:] + "\n" + r.stderr[-1500:])
def piece(spec, n, o, nf, out):   # one shot, nf frames, starting o seconds into the shot
    d = nf / 30
    if spec[0] == "film":
        _, f, t, avail, cx = spec; dur = SEG[n]["dur"]; sp = min(dur / avail, 1.5) if dur > avail else 1.0
        x = int(max(0, min(2560 - 1080, cx * 2560 - 540)))
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t + o / sp:.3f}", "-t", f"{d / sp + 0.3:.3f}", "-i", f"{SRCV}/{f}", "-vf",
             f"{FCROP[f]},setpts={sp:.4f}*(PTS-STARTPTS),fps=30,scale=2560:1920,crop=1080:1920:{x}:0,setsar=1", "-frames:v", str(nf), *ENC, out])
    elif spec[0] == "photo":
        _, pid, cx, cy, zm = spec; z0 = zm; z1 = zm * 1.06; tot = SEG[n]["dur"] * 30
        zexpr = f"{z0}+({z1}-{z0})*({o * 30:.1f}+on)/{tot:.1f}"
        w, h = [int(v) for v in subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", f"{PH}/{pid}.jpg"], text=True).strip().split(",")[:2]]
        f = max(2160 / w, 3840 / h); sw, sh_ = int(w * f / 2 + 1) * 2, int(h * f / 2 + 1) * 2
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", f"{PH}/{pid}.jpg", "-vf",
             f"scale={sw}:{sh_},"
             f"zoompan=z='{zexpr}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s=1080x1920:fps=30,setsar=1",
             "-frames:v", str(nf), *ENC, out])
    else:   # panel: the episode's own 16:9 shot (with its graphic) over a blurred copy
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{o:.3f}", "-i", f"{R}/seg/s{n:03d}.mp4", "-filter_complex",
             "[0:v]split[a][b];[a]scale=3414:1920,crop=1080:1920,boxblur=40:3,eq=brightness=-0.3:saturation=0.8[bg];[b]scale=1080:608[fg];[bg][fg]overlay=0:656,setsar=1",
             "-frames:v", str(nf), *ENC, out])
def tc(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
AMB = "&H0020B0FF&"
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Tag,Inter,32,&H0020B0FF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,6,0,1,2,2,8,60,60,150,1
Style: H1,Inter Display,72,&H00FFFFFF,&H000000FF,&H00000000,&H78000000,-1,0,0,0,100,100,0,0,1,5,4,8,50,50,215,1
Style: H2,Inter Display,92,&H0020B0FF,&H000000FF,&H00000000,&H78000000,-1,0,0,0,100,100,0,0,1,6,4,8,50,50,300,1
Style: Cap,Inter Display,86,&H00FFFFFF,&H000000FF,&H50000000,&H50000000,-1,0,0,0,100,100,0,0,3,14,0,8,60,60,1340,1
Style: Src,Inter,22,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,2,0,1,2,1,1,40,40,230,1
Style: End,Inter,40,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,2,0,1,3,2,2,60,60,150,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def chunks(ws):
    g = []
    for w in ws:
        g.append(w)
        if len(g) == 3 or sum(len(x["w"]) + 1 for x in g) > 16 or w["w"][-1] in ".,?!:;\"": yield g; g = []
    if g: yield g
# top and bottom shade so the text reads over any footage
sh = np.zeros((1920, 1080, 4), np.uint8); y = np.arange(1920)
a = np.clip(0.85 * np.clip(1 - y / 640, 0, 1) ** 0.8 + 0.55 * np.clip((y - 1180) / 740, 0, 1) ** 1.2, 0, 0.88)
sh[..., 3] = (a[:, None] * 255).astype(np.uint8); open(f"{TMP}/shade.rgba", "wb").write(sh.tobytes())
for sid in [int(x) for x in sys.argv[1:]] or SH:
    s = SH[sid]; i0 = find(s["first"]); i1 = find(s["last"], W[i0]["s"]) + len(s["last"].split()) - 1
    t0 = quiet(W[i0]["s"] - 0.6, W[i0]["s"] - 0.03)
    t1 = min(quiet(W[i1]["e"] + 0.1, min(W[i1]["e"] + 0.9, W[i1 + 1]["s"] - 0.05)) + 0.25, W[i1 + 1]["s"] - 0.05); D = t1 - t0
    fo = max(0.15, min(0.6, t1 - quiet(W[i1]["e"] - 0.05, min(W[i1]["e"] + 0.4, t1 - 0.1))))
    NF = round(D * 30); shots = [n for n in s["show"] if st[n] < t1 and st[n] + SEG[n]["dur"] > t0]
    cuts = [0] + [round((st[n] - t0) * 30) for n in shots[1:]] + [NF]; parts = []; ev = []
    for k, n in enumerate(shots):
        nf = cuts[k + 1] - cuts[k]; o = max(0.0, t0 - st[n]); p = f"{TMP}/s{sid}_{n}.mp4"; piece(s["show"][n], n, o, nf, p); parts.append(p)
        sp = s["show"][n]; lab = CREDIT["film"].get(sp[1]) if sp[0] == "film" else (f"NASA PHOTO · {sp[1].upper()}" if sp[0] == "photo" else "")
        if lab: ev.append(f"Dialogue: 0,{tc(cuts[k]/30)},{tc(cuts[k+1]/30)},Src,,0,0,0,,{lab}")
    open(f"{TMP}/c{sid}.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/c{sid}.txt", "-c", "copy", f"{TMP}/v{sid}.mp4"])
    ev += [f"Dialogue: 0,{tc(0)},{tc(D)},Tag,,0,0,0,,STRAPPED IN · SKYLAB 2",
           f"Dialogue: 0,{tc(0)},{tc(D)},H1,,0,0,0,,{s['h1']}\\N{{\\fs92\\c{AMB}\\bord6}}{s['h2']}",
           f"Dialogue: 0,{tc(D-3.0)},{tc(D)},End,,0,0,0,,{{\\fad(300,0)}}Full episode on the channel: What It Was Like Inside Skylab 2"]
    for g in chunks(W[i0:i1 + 1]):
        for k, w in enumerate(g):
            j = W.index(w); a_ = w["s"] - t0; b_ = (g[k + 1]["s"] if k + 1 < len(g) else min(w["e"] + 0.25, W[j + 1]["s"])) - t0
            txt = " ".join((f"{{\\c{AMB}}}{x['w']}{{\\c&HFFFFFF&}}" if x is w else x["w"]) for x in g)
            ev.append(f"Dialogue: 1,{tc(max(a_,0))},{tc(min(b_,D))},Cap,,0,0,0,,{txt}")
    ass = f"{TMP}/s{sid}.ass"; open(ass, "w").write(HEAD + "\n".join(ev) + "\n")
    out = f"{OUT}/Ep12 Short {sid} - {s['name']}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/v{sid}.mp4", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-i", f"{TMP}/shade.rgba",
         "-ss", f"{t0:.3f}", "-t", f"{D:.3f}", "-i", FINAL, "-filter_complex",
         f"[1:v]loop=-1:1:0,setpts=N/30/TB[sh];[0:v][sh]overlay=0:0:shortest=1,ass={ass},fade=t=out:st={D-0.4:.2f}:d=0.4,format=yuv420p[v];"
         f"[2:a]afade=t=in:d=0.03,afade=t=out:st={D-fo:.2f}:d={fo:.2f}[au]",
         "-map", "[v]", "-map", "[au]", "-frames:v", str(NF), "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print(f"Short {sid}: {t0:.2f}-{t1:.2f} ({D:.1f} s), {len(shots)} shots -> {out}")
