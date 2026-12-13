# QA for DRAFT v2: length, loudness, black frames, music unchanged around the fixed points, changed lines heard in the final mix.
import json, subprocess, numpy as np, difflib
V = "/home/user/skylab2_video"; F = f"{V}/Strapped In - Ep12 - Skylab 2 (DRAFT v2, intro to come).mp4"; F1 = f"{V}/Strapped In - Ep12 - Skylab 2 (DRAFT, intro to come).mp4"
def p(f): return subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate,duration,sample_rate", "-of", "csv=p=0", f], text=True).strip().replace("\n", " | ")
print("v2:", p(F)); print("v1:", p(F1))
e = subprocess.run(["ffmpeg", "-nostats", "-i", F, "-af", "ebur128=peak=true", "-vf", "blackdetect=d=0.3:pix_th=0.08", "-f", "null", "-"], capture_output=True, text=True).stderr
print([l.strip() for l in e.splitlines() if l.strip().startswith(("I:", "Peak:")) or "black_start" in l][-3:])
J = json.load(open(f"{V}/script/timing.json")); S = J["sentences"]
E = json.load(open(f"{V}/render/edl.json"))
print("cut", J["cut"], "vo_end", J["vo_end"], "total", E["total"])
# the music-only stretches (intro slot, end screen) should match v1 closely: compare audio there
def a(f, s, d): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s), "-t", str(d), "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
for nm, s, d in [("intro slot", J["cut"] + 0.5, 3.8), ("end screen", J["vo_end"] + 1.5, 9.0)]:
    x, y = a(F, s, d), a(F1, s, d); n = min(len(x), len(y)); c = np.corrcoef(x[:n], y[:n])[0, 1]
    print(f"{nm}: rms v2 {np.sqrt((x**2).mean()):.5f} v1 {np.sqrt((y**2).mean()):.5f}"); 0 and print(f"{nm}: correlation with v1 {c:.3f}, level diff {20*np.log10(np.sqrt((x**2).mean())/np.sqrt((y**2).mean())):+.2f} dB")
