"""Thumbnail: a whole bagel, and beside it the same bagel cut into a knot. The picture comes from Blender: THUMB=1 film.py frames p14 24.0 2560, kept as WORK/x26/thumb/a.jpg"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x26/thumb/"; W,H=1280,720; f=surf(W,H); c=f.getCanvas(); SMP=skia.SamplingOptions(skia.CubicResampler.Mitchell())
im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+"a.jpg","rb").read())); c.drawImageRect(im,skia.Rect.MakeWH(W,H),SMP,skia.Paint(ColorFilter=skia.ColorFilters.Compose(skia.ColorFilters.Matrix([1.14,0,0,0,0, 0,1.14,0,0,0, 0,0,1.14,0,0, 0,0,0,1,0]),vivid(1.30,1.07))))
g=skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0,0),(0,260)],[C4("#07122E",.62),C4("#07122E",0)])); c.drawRect(skia.Rect.MakeWH(W,260),g)
L=[("1","#FFD23F"),(" CUT?","#FFFFFF")]; s=168; x=34
for q,col in L: text(c,q,x,178,s,col,1,800,"l",out=26); x+=tw(q,s)
# the arrow from the bagel to the knot
def arc(w,col):
    p=skia.Path(); p.moveTo(448,560); p.quadTo(540,640,636,566); q=skia.Paint(Color4f=C4(col,1.),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); c.drawPath(p,q); h=skia.Path(); h.moveTo(588,540); h.lineTo(646,556); h.lineTo(632,616); c.drawPath(h,q)
arc(46,"#07122E"); arc(25,"#FFD23F")
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
