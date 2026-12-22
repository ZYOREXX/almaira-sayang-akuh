#!/usr/bin/env bash
# Render satu episode: alat/build.sh <folder-episode> <modul>. Butuh python3 (numpy, scipy, pillow) dan ffmpeg.
# Logo, font, dan letak merek selalu dari ../merek.
set -euo pipefail
A=$(cd "$(dirname "$0")" && pwd); E="$A/../$1"; M=$2; cd "$E/src"; export PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d); trap 'rm -rf "${T:?}"' EXIT
python3 "$A/render.py" "$M" full "$T/v.mp4" & P=$!
python3 audio.py "$T/a.wav"
ffmpeg -v error -y -i "$T/a.wav" -af "loudnorm=I=-12:TP=-2:LRA=11,aresample=192000,alimiter=limit=0.70:attack=1:release=40:level=false,aresample=48000" "$T/b.wav"
wait "$P"
ffmpeg -v error -y -i "$T/v.mp4" -i "$T/b.wav" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "../$(basename "$1").mp4"
