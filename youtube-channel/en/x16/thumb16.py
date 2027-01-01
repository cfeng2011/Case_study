"""thumbnail.png for x16: heads or tails? one half of the flags flies into the black hole; python3 thumb16.py [OUT] [VERSION]"""
import sys,os; H16_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H16_)
OUT_=sys.argv[1] if len(sys.argv)>1 else H16_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "b"; sys.argv=["film.py"]
from scenes16c import *
s=SceneC(); s.setup(); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
def half(x0,x1,k0,k1): c.drawRect(skia.Rect.MakeLTRB(x0,0,x1,H_),lin(0,0,0,H_,((k0,0),(k1,1))))
half(0,640,"#4D9BFF","#0B2C86"); half(640,1280,"#FF9A3C","#9A3A06")
def rays(x,y,k,a=.16,n=22):
    for i in range(n): p=i*math.tau/n; c.drawPath(skia.Path().moveTo(x,y).lineTo(x+1700*math.cos(p),y+1700*math.sin(p)).lineTo(x+1700*math.cos(p+.14),y+1700*math.sin(p+.14)).close(),P(k,a))
c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,640,H_)); rays(640,430,"#FFFFFF",.10); c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(640,0,1280,H_)); rays(640,430,"#FFFFFF",.10); c.restore()
c.drawRect(skia.Rect.MakeLTRB(0,0,W_,H_),skia.Paint(Shader=rad(640,430,760,(("#05021A",.55,0),("#05021A",.0,.6),("#05021A",.25,1)))))
def G(q,x,y,w,rot=0.,look=(1,0),mood=0,**k): guest16(c,q,x,y,w,mood,.2,look=look,rot=rot,sh=False,**k)
if V_=="a":      # both halves wait for the coin
    bob(c,640,520,150.,1.1,look=(0,-.9),say=1.,brow=-1.,big=1.35,hot=1.5)
    for q,x,y,w in(("us",150,560,250),("in",395,600,215)): G(q,x,y,w,0,(.8,-.6),0,fear=.55,shock=.8)
    for q,x,y,w in(("br",1130,560,250),("gb",885,600,215)): G(q,x,y,w,0,(-.8,-.6),0,fear=.55,shock=.8)
    coin(c,640,232,132,.0,1.,1.)
    t2("HEADS",282,212,196,"#FFFFFF",30,"c",-3); t2("TAILS",1002,212,196,"#FFFFFF",30,"c",3)
elif V_ in "bd":      # the right half flies into the mouth
    bob(c,640,438,196.,1.1,look=(.8,.1),gulp=1.12,brow=.55,big=1.12,hot=1.6)
    F=(("us",140,556,262,-4),("in",392,604,206,3)) if V_=="b" else (("us",134,540,250,-4),("in",330,630,176,3),("id",60,672,150,-6))
    for q,x,y,w,r in F: G(q,x,y,w,r,(.9,-.2),2,up=1.)
    for q,x,y,w,r in(("gb",1150,446,262,22),("br",1020,622,214,-34),("de",934,352,150,50),("jp",850,590,120,-60),("mx",812,440,92,74),("fr",752,520,64,-20)): G(q,x,y,w,r,(-1,0),1,fear=1.,shock=1.2)
    f=152; t2("HEADS",38+tw("HEADS",f,900)/2,158,f,"#FFFFFF",26,"c",-2); t2("TAILS?",W_-38-tw("TAILS?",f,900)/2,158,f,"#FFFFFF",26,"c",2); xo=(38+tw("HEADS",f,900)+W_-38-tw("TAILS?",f,900))/2; print("or at",round(xo)); t2("OR",xo,146,78,"#FFE23F",20)
else:      # coin in front of the mouth
    bob(c,640,420,215.,1.1,look=(0,-.5),say=1.,brow=-1.,big=1.5,hot=1.6); coin(c,640,560,96,.0,1.,1.)
    for q,x,y,w in(("us",118,520,215),("in",300,610,190)): G(q,x,y,w,0,(.9,-.2),1,fear=1.)
    for q,x,y,w in(("gb",1162,520,215),("br",980,610,190)): G(q,x,y,w,0,(-.9,-.2),1,fear=1.)
    t2("HEADS",250,180,180,"#FFFFFF",30,"c",-3); t2("TAILS",1035,180,180,"#FFFFFF",30,"c",3)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
