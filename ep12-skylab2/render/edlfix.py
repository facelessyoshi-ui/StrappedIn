# Re-apply the fixes made after the first render (checked against frames).
import json
P = "/home/user/skylab2_video/render/edl.json"; E = json.load(open(P)); s0 = E["segs"][0]
s0["dur"] = round(s0["dur"] + s0["start"], 3); s0["start"] = 0.0
for s in E["segs"]:
    n = s["n"]
    if n == 6: s["t"] = 776.0; s["avail"] = 5.0
    if n == 81: s["t"] = 18 * 60 + 42.0; s["avail"] = 13.0
    if n == 82: s["t"] = 18 * 60 + 47.5; s["avail"] = 7.0
    if n == 84:
        s.update(kind="photo", id="7028737", tag="NASA PHOTO · 7028737"); [s.pop(k, None) for k in ("file", "t", "avail")]
    if n == 97: s["id"] = "sl2-x3-205"; s["tag"] = "NASA PHOTO · SL2-X3-205"
    if n == 101: s["t"] = 776.3; s["avail"] = 4.8
    if n == 117: s["t"] = 160.0; s["avail"] = 9.0
    if n == 138: s["spin"] = True
json.dump(E, open(P, "w"), indent=1); print("fixes applied; total", E["total"], "cut", E["cut"])
