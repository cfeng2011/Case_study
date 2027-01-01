"""meta.json for x13: title, description with the small print and the wins of all 195 countries in 10,000 races, tags; comment.txt = the first comment"""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n,sc: next(a for m,s,a,b in T["ST"] if m==n and s==sc)
OD=json.load(open(D+"/odds.json")); NM=json.load(open(D+"/names.json")); assert OD["n"]==10000 and not OD.get("test"); C=OD["all"]; A=OD["a195"]
SH={"Central African Republic":"CAR","Papua New Guinea":"Papua N. G.","Equatorial Guinea":"Eq. Guinea","Dominican Republic":"Dominican R.","Saint Kitts and Nevis":"St. Kitts","Saint Vincent and the Grenadines":"St. Vincent","Saint Lucia":"St. Lucia","Antigua and Barbuda":"Antigua","Trinidad and Tobago":"Trinidad","Bosnia and Herzegovina":"Bosnia","North Macedonia":"N. Macedonia","Marshall Islands":"Marshall Is.","Solomon Islands":"Solomon Is.","São Tomé and Príncipe":"São Tomé","United Arab Emirates":"UAE"}
nm=lambda i: SH.get(NM[i],NM[i]); G={}
for i in range(195): G.setdefault(C[i],[]).append(nm(i))
LIST="\n".join(f"{v}: {', '.join(sorted(G[v]))}" for v in sorted(G,reverse=True))
CH=[("rain","open","One hungry black hole"),("bell","bell","Level 1: The Bell"),("drum","drum","Level 2: The Drum"),("belts","belts","Level 3: The Belts"),("scale","scale","Level 4: The Scale"),("pin","pin","Level 5: Pinball"),("cups","cups","Level 6: The Cups"),("final","final","Level 7: The Final"),("same","again","The same race again, 1 marble moved"),("quizl","luck","How many countries never win? Make your guess"),("tenk","luck","10,000 races"),("table","luck","Find your country")]
d=f"""195 countries fall through seven levels, and a hungry black hole eats and grows. Only one marble gets out! Find your flag, and if your country gets eaten, don't leave: at the end, all 195 race ten thousand times.

"""+"\n".join(f"{mm(st(a,b))} {x}" for a,b,x in CH)+f"""

WINS IN 10,000 RACES
{LIST}
Nobody (the black hole eats them all): {OD['bob']}

The small print, for the curious:
- This is a real physics simulation: every marble falls, rolls and pushes. All marbles have the same size, weight and bounce. Only the paint is different.
- The film shows race number 1 of 10,000. I didn't pick it. In every race the marbles start in a new random order.
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.
- The moved marble: 0.0000001 pixels. If a marble is 16 millimeters wide, that's about 0.06 nanometers. An atom is 0.1 to 0.5.
- In level 4, two marbles fall off the scale. The black hole gets them, too.
- 195 races, 195 countries: a fair lottery leaves about 72 of them without a win (195 divided by e).

Atoms: @ATOM@
Weather and chaos: @CHAOS@
Flags: flag-icons (MIT license)

Animation made with code. Narration is an AI voice.

#marblerace #countries #countryballs"""
SRC=json.load(open(D+"/src.json")); [d:=d.replace("@"+k+"@",v) for k,v in SRC.items()]
m=dict(title="195 Countries Escape the BLACK HOLE! It Eats and GROWS (Marble Race)",description=d,tags=["marble race","country marble race","195 countries marble race","countries escape black hole","marble race countries elimination","countryballs","countryballs marble race","black hole","it eats and grows","marble run","country elimination","survival marble race","which country wins","flags of the world","country battle","marble simulation","physics simulation","chaos theory","butterfly effect","probability","geography"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
top=sorted(range(195),key=lambda i:-C[i])[:3]
c=f"""Is your country in the final? Write it in the comments, and I'll tell you which of the 10,000 races it won first. 🏁
🥇 {NM[top[0]]} {C[top[0]]} · 🥈 {NM[top[1]]} {C[top[1]]} · 🥉 {NM[top[2]]} {C[top[2]]} wins … and 🕳️ the black hole: {OD['bob']}
Who should chase the countries next time: a giant snake, a flood, or a robot? 👇"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
