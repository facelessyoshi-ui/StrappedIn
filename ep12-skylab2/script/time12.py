# Time every sentence of the Ep12 voiceover (v4 takes: v3 with 11 revised lines spliced in) on the final video timeline.
import sys, re, json, subprocess
sys.argv = ["x"]; import os; os.chdir("/home/user/skylab2_video/script/tts")
exec(open("/tmp/claude-0/s/848832491506/scratchpad/vocheck12v3.py").read().split("rep = {}")[0])
EXTRA["schweickart"] = "SH W AY K AA R T"   # new name in the revised Part 5
P = "/home/user/voiceover/ep12/v4/parts/part{}.wav"
def sents(t):
    S = [s for s in re.split(r"(?<=[.?!:\"])\s+(?=[A-Z\"])", t.replace("\n", " ").strip()) if s]; o = []
    for s in S:
        if o and (o[-1].endswith("U.S.S.") or o[-1].endswith(":") or o[-1].endswith("a.m.") or o[-1].endswith("Mr.")): o[-1] += " " + s
        else: o.append(s)
    return o
REV = [("Wites", "Weitz"), ("Skylab, Roman numeral one", "Skylab I"), ("Saturn One-B", "Saturn IB"), ("Saturn Five", "Saturn V"), ("U.S.S.", "USS"), ("Skylab Two", "Skylab 2"), ("Skylab One", "Skylab 1"), ("Apollo Twelve", "Apollo 12"), ("Voskhod One", "Voskhod 1"), ("Soyuz Eleven", "Soyuz 11"), ("Episode One", "Episode 1"), ("March, nineteen sixty-six", "March 1966")]
dur = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", P.format(i)])) for i in range(1, 7)]
GAPS = [1.0, 1.0, 1.0, 1.0, 1.08]   # last gap absorbs 0.08 s so the narration ends where the music expects it
off = []; o = 0
for i, d in enumerate(dur): off.append(o); o += d + (GAPS[i] if i < 5 else 0)
CUT = 45.43   # fixed: the music bed fades around this intro slot
fa = lambda t: t + (4.8 if t >= CUT else 0); out = []
for i in range(1, 7):
    S = sents(open(f"{i}.txt").read()); T = []; sid = []
    for k, s in enumerate(S):
        for w in s.split():
            for t in toks(w): T.append(t); sid.append(k)
    d = Decoder(samprate=16000, beam=1e-100, wbeam=1e-80, pbeam=1e-100, logfn="/dev/null")
    for t in set(T):
        if d.lookup_word(t) is None: d.add_word(t, EXTRA[t], False)
    d.set_align_text(" ".join(T)); d.start_utt(); d.process_raw(raw(P.format(i)), full_utt=True); d.end_utt()
    ws = [s for s in d.seg() if s.word not in ("<s>", "</s>", "<sil>")]; first = {}; last = {}
    for s, k in zip(ws, sid): first.setdefault(k, s.start_frame / 100); last[k] = s.end_frame / 100
    for k, s in enumerate(S):
        for a, b in REV: s = s.replace(a, b)
        out.append({"part": i, "start": round(fa(off[i - 1] + first[k]), 2), "end": round(fa(off[i - 1] + last[k]), 2), "text": s})
total_vo = fa(off[5] + dur[5])
json.dump({"cut": CUT, "parts": dur, "offsets": off, "vo_end": round(total_vo, 2), "sentences": out}, open("/home/user/skylab2_video/script/timing.json", "w"), indent=0)
print("cut", CUT, "VO end", round(total_vo, 2), "sentences", len(out))
