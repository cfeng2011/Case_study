#!/bin/bash
# check.sh NAME… : loudness, peak, black frames, long silence, length and size of finished videos in en/NAME/NAME.mp4 (each picture check is split into four parts that run at the same time)
cd "$(dirname "$0")" || exit 1
blk(){ ffmpeg -nostdin -hide_banner -ss $2 -t $3 -i $1 -an -vf "scale=320:-1,blackdetect=d=0.1:pix_th=0.06" -f null - 2>&1 | grep -c black_start; }
one(){ f=en/$1/$1.mp4; [ -f $f ] || { echo "MISSING $1"; return; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); G=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 $f); W=$(mktemp -d); L=$(python3 -c "print(round($D/4+.5,2))")
for i in 0 1 2 3; do blk $f $(python3 -c "print(round($D/4*$i,2))") $L > $W/$i & done
A=$(ffmpeg -nostdin -hide_banner -i $f -vn -af ebur128=peak=true,silencedetect=n=-45dB:d=1.5 -f null - 2>&1); wait; B=$(cat $W/0 $W/1 $W/2 $W/3 | awk '{s+=$1}END{print s}')
I=$(echo "$A" | grep -E '^ +I:' | tail -1 | tr -dc '0-9.-'); P=$(echo "$A" | grep -E 'Peak:' | tail -1 | tr -dc '0-9.-'); Q=$(echo "$A" | grep -c silence_start)
ok=$(python3 -c "print('ok ' if -17<=$I<=-13.5 and $P<=-1 and $B==0 and $Q==0 else 'BAD')"); echo "$ok $1 ${D%.*}s $G  $I LUFS  peak $P dBFS  black $B  silence $Q"; }
export -f one blk; printf "%s\n" "$@" | xargs -P2 -I{} bash -c 'one {}'
