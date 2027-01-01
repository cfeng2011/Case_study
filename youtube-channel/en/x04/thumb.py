"""thumbnail.png for x04: a country is rolled up into a planet"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from parade import *
import base as F
Z=2; W,H=1280,720; s=surf(W*Z,H*Z); c=s.getCanvas(); c.scale(Z,Z); PI=math.pi
c.drawRect(skia.Rect.MakeWH(W,H),grad(0,0,W,H,(("#0B1240",1,0),("#3A1E86",1,.55),("#8A2FA8",1,1))))
for x,y,r,k in((1010,300,560,"#4FA8FF"),(260,560,420,"#FF5FA2")): c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=rad(x,y,r,((k,.42,0),(k,.14,.5),(k,0,1)))))
rg=np.random.default_rng(5); [c.drawCircle(float(rg.uniform(0,W)),float(rg.uniform(0,H)),float(rg.uniform(.8,2.4)),P("#FFFFFF",float(rg.uniform(.3,1)))) for _ in range(150)]
def ball(k,x,y,R,look=(0,0),roll=0.,mood=1.,say=0.,ex=1.,**q):
    c.drawCircle(x,y,R*1.22,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*1.22,(("#9FD4FF",.0,0),("#9FD4FF",.60,.80),("#9FD4FF",.20,.90),("#9FD4FF",0,1))))); F.flag(c,F.fl(k),x,y,R,roll,0,.18,ex); face(c,x,y,R,look,mood,0.,1.12,0.,say,roll=roll,**q)
for k,x,y,R in(("jp",600,92,58),("in",742,66,50),("gb",1196,96,76),("br",1222,300,64),("de",420,56,38),("ca",1178,560,84),("fr",250,92,60),("mx",120,150,44),("au",596,430,44)): ball(k,x,y,R,((880-x)/500,(330-y)/-500*-1*0+.1),.10*math.sin(x))
ball("us",905,372,246,(-.75,.25),-.06,1.,.95,1.12)
# the flat country, tipped back, with a thick edge
p=F.shape("usa48",0,0,.118,-96.,38.5); b=p.getBounds(); w,h=b.width(),b.height(); src=[(b.left(),b.top()),(b.right(),b.top()),(b.right(),b.bottom()),(b.left(),b.bottom())]; dst=[(92,262),(520,212),(590,540),(24,580)]
M=skia.Matrix(); M.setPolyToPoly([skia.Point(*q) for q in src],[skia.Point(*q) for q in dst]); im=F.fl("us")
c.drawOval(skia.Rect.MakeXYWH(60,520,500,110),skia.Paint(Color4f=skia.Color4f(0,0,.1,.55),AntiAlias=True,MaskFilter=blur(22)))
for i in range(22,0,-1): c.save(); c.translate(0,i*1.25); c.concat(M); c.drawPath(p,P("#6B4226" if i>7 else "#3F8E3A")); c.restore()
c.save(); c.concat(M); c.clipPath(p,skia.ClipOp.kIntersect,True); L=json.load(open(D+"/lands.json")); fl=skia.Image.open(F.A_+"us_wide.png") if os.path.exists(F.A_+"us_wide.png") else im; c.drawImageRect(fl,skia.Rect.MakeLTRB(b.left(),b.top(),b.right(),b.bottom()),skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.drawRect(skia.Rect.MakeLTRB(b.left(),b.top(),b.right(),b.bottom()),grad(b.left(),b.top(),b.right(),b.bottom(),(("#FFFFFF",.22,0),("#FFFFFF",0,.5),("#000022",.22,1)))); c.restore(); c.save(); c.concat(M); c.drawPath(p,P("#FFFFFF",1,4)); c.restore()
# arrow
z=skia.Path().moveTo(330,212).cubicTo(390,92,540,92,640,196); c.drawPath(z,P("#0A0F2C",.9,44)); c.drawPath(z,P("#FFD23F",1,28)); t=skia.Path().addPoly([skia.Point(x,y) for x,y in((694,262),(594,222),(680,146))],True); c.drawPath(t,P("#0A0F2C",.9,18)); c.drawPath(t,P("#FFD23F"))
x0=34; fs=88; w1=tw("HOW BIG IS ",fs,800); text(c,"HOW BIG IS",x0,686,fs,"#FFFFFF",1,800,"l",out=17); text(c,"YOURS?",x0+w1,686,fs,"#FFD23F",1,800,"l",out=17)
o=surf(W,H); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(os.path.getsize(D+"/thumbnail.png")//1024,"KB")
