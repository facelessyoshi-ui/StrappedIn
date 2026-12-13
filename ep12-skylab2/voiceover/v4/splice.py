# Ep12 v4: replace only the changed sentences in the v3 part takes, keep every part's exact length.
import json, subprocess, numpy as np, wave, re
exec(open("/tmp/claude-0/s/848832491506/scratchpad/al.py").read())
V3 = "/home/user/voiceover/ep12/v3"; V4 = "/home/user/voiceover/ep12/v4"; SR = 44100
OLD_TTS = "/home/user/skylab2_video/versions/v1_dec7/script/tts/{}.txt"
S = json.load(open(f"{V4}/snippets.json")); SP = json.load(open(f"{V4}/take_spans.json"))
OLD = {"p1_toxic": "As it heats up, toxic materials are leaking into the air inside.",
 "p2_kerwin": "The science pilot was Joseph Kerwin, forty-one, a Navy flight surgeon.",
 "p2_easy": "Fixing the station was going to be the easy part.",
 "p3_pole": "Paul Wites opened the hatch, leaned out, and tried to pull the jammed solar panel free with a ten-foot pole with a hook on the end.",
 "p5_power": "Without that jammed solar panel, the next two crews wouldn't be able to do their main experiments.",
 "p5_rehearse": "They had rehearsed it in a huge water tank at NASA's Marshall Space Flight Center.",
 "p5_stood": "So Skylab astronauts usually stood up to eat.",
 "p5_toilet": "And gas in the drinking water added to the flatulence. Again. Even the toilet got good reviews.",
 "p5_exercise": "The day started at six a.m. and ended at ten at night, with up to ninety minutes of exercise in between.",
 "p6_docking": "Three years before the Moon landing, Neil Armstrong pulls off America's first docking of two spacecraft in orbit."}
def rd(f):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); return x
def wr(f, x):
    w = wave.open(f, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.clip(x, -32768, 32767).astype(np.int16).tobytes()); w.close()
def span(T, ws, target):
    tt = [t for w in target.split() for t in toks(w)]
    k = next(k for k in range(len(T)) if T[k:k + len(tt)] == tt)
    a = ws[k].start_frame / 100; b = ws[k + len(tt) - 1].end_frame / 100
    pa = ws[k - 1].end_frame / 100 if k > 0 else 0.0
    nb = ws[k + len(tt)].start_frame / 100 if k + len(tt) < len(ws) else None
    return a, b, pa, nb
def pad(a, b, pa, nb, total):   # extend into the neighbouring silence: half the gap, at most 0.08 s
    lo = a - min(0.08, (a - pa) / 2); hi = b + min(0.08, ((nb if nb is not None else total) - b) / 2)
    return max(lo, 0), min(hi, total)
def rms_voiced(x):
    f = x[: len(x) // 1024 * 1024].reshape(-1, 1024); e = np.sqrt((f ** 2).mean(1)); return np.sqrt((e[e > e.max() * 0.1] ** 2).mean())
log = {}
for part in sorted({s["part"] for s in S}):
    ratio = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{V3}/raw{part}.wav"])) / \
            float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{V3}/part{part}.wav"]))
    x = rd(f"{V3}/part{part}.wav"); L = len(x); tot = L / SR
    T, ws, _ = align(f"{V3}/part{part}.wav", open(OLD_TTS.format(part)).read())
    assert len(ws) == len(T), ("old part alignment", part)
    reps = []
    for s in [s for s in S if s["part"] == part]:
        oa, ob, opa, onb = span(T, ws, OLD[s["id"]]); o0, o1 = pad(oa, ob, opa, onb, tot)
        # new take: cut the target sentence, stretch by the same factor as the rest of the part
        tw = f"{V4}/takes/{s['id']}.wav"; tT, tws, _ = align(tw, s["text"].replace("[long-break]", ""))
        na, nb_, npa, nnb = span(tT, tws, s["target"]); ttot = len(rd(tw)) / SR; n0, n1 = pad(na, nb_, npa, nnb, ttot)
        cut = f"{V4}/takes/{s['id']}_cut.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tw, "-af", f"atrim={n0:.3f}:{n1:.3f},asetpts=PTS-STARTPTS,atempo={ratio:.5f}", "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", cut], check=True)
        y = rd(cut); old = x[int(o0 * SR):int(o1 * SR)]
        g = rms_voiced(old) / rms_voiced(y); g = float(np.clip(g, 10 ** (-3 / 20), 10 ** (3 / 20))); y = y * g
        fl = int(0.005 * SR); y[:fl] *= np.linspace(0, 1, fl); y[-fl:] *= np.linspace(1, 0, fl)
        reps.append((int(o0 * SR), int(o1 * SR), y))
        log[s["id"]] = {"part": part, "old_span": [round(o0, 3), round(o1, 3)], "old_len": round(o1 - o0, 3), "new_len": round(len(y) / SR, 3), "gain_db": round(20 * np.log10(g), 2)}
    # splice, last replacement first so earlier indices stay valid
    for a, b, y in sorted(reps, key=lambda r: -r[0]): x = np.concatenate([x[:a], y, x[b:]])
    delta = (len(x) - L) / SR
    # keep the part's exact length: take (or give) the difference from the pauses outside the replaced lines, in proportion
    T2 = None; fr = 441; e = np.sqrt((x[: len(x) // fr * fr].reshape(-1, fr) ** 2).mean(1)); quiet = e < 10 ** (-48 / 20) * 32768
    gaps = []; i = 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if (j - i) * 0.01 >= 0.40 and i > 0 and j < len(quiet): gaps.append((i * fr, j * fr))
            i = j
        else: i += 1
    # never touch silence inside or right next to a new line
    shift = 0; newr = []
    for a, b, y in sorted(reps, key=lambda r: r[0]): newr.append((a + shift, a + shift + len(y))); shift += len(y) - (b - a)
    gaps = [(a, b) for a, b in gaps if all(b <= r0 - int(0.0 * SR) or a >= r1 for r0, r1 in newr)]
    need = len(x) - L; avail = sum(max(0, (b - a) - int(0.35 * SR)) for a, b in gaps)
    assert need <= avail, ("not enough pause room", part, need / SR, avail / SR)
    edits = []
    for a, b in gaps:
        share = round(need * (b - a) / sum(b2 - a2 for a2, b2 in gaps)) if need < 0 else round(need * max(0, (b - a) - int(0.35 * SR)) / avail)
        edits.append((a, b, share))
    corr = need - sum(s for *_, s in edits); a, b, s = edits[-1]; edits[-1] = (a, b, s + corr)
    for a, b, s in sorted(edits, key=lambda r: -r[0]):
        m = (a + b) // 2
        if s > 0: x = np.concatenate([x[:m - s // 2], x[m - s // 2 + s:]])
        elif s < 0: x = np.concatenate([x[:m], x[m - (-s):m], x[m:]]) if (-s) <= (b - a) // 2 else np.concatenate([x[:m], np.zeros(-s, np.float32), x[m:]])
    assert len(x) == L, (len(x), L)
    wr(f"{V4}/parts/part{part}.wav", x)
    print(f"part {part}: stretch {ratio:.5f}, lines {len(reps)}, net {delta:+.2f}s taken from {len(gaps)} pauses (avg {delta/len(gaps)*1000:+.0f} ms each), length kept {L/SR:.3f}s")
json.dump(log, open(f"{V4}/splice_log.json", "w"), indent=1)
for k, v in log.items(): print(k, v)
