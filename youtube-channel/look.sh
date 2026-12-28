#!/bin/bash
# look.sh NAME… : 27 frames of each Short, evenly spaced, tiled to $WORK/look_NAME.png (long videos: python3 en/NAME/render.py strip out.png 1,2,3 6)
cd "$(dirname "$0")" || exit 1; export WORK=${WORK:-/tmp/work}; mkdir -p "$WORK"
for k in "$@"; do python3 - $k <<'P' 2>/dev/null &
import sys,os; k=sys.argv[1]; sys.path.insert(0,"en"); import sq
E=sq.QShort(k); E.scenes={}; E.strip(f"{os.environ['WORK']}/look_{k}.png",[E.total*(i+.5)/27 for i in range(27)],9); print(k,round(E.total,1),"s")
P
done; wait
