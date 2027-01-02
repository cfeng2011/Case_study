#!/bin/bash
# test strips of several Shorts at the same moments: strips.sh T1,T2,… WIDTH COLS PREFIX NAME…   ->  look/PREFIX_0.png, PREFIX_1.png … (two Shorts on one picture)
cd /home/user/Case_study/youtube-channel/en || exit 1
S=/tmp/claude-0/s/791909806012/scratchpad; export WORK=$S/work SC_FONT=$S/fonts/sc.ttf KOKORO=$S/kok BL=$S/bl/bin/python CV=$S/cvv/bin/python
T=$1; W=$2; C=$3; P=$4; shift 4
for n in "$@"; do
  [ -f "$S/work/$n/test.png" ] && mv "$S/work/$n/test.png" "$S/work/$n/test_old.png"
  timeout 200 nice -n 3 python3 $n/render.py frames $T $W $C </dev/null 2>&1 | grep -v -i fontconfig | grep -i "error\|line [0-9]* in" | cut -c1-200
  if [ -f "$S/work/$n/test.png" ]; then cp "$S/work/$n/test.png" "$S/look/${P}_$n.png"; else echo "$n: no picture"; fi
done
python3 - "$P" "$@" <<'Q'
import sys,os
from PIL import Image,ImageDraw
D="/tmp/claude-0/s/791909806012/scratchpad/look/"; P=sys.argv[1]; N=[n for n in sys.argv[2:] if os.path.exists(D+f"{P}_{n}.png")]
for k in range(0,len(N),2):
    I=[Image.open(D+f"{P}_{n}.png").convert("RGB") for n in N[k:k+2]]; o=Image.new("RGB",(max(i.width for i in I),sum(i.height for i in I))); y=0
    for i,n in zip(I,N[k:]): o.paste(i,(0,y)); ImageDraw.Draw(o).text((6,y+16),n,fill="white"); y+=i.height
    if o.width>2000: q=2000/o.width; o=o.resize((2000,round(o.height*q)),Image.LANCZOS)
    o.save(D+f"{P}_{k//2}.png"); print(f"look/{P}_{k//2}.png",o.size,N[k:k+2])
Q
