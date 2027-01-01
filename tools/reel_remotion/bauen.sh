#!/bin/bash
# bash tools/reel_remotion/bauen.sh <videoordner> [bild SEKUNDE datei.png]
# Braucht im Videoordner: film.tsx, audio_neu/worte.json, ton.m4a (siehe ton.py). Ergebnis: reel.mp4
set -eo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; V="$(cd "$H/../../$1" && pwd)"; cd "$H"
[ -d node_modules ] || npm ci --no-audit --no-fund
npx remotion browser ensure >/dev/null
mkdir -p public; cp ../fonts/InterDisplay-ExtraBold.otf public/head.otf; cp ../fonts/Inter-SemiBold.otf public/body.otf; cp logo/*.png public/
cp "$V/ton.m4a" public/; cp "$V/film.tsx" src/film.tsx; cp "$V/audio_neu/worte.json" src/worte.json
if [ "$2" = bild ]; then
  npx remotion still src/index.tsx reel "$V/$4" --frame="$(awk "BEGIN{print int($3*30)}")"
else
  npx remotion render src/index.tsx reel "$V/reel.mp4" --concurrency=2 --crf=20
fi
