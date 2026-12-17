#!/bin/bash
# usage: scripts/compress_chrome.sh out/x.mp4 /home/claude/x.mp4
# 1080p HEVC deux passes, sous 3,7 Mo (limite de l'import par Chrome : 3,8 Mo)
set -e; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); T=$(mktemp -d)
B=$(python3 -c "print(int(3.55e6*8/$D/1000-100))")
X="-c:v libx265 -preset medium -tag:v hvc1 -b:v ${B}k"
ffmpeg -nostdin -y -v error -i "$1" $X -x265-params pass=1:stats=$T/s:log-level=error -an -f null /dev/null
ffmpeg -nostdin -y -v error -i "$1" $X -x265-params pass=2:stats=$T/s:log-level=error -c:a aac -b:a 96k -movflags +faststart "$2"
stat -c '%s octets (max 3700000)' "$2"
