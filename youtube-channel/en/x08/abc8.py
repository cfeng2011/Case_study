"""x08, the letters: the 195 names as they are spelled in the film, which letters they have, what happens in the two lotteries, who hides in whom.
python3 abc8.py prints everything the script claims; python3 abc8.py exact computes the exact odds over all 26! orders (exact.cpp, 8 seconds)"""
import json,os,sys,unicodedata,itertools,subprocess
D8=os.path.dirname(os.path.abspath(__file__)); FX=json.load(open(D8+"/../x07/facts.json")); ABC26="ABCDEFGHIJKLMNOPQRSTUVWXYZ"; LONG={"cd":"Democratic Republic of the Congo"}
CODE=[q["k"] for q in FX] if "k" in FX[0] else None
def plain(s): return "".join(ch for ch in unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().upper() if ch.isalpha())
def up(s): return "".join(ch if ch in " -'’" else ch.upper() for ch in s)
KEY=next(k for k in ("k","c","code","cc","id") if k in FX[0]); C8=[q[KEY] for q in FX]; NM={q[KEY]:LONG.get(q[KEY],q["n"]) for q in FX}; LS={k:frozenset(plain(n)) for k,n in NM.items()}
GAME1="XYBJASVTNGR"; GAME2="QUZ"; FOUR="AEOI"
def play(order,need=False):
    """who goes with which ball, and who is left after it"""
    L=list(C8); gone=[]; left=[]
    for l in order: g=[k for k in L if (l in LS[k])!=need]; L=[k for k in L if k not in set(g)]; gone.append(g); left.append(list(L))
    return gone,left
G1,L1=play(GAME1); G2,L2=play(GAME2,True); G4,L4=play(FOUR); GA,LA=play("A")
INSIDE={k:[m for m in C8 if m!=k and LS[m]<=LS[k]] for k in C8}; ZERO=[k for k in C8 if INSIDE[k]]; FREE=[k for k in C8 if not INSIDE[k]]
EX=json.load(open(D8+"/exact.json")) if os.path.exists(D8+"/exact.json") else None
def recipe():
    """the fewest letters that leave only this country, for every country that can win"""
    f=D8+"/recipes.json"
    if os.path.exists(f): return json.load(open(f))
    B={k:sum(1<<ABC26.index(l) for l in LS[k]) for k in C8}; out={}
    for k in FREE:
        rows=sorted({B[m]&~B[k] for m in C8 if m!=k},key=lambda x:bin(x).count("1")); rows=[r for i,r in enumerate(rows) if not any(q!=r and q&r==q for q in rows[:i])]; best=[99,0]
        def go(m,n,left):
            left=[r for r in left if not r&m]
            if not left: best[:]=[n,m] if n<best[0] else best; return
            if n+1>=best[0]: return
            r=min(left,key=lambda x:bin(x).count("1"))
            for i in range(26):
                if r>>i&1: go(m|1<<i,n+1,left)
        go(0,0,rows); out[k]="".join(ABC26[i] for i in range(26) if best[1]>>i&1)
    json.dump(out,open(f,"w")); return out
if __name__=="__main__":
    n=lambda L: ", ".join(NM[k] for k in L)
    if sys.argv[1:]==["exact"]:
        b=[sum(1<<ABC26.index(l) for l in LS[k]) for k in C8]; o=subprocess.run([os.environ["WORK"]+"/x08/exact"],input=f"{len(b)} "+" ".join(map(str,b)),capture_output=True,text=True).stdout.splitlines(); R={}
        for r in o: a,l=r.split("|"); a=a.split(); R["lottery" if a[0]=="0" else "upside"]=dict(nobody=float(a[1]),win={k:float(x) for k,x in zip(C8,a[2:])},balls=[float(x) for x in l.split()])
        json.dump(R,open(D8+"/exact.json","w")); print("exact.json written"); sys.exit()
    print("with an A:",len(GA[0]),"left",len(LA[0])); print("fewest letters",sorted((len(LS[k]),NM[k]) for k in C8)[:3],"most",sorted(((len(LS[k]),NM[k]) for k in C8),reverse=True)[:3],"| Saint Vincent",len(LS["vc"]),sorted(LS["vc"]))
    for l,g,q in zip(GAME1,G1,L1): print(l,len(g),"gone,",len(q),"left:",n(g) if len(g)<22 else n(g)[:150]+"…","||",n(q) if len(q)<15 else "")
    for l,g,q in zip(GAME2,G2,L2): print("upside",l,len(g),"gone,",n(q))
    for l,g,q in zip(FOUR,G4,L4): print("four",l,len(g),"gone,",len(q),"left",n(q) if len(q)<9 else "")
    print("can never win:",len(ZERO),"can:",len(FREE)); print("starts with Y:",[NM[k] for k in C8 if plain(NM[k])[0]=="Y"]); [print(NM[k],"<-",n(INSIDE[k])) for k in ("so","ro","ng","pt","de","pk","us","au","gb","id")]; print("Congo",len(INSIDE["cd"]))
    from math import comb,factorial; print("Saint Vincent after 4 balls: 1 in",round(comb(26,4)/comb(26-len(LS["vc"]),4),1),"| 26! =",f"{factorial(26):,}","| sets",f"{2**26:,}","| three letters",comb(26,3),sum(1 for c in itertools.combinations(ABC26,3) if sum(1 for k in C8 if not LS[k]&set(c))==1),"four:",[(NM[[k for k in C8 if not LS[k]&set(c)][0]],"".join(c)) for c in itertools.combinations(ABC26,4) if sum(1 for k in C8 if not LS[k]&set(c))==1])
    import collections; A,B,C=LS["cl"],LS["ma"],LS["pe"]; 
    def fin(al,rest):
        if len(al)==1: return {al[0]:1.}
        if not al: return {"-":1.}
        u=[l for l in rest if any(l in LS[k] for k in al)]; r=collections.Counter()
        for l in u:
            for k,p in fin(tuple(k for k in al if l not in LS[k]),[x for x in rest if x!=l]).items(): r[k]+=p/len(u)
        return r
    print("final three:",{k:round(v,4) for k,v in fin(("cl","ma","pe"),[l for l in ABC26 if l not in GAME1[:-1]]).items()}); R=recipe(); z=collections.Counter(len(v) for v in R.values()); print("recipes by length",sorted(z.items()),{NM[k]:R[k] for k in ("cy","fj","tg","cl","pe","ph","nl","ca","in","br","cn","jp","fr","it","es","pl","mx","eg") if k in R})
    if EX:
        w=EX["lottery"]["win"]; o=sorted(w,key=w.get,reverse=True); print("nobody",EX["lottery"]["nobody"],[(NM[k],round(100*w[k],2)) for k in o[:8]],"Chile 1 in",round(1/w["cl"],1),"never",sum(1 for v in w.values() if v==0)); w=EX["upside"]["win"]; o=sorted(w,key=w.get,reverse=True); print("upside: nobody",EX["upside"]["nobody"],[(NM[k],round(100*w[k],2)) for k in o[:4]])
