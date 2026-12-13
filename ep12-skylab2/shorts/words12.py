# Word-level timing of the Ep12 narration on the final video timeline (for Shorts captions).
import re, json, os, sys
sys.argv = ["x"]; os.chdir("/home/user/skylab2_video/script/tts")
exec(open("/tmp/claude-0/s/848832491506/scratchpad/vocheck12v3.py").read().split("rep = {}")[0])
EXTRA["schweickart"] = "SH W AY K AA R T"
V = "/home/user/skylab2_video"; P = "/home/user/voiceover/ep12/v4/parts/part{}.wav"
TJ = json.load(open(f"{V}/script/timing.json")); off = TJ["offsets"]; CUT = TJ["cut"]
fa = lambda t: t + (4.8 if t >= CUT else 0)
src = open(f"{V}/render/final12.py").read(); exec(src[src.index("STYLE = ["):src.index("WEAK = set(")])
REV = [("Wites", "Weitz"), ("Skylab, Roman numeral one", "Skylab I"), ("Saturn One-B", "Saturn IB"), ("Saturn Five", "Saturn V"), ("U.S.S.", "USS"), ("Skylab Two", "Skylab 2"), ("Skylab One", "Skylab 1"), ("Apollo Twelve", "Apollo 12"), ("Voskhod One", "Voskhod 1"), ("Soyuz Eleven", "Soyuz 11"), ("Episode One", "Episode 1"), ("March, nineteen sixty-six", "March 1966")]
def sents(t):
    S = [s for s in re.split(r"(?<=[.?!:\"])\s+(?=[A-Z\"])", t.replace("\n", " ").strip()) if s]; o = []
    for s in S:
        if o and (o[-1].endswith("U.S.S.") or o[-1].endswith(":") or o[-1].endswith("a.m.") or o[-1].endswith("Mr.")): o[-1] += " " + s
        else: o.append(s)
    return o
out = []; si = 0
for i in range(1, 7):
    S = sents(open(f"{i}.txt").read()); T = []; meta = []
    for k, s in enumerate(S):
        for m in re.finditer(r"\S+", s):
            for t in toks(m.group()): T.append(t); meta.append((k, m.start() / len(s)))
    d = Decoder(samprate=16000, beam=1e-100, wbeam=1e-80, pbeam=1e-100, logfn="/dev/null")
    for t in set(T):
        if d.lookup_word(t) is None: d.add_word(t, EXTRA[t], False)
    d.set_align_text(" ".join(T)); d.start_utt(); d.process_raw(raw(P.format(i)), full_utt=True); d.end_utt()
    ws = [s for s in d.seg() if s.word not in ("<s>", "</s>", "<sil>")]; assert len(ws) == len(T), i
    for k, s in enumerate(S):
        tk = [(rel, fa(off[i - 1] + w.start_frame / 100), fa(off[i - 1] + w.end_frame / 100)) for (kk, rel), w in zip(meta, ws) if kk == k]
        disp = TJ["sentences"][si]["text"]; si += 1
        for a, b in STYLE: disp = disp.replace(a, b)
        words = list(re.finditer(r"\S+", disp)); row = []
        for m in words:
            rel = m.start() / len(disp); best = min(tk, key=lambda x: abs(x[0] - rel)); row.append([m.group(), round(best[1], 2)])
        for j in range(len(row)):   # keep start times in order; end = next word's start (or the last token's end)
            if j and row[j][1] < row[j - 1][1]: row[j][1] = row[j - 1][1]
        for j, r in enumerate(row): out.append({"w": r[0], "s": r[1], "e": row[j + 1][1] if j + 1 < len(row) else round(tk[-1][2], 2)})
json.dump(out, open(f"{V}/shorts/words12.json", "w"), indent=0)
print("words", len(out), "sentences", si)
