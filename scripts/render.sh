#!/bin/bash
# usage: scripts/render.sh specs/x.json sortie.mp4
set -e; cd "$(dirname "$0")/.."; python3 scripts/prepare.py "$1"
CH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | head -1)
npx remotion render src/index.tsx NightShow "$2" --props=props.json --codec=h264 --crf=20 ${CH:+--browser-executable="$CH"} --concurrency=2 --offthreadvideo-cache-size-in-bytes=209715200 --jpeg-quality=90 --log=error
