"""thumbnail.png for x18: one airport eats 22 countries; python3 thumb18.py [OUT] [VERSION]"""
import sys,os; HT_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HT_)
OUT_=sys.argv[1] if len(sys.argv)>1 else HT_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
from scenes18c import *
from parade import Flat
Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z)
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
def bg(x,y,a,b,n=20):
    c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,980,((a,1,0),(b,1,1)))))
    for i in range(n): p=i*math.tau/n; c.drawPath(skia.Path().moveTo(x,y).lineTo(x+1700*math.cos(p),y+1700*math.sin(p)).lineTo(x+1700*math.cos(p+PI/n),y+1700*math.sin(p+PI/n)).close(),P("#FFFFFF",.13))
def crumbs_(x,y,n,seed,cs,r0,r1,wd):
    rg=np.random.default_rng(seed)
    for i in range(n): a,d=rg.uniform(-wd,wd),rg.uniform(r0,r1); crumb18(c,x+d*math.cos(a),y+d*math.sin(a),rg.uniform(5,12),cs[i%len(cs)],rg.uniform(0,360))
def run(q,x,y,r,rot=0.,look=(-1,.0),t=1.3): c.save(); c.translate(x,y); c.rotate(rot); ball(c,IX9[q],0,0,r,t,fear=1.,mood=-1.,look=look,say=.8); c.restore()
if V_ in "ab":
    bg(330,380,"#FFD27A","#E4572E"); X,Y,R=(318,402,300) if V_=="a" else (330,372,322)
    k=R/100
    def prey(g): ball(g,IX9["mt"],62,8,31,1.3,fear=1.,mood=-1.,look=(1,.1),say=.9)
    c.drawOval(skia.Rect.MakeLTRB(X-R*.8,Y+R*.93,X+R*.8,Y+R*1.07),P("#3A0B08",.35))
    L=[("sg",850,470,104,8),("va",735,262,52,-14),("mc",690,560,62,12),("mv",905,250,76,-8),("bb",1040,330,92,10),("gd",1052,560,96,-6),("mh",1190,452,84,12),("kn",1168,222,62,-12),("ad",1236,612,62,8)] if V_=="a" else [("sg",820,420,112,8),("va",745,210,54,-14),("mc",706,560,60,12),("mv",930,205,78,-8),("bb",1040,372,92,10),("gd",930,575,80,-6),("mh",1190,240,80,12),("kn",1120,545,70,-12),("ad",1245,430,70,8)]
    for q,x,y,r,ro in reversed(L): run(q,x,y,r,ro)
    thing(c,3,X,Y,R,1.3,m=1.02,look=(.95,.1),mood=-.3,rot=-4,prey=prey); crumbs_(X+R*.9,Y+10,34,5,["#FFFFFF","#CF142B","#FFE23F","#2E6BD9"],20,230,1.1)
    if V_=="a": t2("1 AIRPORT",905,118,118,"#FFFFFF",26); t2("EATS 22 COUNTRIES!",596,690,106,"#FFE23F",26,"c",-1)
    else: t2("22 COUNTRIES",800,690,136,"#FFE23F",28,"c",-2); t2("AIRPORT",1000,112,100,"#FFFFFF",24)
else:
    bg(640,350,"#6FD3FF","#1E5FC4"); X,Y,R=300,352,270
    c.drawOval(skia.Rect.MakeLTRB(X-R*.8,Y+R*.93,X+R*.8,Y+R*1.07),P("#06163A",.35)); ball(c,IX9["sg"],1000,352+270-236,236,1.3,fear=1.,mood=-1.,look=(-1,.1),say=.8); thing(c,3,X,Y,R,1.3,m=1.1,look=(.95,.1),mood=-.3,rot=-4)
    t2("AIRPORT",300,128,104,"#FFFFFF",24,"c",-3); t2("COUNTRY",1000,128,104,"#FFFFFF",24,"c",3); t2("WHICH IS BIGGER?",640,694,122,"#FFE23F",28,"c",-1)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
