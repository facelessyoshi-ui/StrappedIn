# Ep12 Shorts v3 (music edits approved for Shorts only): cold open on the payoff line, then the setup.
# Sound: phrases of the final mix joined with 60 ms crossfades at silent points (+ real 1973 radio in Short 1).
# Picture: full-screen NASA film/photos re-framed from Ep12's sources; our diagram cards as large panels.
import json, subprocess, sys, os, numpy as np, wave
src = open("/home/user/skylab2_video/shorts/mk12v.py").read(); exec(src[:src.index("for sid in")])   # piece(), find(), quiet(), chunks(), shade, paths
SR = 48000; XF = 0.06
RNG = np.random.default_rng(7)
def _bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
def whoosh(d=0.42):   # filtered noise rising into the cut, panned left to right
    n = int(d * SR); t = np.arange(n) / n; x = RNG.standard_normal(n); y = np.zeros(n)
    for k, (a, b) in enumerate([(0, .3), (.3, .55), (.55, .75), (.75, 1)]):
        m = (t >= a) & (t < b); y[m] = _bp(x, 400 * 1.8 ** k, 400 * 1.8 ** k * 2.4)[m]
    env = np.where(t < 0.8, (t / 0.8) ** 2, np.clip((1 - t) / 0.2, 0, 1)); y = y / (np.abs(y).max() + 1e-9) * env
    return np.stack([y * (1 - 0.6 * t), y * (0.4 + 0.6 * t)], 1)
def hit(d=0.6):       # low thump with a short noise crack
    n = int(d * SR); t = np.arange(n) / SR; f = 42 + 30 * np.exp(-t / 0.08)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22) + _bp(RNG.standard_normal(n), 150, 2500) * np.exp(-t / 0.03) * 0.6
    y /= np.abs(y).max(); return np.stack([y, y], 1)
def add(au, x, at, gain_db):
    i = int(at * SR); x = x[: max(0, len(au) - i)] * 10 ** (gain_db / 20); au[i:i + len(x)] += x
def panel_big(n, o, nf, out):   # the episode's 16:9 card, centre 4:3 crop, 1080x810, over a blur
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{o:.3f}", "-i", f"{R}/seg/s{n:03d}.mp4", "-filter_complex",
         "[0:v]split[a][b];[a]scale=3414:1920,crop=1080:1920,boxblur=40:3,eq=brightness=-0.3:saturation=0.8[bg];[b]crop=1440:1080:240:0,scale=1080:810[fg];[bg][fg]overlay=0:470,setsar=1",
         "-frames:v", str(nf), *ENC, out])
def punch(inp, out, nf):        # quick 10% punch-in over the first 0.3 s, then a slow drift
    run(["ffmpeg", "-v", "error", "-y", "-i", inp, "-vf", "scale=2160:3840,zoompan=z='if(lt(on,9),1+0.1*on/9,1.1+0.0006*(on-9))':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,setsar=1",
         "-frames:v", str(nf), *ENC, out])
def mix_audio(a, b):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", FINAL, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
def radio_audio(a, b):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f"{SRCV}/first40days.mp4", "-ac", "1", "-ar", str(SR),
                     "-af", "highpass=f=250,lowpass=f=3400", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    return np.stack([x, x], 1)
RD = {"film": "first40days.mp4"}
SH = {
 1: dict(name="They Tried to Fix a Space Station With a Pole", h1="THEIR STATION BROKE", h2="THE FIX: A POLE", after=180, keys="brand-new pole pole, doctor. hooked legs legs. 40 gave", hits=["doctor."],
         parts=[("vo", "A brand-new space", "by a doctor.", {49: ("wide",)}, [(("photo", "sl2-04-248", 0.42, 0.5, 1.0), 2.4), (("card", 47), None)]),
                ("radio", 544.5, 548.2, ("film", "first40days.mp4", 544.5, 9.0, 0.5)),
                ("vo", "You tried to fix", "a hooked pole.", {45: ("photo", "sl2-04-248", 0.42, 0.5, 1.0)}),
                ("vo", "Paul Weitz opened", "onto his legs.", {47: ("panel",), 48: ("panel",)}),
                ("vo", "After 40 minutes,", "they gave up.", {50: ("film", "first40days.mp4", 620.0, 4.0, 0.45)})]),
 2: dict(name="Saved by the World's Most Expensive Beach Umbrella", h1="THE STATION WAS COOKING", h2="THE FIX: AN UMBRELLA", after=240, keys="umbrella. umbrella parasol, cool fix-it fix-it. airlock, worked.", hits=["umbrella."],
         parts=[("vo", "America's first space station had", "beach umbrella.", {66: ("photo", "sl2-07-651", 0.5, 0.61, 2.2)}),
                ("vo", "You put up a", "from the inside.", {58: ("photo", "7042380", 0.5, 0.5, 1.6)}),
                ("vo", "Before they could fix", "the station down.", {59: ("wide",)}),
                ("vo", "The answer came from", "like an umbrella.", {60: ("photo", "S69-38766", 0.7, 0.5, 1.0), 61: ("photo", "s73-26401", 0.55, 0.45, 1.0)}),
                ("vo", "Once they were inside,", "it up outside.", {62: ("photo", "sl2-01-111", 0.5, 0.5, 1.0), 63: ("photo", "0101902", 0.5, 0.5, 1.0)}),
                ("vo", "It worked.", "could live with.", {64: ("photo", "7042380", 0.5, 0.5, 1.8)})]),
 3: dict(name="The Panel Broke Free and Threw Them Off the Station", h1="THEY FREED THE PANEL", h2="IT THREW THEM OFF", after=300, keys="threw broke loose, suddenly tethers brute force. proud", hits=["threw"],
         parts=[("vo", "When the panel finally", "off the station.", {73: ("film", "first40days.mp4", 948.0, 8.0, 0.5)}),
                ("vo", "Without power from", "to free it.", {70: ("photo", "S73-27182", 0.5, 0.5, 1.0), 71: ("photo", "sl2-100-799", 0.42, 0.5, 1.0)}),
                ("vo", "Their safety tethers", "finished the job.", {74: ("photo", "s73-27562", 0.5, 0.5, 1.0), 75: ("film", "first40days.mp4", 968.0, 8.0, 0.5)}),
                ("vo", "Conrad had freed", "proud of that.", {77: ("film", "spacestation1.mp4", 260.0, 6.0, 0.5)})]),
}
HEAD = HEAD.replace("Style: H1,Inter Display,72,", "Style: H1,Inter Display,70,").replace(
    "Style: End,", "Style: Sub,Inter,34,&H00FFFFFF,&H000000FF,&H001721E6,&H001721E6,-1,0,0,0,100,100,2,0,3,12,0,2,60,60,330,1\nStyle: Radio,Inter,40,&H0020B0FF,&H000000FF,&H64000000,&H64000000,-1,0,0,0,100,100,5,0,3,12,0,8,60,60,1340,1\nStyle: End,")
for sid in [int(x) for x in sys.argv[1:]] or SH:
    s = SH[sid]; ranges = []
    for p in s["parts"]:
        if p[0] == "vo":
            i0 = find(p[1], s.get("after", 0)); i1 = find(p[2], W[i0]["s"]) + len(p[2].split()) - 1
            a = quiet(W[i0]["s"] - 0.5, W[i0]["s"] - 0.03); b = min(quiet(W[i1]["e"] + 0.05, min(W[i1]["e"] + 0.6, W[i1 + 1]["s"] - 0.05)) + 0.15, W[i1 + 1]["s"] - 0.05)
            ranges.append(dict(kind="vo", a=a, b=b, i0=i0, i1=i1, show=p[3], vis=p[4] if len(p) > 4 else None))
        else: ranges.append(dict(kind="radio", a=p[1], b=p[2], spec=p[3]))
    # sound: join with equal-power crossfades
    au = None; starts = []
    for r in ranges:
        x = mix_audio(r["a"], r["b"]) if r["kind"] == "vo" else radio_audio(r["a"], r["b"])
        if r["kind"] == "radio":   # match the radio to the narration's speech level
            ref = mix_audio(ranges[0]["a"], ranges[0]["b"]); x = x * (np.sqrt((ref ** 2).mean()) / (np.sqrt((x ** 2).mean()) + 1e-9)) * 0.9
        if au is None: starts.append(0.0); au = x; continue
        n = int(XF * SR); starts.append(len(au) / SR - XF); w = np.linspace(0, np.pi / 2, n)[:, None]
        au = np.concatenate([au[:-n], au[-n:] * np.cos(w) + x[:n] * np.sin(w), x[n:]])
    au = au.copy()
    for k in range(1, len(ranges)): add(au, whoosh(), starts[k] + XF / 2 - 0.36, -17)   # whoosh peaks into each cut
    for hw in s.get("hits", []):
        for k, r in enumerate(ranges):
            if r["kind"] != "vo": continue
            ws = [w for w in W[r["i0"]:r["i1"] + 1] if w["w"].lower() == hw.lower()]
            if ws: add(au, hit(), starts[k] + ws[0]["s"] - r["a"], -11); break
    D = len(au) / SR; NF = int(D * 30); f = int(0.12 * SR); au[-f:] *= np.linspace(1, 0, f)[:, None]; au[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))[:, None]
    wf = wave.open(f"{TMP}/a{sid}.wav", "wb"); wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((np.clip(au, -1, 1) * 32767).astype(np.int16).tobytes()); wf.close()
    # picture: per range, its shots (or the radio film) on the short's own timeline
    parts = []; ev = []; cut = 0
    for k, r in enumerate(ranges):
        r0 = starts[k] + (XF / 2 if k else 0); r1 = starts[k + 1] + XF / 2 if k + 1 < len(ranges) else D
        f0, f1 = round(r0 * 30), (round(r1 * 30) if k + 1 < len(ranges) else NF)
        if r["kind"] == "radio":
            segs = [(None, f0, f1, 0.0)]
        elif r.get("vis"):   # an explicit picture sequence for this phrase: (spec, seconds), the last one fills the rest
            segs = []; g = f0
            for q, (vs, secs) in enumerate(r["vis"]):
                g1 = f1 if secs is None or q == len(r["vis"]) - 1 else min(f1, g + round(secs * 30)); segs.append((("V", vs), g, g1, 0.0)); g = g1
        else:
            ns = [n for n in r["show"] if st[n] < r["b"] and st[n] + SEG[n]["dur"] > r["a"]]
            bounds = [f0] + [f0 + round((st[n] - r["a"] + (XF / 2 if k else 0) - (0)) * 30) for n in ns[1:]] + [f1]
            segs = [(n, bounds[j], bounds[j + 1], max(0.0, r["a"] - st[n]) + (bounds[j] - f0) / 30 * 0 ) for j, n in enumerate(ns)]
        for j, (n, g0, g1, o) in enumerate(segs):
            nf = g1 - g0
            if nf <= 0: continue
            pth = f"{TMP}/c{sid}_{k}_{j}.mp4"
            if isinstance(n, tuple):
                vs = n[1]
                if vs[0] == "card": panel_big(vs[1], 0.0, nf, pth)
                else: piece(vs, 49, 0.0, nf, pth)
                if k == 0 and j == 0 and vs[0] != "card": punch(pth, pth.replace(".mp4", "p.mp4"), nf); pth = pth.replace(".mp4", "p.mp4")
                parts.append(pth); lab = f"NASA PHOTO · {vs[1].upper()}" if vs[0] == "photo" else ""
                if lab: ev.append(f"Dialogue: 0,{tc(g0/30)},{tc(g1/30)},Src,,0,0,0,,{lab}")
                continue
            if n is None: spec = r["spec"]; piece(spec, 72, 0.0, nf, pth) if False else run(["ffmpeg", "-v", "error", "-y", "-ss", f"{spec[2]:.3f}", "-t", f"{nf / 30 + 0.3:.3f}", "-i", f"{SRCV}/{spec[1]}", "-vf", f"{FCROP[spec[1]]},fps=30,scale=2560:1920,crop=1080:1920:740:0,setsar=1", "-frames:v", str(nf), *ENC, pth])
            else:
                sp = r["show"][n]; o = max(0.0, r["a"] - st[n]) if j == 0 else 0.0
                if sp[0] == "panel": panel_big(n, o, nf, pth)
                elif sp[0] == "wide": piece(("panel",), n, o, nf, pth)   # photo with our label: whole 16:9 frame, so nothing is cropped
                else: piece(sp, n, o, nf, pth)
            if k == 0 and j == 0 and (n is None or r["show"][n][0] not in ("panel", "wide")):
                punch(pth, pth.replace(".mp4", "p.mp4"), nf); pth = pth.replace(".mp4", "p.mp4")
            parts.append(pth)
            if n is None: lab = "REAL 1973 RADIO · SKYLAB 2 · FILM: NASA, THE FIRST 40 DAYS"
            else:
                sp = r["show"][n]; lab = CREDIT["film"].get(sp[1]) if sp[0] == "film" else (f"NASA PHOTO · {sp[1].upper()}" if sp[0] == "photo" else "")
            if lab: ev.append(f"Dialogue: 0,{tc(g0/30)},{tc(g1/30)},Src,,0,0,0,,{lab}")
        if r["kind"] == "radio": ev.append(f"Dialogue: 1,{tc(f0/30)},{tc(f1/30)},Radio,,0,0,0,,{{\\fad(120,120)}}REAL 1973 RADIO")
        else:
            for g in chunks(W[r["i0"]:r["i1"] + 1]):
                for q, w in enumerate(g):
                    jj = W.index(w); a_ = starts[k] + (w["s"] - r["a"]); b_ = starts[k] + ((g[q + 1]["s"] if q + 1 < len(g) else min(w["e"] + 0.25, W[jj + 1]["s"])) - r["a"])
                    KEYS = set(s.get("keys", "").lower().split())
                    def fmt(x):
                        key = x["w"].lower() in KEYS or x["w"].lower().strip(",.?!\"") in KEYS or x["w"].lower().strip("\"") in KEYS
                        if key and x is w: return f"{{\\c{AMB}\\fscx165\\fscy165\\t(0,140,\\fscx135\\fscy135)}}{x['w'].upper()}{{\\c&HFFFFFF&\\fscx100\\fscy100}}"
                        if key: return f"{{\\c{AMB}\\fscx135\\fscy135}}{x['w'].upper()}{{\\c&HFFFFFF&\\fscx100\\fscy100}}"
                        if x is w: return f"{{\\c{AMB}}}{x['w']}{{\\c&HFFFFFF&}}"
                        return x["w"]
                    txt = " ".join(fmt(x) for x in g)
                    ev.append(f"Dialogue: 1,{tc(max(a_, f0/30))},{tc(min(b_, f1/30))},Cap,,0,0,0,,{txt}")
    open(f"{TMP}/c{sid}.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/c{sid}.txt", "-c", "copy", f"{TMP}/v{sid}.mp4"])
    ev += [f"Dialogue: 0,{tc(0)},{tc(D)},Tag,,0,0,0,,STRAPPED IN · SKYLAB 2",
           f"Dialogue: 0,{tc(0)},{tc(D)},H1,,0,0,0,,{s['h1']}\\N{{\\fs88\\c{AMB}\\bord6}}{s['h2']}",
           f"Dialogue: 2,{tc(5.0)},{tc(8.0)},Sub,,0,0,0,,{{\\fad(150,200)\\fscx80\\fscy80\\t(0,180,\\fscx100\\fscy100)}}SUBSCRIBE · A NEW MISSION EVERY WEEK",
           f"Dialogue: 0,{tc(D-3.0)},{tc(D)},End,,0,0,0,,{{\\fad(300,0)}}Full episode on the channel: What It Was Like Inside Skylab 2"]
    ass = f"{TMP}/c{sid}.ass"; open(ass, "w").write(HEAD + "\n".join(ev) + "\n")
    out = f"{OUT}/Ep12 Short {sid} - {s['name']}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/v{sid}.mp4", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-i", f"{TMP}/shade.rgba", "-i", f"{TMP}/a{sid}.wav",
         "-filter_complex", f"[1:v]loop=-1:1:0,setpts=N/30/TB[sh];[0:v][sh]overlay=0:0:shortest=1,ass={ass},format=yuv420p[v];[2:a]alimiter=limit=0.85:level=0[au]",
         "-map", "[v]", "-map", "[au]", "-frames:v", str(NF), "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print(f"Short {sid}: {D:.1f} s, {len(ranges)} parts, {len(parts)} shots -> {out}")
