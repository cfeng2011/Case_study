"""Thumbnail: two linked rubber rings, an arrow, the same rings apart. Pictures a and b come from Blender: film.py frames p12 0.8,20.4 1600, kept in WORK/x24/thumb."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
T=WD+"/x24/thumb/"; W,H=1280,720; f=surf(W,H); c=f.getCanvas(); SL=46; M=640; UP=56
t=skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1.22,0,0,0,.02, 0,1.22,0,0,.02, 0,0,1.22,0,.02, 0,0,0,1,0]))
for q,x0,(cx,cy),w,mirror in(("a.jpg",0,(900,505),800,0),("b.jpg",M,(1000,470),800,0)):
    im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(T+q,"rb").read())); hh=im.height(); k=H/hh; w=M*1.34; p=skia.Path(); [(p.lineTo if i else p.moveTo)(x,y) for i,(x,y) in enumerate(((-60,0),(M+SL,0),(M-SL,H),(-60,H)) if x0==0 else ((M+SL,0),(W+60,0),(W+60,H),(M-SL,H)))]; p.close()
    c.save(); c.clipPath(p,True); R=skia.Rect.MakeXYWH(cx-w/k/2,0,w/k,hh); O=x0-M*.17+(-22 if x0==0 else 44)
    for up in(1,0):      # the wall goes on above the picture
        c.save(); c.translate(0,UP); c.scale(1,-1 if up else 1); c.drawImageRect(im,R,skia.Rect.MakeXYWH(O,0,w,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),t,skia.Canvas.kFast_SrcRectConstraint); c.restore()
    c.restore()
g=skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0,0),(0,250)],[C4("#050A18",.92),C4("#050A18",0)])); c.drawRect(skia.Rect.MakeWH(W,250),g)
p=skia.Path(); p.moveTo(M+SL,-10); p.lineTo(M-SL,H+10); c.drawPath(p,P("#FFFFFF",1,12))
# the arrow
c.save(); c.translate(566,300); c.scale(.92,.92); p=skia.Path(); [(p.lineTo if i else p.moveTo)(x,y) for i,(x,y) in enumerate(((-98,-34),(18,-34),(18,-84),(112,0),(18,84),(18,34),(-98,34)))]; p.close(); c.drawPath(p,P("#0B142B",1,30)); c.drawPath(p,P("#FFC93C")); c.restore()
# the words
L=[("NO CUTTING","#FFFFFF"),("?!","#FFC93C")]; s=150; w=sum(tw(q,s) for q,_ in L)+10; s=min(s,s*1180/w); w=sum(tw(q,s) for q,_ in L)+10; x=640-w/2
for q,col in L: text(c,q,x,150,s,col,1,800,"l",out=22); x+=tw(q,s)+10
f.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(D+"/thumbnail.png",os.path.getsize(D+"/thumbnail.png")//1024,"KB")
