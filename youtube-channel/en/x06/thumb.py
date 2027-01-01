"""thumbnail.png for x06: a giant eats the frightened rest"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from cast import *
from parade import grad
Z=2; W,H=1280,720; s=surf(W*Z,H*Z); c=s.getCanvas(); c.scale(Z,Z); rg=np.random.default_rng(11); big_=sys.argv[1] if len(sys.argv)>1 else "br"
c.drawRect(skia.Rect.MakeWH(W,H),grad(0,0,W,H,(("#070A2E",1,0),("#2A1572",1,.52),("#7A1F8F",1,1))))
for x,y,r,k,a in((1180,60,620,"#FFB02E",.62),(330,420,560,"#3BE08A",.30),(860,700,420,"#FF3D7F",.34)): c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
[c.drawCircle(float(rg.uniform(0,W)),float(rg.uniform(0,H)),float(rg.uniform(.8,2.6)),P("#FFFFFF",float(rg.uniform(.3,1)))) for _ in range(170)]
sun(c,1196,84,86,1.3,look=(-.7,-.5),fear=.8)
mx,my=372,500      # the mouth
def tail(x,y,R,col,l=3.2):
    """a tail of light, away from the mouth"""
    a=math.atan2(y-my,x-mx); ux,uy=math.cos(a),math.sin(a); p=skia.Path().moveTo(x-uy*R*.86,y+ux*R*.86).lineTo(x+ux*R*l*1.25,y+uy*R*l*1.25).lineTo(x+uy*R*.86,y-ux*R*.86).close(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x,y),(x+ux*R*l*1.25,y+uy*R*l*1.25)],[C4(col,.85),C4(col,0)])))
def ball(k,x,y,R,look=(0,0),roll=0.,ex=1.05,glow="#9FD4FF",fc=True,**q):
    c.drawCircle(x,y,R*1.2,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*1.2,((glow,.0,0),(glow,.55,.80),(glow,.18,.90),(glow,0,1))))); flag(c,load(FL+k+".png"),x,y,R,roll,0,.16,ex); fc and face(c,x,y,R,look,q.pop("mood",-1.),0.,q.pop("big",1.32),q.pop("brow",1.),q.pop("say",.95),roll=roll,**q)
def drops(x,y,R,n=3):
    for i in range(n): a=-1.9+i*.42; X,Y=x+math.cos(a)*R*1.22,y+math.sin(a)*R*1.22; z=R*.13; c.drawPath(skia.Path().moveTo(X,Y-z*1.7).quadTo(X+z*1.15,Y,X,Y+z*.85).quadTo(X-z*1.15,Y,X,Y-z*1.7).close(),P("#BFEFFF",.95))
# the giant
X,Y,R=292,318,336; ball(big_,X,Y,R,roll=-.10,glow="#8CFFB8",fc=False)
c.drawCircle(X,Y,R*1.001,skia.Paint(AntiAlias=True,Shader=rad(X+R*.35,Y-R*.3,R*1.5,(("#000000",0,0),("#000000",0,.62),("#02122E",.55,1)))))
L=[("jp",806,92,42),("mx",948,120,46),("ar",1206,452,40),("fr",1046,226,52),("de",1180,300,56),("gb",690,196,62),("it",1046,520,54),("ca",1094,92,0),("cn",866,262,90),("in",984,392,84),("us",668,426,116)]
cols=dict(jp="#FFFFFF",mx="#35C46A",gb="#5B8CFF",fr="#6FA0FF",ar="#8FD0FF",de="#FFCB2E",it="#58D68D",cn="#FF4B4B",ru="#6FA0FF",us="#FF6B6B",ca="#FF6B6B",**{"in":"#FF9F43"})
for k,x,y,r in L:
    if r: tail(x,y,r,cols[k],2.6)
jaw(c,X+R*.20,Y+R*.02,R*1.10,.98,-.10)
def eyes(x,y,R):      # only eyes and brows: the mouth is the jaw
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x-R*.36,y+R*.245,x+R*.36,y+R*.9),skia.ClipOp.kDifference); face(c,x,y,R,(.95,-.40),1.,0.,1.16,-1.,0.,sep=.335); c.restore()
eyes(X+R*.16,Y-R*.10,R*1.0)
ball("ru",X+R*.27,Y+R*.64,70,(.2,.95),.22,glow="#FFB0BC",say=1.)
for k,x,y,r in L:
    if r: a=math.atan2(y-my,x-mx); ball(k,x,y,r,(-math.cos(a)*.8,math.sin(a)*.8),.12*math.sin(x),say=.95 if r>50 else .7); drops(x,y,r)
def t2(a,x,y,f,col,al="l",o=18): text(c,a,x,y,f,col,1,900,al,out=o)
x0=462; w=tw("1",176,900); t2("SURVIVES",x0+w+22,690,112,"#FFFFFF",o=22); t2("1",x0,696,176,"#FFD23F",o=24); print("text until",x0+w+22+tw("SURVIVES",112,900))
o=surf(W,H); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); f=sys.argv[2] if len(sys.argv)>2 else D+"/thumbnail.png"; o.makeImageSnapshot().save(f,skia.kPNG); print(f,os.path.getsize(f)//1024,"KB")
