#!/bin/bash
# Ep12 DRAFT v2: assemble with the unchanged music bed, keep v1 deliverables untouched, write versioned outputs.
set -e
V=/home/user/skylab2_video; R=$V/render
OLD_SRT="$V/Ep12 - subtitles (English).srt"; KEEP=$(mktemp -p /tmp/claude-0/s/848832491506/scratchpad srtXXXX)
cp "$OLD_SRT" "$KEEP"
test ! -e "$V/Strapped In - Ep12 - Skylab 2 (DRAFT, no intro).mp4"
cd $R && MUSIC="/home/user/music/Strapped In - Ep12 Skylab 2 bed.wav" python3 final12.py
mv "$V/Strapped In - Ep12 - Skylab 2 (DRAFT, no intro).mp4" "$V/Strapped In - Ep12 - Skylab 2 (DRAFT v2, intro to come).mp4"
mv "$OLD_SRT" "$V/Ep12 - subtitles (English) - DRAFT v2.srt"; cp "$KEEP" "$OLD_SRT"
python3 - <<'PY'
p = "/home/user/skylab2_video/Ep12 - subtitles (English) - DRAFT v2.srt"; s = open(p).read()
R = [("three hours and twenty-five minutes", "3 hours and 25 minutes"), ("forty-two", "42"), ("forty-one", "41"), ("Weitz, forty,", "Weitz, 40,"), ("forty minutes", "40 minutes"),
     ("twenty-eight days", "28 days"), ("four hundred and twenty", "420"), ("fifteen meters", "15 meters"), ("fifty feet", "50 feet"), ("six a.m.", "6 a.m."), ("ten at night", "10 at night"),
     ("twenty-nine thousand", "29,000"), ("thirty-six books and", "36 books, and"), ("a hundred and seventy-one", "171"), ("sixty-nine", "69"), ("eighty-five", "85"),
     ("ten-thousand-dollar", "$10,000"), ("four percent", "4 percent"), ("ten miles", "10 miles"), ("four hundred Australian", "400 Australian"), ("four-hundred-dollar", "400-dollar"), ("five-hundred-dollar", "500-dollar"), ("ten-foot", "10-foot"),
     ("waited ten days", "waited 10 days"), ("again ten years", "again 10 years"), ("Forks, food containers and", "Forks, food containers, and"),
     ('"Mr. Fix It".', '"Mr. Fix-It."'), ('"Skylab Repellent", with', '"Skylab Repellent," with')]
for a, b in R: s = s.replace(a, b)
open(p, "w").write(s); print("srt fixed")
PY
