"""Thumbnail: the loose hook of a tape measure, a worried face behind it, and one word. The picture comes from thumbscene.py (WIDEX=-.16 WIDEY=.02 WIDE=1 bash $S/work/still.sh .../thumbscene.py WORK/x30/thumb/t 1920 1080 40)"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x30/thumb/t/"; W,H=1280,720; f=surf(W,H); c=f.getCanvas(); SMP=skia.SamplingOptions(skia.CubicResampler.Mitchell())
im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+"p00000.jpg","rb").read())); c.drawImageRect(im,skia.Rect.MakeWH(W,H),SMP,skia.Paint(ColorFilter=vivid(1.34,1.10)))
x=36; s=166; text(c,"?",x+tw("BROKEN",s)+8,196,s,"#FFD23F",1,800,"l",out=28); text(c,"BROKEN",x,196,s,"#FFFFFF",1,800,"l",out=28)
def arc(w,col):
    p=skia.Path(); p.moveTo(170,250); p.quadTo(190,420,410,452); q=skia.Paint(Color4f=C4(col,1.),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); c.drawPath(p,q); h=skia.Path(); h.moveTo(352,390); h.lineTo(416,453); h.lineTo(338,498); c.drawPath(h,q)
arc(50,"#07122E"); arc(28,"#FFD23F")
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
