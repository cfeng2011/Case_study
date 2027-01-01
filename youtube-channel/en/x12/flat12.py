"""x12: a flat map of the world that keeps areas true (Equal Earth projection), from the borders of x09 (Natural Earth 1:10m, public domain) -> world12.npz
python3 flat12.py ATLAS"""
import os,sys,json,numpy as np; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../x09")
A1,A2,A3,A4=1.340264,-.081106,.000893,.003796
def proj(lo,la): q=np.arcsin(3**.5/2*np.sin(np.radians(la))); q2=q*q; q6=q2**3; return 2*3**.5*np.radians(lo)*np.cos(q)/(3*(9*A4*q6*q2+7*A3*q6+3*A2*q2+A1)),-(A4*q6*q2*q+A3*q6*q+A2*q2*q+A1*q)
def clip(r,x,sg):
    """the part of a ring with sg*(lon-x) <= 0"""
    o=[]; n=len(r)
    for i in range(n):
        a,b=r[i],r[(i+1)%n]; ia,ib=sg*(a[0]-x)<=0,sg*(b[0]-x)<=0
        if ia: o.append(a)
        if ia!=ib: u=(x-a[0])/(b[0]-a[0]); o.append(a+(b-a)*u)
    return np.array(o).reshape(-1,2)
def thin(p,d):
    o=[p[0]]
    for q in p[1:-1]:
        if abs(q-o[-1]).max()>=d: o.append(q)
    o.append(p[-1]); return np.array(o)
if __name__=="__main__":
    from geo9 import countries; F=[f["c"] for f in json.load(open(D+"/../x07/facts.json"))]; C,R=countries(sys.argv[1],F); R=[(n,p) for n,p in (R.items() if isinstance(R,dict) else R)]; P=[]; who=[]; grp=[]; g=0
    for c,polys in list(C.items())+R:
        k=F.index(c) if c in F and c in C else -1
        if k<0 and "ntarc" in str(c): continue
        for poly in polys:
            g+=1
            for ring in poly:
                r=np.asarray(ring,float); m=360*np.floor((r[:,0].min()+180)/360); r=r-[m,0]; parts=[r] if r[:,0].max()<=180 else [clip(r,180,1),clip(r,180,-1)-[360,0]]
                for j,q in enumerate(parts):
                    if len(q)<3: continue
                    n=np.maximum(1,np.ceil(np.abs(np.diff(np.r_[q,q[:1]],axis=0)).max(1)/2).astype(int)); q=np.concatenate([q[i]+(np.r_[q,q[:1]][i+1]-q[i])*np.arange(n[i])[:,None]/n[i] for i in range(len(q))]); x,y=proj(q[:,0],q[:,1]); e=thin(np.stack([x,y],1),.0011)
                    if len(e)<3 or (np.ptp(e,0).max()<.0016 and len(polys)>3): continue
                    P.append(e.astype(np.float32)); who.append(k); grp.append(2*g+j)
    off=np.cumsum([0]+[len(p) for p in P]); np.savez_compressed(D+"/world12.npz",p=np.concatenate(P),off=off,who=np.array(who),grp=np.array(grp)); print(len(P),"rings",off[-1],"points",len(set(who)),os.path.getsize(D+"/world12.npz")//1024,"KB")
