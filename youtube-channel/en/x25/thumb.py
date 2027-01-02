"""Thumbnail: a mouse on a swing holds a car, with the rope around a pole. The picture comes from Blender: THUMB=1 film.py frames p10 22.3 2560, kept as WORK/x25/thumb/a.jpg"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x25/thumb/"; W,H=1280,720; f=surf(W,H); c=f.getCanvas()
t=skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1.20,0,0,0,.0, 0,1.20,0,0,.0, 0,0,1.20,0,.0, 0,0,0,1,0]))
im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+"a.jpg","rb").read())); c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),t)
g=skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0,0),(0,230)],[C4("#07122E",.80),C4("#07122E",0)])); c.drawRect(skia.Rect.MakeWH(W,230),g)
L=[("REAL","#5BE38B"),(" OR ","#FFFFFF"),("FAKE","#FF5A4D"),("?","#FFFFFF")]; s=150; w=sum(tw(q,s) for q,_ in L); s=min(s,s*1190/w); w=sum(tw(q,s) for q,_ in L); x=640-w/2
for q,col in L: text(c,q,x,146,s,col,1,800,"l",out=24); x+=tw(q,s)
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
