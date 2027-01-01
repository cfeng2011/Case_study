"""meta.json for x15: title, description with the 42 twins, the last seven and the small print, tags; comment.txt = the first comment"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3",D+"/../sim",D+"/../x06"]
from kit import SN9,CC9,IX9
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n); W=json.load(open(D+"/twins.json")); ALL=14400; pc=lambda q: 100*W[q]["dots"]/ALL
SH={"Papua New Guinea":"PNG","Central African Republic":"Central African Rep.","Dominican Republic":"Dominican Rep."}; nm=lambda q: SH.get(SN9[IX9[q]],SN9[IX9[q]])
import numpy as np, twins as TW
N=np.load(D+"/dots.npz")["N"].astype(int); M=TW.table(N)
def mate(q,r):
    """the best partner in round r: face to face, from behind, upside down, lying down"""
    X=M[:(1,2,4,8)[r-1],TW.IX[q]].max(0); j=int(X.argmax()); z=TW.SAY.get(q); j=TW.IX[z] if z and X[TW.IX[z]]==X.max() else j; return TW.CC[j],100*int(X[j])/ALL
RN={1:"Face to face",2:"From behind",3:"Upside down",4:"Lying down"}; L=[]; n=0
for r in(1,2,3,4):
    G=sorted((q for q in CC9 if W[q]["round"]==r),key=lambda q:(-pc(q),nm(q))); n+=len(G); L.append(f"{RN[r]}: "+", ".join(f"{nm(q)} ({nm(mate(q,r)[0])}{'' if mate(q,r)[1]>99.95 else f' {mate(q,r)[1]:.1f}%'})" for q in sorted(G,key=lambda q:(-round(mate(q,r)[1],3),nm(q)))))
assert n==42
K=sorted(CC9,key=pc)[:7]; assert SN9[IX9[K[0]]]=="Brunei" and W["bn"]["dots"]==6051 and W["bt"]["dots"]==6116
CH=[("hook","Two guests, one outfit"),("wall","Find your flag"),("cloth","Nepal gets a tablecloth"),("test","The twin test"),("r1","Round 1: face to face"),("r2","Round 2: turn around"),("runner","The flag that was turned around"),("r3","Round 3: a handstand"),("r4","Round 4: lie down"),("copy","Did they copy?"),("g90","The limit goes down"),("quiz2","Who looks like Canada?"),("ukraine","Ukraine's twin"),("quiz3","Who looks like the USA?"),("seven","The last 7: make your guess"),("photo","Photo finish"),("nep2","The true winner?"),("table","Find your flag's closest relative")]
d=f"""A black hole is the DJ, and 195 flags come to his party. There's only one rule: if your flag has a twin, it's out! We look at every flag from behind, upside down and lying on its side. Who gets to stay?

"""+"\n".join(f"{mm(st(a))} {x}" for a,x in CH)+"""

THE 42 TWINS (100% or as shown)
"""+"\n".join(L)+"""

THE LAST 7 and their best match
"""+"\n".join(f"{nm(q)}: {pc(q):.1f}% {nm(W[q]['twin'])}" for q in reversed(K))+"""

The small print, for the curious:
- Every flag is stretched to the same shape and gets seven colors: white, black, red, orange, yellow, green and blue (light blue is blue, maroon is red). Then 120 x 120 = 14,400 dots are compared, from both sides and in all directions.
- It doesn't matter if the twin is already out: a twin is a twin.
- Without its tablecloth, Nepal's best match is only 22.9%.
- 147 flags: seven colors, three equal stripes, no color next to itself. Turning a flag doesn't make a new one. If countries picked such flags at random, twins would be likely (55%) after 15 countries.
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.

Flags: flag-icons (MIT license)
The runner with the Irish flag: https://www.irishexaminer.com/sport/arid-30830972.html
Liechtenstein's crown: https://www.flaginstitute.org/wp/flag-facts/flag-of-liechtenstein/
Monaco and Indonesia: https://en.wikipedia.org/wiki/Flag_of_Indonesia

Animation made with code. Narration is an AI voice.

#flags #countries #flagquiz"""
m=dict(title="If Your FLAG Has a TWIN, It's OUT! (195 Flags, Only 1 Is Unique)",description=d,tags=["if your flag has this","flag elimination","flag twins","similar flags","countries elimination","flags of the world","same flag countries","chad and romania flag","indonesia and monaco flag","ireland ivory coast flag","country flags","flag quiz","guess the flag","flag game","195 countries","flag facts","last flag standing","most unique flag","countryballs","vexillology"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
fe=lambda q: "".join(chr(0x1F1E6+ord(x)-97) for x in q)
c=f"""Who is YOUR flag's twin? 🪩 Write your country, and I'll tell you its closest relative and how many of the 14,400 dots are the same. 👇
The last 7 at the party: {' '.join(fe(q) for q in ("ug","zw","cf","za","jm","bt","bn"))}"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
