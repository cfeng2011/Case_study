"""x22: which countries fit into an outline, exactly as they are? The outline and the tile as pictures (10 km a pixel); their overlap for every place at once by Fourier, in steps of 3 degrees.
python3 fit22.py OUTLINE one CODE… | many CODE… (each as many copies as one after the other finds a place) | all CODE,CODE,… (greedy, the largest first)"""
import sys,os,math,json; FD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[FD+"/../b3",FD+"/../x09"]
import numpy as np,skia
import tiles as TL,lands as LA
WH=skia.Paint(Color=skia.ColorWHITE,AntiAlias=True); BL=skia.Paint(Color=skia.ColorBLACK,AntiAlias=True)
class Box:
    def __init__(s,name,g=10.):
        s.g=g; s.L=LA.land(name); s.r=s.L["ring"]; s.lo=s.r.min(0)-60; w,h=(s.r.max(0)+60-s.lo)/g; s.w,s.h=int(w)+1,int(h)+1; s.P=[]
    def taken(s):
        q=skia.Surface(s.w,s.h); c=q.getCanvas(); c.clear(skia.ColorWHITE); c.scale(1/s.g,1/s.g); c.translate(-float(s.lo[0]),-float(s.lo[1])); z=skia.Path(); z.addPoly([skia.Point(float(a),float(b)) for a,b in s.r],True); c.drawPath(z,BL)
        for code,x,y,a in s.P: c.save(); c.translate(x,y); c.rotate(math.degrees(a)); c.drawPath(shape(code),WH); c.restore()
        return (q.makeImageSnapshot().toarray()[:,:,0]>100).astype(np.float32)
    def place(s,code,step=3,best="low",tol=0.):
        """free places for a country in every direction; best: low = as deep as possible, any = first found"""
        T=s.taken(); FT=np.fft.rfft2(T); R=TL.load([code])[code]["R"]; m=int(2*R/s.g)+4; B=None
        if m>max(s.w,s.h)*1.6: return None
        H,W=max(s.h,m)+0,max(s.w,m)+0; ny,nx=s.h+m,s.w+m; FT=np.fft.rfft2(np.pad(T,((0,m),(0,m)),constant_values=1.))
        for d in range(0,360,step):
            q=skia.Surface(m,m); c=q.getCanvas(); c.clear(skia.ColorBLACK); c.translate(m/2,m/2); c.scale(1/s.g,1/s.g); c.rotate(d); c.drawPath(shape(code),WH); t=np.zeros((ny,nx),np.float32); t[:m,:m]=q.makeImageSnapshot().toarray()[:,:,0]>100; o=np.fft.irfft2(FT*np.conj(np.fft.rfft2(t)),s=(ny,nx)); o=o[:s.h,:s.w]; Y,X=np.nonzero(o<.5+tol)
            if len(Y):
                i=int(np.argmax(Y)); v=(Y[i],X[i],d,len(Y))
                if B is None or v[0]>B[0]: B=v
                if best=="any": break
            elif B is None or True: s.least=min(getattr(s,"least",1e18),float(o.min()))
        if B is None: return None
        return (s.lo[0]+(B[1]+m/2)*s.g,s.lo[1]+(B[0]+m/2)*s.g,math.radians(B[2]))
_S={}
def shape(code):
    if code not in _S:
        z=skia.Path()
        for p in TL.load([code])[code]["P"]: z.addPoly([skia.Point(float(a),float(b)) for a,b in p[0]],True)
        _S[code]=z
    return _S[code]
if __name__=="__main__":
    import time; n,what,C=sys.argv[1],sys.argv[2],sys.argv[3:]; D=TL.load(list(json.load(open(FD+"/../x19/people.json"))))
    if what=="one":
        for c in C: z=time.time(); b=Box(n); b.least=1e18; p=b.place(c); print(c,"FITS, turned by %d degrees"%round(math.degrees(p[2])) if p else f"does not fit; at least {b.least*100/1e3:.0f} thousand square kilometers stay outside",f"| area {D[c]['km2']/b.L['km2']*100:.0f} %",round(time.time()-z,1),"s",flush=True)
    if what=="many":
        for c in C:
            z=time.time(); b=Box(n,14.)
            while True:
                p=b.place(c,6)
                if not p: break
                b.P.append((c,*p))
            print(c,len(b.P),"copies | by area",int(b.L["km2"]/D[c]["km2"]),round(time.time()-z,1),"s",flush=True)
    if what=="all":
        b=Box(n,12.); L=sorted(C[0].split(","),key=lambda c:-D[c]["km2"]); miss=[]
        for c in L:
            p=b.place(c,6)
            if p: b.P.append((c,*p))
            else: miss.append(c)
        print(len(b.P),"of",len(L),"missing:",miss,"| area",round(sum(D[c]["km2"] for c in L)/b.L["km2"]*100),"%")
