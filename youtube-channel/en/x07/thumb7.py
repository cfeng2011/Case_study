"""thumbnail.png for x07: Bob swallows a planet with a star on its flag; python3 thumb7.py [victim] [OUT]"""
import sys,os; H7=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H7); os.environ.setdefault("SC_FONT","")
from show7 import *
Z=2; W_,H_=1280,720; s=surf(W_*Z,H_*Z); c=s.getCanvas(); c.scale(Z,Z); rg=np.random.default_rng(7); vic=sys.argv[1] if len(sys.argv)>1 else "us"
c.drawRect(skia.Rect.MakeWH(W_,H_),grad(0,0,W_,H_,(("#05081F",1,0),("#1B1463",1,.55),("#5B1A86",1,1))))
for x,y,r,k,a in((930,330,640,"#FF7A2E",.55),(200,640,520,"#3B6BFF",.38),(640,60,420,"#C23BFF",.25)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
[c.drawCircle(float(rg.uniform(0,W_)),float(rg.uniform(0,H_)),float(rg.uniform(.8,2.6)),P("#FFFFFF",float(rg.uniform(.3,1)))) for _ in range(170)]
BXx,BYy,R=905,330,262; mx,my=BXx,BYy+R*.34
bob(c,BXx,BYy,R,2.1,look=(-.75,.30),say=0.,gulp=1.12,brow=.95,lid=.0,big=1.30,tools=0.,glow=1.25,blink=0.)
def ball(k,x,y,r,look,roll=0.,ex=1.10,stretch=1.,th=0.,glow="#9FD4FF",**q):
    c.save(); c.translate(x,y); c.rotate(math.degrees(th)); c.scale(stretch,1/stretch**.55); c.rotate(-math.degrees(th)); c.drawCircle(0,0,r*1.18,skia.Paint(AntiAlias=True,Shader=rad(0,0,r*1.18,((glow,.0,0),(glow,.55,.82),(glow,.16,.91),(glow,0,1))))); flag(c,flagim(IX[k]),0,0,r,roll,0,.16,ex); face(c,0,0,r,look,-1.,0.,q.pop("big",1.34),q.pop("brow",1.),q.pop("say",.95),roll=roll); c.restore()
def drops(x,y,r,n=3,a0=-2.5):
    for i in range(n): a=a0+i*.40; X,Y=x+math.cos(a)*r*1.25,y+math.sin(a)*r*1.25; z=r*.12; c.drawPath(skia.Path().moveTo(X,Y-z*1.7).quadTo(X+z*1.15,Y,X,Y+z*.85).quadTo(X-z*1.15,Y,X,Y-z*1.7).close(),P("#BFEFFF",.95))
def streak(x,y,r,n=9,ln=1.9):
    for i in range(n):
        u=(i/(n-1)-.5)*1.7; a=math.atan2(y-my,x-mx); ux,uy=math.cos(a),math.sin(a); X,Y=x+ux*r*.9-uy*r*u,y+uy*r*.9+ux*r*u; l_=r*ln*(1-.5*abs(u)); c.drawLine(X,Y,X+ux*l_,Y+uy*l_,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=r*.045,Shader=skia.GradientShader.MakeLinear([(X,Y),(X+ux*l_,Y+uy*l_)],[C4("#FFFFFF",.75),C4("#FFFFFF",0)])))
L=[("br",1180,560,66),("gb",700,650,64),("jp",1212,420,42),("mx",572,664,48),("ca",1010,668,52),("in",862,664,56),("de",96,622,66),("au",250,652,60),("fr",408,660,50)]
for k,x,y,r in L: a=math.atan2(my-y,mx-x); ball(k,x,y,r,(math.cos(a)*.8,math.sin(a)*.8),.12*math.sin(x),say=.9)
vx,vy,vr=572,498,116; th=math.atan2(my-vy,mx-vx); streak(vx,vy,vr); ball(vic,vx,vy,vr,(.95,-.15),roll=-.06,stretch=1.42,th=th,glow="#FFD0A0"); drops(vx-10,vy-6,vr,3,-2.55)
def t2(a,x,y,f,col,o=20): text(c,a,x,y,f,col,1,900,"l",out=o)
t2("STAR ON",34,118,110,"#FFFFFF"); t2("YOUR FLAG?",34,224,110,"#FFFFFF"); c.save(); c.translate(38,392); c.rotate(-4); t2("EATEN!",0,0,146,"#FFD23F",22); c.restore()
o=surf(W_,H_); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); f=sys.argv[2] if len(sys.argv)>2 else H7+"/thumbnail.png"; o.makeImageSnapshot().save(f,skia.kPNG); print(f,os.path.getsize(f)//1024,"KB")
