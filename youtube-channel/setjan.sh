#!/bin/bash
# FEBNEW="sNNN@2": a new one for February, place counted from 0 (before 4, 14 and 15 February are put in)
# JAN order given as arguments (30 names): chain, spoken lines, queue, cards; new names to render in ADD="add:sNNN ..."
cd /home/user/Case_study/youtube-channel; export JAN="$*"
export FEB="$(python3 - <<'P'
import os,re
C=re.search(r'CHAIN="([^"]+)"',open("/home/user/Case_study/youtube-channel/en/b3/nextup.py").read())[1].split(); jan=os.environ["JAN"].split(); feb=[x for x in C if x not in jan and x not in("s182","s186","s177")]; new=[q.split("@") for q in os.environ.get("FEBNEW","").split()]; feb=[x for x in feb if x not in[n for n,_ in new]]; [feb.insert(int(d),n) for n,d in new]; feb.insert(3,"s182"); feb.insert(13,"s186"); feb.insert(14,"s177"); print(" ".join(feb))
P
)"
python3 newshort.py chain || exit 1; python3 tts_local.py en/b3/tease af_heart 1.15 2>&1 | grep -v -i fontconfig | tail -1; cp replan.py $S/work/; python3 replan.py $ADD > $S/work/replan.out 2>&1; tail -n 1 $S/work/replan.out | cut -c1-150; python3 en/b3/bonus.py 2>&1 | tail -1; python3 en/b3/nextup.py build $S/next 2>&1 | grep -v -i fontconfig | tail -1
for a in $ADD; do n=${a#add:}; python3 $S/work/teasecheck.py $n 2>&1 | grep -v -i fontconfig | tail -1; python3 listen.py -a $n 2>&1 | grep -v -i fontconfig | tail -1; done
