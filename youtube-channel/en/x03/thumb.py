"""thumbnail.png for x03: couch against rocket. Needs the picture of thumb3d.py: $WORK/x03/th/big.png (+ .json: lines of wind)"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../b3",D+"/../sim",D+"/../.."]
import enlib,lib,skia,numpy as np
from look import *; from real import vivid
T=os.environ["WORK"]+"/x03/th/"; W,H=1280,720; s=skia.Surface(W,H); c=s.getCanvas(); o=skia.SamplingOptions(skia.CubicResampler.Mitchell()); R=np.random.default_rng(3)
b=skia.Image.open(T+"big.png"); c.drawImageRect(b,skia.Rect.MakeWH(W,H),o,skia.Paint(ColorFilter=vivid(1.45,1.12)))
for i,((x0,y0),(x1,y1)) in enumerate(json.load(open(T+"big.json"))):      # wind: thick near us, thin far away
    if i<16 or any(390<x0+(x1-x0)*u<925 and 225<y0+(y1-y0)*u<720 for u in np.linspace(0,1,12)): continue      # none across the couch
    L=np.hypot(x1-x0,y1-y0); w=3+R.uniform(0,6); nx,ny=-(y1-y0)/L,(x1-x0)/L; p=skia.Path(); p.moveTo(x0+nx*w/2,y0+ny*w/2); p.lineTo(x0-nx*w/2,y0-ny*w/2); p.lineTo(x1,y1); p.close()
    c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[skia.Color(255,255,255,190),skia.Color(255,255,255,0)])))
c.drawRect(skia.Rect.MakeWH(W,250),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,250)],[skia.Color(10,40,120,150),skia.Color(10,40,120,0)])))
F=132; f2=84; P=[("COUCH",F,"#FFD21F"),("vs",f2,"#FFFFFF"),("ROCKET",F,"#FFFFFF")]; g=26; tot=sum(tw(a,f,900) if tw.__code__.co_argcount>2 else tw(a,f) for a,f,_ in P)+2*g; x=(W-tot)/2
for a,f,col in P: text(c,a,x,136,f,col,1,900,"l",out=24); x+=tw(a,f,900)+g
s.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); im=s.makeImageSnapshot(); k=skia.Surface(W+356,H); d=k.getCanvas(); d.clear(skia.Color(20,20,20)); d.drawImage(im,0,0); d.drawImageRect(im,skia.Rect.MakeXYWH(W+20,0,336,189),o); d.drawImageRect(im,skia.Rect.MakeXYWH(W+20,220,168,94),o); k.makeImageSnapshot().save(T+"see.png",skia.kPNG); print("ok",os.path.getsize(D+"/thumbnail.png"))
