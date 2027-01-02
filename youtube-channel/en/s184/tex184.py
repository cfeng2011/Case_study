"""textures: T-shirt front and back, pants, stripes of the straw. python3 tex184.py"""
import os,sys,numpy as np,skia
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from cloth import SH,PA
T=D+"/../b3/tex/"; Z=200; W,H=int(5.6*Z),int(4.7*Z); X=lambda x: (x+2.8)*Z; Y=lambda y: (2.2-y)*Z
def col(h,a=1.): return skia.Color4f(int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
def line(c,P,cl,w,dash=None):
    p=skia.Path(); p.moveTo(X(P[0][0]),Y(P[0][1])); [p.lineTo(X(x),Y(y)) for x,y in P[1:]]; q=skia.Paint(Color4f=col(cl),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w*Z,StrokeCap=skia.Paint.kButt_Cap if dash else skia.Paint.kRound_Cap); dash and q.setPathEffect(skia.DashPathEffect.Make([dash*Z,dash*Z*.8],0)); c.drawPath(p,q)
def weave(s,name,k=.035):
    a=s.makeImageSnapshot().toarray()[:,:,:3][:,:,::-1].astype(float); r=np.random.default_rng(3); n=r.normal(size=a.shape[:2]); n=(n+np.roll(n,1,0)+np.roll(n,1,1)+np.roll(n,2,0))/2; a*=1+k*n[...,None]; from PIL import Image; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(T+name)
S=dict((n if n else "s%d"%i,P) for i,(n,P) in enumerate(SH))
for side in "fb":
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(col("#16BFB2")); q=skia.Paint(Color4f=col("#FFC22E"),AntiAlias=True)
    for a,b in((-9,-1.40),(1.40,9)): c.drawRect(skia.Rect.MakeLTRB(X(a),0,X(b),Y(-.35)),q)
    for x in(-1.40,1.40): line(c,[(x,2.1),(x,-.30)],"#FFFFFF",.035)
    line(c,S["hem"],"#F0303F",.34); line(c,S["neck"],"#FFFFFF",.26); line(c,S["R"],"#FFFFFF",.20); line(c,S["L"],"#FFFFFF",.20)
    if side=="f":      # a smiling face that will be stretched
        for x in(-.46,.46): c.drawCircle(X(x),Y(.10),.25*Z,skia.Paint(Color4f=col("#FFFFFF"),AntiAlias=True)); c.drawCircle(X(x*.93),Y(.08),.13*Z,skia.Paint(Color4f=col("#0B1020"),AntiAlias=True))
        line(c,[(x,-.52-.34*(1-(x/.62)**2)) for x in np.linspace(-.62,.62,30)],"#0B3A4A",.12)
    weave(s,"shirt_%s.png"%side)
s=skia.Surface(W,H); c=s.getCanvas(); c.clear(col("#3B6FD8")); P=dict((n if n else "s%d"%i,q) for i,(n,q) in enumerate(PA)); line(c,P["waist"],"#274C9E",.46); line(c,[(0,1.9),(0,.42)],"#FFC22E",.03,.07)
for k in(-1,1): line(c,[(k*.42,1.72),(k*.62,1.25),(k*1.22,1.12)],"#FFC22E",.035,.07); line(c,[(k*.40,-2.3),(k*1.8,-2.3)],"#274C9E",.34)
c.drawCircle(X(0),Y(1.82),.08*Z,skia.Paint(Color4f=col("#FFD25A"),AntiAlias=True)); weave(s,"pants.png",.06)
a=np.zeros((64,256,3),np.uint8); a[:]=(255,255,255); u=(np.arange(256)+.5)/256; a[:,(u<.5)]=(238,48,62); from PIL import Image; Image.fromarray(a).save(T+"candy.png"); print("ok",W,H)
