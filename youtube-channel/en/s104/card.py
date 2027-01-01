"""draws the picture side of the postcard"""
import sys,os,math,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../.."]
import enlib,lib,skia
from lib import *
W_,H_=1500,1000; f=surf(W_,H_); c=f.getCanvas(); c.clear(skia.ColorSetRGB(255,249,236)); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(45,45,W_-90,H_-90),14,14),skia.ClipOp.kIntersect,True)
G=lambda y0,y1,cols,pos=None: skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[skia.Color(*(int(h[i:i+2],16) for i in(1,3,5))) for h in cols],pos),AntiAlias=True)
c.drawRect(skia.Rect.MakeWH(W_,640),G(40,640,["#4F6BF0","#E35BA8","#FF8A5C","#FFD66E"])); c.drawCircle(960,600,205,G(395,640,["#FFF3A8","#FFB03A"])); c.drawRect(skia.Rect.MakeXYWH(0,600,W_,400),G(600,860,["#FF9D5C","#2B8FB8","#1C6E9E"]))
random.seed(4)
for i in range(46): y=612+i*4.6; w=max(20,(210-i*2.2)*random.uniform(.45,1)); rr(c,960-w+random.uniform(-26,26),y,2*w*random.uniform(.5,1),4,2,"#FFE7A0",.75*(1-i/60))
p=skia.Path(); p.moveTo(0,820); p.cubicTo(300,760,640,850,900,905); p.cubicTo(1150,950,1350,900,W_,930); p.lineTo(W_,H_); p.lineTo(0,H_); p.close(); c.drawPath(p,G(780,1000,["#FFE3A6","#F2BE73"]))
p=skia.Path(); p.moveTo(238,860); p.cubicTo(262,640,300,470,392,330); q=skia.Paint(Color=skia.ColorSetRGB(58,32,60),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=34,StrokeCap=skia.Paint.kRound_Cap); c.drawPath(p,q)
for a in(-172,-142,-108,-68,-36,-4,22): L=265; r=math.radians(a); x,y=392+L*math.cos(r),330+L*math.sin(r)*.8+95; p=skia.Path(); p.moveTo(392,330); mx,my=392+L*.55*math.cos(r),330+L*.62*math.sin(r)-60; p.quadTo(mx,my-28,x,y); p.quadTo(mx,my+44,392,330); c.drawPath(p,skia.Paint(Color=skia.ColorSetRGB(38,88,72),AntiAlias=True))
c.restore()
text(c,"Hello from",960,205,92,"#FFFFFF",1,700,"c")
for dx,dy,col in((9,9,"#3A203C"),(0,0,"#FFFFFF")): text(c,"PARADISE",930+dx,345+dy,168,col,1,800,"c")
f.makeImageSnapshot().save(D+"/../b3/tex/card104.png",skia.kPNG)
