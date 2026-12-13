# Build the Ep12 edit list from the shot list rows (shot n, start, narration, visual, source, on-screen).
import json, re
R = json.load(open("/home/user/skylab2_video/shotlist/rows.json"))
TJ = json.load(open("/home/user/skylab2_video/script/timing.json")); END = round(TJ["vo_end"] + 12.0, 2)
FILMS = {"First 40 Days": ("first40days.mp4", "NASA FILM · SKYLAB – THE FIRST 40 DAYS, 1973"),
         "Space Station I": ("spacestation1.mp4", "NASA FILM · SKYLAB – SPACE STATION I, 1973"),
         "F40": ("first40days.mp4", "NASA FILM · SKYLAB – THE FIRST 40 DAYS, 1973")}
SHIFT = 4.0   # contact-sheet times run 4 s early
def ts(s):
    m, sec = s.split(":"); return int(m) * 60 + float(sec)
# full-frame cards for "Our graphic" shots: kind, big text, small text
CARDS = {
 21: ("satellite", "NATIONAL RECONNAISSANCE OFFICE", "A KH-8 GAMBIT 3 SPY SATELLITE PHOTOGRAPHED THE DAMAGED STATION"),
 28: ("ep1", "BORIS YEGOROV", "VOSKHOD 1 · OCTOBER 1964 · THE FIRST DOCTOR IN SPACE · EPISODE 1"),
 47: ("pole", "10-FOOT HOOKED POLE", "PAUL WEITZ, STANDING IN THE OPEN HATCH"),
 48: ("pole2", "KERWIN HOLDING HIS LEGS", "JOE KERWIN, INSIDE THE COMMAND MODULE"),
 53: ("probe", "CAPTURE LATCHES", "THEY WERE SUPPOSED TO LOCK THE TWO SPACECRAFT TOGETHER"),
 113: ("memorial", "SOYUZ 11 · JUNE 1971", "DOBROVOLSKY · VOLKOV · PATSAYEV · THE FIRST CREW OF A SPACE STATION, LOST ON THE WAY HOME"),
 126: ("reentry", "JULY 11, 1979", "SKYLAB FALLS BACK TO EARTH"),
 127: ("spray", "\"SKYLAB REPELLENT\"", "MONEY-BACK GUARANTEE · 1979"),
 128: ("prize", "FIRST PIECE WINS", "A SAN FRANCISCO NEWSPAPER'S PRIZE, 1979 · DELIVERED TO ITS OFFICES"),
 129: ("map0", "TARGET", "THE OCEAN, 810 MILES SOUTH-SOUTHEAST OF CAPE TOWN"),
 130: ("map1", "4% ERROR", "THE DEBRIS CAME DOWN ON WESTERN AUSTRALIA, EAST OF PERTH"),
 131: ("map2", "10 MILES UP", "WHERE THE STATION BROKE UP: MUCH LOWER THAN EXPECTED"),
 132: ("map3", "NOBODY HURT", ""),
 133: ("fine", "LITTERING FINE: A$400", "SHIRE OF ESPERANCE, WESTERN AUSTRALIA, 1979"),
 134: ("paid", "PAID · 2009", "RAISED BY A RADIO HOST'S LISTENERS"),
 14: ("intro", "CHANNEL INTRO", "PLACEHOLDER UNTIL THE INTRO FILE IS BACK"),
}
segs = []
for i, (n, t, nar, vis, src, ons, pre) in enumerate(R):
    t1 = R[i + 1][1] if i + 1 < len(R) else END
    d = round(t1 - t, 3); s = {"n": n, "start": round(t, 3), "dur": d, "ons": ons, "vis": vis}
    m = re.match(r"(First 40 Days|Space Station I) (\d+:\d+)(?:–(\d+:\d+))? \((film)", src)
    if n == 135:   # recap montage
        s["kind"] = "recap"; s["parts"] = [
            {"k": "photo", "id": "sl2-04-248", "txt": "A SHIELD TORN OFF"},
            {"k": "card", "card": ["pole", "", ""], "txt": "A MAN WITH A POLE"},
            {"k": "card", "card": ["probe", "", ""], "txt": "8 FAILED DOCKINGS"},
            {"k": "photo", "id": "7042380", "txt": "A BEACH UMBRELLA"},
            {"k": "film", "file": "first40days.mp4", "t": ts("15:44") + SHIFT, "tag": FILMS["F40"][1], "txt": "2 ASTRONAUTS THROWN OFF"},
            {"k": "card", "card": ["fine", "", ""], "txt": "AN A$400 FINE FOR LITTERING"}]
    elif n in CARDS:
        s["kind"] = "card"; s["card"] = list(CARDS[n]); s["tag"] = ("" if n == 14 else "OUR GRAPHIC · SCHEMATIC")
    elif m:
        f, tag = FILMS[m.group(1)]; a = ts(m.group(2)) + SHIFT
        b = ts(m.group(3)) + SHIFT if m.group(3) else a + d
        s.update(kind="film", file=f, t=a, avail=round(b - a, 2), tag=tag)
    else:
        pm = re.match(r"([A-Za-z0-9-]+) \(photo", src)
        if not pm: raise SystemExit(f"unparsed source for shot {n}: {src}")
        s.update(kind="photo", id=pm.group(1), tag="NASA PHOTO · " + pm.group(1).upper())
    if n == 139: s["endscreen"] = True
    segs.append(s)
json.dump({"segs": segs, "total": END, "cut": TJ["cut"]}, open("/home/user/skylab2_video/render/edl.json", "w"), indent=1)
from collections import Counter
print(Counter(s["kind"] for s in segs), "total", END, "sum", round(sum(s["dur"] for s in segs), 2))
over = [(s["n"], s["dur"], s["avail"]) for s in segs if s["kind"] == "film" and s["dur"] > s["avail"] + 0.5]
print("film shots longer than the listed range:", over)
