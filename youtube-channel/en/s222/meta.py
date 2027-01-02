"""meta.json for s222"""
import json,os
D=os.path.dirname(os.path.abspath(__file__))
T="1 straight cut through a rolled-up sausage: how many pieces? 🌭 #math #puzzle"
X='''A banana is bent, so one straight cut can go through it twice: three pieces. This sausage is rolled up like a snail, and the knife goes through it ten times: eleven pieces with one single cut.

Why: every time the knife crosses the sausage, one piece becomes two. So it's always one piece more than crossings, no matter how wild the sausage is bent.

Check it yourself (Python):

from math import ceil, floor
start, end = 0.35, 10.6      # a snail with a bit more than 5 turns; angles from the middle, in half turns
crossings = floor(end) - ceil(start) + 1      # the knife goes through at every full half turn
print("crossings:", crossings, "pieces:", crossings + 1)

Every extra turn adds two more pieces. With twenty turns, one cut gives you about forty.

Animation generated with code. Narration is an AI voice.

#math #food #puzzle #shorts'''
G=["math","math puzzle","puzzle","brain teaser","guess the answer","riddle","one cut","how many pieces","sausage","banana","food puzzle","cutting puzzle","spiral","3d animation","shorts"]
assert len(T)<=100 and len(X.encode())<=5000 and not set("<>")&set(T+X)
json.dump(dict(title=T,description=X,tags=G,chapters={}),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),len(X.encode()))
