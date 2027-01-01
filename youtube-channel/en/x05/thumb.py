"""thumbnail.png for x05: one country loses its air, another one swells"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from parade import *
import base as F
Z=2; W,H=1280,720; s=surf(W*Z,H*Z); c=s.getCanvas(); c.scale(Z,Z); PI=math.pi
c.drawRect(skia.Rect.MakeWH(W,H),grad(0,0,W,H,(("#0B1240",1,0),("#3A1E86",1,.55),("#8A2FA8",1,1))))
for x,y,r,k in((930,300,620,"#4FFFA8"),(250,380,420,"#FF8A5F")): c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=rad(x,y,r,((k,.34,0),(k,.12,.5),(k,0,1)))))
rg=np.random.default_rng(5); [c.drawCircle(float(rg.uniform(0,W)),float(rg.uniform(0,H)),float(rg.uniform(.8,2.4)),P("#FFFFFF",float(rg.uniform(.3,1)))) for _ in range(150)]
def ball(k,x,y,R,look=(0,0),roll=0.,mood=1.,say=0.,ex=1.,brow=0.,big=1.12,glow="#9FD4FF",**q):
    c.drawCircle(x,y,R*1.22,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*1.22,((glow,.0,0),(glow,.60,.80),(glow,.20,.90),(glow,0,1))))); F.flag(c,F.fl(k),x,y,R,roll,0,.18,ex); face(c,x,y,R,look,mood,0.,big,brow,say,roll=roll,**q)
def arr(x,y,h,up,col):
    k=-1 if up else 1; p=skia.Path().moveTo(x,y+k*h).lineTo(x-h*.72,y+k*h*.10).lineTo(x-h*.30,y+k*h*.10).lineTo(x-h*.30,y-k*h*.72).lineTo(x+h*.30,y-k*h*.72).lineTo(x+h*.30,y+k*h*.10).lineTo(x+h*.72,y+k*h*.10).close(); c.drawPath(p,P("#0A0F2C",.95,26)); c.drawPath(p,P(col))
for k,x,y,R in(("us",560,70,42),("br",70,80,44),("jp",1224,520,50),("gb",640,520,40),("au",70,560,0)): R and ball(k,x,y,R,((880-x)/500,.1),.10*math.sin(x))
# Canada in the ring of its old size
cx,by,R0,R1=262,574,232,86; cy=by-R0; c.drawCircle(cx,cy,R0,P("#FFFFFF",.07)); p=P("#0A0F2C",.9,20); p.setPathEffect(skia.DashPathEffect.Make([42,26],0)); c.drawCircle(cx,cy,R0,p); p=P("#FF9F6B",1,11); p.setPathEffect(skia.DashPathEffect.Make([42,26],0)); c.drawCircle(cx,cy,R0,p)
for a in(-150,-118,-62,-30):      # the air is gone: the rim moves in
    q=math.radians(a); r0,r1=R0-34,R0-96; x0,y0,x1,y1=cx+r0*math.cos(q),cy+r0*math.sin(q),cx+r1*math.cos(q),cy+r1*math.sin(q); w=8; g=math.atan2(y1-y0,x1-x0); [c.drawPath(skia.Path().moveTo(x0,y0).lineTo(x1,y1).moveTo(x1-26*math.cos(g-.55),y1-26*math.sin(g-.55)).lineTo(x1,y1).lineTo(x1-26*math.cos(g+.55),y1-26*math.sin(g+.55)),P(k,1,z)) for k,z in(("#0A0F2C",w+12),("#FF9F6B",w))]
ball("ca",cx,by-R1-4,R1,(.5,-.5),-.05,-1.,.0,1.06,1.,1.25,"#FFB38A",blush=.3)
ball("in",905,322,300,(-.75,.35),.05,1.,1.,1.08,0.,1.10,"#9FFFCF",blush=.5)
arr(560,300,86,False,"#FF9F6B") if 0 else None; arr(1196,140,70,True,"#6CF0A0")
x0=34; fs=88; w1=tw("WHO ",fs,800); text(c,"WHO",x0,686,fs,"#FFFFFF",1,800,"l",out=17); text(c,"SHRINKS?",x0+w1,686,fs,"#FFD23F",1,800,"l",out=17)
o=surf(W,H); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(D+"/thumbnail.png",skia.kPNG); print(os.path.getsize(D+"/thumbnail.png")//1024,"KB")
