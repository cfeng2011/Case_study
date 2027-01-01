"""thumbnail.png for x17: a hole in the middle of America; python3 thumb17.py [OUT] [VERSION]"""
import sys,os; HT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HT)
OUT_=sys.argv[1] if len(sys.argv)>1 else HT+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "d"; sys.argv=["film.py"]
from scenes17c import *
class T17(SceneC,Flat): pass
s=T17.__new__(T17); s.lay={}; Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
K=1.235 if V_ in "abc" else 1.17; CX,CY=452.,322.; BX,BY,R=(640.,382.,118.) if V_ in "ab" else (640.,360.,128.) if V_=="c" else (628.,318.,124.)
def scr(x,y): return BX+(x-CX)*K,BY+(y-CY)*K+(18 if V_ in "ab" else 30 if V_=="c" else 26)
c.drawRect(skia.Rect.MakeLTRB(0,0,W_,H_),skia.Paint(Shader=rad(BX,BY,820,(("#FFF7E2",1,0),("#FFE7B0",1,.55),("#F6B95A",1,1)))))
for i in range(26): p=i*math.tau/26; c.drawPath(skia.Path().moveTo(BX,BY).lineTo(BX+1700*math.cos(p),BY+1700*math.sin(p)).lineTo(BX+1700*math.cos(p+.12),BY+1700*math.sin(p+.12)).close(),P("#FFFFFF",.30))
# the ghosts of the states that are gone
EATEN=set("KS CO NE WY SD OK MO IA NM UT AR MN ND MT ID".split()) if V_ in "ab" else set("KS CO NE WY SD OK MO IA".split())
FLY={"CO":(-205,-58,.62,-38),"NE":(-20,-196,.55,24),"MO":(176,60,.62,44),"OK":(118,166,.60,-20),"WY":(-150,-176,.58,-22),"IA":(150,-120,.66,30),"KS":(-178,104,.58,18),"NM":(-250,150,.82,-16),"SD":(66,-236,.6,-14),"AR":(226,150,.80,22)}
order=sorted(G17,key=lambda q:-math.hypot(pole(q)[0]-CX,pole(q)[1]-CY))
for q in order:
    if q in EATEN: continue
    x,y=ctr(q); X,Y=scr(x,y); dx,dy=X-BX,Y-BY; d=math.hypot(dx,dy); pull=max(0.,1-(d-200)/330); f=1-.11*pull**1.5; rot=(-1 if dx*dy>0 else 1)*9*pull**1.3*(1 if sum(map(ord,q))%2 else -.6); s.sprite(c,q,BX+dx*f,BY+dy*f,K*(1-.05*pull),rot)
bob(c,BX,BY,R,1.1,look=(.0,.1),gulp=1.16,brow=-.7,big=1.22,hot=1.7)
for q,(dx,dy,k,r) in FLY.items():
    if q in EATEN: s.sprite(c,q,BX+dx,BY+dy,K*k,r,math.atan2(-dy,-dx),.10)
rg=np.random.default_rng(4)
for i in range(60): a,d=rg.uniform(0,math.tau),rg.uniform(120,330); c.save(); c.translate(BX+d*math.cos(a),BY+d*.8*math.sin(a)); c.rotate(rg.uniform(0,360)); rr(c,-5,-3.4,rg.uniform(7,13),rg.uniform(5,9),2,rg.choice(K4+["#C9884A","#E7B36B","#FFFFFF"])); c.restore()
if V_=="a": t2("49 GET EATEN!",640,128,150,"#FFE23F",28,"c",-2)
elif V_=="b": t2("YOUR STATE?",640,128,158,"#FFE23F",28,"c",-2)
elif V_=="c": t2("49 GET EATEN!",640,690,140,"#FFE23F",28,"c",-2)
else: t2("49 GET EATEN!",600,686,126,"#FFE23F",26,"c",-2)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
