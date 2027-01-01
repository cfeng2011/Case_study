"""x12: two teams with the same number of countries (97 each, Vatican City is the referee), the same land and the same number of people. Old sports rivals are never on the same team.
python3 split.py SEED... -> teams.json"""
import json,os,sys,subprocess; D=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("WORK","/tmp")+"/x12/"; os.makedirs(W,exist_ok=True)
F=json.load(open(D+"/../x07/facts.json")); P={f["c"]:f["people"] for f in F}; A={f["c"]:round(f["area"]*100) for f in F}; N={f["c"]:f["n"] for f in F}
RIV="in-cn in-us in-pk br-ar fr-gb de-nl es-pt au-nz us-mx us-ca jp-kr se-dk se-fi se-no tr-gr ng-gh ng-cm eg-dz cl-pe uy-ar be-nl ch-at it-fr ie-gb ke-et ke-ug jm-tt id-my th-vn cr-hn bd-lk za-nz pl-de cz-sk co-ve ma-tn sn-ci ws-to ru-ua il-ps il-ir am-az rs-hr".split()
def units():
    side={}; E={}
    for r in RIV: a,b=r.split("-"); E.setdefault(a,[]).append(b); E.setdefault(b,[]).append(a)
    out=[]
    for c in P:
        if c=="va" or c in side: continue
        side[c]=1; q=[c]; g=[c]
        while q:
            a=q.pop()
            for b in E.get(a,[]):
                if b in side: assert side[b]==-side[a],(a,b)
                else: side[b]=-side[a]; q.append(b); g.append(b)
        out.append([(x,side[x]) for x in g])
    return out
if __name__=="__main__":
    U=units(); open(W+"units.txt","w").write("\n".join(f"{'.'.join(x+('+' if s>0 else '-') for x,s in g)} {sum(s for _,s in g)} {sum(s*P[x] for x,s in g)} {sum(s*A[x] for x,s in g)}" for g in U)+"\n"); subprocess.check_call(["g++","-O3","-march=native","-o",W+"split",D+"/split.cpp"]); R=[]
    for sd in sys.argv[1:] or ["1"]:
        o=subprocess.run([W+"split",W+"units.txt",sd,"21"],stdout=subprocess.PIPE,text=True).stdout; S={}
        for l in o.split("\n"):
            if l: u,s=l.split(); [S.__setitem__(x[:2],int(s)*(1 if x[2]=="+" else -1)) for x in u.split(".")]
        if len(S)!=194: print("nothing",sd); continue
        k=S["in"]; T=[sorted((c for c in S if S[c]==z*k),key=lambda c:N[c]) for z in (1,-1)]; print("seed",sd,[(len(t),f"{sum(P[c] for c in t):,}",sum(A[c] for c in t)/100) for t in T]); print("  with India:",[N[c] for c in sorted(T[0],key=lambda c:-P[c])[:22]]); print("  with China:",[N[c] for c in sorted(T[1],key=lambda c:-P[c])[:22]]); R.append(T); json.dump(R,open(D+"/teams.json","w"))
