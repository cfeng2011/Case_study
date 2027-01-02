"""Thumbnail of x27: the picture from thumb3d.py (WORK/x27/thumb/p00000.jpg), two words and an arrow"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x27/thumb/"; W,H=1280,720; f=surf(W,H); c=f.getCanvas(); SMP=skia.SamplingOptions(skia.CubicResampler.Mitchell())
im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+"p00000.jpg","rb").read())); c.drawImageRect(im,skia.Rect.MakeWH(W,H),SMP,skia.Paint(ColorFilter=skia.ColorFilters.Compose(skia.ColorFilters.Matrix([1.22,0,0,0,0, 0,1.22,0,0,0, 0,0,1.22,0,0, 0,0,0,1,0]),vivid(1.32,1.06))))
L=[("1","#FFD23F"),(" CUT","#FFFFFF")]; s=176; x=30
for q,col in L: text(c,q,x,160,s,col,1,800,"l",out=27); x+=tw(q,s)
def arc(w,col):
    p=skia.Path(); p.moveTo(396,600); p.quadTo(500,668,606,612); q=skia.Paint(Color4f=C4(col,1.),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); c.drawPath(p,q); h=skia.Path(); h.moveTo(560,578); h.lineTo(617,604); h.lineTo(594,662); c.drawPath(h,q)
arc(46,"#07122E"); arc(25,"#FFD23F")
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
