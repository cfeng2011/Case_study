"""x07, part 2: the world map (equal-area, "Equal Earth"), every country filled with its flag; who is out turns black.
python3 world7.py build DATA   outlines of world-countries (ODbL) → world.npz and the picture $WORK/x07/map.png"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,glob,numpy as np
A1,A2,A3,A4=1.340264,-.081106,.000893,.003796; KM=258.0      # KM: points on the stage for one unit of the projection
def ee(lo,la):
    """longitude, latitude in degrees → x, y of the stage map (y down, 0,0 = equator and Greenwich)"""
    lo,la=np.radians(np.asarray(lo,float)),np.radians(np.asarray(la,float)); th=np.arcsin(math.sqrt(3)/2*np.sin(la)); t2=th*th; x=2*math.sqrt(3)*lo*np.cos(th)/(3*(9*A4*t2**4+7*A3*t2**3+3*A2*t2+A1)); y=th*(A4*t2**4+A3*t2**3+A2*t2+A1); return x*KM,-y*KM
def thin(a,tol):
    """Douglas-Peucker without recursion"""
    n=len(a)
    if n<6: return a
    k=np.zeros(n,bool); k[0]=k[-1]=True; S=[(0,n-1)]
    while S:
        i,j=S.pop()
        if j-i<2: continue
        p,q=a[i],a[j]; d=q-p; L=math.hypot(*d); v=a[i+1:j]-p; e=np.abs(v[:,0]*d[1]-v[:,1]*d[0])/L if L>1e-9 else np.hypot(v[:,0],v[:,1]); m=int(np.argmax(e))
        if e[m]>tol: k[i+1+m]=True; S+=[(i,i+1+m),(i+1+m,j)]
    return a[k]
SC_=4.; MX0,MX1=-2.72*KM,2.72*KM; MY0,MY1=float(ee(0,84)[1]),float(ee(0,-57)[1])
def build(src):
    C={c["cca3"].lower():c["cca2"].lower() for c in json.load(open(src+"/countries.json"))}; o={}
    for f in sorted(glob.glob(src+"/data/*.geo.json")):
        k3=os.path.basename(f)[:3]; k=C.get(k3,k3)
        if k=="aq": continue
        R=[]
        for g in json.load(open(f))["features"]:
            G=g.get("geometry")
            if not G: continue
            for p in (G["coordinates"] if G["type"]=="MultiPolygon" else [G["coordinates"]]):
                a=np.array([q[:2] for q in p[0]],float); x,y=ee(a[:,0],a[:,1]); b=np.stack([x,y],1); b=thin(b,.06); len(b)>2 and R.append(b.astype(np.float32))
        R.sort(key=lambda b:-abs(float(np.dot(b[:,0],np.roll(b[:,1],1))-np.dot(b[:,1],np.roll(b[:,0],1))))); o[k]=R
    d={}; [d.__setitem__(f"{k}|{i}",r) for k,R in o.items() for i,r in enumerate(R)]; np.savez_compressed(os.path.dirname(os.path.abspath(__file__))+"/world.npz",**d); print(len(o),"places",sum(len(r) for r in d.values()),"points")
if __name__=="__main__" and sys.argv[1:2]==["build"]: build(sys.argv[2]); sys.exit()
from base7 import *
area=lambda b: abs(float(np.dot(b[:,0],np.roll(b[:,1],1))-np.dot(b[:,1],np.roll(b[:,0],1))))/2
class World:
    def __init__(s):
        z=np.load(H7+"/world.npz"); s.R={}
        for k in z.files: q,i=k.split("|"); s.R.setdefault(q,[]).append(z[k])
        s.P={}; s.cen={}; s.box={}; s.tiny=set()
        for k,R in s.R.items():
            p=skia.Path(); [p.addPoly([skia.Point(float(x),float(y)) for x,y in r],True) for r in R]; s.P[k]=p; r=R[0]; s.box[k]=(r.min(0),r.max(0)); s.cen[k]=tuple(((r.min(0)+r.max(0))/2).tolist())
            if k in IX and max(r.max(0)-r.min(0))<7.5: s.tiny.add(k)
        s._im=None; s._st=None
    def image(s):
        """all flags in their outlines, drawn once"""
        f=W7+"map.png"
        if s._im is None:
            if not os.path.exists(f):
                q=surf(int((MX1-MX0)*SC_),int((MY1-MY0)*SC_)); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.scale(SC_,SC_); c.translate(-MX0,-MY0)
                for k,p in s.P.items():
                    if k not in IX: c.drawPath(p,P("#33406E")); c.drawPath(p,P("#1A2450",1,.5)); continue
                    im=rect_(k) if k in("us","ca","br","au","mx") else flagim(IX[k]); A_=area(s.R[k][0])
                    for j,r in enumerate(s.R[k]):
                        if j and area(r)<.10*A_ and j>8 and area(r)<2: continue
                    for j,r in enumerate(s.R[k]):
                        own=j==0 or area(r)>.06*A_; b0,b1=(r.min(0),r.max(0)) if own else s.box[k]; w,h=float(b1[0]-b0[0]),float(b1[1]-b0[1]); q_=min(2.2,max(.62,w/max(h,.01))); H=max(h,w/q_)*1.03; W_=H*q_; cx,cy=float(b0[0]+b1[0])/2,float(b0[1]+b1[1])/2; m=skia.Matrix.MakeRectToRect(skia.Rect.MakeWH(im.width(),im.height()),skia.Rect.MakeXYWH(cx-W_/2,cy-H/2,W_,H),skia.Matrix.kFill_ScaleToFit); pp=skia.Path(); pp.addPoly([skia.Point(float(x),float(y)) for x,y in r],True); c.drawPath(pp,skia.Paint(AntiAlias=True,Shader=im.makeShader(CL,CL,SP,m)))
                    c.drawPath(p,P("#FFFFFF",.85,.42))
                q.makeImageSnapshot().save(f,skia.kPNG)
            s._im=load(f)
        return s._im
    def to(s,cam,x,y): return (X0+X1)/2+(x-cam[0])*cam[2],cam[3]+(y-cam[1])*cam[2]
    def ll(s,cam,lo,la): x,y=ee(lo,la); return s.to(cam,float(x),float(y))
    def draw(s,c,cam,dead=(),hot={},t=0.,a=1.,glow={}):
        """cam = (x, y, zoom, middle of the picture); dead: black; hot {country: 0…1}: red and lifted; glow: golden outline"""
        c.save(); c.translate((X0+X1)/2,cam[3]); c.scale(cam[2],cam[2]); c.translate(-cam[0],-cam[1]); a<1 and c.saveLayerAlpha(skia.Rect.MakeLTRB(MX0-400,MY0-400,MX1+400,MY1+400),int(255*a)); c.drawImageRect(s.image(),skia.Rect.MakeLTRB(MX0,MY0,MX1,MY1),SP); z=1/cam[2]**.6
        for k in dead:
            if k in s.P: c.drawPath(s.P[k],P("#05060F",.90)); c.drawPath(s.P[k],P("#3A4680",.8,.6*z))
        for k in s.tiny:
            x,y=s.cen[k]; d=k in dead; r=4.4*z; c.drawCircle(x,y,r,P("#05060F" if d else "#FFFFFF",.9)); d or chip(c,IX[k],x,y,r*.86)
        for k,v in hot.items():
            if v<=0 or k not in s.P: continue
            p_=.5+.5*math.sin(t*7); c.drawPath(s.P[k],P("#FF2E46",(.66+.14*p_)*min(1,v))); c.drawPath(s.P[k],P("#FFD0D6",min(1,v),(1.1+1.6*max(0,1-v)+.5*p_)*z))
            if k in s.tiny: x,y=s.cen[k]; c.drawCircle(x,y,(5.5+9*max(0,1-v))*z,P("#FF2E46",min(1,v))); c.drawCircle(x,y,(5.5+9*max(0,1-v))*z,P("#FFD0D6",min(1,v),1.2*z))
        for k,v in glow.items():
            if v>0 and k in s.P: c.drawPath(s.P[k],P(GOLD,.35*v,7*z)); c.drawPath(s.P[k],P(GOLD,v,2.2*z))
        a<1 and c.restore(); c.restore()
if __name__=="__main__":
    import time; z=time.time(); w=World(); w.image(); print("picture",round(time.time()-z,1),"s; tiny",len(w.tiny)); q=surf(2560,1440); c=q.getCanvas(); c.scale(4/3,4/3); c.clear(0xFF0A1236); z=time.time(); dead={NAME and CC[i] for i in GONE[0]}; w.draw(c,(0,-30,1.,600),dead=dead,hot={CC[i]:1. for i in GONE[1]},t=1.); print("map",round(time.time()-z,3),"s"); q.makeImageSnapshot().save(W7+"maptest.png",skia.kPNG)
