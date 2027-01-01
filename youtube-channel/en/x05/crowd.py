"""art/crowd.png: a ball covered with people seen from above (equirectangular), every one with the same room. python3 crowd.py"""
import sys,os,math,numpy as np; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/../b3"]
from parade import *
W,H=3072,1536; n=3200; rg=np.random.default_rng(1); q=surf(W,H); c=q.getCanvas(); k=q.imageInfo().width()/W; c.scale(1,1); c.clear(skia.Color(38,44,74)); i=np.arange(n)+.5; la=np.arcsin(1-2*i/n); lo=(i*math.pi*(3-math.sqrt(5)))%(2*math.pi); st=math.sqrt(4*math.pi/n); la=la+rg.normal(0,st*.10,n); lo=lo+rg.normal(0,st*.10,n)/np.maximum(.05,np.cos(la)); SH="#FFC83D #FF5A8C #5ACBFF #6CF0A0 #FF9F6B #B78CFF #FFFFFF #F2545B #3E7BFA #2BC7A8".split(); SK="#F2BF92 #C68642 #8D5524 #E0AC69 #FFDBAC #5C3A21".split(); HA="#2A1A10 #4A2C1A #15120F #7A4A24 #C98A3B #15120F #8A8A92".split(); u=H/math.pi
for a,b in zip(la,lo):
    x=(b%(2*math.pi))*u; y=H/2-a*u; f=1/max(.04,math.cos(a)); r=st*u*.44; t=rg.uniform(0,360); cs=(SH[rg.integers(10)],SK[rg.integers(6)],HA[rg.integers(7)])
    for X in(x-W,x,x+W):
        if X<-r*f-4 or X>W+r*f+4: continue
        c.save(); c.translate(X,y); c.scale(f,1); c.rotate(t); c.drawOval(skia.Rect.MakeXYWH(-r,-r*.56,2*r,r*1.12),P(cs[0])); c.drawCircle(0,0,r*.50,P(cs[1])); c.drawArc(skia.Rect.MakeXYWH(-r*.53,-r*.53,r*1.06,r*1.06),150,240,True,P(cs[2])); c.restore()
im=q.makeImageSnapshot(); print(im.width(),im.height()); os.makedirs(D+"/art",exist_ok=True); im.save(D+"/art/crowd.png",skia.kPNG)
