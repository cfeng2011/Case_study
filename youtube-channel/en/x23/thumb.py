"""Thumbnail: three slanted panels, easy, hard, and the one that took 140 years. Pictures a, b, c come from Blender (WORK/x23/thumb)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x23/thumb/"; f=surf(1280,720); c=f.getCanvas(); W=1280; H=720; SL=66
P_=[("a.jpg","EASY","#5BE07A",(.345,.50),1.06),("b.jpg","HARD","#FFA531",(.5,.50),1.04),("c.jpg","140 YEARS","#8E3BE8",(.5,.44),1.0)]; X=[-SL,404,822,W+SL]
for i,(q,lab,col,(ax,ay),z) in enumerate(P_):
    im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+q,"rb").read())); w,h=im.width(),im.height(); a,b=X[i],X[i+1]; p=skia.Path(); p.moveTo(a+SL/2,0); p.lineTo(b+SL/2,0); p.lineTo(b-SL/2,H); p.lineTo(a-SL/2,H); p.close()
    c.save(); c.clipPath(p,True); k=(b-a+SL)/w*z; k=max(k,H/h*1.0); cx=(a+b)/2; m=skia.ColorFilters.Matrix([1.12,0,0,0,.015, 0,1.12,0,0,.015, 0,0,1.12,0,.015, 0,0,0,1,0]); t=skia.Paint(ColorFilter=m); c.drawImageRect(im,skia.Rect.MakeXYWH(cx-w*k*ax,H/2-h*k*ay+34,w*k,h*k),skia.SamplingOptions(skia.CubicResampler.Mitchell()),t)
    g=skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0,0),(0,200)],[C4("#050A18",.62),C4("#050A18",0)])); c.drawRect(skia.Rect.MakeWH(W,200),g); c.restore()
x,y=1046,706; text(c,"?",x,y,215,"#0B142B",.55,800,"c"); text(c,"?",x-5,y-7,215,"#FFC93C",1,800,"c")
for i in(1,2): p=skia.Path(); p.moveTo(X[i]+SL/2,-10); p.lineTo(X[i]-SL/2,H+10); c.drawPath(p,P("#FFFFFF",1,13))
for i,(q,lab,col,_,_) in enumerate(P_):
    a,b=max(0,X[i]),min(W,X[i+1]); s=66; w=tw(lab,s)+52; x=(a+b)/2+(10 if i<2 else 14); rr(c,x-w/2+5,31,w,98,28,"#000000",.45); rr(c,x-w/2,24,w,98,28,col); text(c,lab,x,24+49+s*.36,s,"#10182E" if i<2 else "#FFFFFF",1,800,"c")
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
