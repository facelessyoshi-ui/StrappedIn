# Join the Ep12 segments, lay the voiceover on the final timeline (gap for the channel intro), loudnorm to -14 LUFS, mux, write SRT.
import json, os, subprocess, re
R = "/home/user/skylab2_video/render"; V = "/home/user/skylab2_video"; VO = f"{R}/vo_proc.wav"   # Ethan voiceover after the EQ/de-ess/compression chain in vo_chain.txt
E = json.load(open(f"{R}/edl.json")); CUT = E["cut"]; T = E["total"]; IN = 4.8
J_end = json.load(open(f"{V}/script/timing.json"))["vo_end"]
INTRO = os.environ.get("INTRO")       # a video holding the channel intro (the Ep11 file); INTRO_SS says where it starts
MUSIC = os.environ.get("MUSIC")       # music bed, when it's back
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    return r.stderr
segs = [f"{R}/seg/s{s['n']:03d}.mp4" for s in E["segs"]]
INTRO_SS = float(os.environ.get("INTRO_SS", "46.2"))   # where the 4.8-second intro starts in the source (Ep11: 0:46.2-0:51.0)
if INTRO:
    k = next(i for i, s in enumerate(E["segs"]) if s["vis"].startswith("4.8-second channel intro"))
    ph = segs[k]; nf = int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", ph]).strip())
    hold = nf / 30 - IN   # the slot runs a few frames past 4.8 s to the next sentence: hold the intro's last frame
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{INTRO_SS}", "-t", f"{IN}", "-i", INTRO, "-vf",
         f"scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration={max(hold, 0) + 0.2:.3f}",
         "-frames:v", str(nf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-an", f"{R}/seg/intro.mp4"])
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{INTRO_SS}", "-t", f"{IN}", "-i", INTRO, "-vn", "-ac", "2", "-ar", "48000", f"{R}/intro_audio.wav"])
    segs[k] = f"{R}/seg/intro.mp4"
open(f"{R}/concat.txt", "w").write("".join(f"file '{x}'\n" for x in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{R}/concat.txt", "-c", "copy", f"{R}/video_only.mp4"])
d = int(CUT * 1000); di = int((CUT + IN) * 1000)
fc = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit[a][b];[a]atrim=0:{CUT},asetpts=PTS-STARTPTS[a1];"
      f"[b]atrim=start={CUT},asetpts=PTS-STARTPTS,adelay={di}|{di}[b1];[a1][b1]amix=inputs=2:normalize=0:duration=longest,apad[vo]")
run(["ffmpeg", "-v", "error", "-y", "-i", VO, "-filter_complex", fc, "-map", "[vo]", "-t", f"{T}", "-ar", "48000", f"{R}/vo_timeline.wav"])
ins = ["-i", f"{R}/vo_timeline.wav"]; fc = "[0:a]anull[vo]"; mix = "[vo]"
if MUSIC:
    END = J_end + 0.3; up = 10 ** (7 / 20)
    vol = f"if(lt(t,{END}),1,min(1+({up}-1)*(t-{END})/0.6,{up}))"
    ins += ["-i", MUSIC]
    fc += (f";[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit[m1][m2];[m1]atrim=0:{CUT},afade=t=in:d=1.5,afade=t=out:st={CUT-1.5}:d=1.5[ma];"
           f"[m2]atrim=start={CUT},asetpts=PTS-STARTPTS,afade=t=in:d=2,adelay={di}|{di}[mb];[ma][mb]concat=n=2:v=0:a=1,apad,atrim=0:{T},volume=-22.5dB,volume='{vol}':eval=frame,afade=t=out:st={T-3:.2f}:d=3[mu];"
           f"[vo]asplit[v1][v2];[mu][v2]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=400[dk];[v1][dk]amix=inputs=2:normalize=0:duration=first[mx]")
    mix = "[mx]"
if INTRO:
    ins += ["-i", f"{R}/intro_audio.wav"]; ii = len(ins) // 2 - 1
    fc += f";[{ii}:a]afade=t=in:d=0.02,afade=t=out:st={IN - 0.05}:d=0.05,adelay={d}|{d},apad[ia];{mix}[ia]amix=inputs=2:normalize=0:duration=first[mi]"
    mix = "[mi]"
fc += f";{mix}alimiter=limit=0.95[pre]"
run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[pre]", "-t", f"{T}", "-ar", "48000", f"{R}/mix_pre.wav"])
e = run(["ffmpeg", "-v", "info", "-i", f"{R}/mix_pre.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
ln = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/mix_pre.wav", "-af", f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={ln['input_i']}:measured_TP={ln['input_tp']}:measured_LRA={ln['input_lra']}:measured_thresh={ln['input_thresh']}:offset={ln['target_offset']}:linear=true", "-ar", "48000", f"{R}/mix_final.wav"])
OUT = os.environ.get("OUT") or f"{V}/Strapped In - Ep12 - Skylab 2 (" + ("1080p" if INTRO and MUSIC else ("DRAFT, no intro" if MUSIC else "DRAFT, no intro or music")) + ").mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/video_only.mp4", "-i", f"{R}/mix_final.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{T}", "-movflags", "+faststart", OUT])
# subtitles: numerals and house style first, then one cue per sentence (split into two-line cues of up to 92 characters),
# each cue wrapped to at most two lines (single line up to 50 characters, 54 at most), never breaking right after a small word like "a" or "was"
SRT = os.environ.get("SRT") or f"{V}/Ep12 - subtitles (English).srt"
J = json.load(open(f"{V}/script/timing.json"))
STYLE = [("three hours and twenty-five minutes", "3 hours and 25 minutes"), ("forty-two", "42"), ("forty-one", "41"), ("Weitz, forty,", "Weitz, 40,"), ("forty minutes", "40 minutes"),
     ("twenty-eight days", "28 days"), ("four hundred and twenty", "420"), ("fifteen meters", "15 meters"), ("fifty feet", "50 feet"), ("six a.m.", "6 a.m."), ("ten at night", "10 at night"),
     ("twenty-nine thousand", "29,000"), ("thirty-six books and", "36 books, and"), ("a hundred and seventy-one", "171"), ("sixty-nine", "69"), ("eighty-five", "85"),
     ("ten-thousand-dollar", "10,000-dollar"), ("four percent", "4 percent"), ("ten miles", "10 miles"), ("four hundred Australian", "400 Australian"), ("four-hundred-dollar", "400-dollar"),
     ("five-hundred-dollar", "500-dollar"), ("ten-foot", "10-foot"), ("waited ten days", "waited 10 days"), ("again ten years", "again 10 years"),
     ("Forks, food containers and", "Forks, food containers, and"), ('"Mr. Fix It".', '"Mr. Fix-It."'), ('"Skylab Repellent", with', '"Skylab Repellent," with'),
     ("Medal of Honor, for saving", "Medal of Honor for saving"), ("Next time: March 1966.", "Next time, March 1966.")]
WEAK = set("a an the to of was were is be his her its their our your my and or but by with on in at for from that who which than as into had has have would could will very more".split())
START = set("with to in on at for from by through using and but or who which that while as about around into before after than because when where was were is had has would could".split())
ARTS = set("the a an".split())
PHRASAL = set("called pulls put took made gave broke threw flew picked set get got stood".split())
UNIT = set("hours minutes days years feet miles meters percent dollars books frames pints towels off up".split())
FUNC = WEAK | START
def best_break(words, maxlen, bw=0.5):
    best = None
    for i in range(1, len(words)):
        l, r = " ".join(words[:i]), " ".join(words[i:])
        pw, nw = words[i - 1], words[i]; prev = pw.lower().strip(",.;:!?\"'"); nxt = nw.lower().strip(",.;:!?\"'")
        sc = bw * abs(len(l) - len(r)) + 1000 * (max(len(l), len(r)) > maxlen)
        if pw[-1] in ".!?": sc -= 45
        elif pw[-1] in ",;:": sc -= 25 + 10 * (nxt in START)
        else:
            if prev in WEAK: sc += 60
            if nxt in UNIT: sc += 50
            if pw[0].isupper() and nw[0].isupper() and i > 1: sc += 50          # names: Jack Kinzler, Neil Armstrong
            if pw[0].isupper() and nxt == "of": sc += 50                         # Medal of Honor
            if prev in PHRASAL and nxt in ("in", "off", "up", "on", "out", "back", "down", "around"): sc += 40
            if any(c.isdigit() for c in pw): sc += 30                            # never end a line on a bare number: "10 / at night"
            if pw.endswith("'s"): sc += 40                                        # "a radio host's / listeners"
            if nxt.endswith("ed") and prev not in FUNC: sc -= 10                 # "calculation error / dropped"
            if nxt == "and": sc += 10                                            # "space and life sciences", "NASA and the Navy"
            if nxt in START: sc -= 20
            elif nxt in ARTS: sc -= 8
            elif prev not in FUNC: sc += 15                                       # inside a phrase
        if pw.rstrip(",").endswith(("th", "st", "nd", "rd")) and nw[:2] in ("19", "20"): sc += 80   # May 14th, 1973
        if min(len(l), len(r)) < 12: sc += 30                                     # no orphan scraps like "to eat."
        if best is None or sc < best[0]: best = (sc, i)
    return best[1]
def split_cues(txt):
    if len(txt) <= 92: return [txt]
    w = txt.split(); i = best_break(w, 92, 0.3); return split_cues(" ".join(w[:i])) + split_cues(" ".join(w[i:]))
def wrap(txt):
    if len(txt) <= 50: return txt
    w = txt.split(); i = best_break(w, 54); return " ".join(w[:i]) + "\n" + " ".join(w[i:])
def tc(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round((t%1)*1000)) % 1000:03d}"
cues = []
for s in J["sentences"]:
    txt = s["text"]
    for a_, b_ in STYLE: txt = txt.replace(a_, b_)
    a, b = s["start"], s["end"] + 0.25; parts = split_cues(txt); n = sum(len(p) for p in parts)
    nxt = next((x["start"] - 0.02 for x in J["sentences"] if x["start"] > s["start"]), b)   # the next sentence cuts this one short
    if len(txt) / (min(b, nxt) - a) > 20 and cues: a = max(a - 0.4, cues[-1][1] + 0.05)   # a fast sentence may appear up to 0.4 s early, into an empty screen
    t = a
    for p in parts:
        e = t + (b - a) * len(p) / n; cues.append((t, e, p)); t = e
cues = [(a, min(b, cues[i + 1][0] - 0.02) if i + 1 < len(cues) else b, x) for i, (a, b, x) in enumerate(cues)]
# a cue that reads faster than 20 characters a second stays up into the pause after it (never into the next cue)
cues = [(a, max(b, min(a + len(x) / 20.0, cues[i + 1][0] - 0.05 if i + 1 < len(cues) else a + len(x) / 20.0)), x) for i, (a, b, x) in enumerate(cues)]
open(SRT, "w").write("\n".join(f"{i+1}\n{tc(a)} --> {tc(b)}\n{wrap(x)}\n" for i, (a, b, x) in enumerate(cues)))
print(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT], text=True).strip(), "s;", len(cues), "cues ->", SRT)
