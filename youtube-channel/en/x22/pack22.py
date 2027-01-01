"""x22: the N smallest countries into an outline, the largest first, every one where it touches the most (greedy; overlap and contact for all places at once by Fourier).
python3 pack22.py OUTLINE N [km per pixel] [step in degrees] [variant] → $WORK/x21/pack_OUTLINE_N_V.json [(code, x, y, angle)] + who found no place"""
import sys,os,math,json,time; FD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[FD,FD+"/../b3",FD+"/../x09"]
import numpy as np,skia
from scipy import fft as F,ndimage as nd
import tiles as TL
from fit22 import Box,shape,WH,BL
def mask(w,h,f,lim): q=skia.Surface(w,h); c=q.getCanvas(); f(c); return q.makeImageSnapshot().toarray()[:,:,0]>lim
def run(name,N,g=9.,step=6,var=0,codes=None,say=True,lim=70):
    D=TL.load(list(json.load(open(FD+"/../x19/people.json")))); b=Box(name,g); order=codes or sorted([c for c in D if c!=name],key=lambda c:D[c]["km2"])[:N]; rg=np.random.default_rng(var); L=sorted(order,key=lambda c:-D[c]["km2"]*(1+.12*rg.normal() if var else 1)); miss=[]; z0=time.time()
    o=skia.Path(); o.addPoly([skia.Point(float(x),float(y)) for x,y in b.r],True)
    def start(c): c.clear(skia.ColorWHITE); c.scale(1/g,1/g); c.translate(-float(b.lo[0]),-float(b.lo[1])); c.drawPath(o,BL)
    T=mask(b.w,b.h,start,lim).astype(np.float32)
    for n,code in enumerate(L):
        R=D[code]["R"]; m=int(2*R/g)+6; ny,nx=F.next_fast_len(b.h+m,True),F.next_fast_len(b.w+m,True); A=np.ones((ny,nx),np.float32); A[:b.h,:b.w]=T; FT=F.rfft2(A); r=math.sqrt(D[code]["km2"])/g; dirs=np.arange(0,360,step if r>6 else 15 if r>2.5 else 45)+(rg.uniform(0,step) if var else 0); best=None
        for d in dirs:
            def f(c): c.clear(skia.ColorBLACK); c.translate(m/2,m/2); c.scale(1/g,1/g); c.rotate(float(d)); c.drawPath(shape(code),WH)
            t=mask(m,m,f,lim)
            if not t.any(): t[m//2,m//2]=True
            e=nd.binary_dilation(t,iterations=2)&~t; P=np.zeros((ny,nx),np.float32); P[:m,:m]=t; o1=F.irfft2(FT*np.conj(F.rfft2(P)),s=(ny,nx))[:b.h,:b.w]; free=o1<.5
            if not free.any(): continue
            P[:]=0; P[:m,:m]=e; o2=F.irfft2(FT*np.conj(F.rfft2(P)),s=(ny,nx))[:b.h,:b.w]/max(1,e.sum()); o2=np.where(free,o2,-1); i=int(np.argmax(o2)); v=float(o2.flat[i])
            if best is None or v>best[0]: best=(v,i//b.w,i%b.w,float(d))
        if best is None: miss.append(code); continue
        v,y,x,d=best; X,Y=b.lo[0]+(x+m/2)*g,b.lo[1]+(y+m/2)*g; b.P.append((code,float(X),float(Y),math.radians(d)))
        def f(c): c.clear(skia.ColorBLACK); c.scale(1/g,1/g); c.translate(float(X-b.lo[0]),float(Y-b.lo[1])); c.rotate(d); c.drawPath(shape(code),WH)
        T=np.maximum(T,mask(b.w,b.h,f,lim))
        if say and n%10==0: print(n,code,round(v,2),round(time.time()-z0),"s",flush=True)
        if len(miss)>6: break
    a=sum(D[c]["km2"] for c,*_ in b.P)/b.L["km2"]; print(f"## {name} N={N} variant {var}: {len(b.P)} placed, no place: {miss}, filled {a*100:.1f} %, {time.time()-z0:.0f} s",flush=True); json.dump(dict(P=b.P,miss=miss,N=N),open(os.environ["WORK"]+f"/x21/pack_{name}_{N}_{var}.json","w")); return b.P,miss
if __name__=="__main__": run(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]) if len(sys.argv)>3 else 9.,int(sys.argv[4]) if len(sys.argv)>4 else 6,int(sys.argv[5]) if len(sys.argv)>5 else 0)
