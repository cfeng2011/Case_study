"""thumbnail.png for x02: one ant after one second, a ball of ants heavier than the Earth after five minutes. Needs the two pictures of thumb3d.py in $WORK/x02/th"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../b3",D+"/../sim",D+"/../.."]
import enlib,lib,skia,numpy as np
from look import *; from real import vivid
T=os.environ["WORK"]+"/x02/th/"; W,H=1280,720; s=skia.Surface(W,H); c=s.getCanvas(); o=skia.SamplingOptions(skia.CubicResampler.Mitchell()); V=vivid(1.42,1.10)
P=lambda col,**k: skia.Paint(Color=skia.Color(*[int(col[i:i+2],16) for i in(1,3,5)]),AntiAlias=True,**k)
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((760,380),760,[skia.Color(36,48,150),skia.Color(8,8,40)]))); R=np.random.default_rng(3)
for x,y,r in zip(R.uniform(330,W,120),R.uniform(0,H,120),R.uniform(.8,2.6,120)): c.drawCircle(x,y,r,P("#FFFFFF",))
def glow(im,rc,sig,col,a):
    p=skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0,0,sig,sig,col)); c.drawImageRect(im,rc,o,p)
b=skia.Image.open(T+"ball.png"); rc=skia.Rect.MakeWH(W,H); glow(b,rc,22,skia.Color(255,120,40,230),1); c.drawImageRect(b,rc,o,skia.Paint(ColorFilter=V))
q=skia.Path(); q.moveTo(0,0); q.lineTo(424,0); q.lineTo(326,H); q.lineTo(0,H); q.close(); c.save(); c.clipPath(q,True); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((190,430),520,[skia.Color(255,236,120),skia.Color(255,186,20)])))
a=skia.Image.open(T+"ant.png"); g=440; ra=skia.Rect.MakeXYWH(-38,222,g,g); c.drawOval(skia.Rect.MakeXYWH(30,566,300,40),skia.Paint(Color=skia.Color(150,90,0,90),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9))); c.drawImageRect(a,ra,o,skia.Paint(ColorFilter=vivid(1.35,1.08))); c.restore()
l=skia.Path(); l.moveTo(424,-10); l.lineTo(326,H+10); c.drawPath(l,P("#FFFFFF",Style=skia.Paint.kStroke_Style,StrokeWidth=12))
def num(tx,x,y,f,col,ol=26):
    F=lib.font(f,900) if hasattr(lib,"font") else None
    text(c,tx,x,y,f,col,1,900,"c",out=ol)
num("0:01",186,182,150,"#FFFFFF",24); num("5:00",1092,178,156,"#FFD21F",24)
s.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); im=s.makeImageSnapshot(); k=skia.Surface(W+336+20,H+200); d=k.getCanvas(); d.clear(skia.Color(20,20,20)); d.drawImage(im,0,0); d.drawImageRect(im,skia.Rect.MakeXYWH(W+20,0,336,189),o); d.drawImageRect(im,skia.Rect.MakeXYWH(W+20,220,168,94),o); k.makeImageSnapshot().save(T+"see.png",skia.kPNG); print("ok",os.path.getsize(D+"/thumbnail.png"))
