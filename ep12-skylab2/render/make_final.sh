#!/bin/bash
# Final Ep12 render: put the channel intro (from the Ep11 video, 0:46.2-0:51.0 by default) into the 0:45.43 slot.
# Usage: ./make_final.sh "/path/to/Ep11 video.mp4" [intro start in seconds]
set -e
V=/home/user/skylab2_video; R=$V/render
test -f "$1" || { echo "Ep11 video not found: $1"; exit 1; }
OUT="$V/Strapped In - Ep12 - Skylab 2 (1080p).mp4"; test ! -e "$OUT" || { echo "already exists: $OUT"; exit 1; }
cd $R && INTRO="$1" INTRO_SS="${2:-46.2}" OUT="$OUT" SRT="$V/Ep12 - subtitles (English) - final.srt" \
  MUSIC="/home/user/music/Strapped In - Ep12 Skylab 2 bed.wav" python3 final12.py
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 "$OUT"
ffmpeg -nostats -i "$OUT" -af ebur128=peak=true -vf blackdetect=d=0.3:pix_th=0.08 -f null - 2>&1 | grep -E "^\s+(I|Peak):|black_start" | tail -4
