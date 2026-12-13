# Ep12 Shorts: one unbroken clip of the final video each (music exactly as in the video, trimmed only at the ends).
# 1080x1920: blurred fill, the 16:9 picture at y=560, headline above, word-by-word captions below.
import json, subprocess, sys
V = "/home/user/skylab2_video"; SRC = f"{V}/Strapped In - Ep12 - Skylab 2 (1080p).mp4"; OUT = f"{V}/shorts"
W = json.load(open(f"{OUT}/words12.json"))
SH = {
 1: dict(name="They Tried to Fix a Space Station With a Pole", first="Paul Weitz opened", last="for maneuvering.",
         h1="THEIR SPACE STATION WAS BROKEN", h2="THE FIX: A 10-FOOT POLE"),
 2: dict(name="Saved by the World's Most Expensive Beach Umbrella", first="Before they could fix", last="beach umbrella.",
         h1="THE SPACE STATION WAS BAKING", h2="SO THEY OPENED AN UMBRELLA"),
 3: dict(name="The Panel Broke Free and Threw Them Off the Station", first="Without power from", last="proud of that.",
         h1="THEY FREED THE JAMMED PANEL", h2="IT THREW THEM OFF THE STATION"),
}
def find(phrase, after=0):
    p = phrase.split()
    for i in range(len(W) - len(p) + 1):
        if W[i]["s"] >= after and all(W[i + j]["w"].strip(",.?!\"") .lower() == p[j].strip(",.?!\"").lower() for j in range(len(p))): return i
    raise SystemExit(f"not found: {phrase}")
import numpy as np
VO = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/render/vo_timeline.wav", "-ac", "1", "-ar", "1000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def quiet(a, b):   # the quietest 20 ms of the narration between a and b (seconds): a cut there never clips a word
    e = np.convolve(VO ** 2, np.ones(20) / 20, "same"); i0, i1 = int(a * 1000), int(b * 1000); return (i0 + int(np.argmin(e[i0:i1]))) / 1000
def tc(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
AMB = "&H0020B0FF&"
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Tag,Inter,34,&H0020B0FF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,6,0,1,0,3,8,60,60,190,1
Style: H1,Inter Display,66,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,3,8,50,50,280,1
Style: H2,Inter Display,74,&H0020B0FF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,3,8,50,50,370,1
Style: Cap,Inter Display,84,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,6,4,8,60,60,1300,1
Style: End,Inter,40,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,2,0,1,3,2,2,60,60,150,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def chunks(ws):   # caption groups of up to 3 words / 18 characters, broken after punctuation
    g = []
    for w in ws:
        g.append(w)
        if len(g) == 3 or sum(len(x["w"]) + 1 for x in g) > 16 or w["w"][-1] in ".,?!:;\"":
            yield g; g = []
    if g: yield g
for sid in [int(x) for x in sys.argv[1:]] or SH:
    s = SH[sid]; i0 = find(s["first"]); i1 = find(s["last"], W[i0]["s"]) + len(s["last"].split()) - 1
    t0 = quiet(W[i0]["s"] - 0.6, W[i0]["s"] - 0.03)
    t1 = min(quiet(W[i1]["e"] + 0.1, min(W[i1]["e"] + 0.9, W[i1 + 1]["s"] - 0.05)) + 0.25, W[i1 + 1]["s"] - 0.05); D = t1 - t0
    fo = max(0.15, min(0.6, t1 - quiet(W[i1]["e"] - 0.05, min(W[i1]["e"] + 0.4, t1 - 0.1))))   # the fade starts only after the last word
    ev = [f"Dialogue: 0,{tc(0)},{tc(D)},Tag,,0,0,0,,STRAPPED IN · SKYLAB 2",
          f"Dialogue: 0,{tc(0)},{tc(D)},H1,,0,0,0,,{{\\fad(200,0)}}{s['h1']}",
          f"Dialogue: 0,{tc(0)},{tc(D)},H2,,0,0,0,,{{\\fad(200,0)}}{s['h2']}",
          f"Dialogue: 0,{tc(D-3.0)},{tc(D)},End,,0,0,0,,{{\\fad(300,0)}}Full episode on the channel: What It Was Like Inside Skylab 2"]
    ws = W[i0:i1 + 1]
    for g in chunks(ws):
        for k, w in enumerate(g):
            a = w["s"] - t0; b = (g[k + 1]["s"] if k + 1 < len(g) else min(w["e"] + 0.25, (W[W.index(w) + 1]["s"] if W.index(w) + 1 < len(W) else w["e"]))) - t0
            txt = " ".join((f"{{\\c{AMB}}}{x['w']}{{\\c&HFFFFFF&}}" if x is w else x["w"]) for x in g)
            ev.append(f"Dialogue: 1,{tc(max(a,0))},{tc(min(b,D))},Cap,,0,0,0,,{txt}")
    ass = f"{OUT}/short{sid}.ass"; open(ass, "w").write(HEAD + "\n".join(ev) + "\n")
    out = f"{OUT}/Ep12 Short {sid} - {s['name']}.mp4"
    fc = (f"[0:v]split[a][b];[a]scale=3414:1920,crop=1080:1920,boxblur=40:3,eq=brightness=-0.28:saturation=0.8[bg];"
          f"[b]scale=1080:608[fg];[bg][fg]overlay=0:560,ass={ass},fade=t=out:st={D-0.4:.2f}:d=0.4,format=yuv420p[v];"
          f"[0:a]afade=t=in:d=0.03,afade=t=out:st={D-fo:.2f}:d={fo:.2f}[au]")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-t", f"{D:.3f}", "-i", SRC, "-filter_complex", fc, "-map", "[v]", "-map", "[au]",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    print(f"Short {sid}: {t0:.2f}-{t1:.2f} ({D:.1f} s) -> {out}")
