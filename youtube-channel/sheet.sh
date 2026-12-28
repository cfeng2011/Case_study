#!/bin/bash
# sheet.sh NAME [N] [COLS] : N frames of the finished video, evenly spaced, tiled to $WORK/sheet_NAME.png (reads the mp4 itself, all frames fetched at the same time)
cd "$(dirname "$0")" || exit 1; k=$1; n=${2:-24}; c=${3:-8}; f=en/$k/$k.mp4; O=${WORK:-/tmp/work}; mkdir -p "$O"; W=$(mktemp -d); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
seq 0 $((n-1)) | xargs -P6 -I{} bash -c 'ffmpeg -nostdin -v error -ss $(python3 -c "print($1*({}+.5)/$2)") -i $3 -frames:v 1 -vf "scale=w=640:h=640:force_original_aspect_ratio=decrease" $4/$(printf %04d {}).png' _ $D $n $f $W
ffmpeg -nostdin -v error -y -i $W/%04d.png -vf "tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 "$O/sheet_$k.png" && echo "$O/sheet_$k.png"
