"""what is exactly on the other side of the world: for every country the places opposite its area (sea or countries) -> opposite.json"""
import numpy as np,json,os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from globe9 import W9,F9,D9
I=np.load(W9+"id1.npy",mmap_mode="r"); h,w=I.shape; I=np.asarray(I); la=90-(np.arange(h)+.5)*180/h; lo=(np.arange(w)+.5)*360/w-180; CW=np.cos(np.radians(la)); print(I.shape,np.unique(I)[-5:])
def sea(lo,la):
    if la<-60: return "the Southern Ocean"
    if la>66: return "the Arctic Ocean"
    if la<0: return "the Atlantic Ocean" if -67<=lo<20 else "the Indian Ocean" if 20<=lo<(147 if la<-30 else 129 if la<-8 else 105) else "the Pacific Ocean"
    return "the Indian Ocean" if 40<=lo<99 and la<30 else "the Atlantic Ocean" if -82<lo<20 and not(lo<-77 and la<8.5) else "the Pacific Ocean"
O={}
for i,f in enumerate(F9):
    y,x=np.nonzero(I==i+1)
    if not len(y): print("nothing for",f["n"]); continue
    wt=CW[y]; Y=h-1-y; X=(x+w//2)%w; k=I[Y,X]; t={}
    for j in np.unique(k):
        m=k==j; s=float(wt[m].sum()/wt.sum())
        if 1<=j<=len(F9): t[F9[j-1]["n"]]=t.get(F9[j-1]["n"],0)+s
        elif j==0:
            a,b=la[Y[m]],lo[X[m]]; q=np.array([sea(u,v) for u,v in zip(b[::max(1,len(b)//400)],a[::max(1,len(a)//400)])]); 
            for n in set(q): t[n]=t.get(n,0)+s*float((q==n).mean())
        else: t[f"other land {j}"]=t.get(f"other land {j}",0)+s
    O[f["c"]]=[[n,round(v*100,1)] for n,v in sorted(t.items(),key=lambda z:-z[1]) if v>.01]
json.dump(O,open(D9+"/opposite.json","w"),ensure_ascii=False,indent=0)
for i,f in enumerate(F9): print(f["n"],"->",", ".join(f"{n} {v:.0f}%" for n,v in O.get(f["c"],[])[:4]))
