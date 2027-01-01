"""thumbnail.png for x09: the laser burns a line across the real globe, the USA is on fire; python3 thumb9.py [a|b] [OUT]"""
import sys,os; H9_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H9_); os.environ.setdefault("SC_FONT","")
from show9 import *
V_=sys.argv[1] if len(sys.argv)>1 else "a"; Z=2; W_,H_=1280,720; s=surf(W_*Z,H_*Z); c=s.getCanvas(); c.scale(Z,Z); rg=np.random.default_rng(5); G=Globe(light=(-.30,.50,.82))
c.drawRect(skia.Rect.MakeWH(W_,H_),grad(0,0,W_,H_,(("#050A26",1,0),("#15246E",1,.5),("#4B1E8E",1,1))))
for x,y,r,k,a in((980,160,560,"#FF3A4A",.42),(300,300,620,"#3B8BFF",.40),(1150,690,420,"#C23BFF",.35)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
[c.drawCircle(float(rg.uniform(0,W_)),float(rg.uniform(0,H_)),float(rg.uniform(.8,2.4)),P("#FFFFFF",float(rg.uniform(.3,.9)))) for _ in range(150)]
def t2(a,x,y,f,col,o=20,al="l"): text(c,a,x,y,f,col,1,900,al,out=o)
def line_(p,q,lo0,f0=0.):
    """the line from place p to place q (lon, lat)"""
    a,b=ll(*p),ll(*q); return Line(np.cross(a,b),p)
def glow_(x,y,r): c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=rad(x,y,r,(("#FFFFF0",1.,0),("#FFC050",.85,.20),("#FF3A2A",.34,.52),("#FF2030",0,1))),BlendMode=skia.BlendMode.kPlus))
if V_=="a": cx,cy,R=470,420,470; M=turn(ll(-62,38),2); p,q=(-112,25),(-60,47.5)
else: cx,cy,R=470,400,460; M=turn(ll(-30,40),0); p,q=(-100,28),(10,50)
L=line_(p,q,0); a=ll(*p); f1=math.atan2(ll(*q)@L.b,ll(*q)@L.a); hit=[(f,i) for i,f in L.first.items() if f<=f1+.02]; print([CC9[i] for f,i in sorted(hit)])
g=Ground(); us=IX9["us"]; FT=float(os.environ.get("FT",".225"))
# how long ago the laser was there: the USA right now in flames, the ones before already dark
N_=L.n
for f,i in hit: g.fire[i+1,0]=FT; g.fire[i+1,1:4]=N_
G.paint(c,cx,cy,R,M,g,lum=1.16,glow=1.25)
x,y,z=spot(M,cx,cy,R,ll(*q))
for col,w,a_,b in(("#FF3020",46,.55,16),("#FF7A2A",26,.95,0),("#FFD25A",16,1,0),("#FFFFF0",8,1,0)):
    pt=trace(M,cx,cy,R,L,-.9 if V_=="a" else -.6,f1); pa=P(col,a_,w); b and pa.setMaskFilter(blur(b)); c.drawPath(pt,pa)
mx,my=842,300; on=1.
beam(c,mx,my,x,y,.35,20.); glow_(x,y,120)
for k in range(46): an=rg.uniform(0,2*PI); d=rg.uniform(50,190); l=rg.uniform(10,40); X,Y=x+d*math.cos(an),y+d*math.sin(an); c.drawLine(X,Y,X+l*math.cos(an),Y+l*math.sin(an),P(("#FFFFF0","#FFD267","#FF8A3C")[k%3],rg.uniform(.6,1),rg.uniform(2.5,6)))
bob(c,1128,112,92,1.3,look=(-.9,-.45),say=.55,brow=.75,lid=.05,smile=1.,big=1.15); gun(c,mx,my,math.atan2(y-my,x-mx),285,.35,1.,0.)
if V_=="a": t2("TOUCHED?",1262,520,118,"#FFFFFF",24,"r"); c.save(); c.translate(1266,690); c.rotate(-3); t2("DELETED!",0,0,176,"#FFD23F",28,"r"); c.restore()
else: t2("1 TOUCH =",1262,520,118,"#FFFFFF",24,"r"); c.save(); c.translate(1266,690); c.rotate(-3); t2("GONE!",0,0,200,"#FFD23F",28,"r"); c.restore()
o=surf(W_,H_); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); f=sys.argv[2] if len(sys.argv)>2 else H9_+"/thumbnail.png"; o.makeImageSnapshot().save(f,skia.kPNG); print(f,os.path.getsize(f)//1024,"KB")
