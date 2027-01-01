"""thumbnail.png for x10: Canada has only one neighbor; it jumps out of the globe like a piece of a puzzle and flies into Bob's mouth; python3 thumb10.py [OUT]"""
import sys,os; H10_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H10_); os.environ.setdefault("SC_FONT","")
OUT_=sys.argv[1] if len(sys.argv)>1 else H10_+"/thumbnail.png"; sys.argv=["film.py"]
import film as _f; from scenes10c import *
from orbs import face
s=_f.Neighbors(H10_); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z; rg=np.random.default_rng(7)
c.drawRect(skia.Rect.MakeWH(W_,H_),grad(0,0,W_,H_,(("#050A26",1,0),("#15246E",1,.5),("#4B1E8E",1,1))))
for x,y,r,k,a in((1030,190,560,"#FF7A2A",.46),(300,300,620,"#3B8BFF",.42),(1150,690,420,"#C23BFF",.35)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
[c.drawCircle(float(rg.uniform(0,W_)),float(rg.uniform(0,H_)),float(rg.uniform(.8,2.4)),P("#FFFFFF",float(rg.uniform(.3,.9)))) for _ in range(150)]
def t2(a,x,y,f,col,o=20,al="l"): text(c,a,x,y,f,col,1,900,al,out=o)
ca,us,mx=IX9["ca"],IX9["us"],IX9["mx"]; cx,cy,R=330,560,640; M=turn(ll(-92,38),0)
g=Ground().mark({ca:(.10,.02,.05,1.)}); s.G.paint(c,cx,cy,R,M,g,lum=1.16,glow=1.25)
# the USA is afraid: it is next
x,y,_=spot(M,cx,cy,R,ll(-99,39.5)); face(c,x,y-6,118,look=(.62,.78),mood=-1.,brow=1.,say=.5,big=1.15)
# the piece: Canada
im,x0,y0,w,h,mx_,my_=s.cut(("th",),ca,M,R,cx,cy); k=.66; X,Y,rot=700,190,16.; rc=skia.Rect.MakeXYWH(x0,y0,w,h); MX,MY=x0+w/2,y0+h/2
c.save(); c.translate(X+20,Y+46); c.rotate(rot); c.scale(k,k); c.translate(-MX,-MY); c.drawImageRect(im,rc,SP,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF02030C,skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(16,16),Alphaf=.6)); c.restore()
for j in range(16,0,-1): c.save(); c.translate(X,Y+j*1.3); c.rotate(rot); c.scale(k,k); c.translate(-MX,-MY); c.drawImageRect(im,rc,SP,skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(skia.Color4f(.36,.22,.36,1.).toColor(),skia.BlendMode.kModulate))); c.restore()
c.save(); c.translate(X,Y); c.rotate(rot); c.scale(k,k); c.translate(-MX,-MY); c.drawImageRect(im,rc,SP,skia.Paint(AntiAlias=True)); c.restore()
face(c,X-30,Y+18,128,look=(.95,-.1),mood=-1.,brow=1.,say=.9,big=1.15)
badge(c,566,98,54,1,2)
bob(c,1105,205,128,1.3,look=(-.95,-.05),gulp=1.25,brow=.75,lid=.05,smile=1.,big=1.1)
for k_ in range(26): a=rg.uniform(PI*.80,PI*1.2); d=rg.uniform(150,330); l=rg.uniform(20,60); X1,Y1=1105+d*math.cos(a),215+d*math.sin(a)*.8; c.drawLine(X1,Y1,X1+l*math.cos(a),Y1+l*math.sin(a)*.8,P(("#FFFFF0","#FFD267","#FF8A3C")[k_%3],rg.uniform(.3,.8),rg.uniform(2.5,5)))
t2("1 NEIGHBOR?",1262,508,108,"#FFFFFF",24,"r"); c.save(); c.translate(1262,664); c.rotate(-3); t2("DELETED!",0,0,164,"#FFD23F",28,"r"); c.restore()
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
