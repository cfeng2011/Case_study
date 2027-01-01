"""x10: a small circle of 62 people: a tight group in the middle, one very popular person at the edge. Peels away everybody with too few friends, and lets news run from both (each friend passes it on with a chance of 1 in 3)
python3 net10.py → net.json"""
import json,os,math,numpy as np; H10=os.path.dirname(os.path.abspath(__file__))
def make(seed=4):
    rg=np.random.default_rng(seed); E=set(); add=lambda a,b: a!=b and E.add((min(a,b),max(a,b))); core=list(range(10)); mid=list(range(10,30)); out=list(range(30,48)); hub=48; fan=list(range(49,62)); P=np.zeros((62,2))
    for i in core: [add(i,core[(i+d)%10]) for d in(1,2,3)]                 # everybody knows six others
    for n,i in enumerate(mid): add(i,core[n%10]); add(i,mid[(n+1)%20]); n%3==0 and add(i,mid[(n+2)%20])
    for n,i in enumerate(out): add(i,mid[int(n*20/18)])
    add(hub,mid[9]); [add(hub,f) for f in fan]
    for n,i in enumerate(core): w=2*math.pi*n/10; P[i]=(.155*math.cos(w),.155*math.sin(w))
    for n,i in enumerate(mid): w=2*math.pi*(n%10)/10+(.16 if n>9 else -.16); r=.32+.07*(n%2); P[i]=(r*math.cos(w),r*math.sin(w))
    for n,i in enumerate(out): a=mid[int(n*20/18)]; w=math.atan2(P[a][1],P[a][0])+rg.uniform(-.10,.10); P[i]=(.52*math.cos(w),.52*math.sin(w))
    w=math.atan2(P[mid[9]][1],P[mid[9]][0]); P[hub]=(-.80,.02)
    for n,f in enumerate(fan): w=math.pi*.27+2*math.pi*(1-.27)*(n+.5)/13; P[f]=(P[hub][0]+.165*math.cos(w),P[hub][1]+.165*math.sin(w))
    return sorted(E),P,hub
def peel(E,n=62):
    nb=[set() for _ in range(n)]; [(nb[a].add(b),nb[b].add(a)) for a,b in E]; al=set(range(n)); o=[]
    for k in range(1,9):
        while True:
            q=[i for i in al if len(nb[i]&al)<k]
            if not q: break
            if len(q)==len(al): return o,sorted(al),nb,k
            al-=set(q); o.append((k,sorted(q)))
    return o,sorted(al),nb,9
def run(nb,s,p,rg):
    """who hears the news, in which step"""
    T={s:0}; fr=[s]; st=0
    while fr:
        st+=1; new=[]
        for a in fr:
            for b in sorted(nb[a]):
                if b not in T and rg.random()<p: T[b]=st; new.append(b)
        fr=new
    return T
if __name__=="__main__":
    E,P,hub=make(); o,core,nb,k=peel(E); d=[len(x) for x in nb]; print(len(E),"friendships; popular:",hub,"with",d[hub],"| others at most",max(x for i,x in enumerate(d) if i!=hub),"| left at the end:",core,"(k =",k-1,") friends",[d[i] for i in core]); p=1/3; rg=np.random.default_rng(1); N=20000; m={s:np.mean([len(run(nb,s,p,rg)) for _ in range(N//(1 if s in(hub,0) else 10))]) for s in(hub,0,5)}; print("people reached on average: popular",round(m[hub],1),"core",round(m[0],1),round(m[5],1))
    def typ(s):
        for q in range(4000):
            T=run(nb,s,p,np.random.default_rng(q))
            if len(T)==round(m[s]): return T
    json.dump(dict(E=E,P=P.tolist(),hub=hub,core=core,peel=o,m=[round(float(m[hub]),1),round(float(m[0]),1)],rh={str(a):b for a,b in typ(hub).items()},rc={str(a):b for a,b in typ(0).items()}),open(H10+"/net.json","w"))
