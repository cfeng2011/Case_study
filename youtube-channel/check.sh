#!/bin/bash
# check.sh NAME… : loudness, peak, black frames, long silence, length and size of finished videos in en/NAME/NAME.mp4 (four at a time)
cd "$(dirname "$0")" || exit 1
one(){ f=en/$1/$1.mp4; [ -f $f ] || { echo "MISSING $1"; return; }
A=$(ffmpeg -nostdin -hide_banner -i $f -vn -af ebur128=peak=true,silencedetect=n=-45dB:d=1.5 -f null - 2>&1); B=$(ffmpeg -nostdin -hide_banner -i $f -an -vf "scale=320:-1,blackdetect=d=0.1:pix_th=0.06" -f null - 2>&1 | grep -c black_start)
I=$(echo "$A" | grep -E '^ +I:' | tail -1 | tr -dc '0-9.-'); P=$(echo "$A" | grep -E 'Peak:' | tail -1 | tr -dc '0-9.-'); Q=$(echo "$A" | grep -c silence_start); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); G=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 $f)
ok=$(python3 -c "print('ok ' if -17<=$I<=-13.5 and $P<=-1 and $B==0 and $Q==0 else 'BAD')"); echo "$ok $1 ${D%.*}s $G  $I LUFS  peak $P dBFS  black $B  silence $Q"; }
export -f one; printf "%s\n" "$@" | xargs -P4 -I{} bash -c 'one {}'
