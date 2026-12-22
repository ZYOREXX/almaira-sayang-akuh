#!/usr/bin/env bash
# Butuh: python3 (numpy, scipy, pillow) dan ffmpeg. Logo, font, dan letak merek dari ../../merek
set -euo pipefail
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 render.py full "$T/v.mp4" & P=$!
python3 audio.py "$T/a.wav"
ffmpeg -v error -y -i "$T/a.wav" -af "loudnorm=I=-12:TP=-2:LRA=11,aresample=192000,alimiter=limit=0.70:attack=1:release=40:level=false,aresample=48000" "$T/b.wav"
wait "$P"
ffmpeg -v error -y -i "$T/v.mp4" -i "$T/b.wav" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart ../mitos-olahraga-malam.mp4
