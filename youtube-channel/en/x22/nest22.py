"""x22: do all these countries fit into the outline at the same time? Guided local search: everything lies in the box with overlaps; again and again one tile that overlaps jumps to the place (every place, many directions, by Fourier) where its weighted overlap is smallest; overlaps that stay become more expensive.
python3 nest22.py OUTLINE N|CODE:COUNT,CODE,… [km per pixel] [minutes] [seed] [start.json]  → $WORK/x21/nest_OUTLINE_N.json when nothing overlaps any more"""
import sys,os,math,json,time; FD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[FD,FD+"/../b3",FD+"/../x09"]
import numpy as np,skia
from scipy import fft as F,ndimage as nd
import tiles as TL
from fit22 import Box,shape,WH,BL
def pic(w,h,f): q=skia.Surface(w,h); c=q.getCanvas(); f(c); return q.makeImageSnapshot().toarray()[:,:,0]
class Nest:
    def __init__(s,name,L,g=12.,seed=0,lim=110,rmin=0.,start=None):
        s.name=name; s.g=g; s.lim=lim; s.b=Box(name,g); s.D=TL.load(sorted(set(L))); s.rg=np.random.default_rng(seed); s.L=sorted(L,key=lambda c:-s.D[c]["km2"]); s.n=len(s.L); o=skia.Path(); o.addPoly([skia.Point(float(x),float(y)) for x,y in s.b.r],True); s.w,s.h=s.b.w,s.b.h
        def f(c): c.clear(skia.ColorWHITE); c.scale(1/g,1/g); c.translate(-float(s.b.lo[0]),-float(s.b.lo[1])); c.drawPath(o,BL)
        s.log=[]; s.out=(pic(s.w,s.h,f)>lim); s.m=[int(2*s.D[c]["R"]/g)+5 for c in s.L]; s.cache={}; s.X=[None]*s.n; s.wt=np.ones((s.n,s.n+1)); s.area=[s.D[c]["km2"]/g/g for c in s.L]; s.M=[None]*s.n
        if start: 
            P=list(start)
            for i,c in enumerate(s.L):
                q=next((p for p in P if p[0]==c),None)
                if q: P.remove(q); m=s.m[i]; s.put(i,round((q[2]-s.b.lo[1])/g-m/2),round((q[1]-s.b.lo[0])/g-m/2),round(math.degrees(q[3]),2)%360)
    def tile(s,c,m,d):
        k=(c,d)
        if k not in s.cache:
            if len(s.cache)>6000: s.cache.clear()
            def f(cv): cv.clear(skia.ColorBLACK); cv.translate(m/2,m/2); cv.scale(1/s.g,1/s.g); cv.rotate(float(d)); cv.drawPath(shape(c),WH)
            t=pic(m,m,f)>s.lim
            if not t.any(): t[m//2,m//2]=True
            s.cache[k]=t
        return s.cache[k]
    def put(s,i,y,x,d): s.X[i]=(y,x,d); s.M[i]=s.tile(s.L[i],s.m[i],d); m=s.m[i]; s.log.append((i,round(float(s.b.lo[0]+(x+m/2)*s.g),1),round(float(s.b.lo[1]+(y+m/2)*s.g),1),round(float(d),2),round(getattr(s,'tot',0)*s.g*s.g)))
    def onto(s,A,i,v=1.):
        y,x,d=s.X[i]; m=s.m[i]; y0,x0=max(0,y),max(0,x); y1,x1=min(A.shape[0],y+m),min(A.shape[1],x+m)
        if y1>y0 and x1>x0: A[y0:y1,x0:x1]+=v*s.M[i][y0-y:y1-y,x0-x:x1-x]
    def over(s,i,j):
        """pixels both of them cover; j = n: outside the box"""
        y,x,_=s.X[i]; m=s.m[i]
        if j==s.n:
            a=s.M[i]; t=int(a.sum()); y0,x0=max(0,y),max(0,x); y1,x1=min(s.h,y+m),min(s.w,x+m); return t if y1<=y0 or x1<=x0 else t-int((a[y0-y:y1-y,x0-x:x1-x]&~s.out[y0:y1,x0:x1]).sum())
        v,u,_=s.X[j]; k=s.m[j]; y0,x0=max(y,v),max(x,u); y1,x1=min(y+m,v+k),min(x+m,u+k)
        return 0 if y1<=y0 or x1<=x0 else int((s.M[i][y0-y:y1-y,x0-x:x1-x]&s.M[j][y0-v:y1-v,x0-u:x1-u]).sum())
    def best(s,i,dirs,contact=False):
        m=s.m[i]; A=np.zeros((s.h,s.w),np.float32); A+=s.out*float(s.wt[i,s.n])
        for j in range(s.n):
            if j!=i and s.X[j] is not None: s.onto(A,j,float(s.wt[i,j]))
        ny,nx=F.next_fast_len(s.h+m,True),F.next_fast_len(s.w+m,True); B=np.full((ny,nx),float(s.wt[i,s.n]),np.float32); B[:s.h,:s.w]=A; FB=F.rfft2(B); b=None
        for d in dirs:
            t=s.tile(s.L[i],m,d); P=np.zeros((ny,nx),np.float32); P[:m,:m]=t; o=F.irfft2(FB*np.conj(F.rfft2(P)),s=(ny,nx))[:s.h,:s.w]; v=float(o.min())
            if contact and v<.5:
                e=nd.binary_dilation(t,iterations=2)&~t; P[:]=0; P[:m,:m]=e; q=F.irfft2((FB if contact!=2 else FB)*np.conj(F.rfft2(P)),s=(ny,nx))[:s.h,:s.w]; q=np.where(o<.5,q,-1); k=int(np.argmax(q)); v=-float(q.flat[k])
            else: k=int(np.argmin(o+s.rg.random(o.shape)*.4))
            if b is None or v<b[0]: b=(v,k//s.w,k%s.w,d)
        return b
    def run(s,minutes=5.,say=20.,small=5.):
        """True when nothing overlaps"""
        z0=time.time(); last=0; G=s.g; big=[i for i in range(s.n) if s.area[i]>small]
        for i in range(s.n):
            if s.X[i] is None and i in big: D_=np.round(s.rg.uniform(0,360,10),1); v,y,x,d=s.best(i,D_); s.put(i,y,x,d)
        it=0
        while time.time()-z0<minutes*60:
            O=np.zeros((s.n,s.n+1))
            for a,i in enumerate(big):
                O[i,s.n]=s.over(i,s.n)
                for j in big[a+1:]: O[i,j]=O[j,i]=s.over(i,j)
            tot=O[:,:s.n].sum()/2+O[:,s.n].sum(); s.tot=tot
            if time.time()-last>say: last=time.time(); print(f"{time.time()-z0:5.0f} s, step {it}: overlap {tot*G*G/1e3:.0f} thousand km², {int((O.sum(1)>0).sum())} tiles",flush=True)
            if tot<=s.tol: return True
            c=(O*s.wt).sum(1); q=[i for i in big if c[i]>0]; p=np.array([c[i] for i in q])**.5; i=int(s.rg.choice(q,p=p/p.sum())); cur=s.X[i]; dirs=[cur[2]]+[round(float(x),1) for x in s.rg.uniform(0,360,8)]+[round((cur[2]+float(x))%360,1) for x in s.rg.normal(0,6,5)]; v,y,x,d=s.best(i,dirs); old=c[i]
            if v<old-.4: s.put(i,y,x,d)
            else:
                for j in range(s.n+1):
                    if O[i,j]>0: s.wt[i,j]*=1.25; 
                    if O[i,j]>0 and j<s.n: s.wt[j,i]=s.wt[i,j]
            it+=1
            if it%60==0: s.wt=1+(s.wt-1)*.9
        return False
    tol=0
    def rest(s):
        """the small ones into the holes"""
        miss=[]
        s.wt[:]=1
        for i in range(s.n):
            if s.X[i] is not None: continue
            b=s.best(i,[0,90,45,135,20,60,110,160][:8 if s.area[i]>2 else 2],True)
            if b[0]<.5: s.put(i,*b[1:])
            else: miss.append(s.L[i])
        return miss
    def places(s): return [(c,float(s.b.lo[0]+(x+m/2)*s.g),float(s.b.lo[1]+(y+m/2)*s.g),math.radians(d)) for c,m,X in zip(s.L,s.m,s.X) if X for y,x,d in [X]]
def codes(name,what):
    D=TL.load(list(json.load(open(FD+"/../x19/people.json"))))
    if what.isdigit(): return sorted([c for c in D if c!=name],key=lambda c:D[c]["km2"])[:int(what)]
    o=[]
    for w in what.split(","): c,_,n=w.partition(":"); o+=[c]*int(n or 1)
    return o
if __name__=="__main__":
    name,what=sys.argv[1:3]; g=float(sys.argv[3]) if len(sys.argv)>3 else 12.; mi=float(sys.argv[4]) if len(sys.argv)>4 else 3.; seed=int(sys.argv[5]) if len(sys.argv)>5 else 0; st=json.load(open(sys.argv[6]))["P"] if len(sys.argv)>6 else None
    L=codes(name,what); N=Nest(name,L,g,seed,start=st); print(name,what,len(L),"tiles, area",round(sum(N.area)*g*g/N.b.L["km2"]*100,1),"%",flush=True); ok=N.run(mi); miss=N.rest() if ok else None; f=os.environ["WORK"]+f"/x21/nest_{name}_{what.replace(':','x').replace(',','_')[:60]}_{g:g}.json"
    print("## ",name,what,"ALL FIT" if ok and not miss else f"NOT YET (overlap {N.tot*g*g/1e3:.0f} thousand km²)" if not ok else f"big ones fit, missing {miss}",flush=True); json.dump(dict(P=N.places(),ok=bool(ok),miss=miss,g=g),open(f,"w")); ok and json.dump(dict(L=N.L,moves=N.log,g=g,seed=seed),open(f.replace('.json','_log.json'),"w")); print(f,len(N.log),'moves')
