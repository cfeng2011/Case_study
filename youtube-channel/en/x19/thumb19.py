"""thumbnail.png for x19: one YouTube channel against 195 countries; python3 thumb19.py [OUT] [VERSION]"""
import sys,os; HT_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HT_)
OUT_=sys.argv[1] if len(sys.argv)>1 else HT_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
from scenes19c import *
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
    bg(330,380,"#8E6BFF","#E4336E"); X,Y,R=(318,412,292) if V_=="a" else (330,392,300)
    def prey(g): ball(g,IX9["us"],66,10,40,1.3,fear=1.,mood=-1.,look=(1,.1),say=.9)
    c.drawOval(skia.Rect.MakeLTRB(X-R*.8,Y+R*.93,X+R*.8,Y+R*1.07),P("#2A0B38",.35))
    L=[("ru",842,452,100,8),("gb",738,262,58,-14),("ca",690,566,58,12),("br",905,256,84,-8),("jp",1048,338,92,10),("mx",1052,566,92,-6),("de",1194,452,84,12),("fr",1172,222,66,-12),("eg",1238,612,62,8)]
    for q,x,y,r,ro in reversed(L): run(q,x,y,r,ro)
    thing(c,9,X,Y,R,1.3,m=1.02,look=(.95,.1),mood=-.3,rot=-4,prey=prey); crumbs_(X+R*.9,Y+10,34,5,["#FFFFFF","#B22234","#FFC83D","#3C3B6E"],20,230,1.1)
    t2("1 YOUTUBER",905,118,118,"#FFFFFF",26); t2("VS 195 COUNTRIES!" if V_=="a" else "DELETES THE USA!",620,690,106,"#FFE23F",26,"c",-1)
else:
    bg(640,350,"#8E6BFF","#3A1E9E"); X,Y,R=300,372,262
    c.drawOval(skia.Rect.MakeLTRB(X-R*.8,Y+R*.93,X+R*.8,Y+R*1.07),P("#06163A",.35)); ball(c,IX9["us"],1000,372+262-212,212,1.3,fear=1.,mood=-1.,look=(-1,.1),say=.8); thing(c,9,X,Y,R,1.3,m=1.1,look=(.95,.1),mood=-.3,rot=-4)
    t2("533 MILLION",330,104,84,"#FFFFFF",22,"c",-3); t2("349 MILLION",985,128,84,"#FFFFFF",22,"c",3); t2("1 YOUTUBER > THE USA",640,694,96,"#FFE23F",26,"c",-1)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
