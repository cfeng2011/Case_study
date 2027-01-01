"""thumbnail.png for x21: a scared Moon full of countries, and the USA still wants to get in; python3 thumb21.py [OUT] [VERSION]"""
import sys,os; HT_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HT_)
OUT_=sys.argv[1] if len(sys.argv)>1 else HT_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
sys.path[:0]=[HT_,HT_+"/../b3",HT_+"/../x06",HT_+"/../sim"]
from scenes21b import *
Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z)
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
def bg(x,y,cols,n=18,stars=True):
    c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,1050,[(q,1,i/(len(cols)-1)) for i,q in enumerate(cols)])))
    for i in range(n): p=i*math.tau/n+.1; c.drawPath(skia.Path().moveTo(x,y).lineTo(x+1700*math.cos(p),y+1700*math.sin(p)).lineTo(x+1700*math.cos(p+PI/n),y+1700*math.sin(p+PI/n)).close(),P("#FFFFFF",.07))
    if stars: g=np.random.default_rng(3); [c.drawCircle(float(X),float(Y),float(r),P("#FFFFFF",.8)) for X,Y,r in zip(g.uniform(0,1280,120),g.uniform(0,720,120),.6+2.4*g.random(120)**3)]
def full(name,at,mx,x,mood=-1.,fr=None,look=(.6,.8),fy=0.,glow="#FFE9A8"):
    """a box full of countries with a frightened face on top of them"""
    B=Box(name,at,(mx,mx)); c.drawPath(B.path,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,.9,.55,.55),Style=skia.Paint.kStroke_Style,StrokeWidth=34,MaskFilter=blur(18))); B.draw(c,x); R=fr or mx*.40; X,Y=at[0],at[1]+fy; c.save(); face(c,X,Y,R,look=look,mood=mood,say=.95,big=1.55,brow=.9,sep=.40); c.restore(); return B
def tile(code,x,y,r,rot,eyes=True,look=(-1,-.4),mood=-.2,say=.5,brow=0.):
    A=TL.Art(code,r/TL.load([code])[code]["R"]); c.save(); c.translate(x,y); c.rotate(rot); c.save(); c.translate(7,12); c.drawPath(A.path,P("#000010",.45)); c.restore(); c.drawPath(A.path,P("#FFFFFF",1,11)); A.draw(c,lw=2.5,turn=math.radians(rot)); eyes and face(c,0,r*.02,r*.50,look=look,mood=mood,say=say,big=1.35,brow=brow); c.restore()
if V_ in "ad":
    bg(400,372,("#7B8CFF","#3A3FC4","#14175E")); full("moon",(388.,346.),640.,10.6,look=(.9,-.25))
    for i in range(5): c.drawLine(1188+10*i,386+62*i,1270+10*i,352+62*i,P("#FFFFFF",.8,10))
    tile("us",1000,486,222,-14,look=(-1,.25),mood=1.,say=.8,brow=.0)
    if V_=="a": t2("FIT?",1000,272,180,"#FFE23F",32,"c",-3); t2("HOW MANY",985,110,94,"#FFFFFF",24,"c",-3); t2("THE MOON",388,694,92,"#FFFFFF",26)
    else: t2("195 COUNTRIES",985,106,72,"#FFFFFF",24,"c",-3); t2("1 MOON",985,252,150,"#FFE23F",34,"c",-3)
elif V_=="b":
    bg(640,380,("#4A7BFF","#1C3AA8","#081246")); full("moon",(330.,392.),560.,10.6)
    t2("195 COUNTRIES",900,140,104,"#FFFFFF",26,"c",-2); t2("1 MOON",910,300,176,"#FFE23F",34,"c",-2)
    for q,x,y,r,ro in(("us",1010,500,140,-16),("br",1190,600,80,12),("in",800,610,78,-10)): tile(q,x,y,r,ro,look=(-1,0),say=.6)
else:
    bg(900,420,("#4A7BFF","#1C3AA8","#081246")); B=full("texas",(215.,470.),330.,9.5,fr=120.,fy=-6); B=full("africa",(560.,455.),440.,9.2,fr=150.,fy=-70); full("moon",(1000.,418.),560.,10.6)
    t2("52",205,262,110,"#FFE23F",26); t2("144",470,210,120,"#FFE23F",26); t2("???",1010,118,140,"#FFE23F",30); t2("HOW MANY COUNTRIES FIT?",640,704,86,"#FFFFFF",24)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
