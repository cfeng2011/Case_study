#!/bin/bash
# record.sh SPEED NAME… : record en/NAME again, check the timing files against the sound, then put the new audio in place (long videos 1.03, Shorts 1.1)
cd "$(dirname "$0")" || exit 1; SP=$1; shift
for k in "$@"; do W=$(mktemp -d) || exit 1; python3 tts_local.py en/$k af_heart $SP $W 2>&1 | grep -v Warn
 n=$(python3 -c "import json;print(len(json.load(open('en/$k/script.json'))))"); m=$(ls $W/*.mp3 | wc -l); python3 audio_check.py $W; good=$?
 if [ $n = $m ] && [ $good = 0 ]; then mkdir -p en/$k/audio; cp $W/* en/$k/audio/; echo "$k in place"; else echo "$k NOT GOOD $m/$n, old audio kept"; fi; done
