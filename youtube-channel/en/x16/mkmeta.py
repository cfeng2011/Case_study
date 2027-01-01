"""meta.json for x16: title, description with the real numbers of every round, when which country was out, and the small print; comment.txt = the first comment"""
import json,os,sys,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3",D+"/../sim",D+"/../x06"]; sys.argv=["x"]
from base16 import *
D=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n); H=json.load(open(D+"/hundred.json"))
SH={"Papua New Guinea":"PNG","Central African Republic":"Central African Rep.","Dominican Republic":"Dominican Rep.","Saint Vincent and the Grenadines":"St. Vincent","Antigua and Barbuda":"Antigua","Trinidad and Tobago":"Trinidad","Bosnia and Herzegovina":"Bosnia"}; nm=lambda i: SH.get(SN9[i],SN9[i])
NUM_=lambda n: f"{n:,}"; rows=[f"{r}. {'Heads' if COIN[r]=='H' else 'Tails'}: {NUM_(int(TOT[r]))}" for r in range(1,34)]
OUT=[f"Round {r}: "+", ".join(sorted(nm(i) for i in OUTR[r])) for r in sorted(OUTR) if len(OUTR[r]) and r<=33]; cnt=sum(len(OUTR[r]) for r in OUTR if r<=33); print("countries out until round 33:",cnt); assert cnt==194
CH=[("hook","Heads or tails?"),("rule","The rules"),("quiz1","How many rounds will it take?"),("wall","Find your country"),("r2","Round 2: back to the year 1928"),("r6","Does a coin remember?"),("ten","After 10 rounds"),("r16","Gut sees a pattern"),("wall2","Who is left after 20 rounds?"),("r21","The last 7,825 people"),("r27","The last person from Bahrain"),("nine","The last 13: make your guess"),("r33","India against Indonesia"),("half","Why it takes only 33 rounds"),("genius","Is the winner a genius?"),("quiz2","How often did YOU play?"),("again","We play 100 more games"),("table","In which round was your country out?")]
d=f"""Everybody on Earth guesses a coin at the same time. Wrong? You get eaten by a black hole. Right? You play again, until only ONE person is left. How far do you get, and which country wins?

"""+"\n".join(f"{mm(st(a))} {x}" for a,x in CH)+"""

PEOPLE LEFT AFTER EVERY ROUND
"""+"\n".join(rows)+"""

WHEN WAS THE LAST PERSON OF YOUR COUNTRY OUT?
"""
E_=f"""
The small print, for the curious:
- This is one real game: my computer made 16,356,262,991 random guesses, one by one, for {NUM_(int(TOT[0]))} people. I didn't pick a nice result: the first run is the one you see.
- People per country: the World Bank's estimates for the middle of 2025. Nobody knows the exact number.
- On average every person played only 2 times.
- 100 more games: China won 16, India 9, Brazil 5. In 27 games nobody won, because the last ones were all wrong at the same time.
- 195 countries = 193 members of the United Nations plus its 2 observer states. That is a counting rule, not an opinion.

People per country: https://data.worldbank.org/indicator/SP.POP.TOTL
World population in the past: https://ourworldindata.org/grapher/population
2 billion and 1 billion people: https://en.wikipedia.org/wiki/World_population_milestones
Flags: flag-icons (MIT license)

Animation made with code. Narration is an AI voice.

#flags #countries #probability"""
room=4990-len((d+E_).encode()); L=[]; used=0
for o in OUT:
    n=len((o+"\n").encode())
    if used+n<=room: L.append(o); used+=n
print("rounds in the list",len(L),"of",len(OUT),"room",room)
if len(L)<len(OUT): print("does not fit:",[o[:9] for o in OUT if o not in L])
d=d+"\n".join(L)+"\n"+E_
m=dict(title="HEADS or TAILS? Wrong = EATEN by a Black Hole! (8 Billion People, 1 Left)",description=d,tags=["heads or tails","coin flip","8 billion people","last person on earth","country elimination","countries battle","what if everyone on earth","flag elimination","195 countries","probability","coin flip challenge","1 in 8 billion","countries of the world","last country standing","guessing game","play along","simulation","flags","world population","countryballs"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
c="""Which round did YOU get to? 🪙 Be honest: about half of you should say "round 1". 👇
And if you write your country, I'll tell you how many people it had left after 10 rounds and when its last one was eaten. Somebody from 🇧🇭 Bahrain was right 26 times in a row!"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
