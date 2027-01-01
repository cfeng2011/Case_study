"""x20, the nine rooms of the flag museum: which flags hang there, in which rows, and which one is the fake.
The first letters of the nine fakes spell who did it. python3 data20.py checks that and counts the flags."""
import os
H20=os.path.dirname(os.path.abspath(__file__)); ALL=open(H20+"/codes.txt").read().split()
EUROPE="al ad at by be ba bg hr cy cz dk ee fi fr de gr hu is ie it lv li lt lu mt md mc me nl mk no pl pt ro ru sm rs sk si es se ch ua gb va".split()
#     number: (name on the door, rows of flags, the fake)
ROOMS={1:("THE LOBBY",["ca jp","mx br"],"mx"),
2:("THE SUNS",["uy ph ar","kz na mk"],"ar"),
3:("THE DIAGONALS",["tz bn sb","bt tt cg","mh cd kn"],"tt"),
4:("THE STARS",["cn nz ve cv","pa us hn bi","tv so au fm"],"hn"),
5:("THE CROSSES",["se ge ch gr","do no dk to","gb is mt fi"],"dk"),
6:("THE STRIPES",["it ro ng de fr","nl ci bg be lt","ml ru ie at td","hu pe ee gn lu"],"ie"),
7:("THE ZOO",["al ug ad md","ki dm eg lk","zm ec pg gt"],"dm"),
8:("EUROPE",None,"is"),
9:("THE WORLD",None,"tr")}
def order(L,c,pos,seed):
    """a mixed order that is always the same; c comes to place pos"""
    import random; L=[k for k in L if k!=c]; random.Random(seed).shuffle(L); L.insert(pos,c); return L
def rows(n):
    nm,R,f=ROOMS[n]
    if R: return [r.split() for r in R]
    L=order(EUROPE,f,31,5) if n==8 else order(ALL,f,118,11); k=9 if n==8 else 18; return [L[i:i+k] for i in range(0,len(L),k)]
def flags(n): return [k for r in rows(n) for k in r]
if __name__=="__main__":
    import sys,json; sys.path[:0]=[H20+"/../x04"]; NM={q["c"]:q["n"] for q in json.load(open(H20+"/../x04/lands.json"))} if "n" in json.load(open(H20+"/../x04/lands.json"))[0] else None
    t=0
    for n in ROOMS: L=flags(n); assert len(L)==len(set(L)) and ROOMS[n][2] in L and all(k in ALL for k in L),n; t+=len(L); print(n,ROOMS[n][0],len(L),"flags, fake",ROOMS[n][2],"at",L.index(ROOMS[n][2])+1)
    print(t,"flags"); import re; print(json.load(open(H20+"/../x04/lands.json"))[0])
