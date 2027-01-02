"""Thumbnail: a giant pencil, cut open, the lead inside, and one word. The picture comes from thumbscene.py (bash $S/work/still.sh .../thumbscene.py WORK/x28/thumb/t 1920 1080 40)"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x28/thumb/t/"; W,H=1280,720; f=surf(W,H); c=f.getCanvas(); SMP=skia.SamplingOptions(skia.CubicResampler.Mitchell())
im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+"p00000.jpg","rb").read())); c.drawImageRect(im,skia.Rect.MakeWH(W,H),SMP,skia.Paint(ColorFilter=skia.ColorFilters.Compose(skia.ColorFilters.Matrix([1.16,0,0,0,0, 0,1.12,0,0,0, 0,0,1.06,0,0, 0,0,0,1,0]),vivid(1.38,1.08))))
L=[("HOW","#FFFFFF"),("?","#FFD23F")]; s=212; x=38
for q,col in L: text(c,q,x,198,s,col,1,800,"l",out=30); x+=tw(q,s)
def arc(w,col):
    p=skia.Path(); p.moveTo(724,92); p.quadTo(800,104,800,212); q=skia.Paint(Color4f=C4(col,1.),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); c.drawPath(p,q); h=skia.Path(); h.moveTo(752,168); h.lineTo(800,222); h.lineTo(848,168); c.drawPath(h,q)
arc(50,"#07122E"); arc(28,"#FFD23F")
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
