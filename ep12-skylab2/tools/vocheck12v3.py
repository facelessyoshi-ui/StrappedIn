import re, os, sys, json, subprocess, difflib
from pocketsphinx import Decoder
import pocketsphinx
NUM = {"1973": "nineteen seventy three", "1978": "nineteen seventy eight", "1999": "nineteen ninety nine", "1983": "nineteen eighty three",
 "2017": "twenty seventeen", "1979": "nineteen seventy nine", "2009": "two thousand nine", "1966": "nineteen sixty six",
 "25th": "twenty fifth", "14th": "fourteenth", "7th": "seventh", "22nd": "twenty second"}
MD = os.path.join(os.path.dirname(pocketsphinx.__file__), "model/en-us")
EXTRA = {"crewed": "K R UW D", "esperance": "EH S P ER AH N S", "flatulence": "F L AE CH AH L AH N S", "jetpack": "JH EH T P AE K",
 "parasol": "P EH R AH S AO L", "refilling": "R IY F IH L IH NG", "skylab": "S K AY L AE B", "skylab's": "S K AY L AE B Z",
 "spaceflight": "S P EY S F L AY T", "sunshade": "S AH N SH EY D", "teleprinter": "T EH L AH P R IH N T ER", "voskhod": "V AA S K AA D",
 "wites": "W AY T S", "wites's": "W AY T S IH Z", "yegorov": "Y EH G AO R AO F"}
def toks(w):
    w = w.lower().replace("’", "'")
    w = w.replace("a.m.", "a m").replace("u.s.s.", "u s s")
    out = []
    for p in re.split(r"[\s\-]+", w):
        p = p.strip(".,:;!?\"“”()").strip("'")
        if not p: continue
        if p in NUM: out += NUM[p].split(); continue
        out.append(p)
    return out
def raw(f): return subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
rep = {}
for i in sys.argv[1:]:
    text = open(f"{i}.txt").read(); words = text.split()
    T = []; idx = []
    for wi, w in enumerate(words):
        for t in toks(w): T.append(t); idx.append(wi)
    audio = raw(f"/home/user/voiceover/ep12/v3/part{i}.wav")
    d = Decoder(samprate=16000, beam=1e-100, wbeam=1e-80, pbeam=1e-100, logfn="/dev/null")
    for t in set(T):
        if d.lookup_word(t) is None: d.add_word(t, EXTRA[t], False)
    d.set_align_text(" ".join(T)); d.start_utt(); d.process_raw(audio, full_utt=True); d.end_utt()
    seg = [s for s in d.seg()]
    sil = [(s.start_frame/100, s.end_frame/100) for s in seg if s.word == "<sil>" and (s.end_frame - s.start_frame) > 90]
    ws = [s for s in seg if s.word not in ("<s>", "</s>", "<sil>")]
    ok = len(ws) == len(T)
    longw = [(s.word, s.start_frame/100, round((s.end_frame-s.start_frame)/100, 2)) for s in ws if (s.end_frame - s.start_frame) > 110 - 0]
    # free decode
    d2 = Decoder(samprate=16000, logfn="/dev/null")
    for t in set(T):
        if d2.lookup_word(t) is None: d2.add_word(t, EXTRA[t], False)
    d2.start_utt(); d2.process_raw(audio, full_utt=True); d2.end_utt()
    hyp = d2.hyp().hypstr.split() if d2.hyp() else []
    sm = difflib.SequenceMatcher(a=T, b=hyp, autojunk=False)
    gaps = [(" ".join(T[a1:a2]), " ".join(hyp[b1:b2])) for op, a1, a2, b1, b2 in sm.get_opcodes() if op != "equal" and (a2 - a1) >= 3]
    print(f"== part {i}: aligned={ok} ({len(ws)}/{len(T)}), free-decode match {sm.ratio():.2f}")
    print("   long pauses >0.9s:", [(round(a,1), round(b-a,1)) for a, b in sil])
    print("   words >1.1s:", longw)
    for g in gaps: print("   GAP expected:", g[0], "| heard:", g[1])
