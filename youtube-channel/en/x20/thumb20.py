"""thumbnail.png for x20: six flags in golden frames, one is a fake that is not in the film (so nothing is given away); python3 thumb20.py [OUT] [VERSION]"""
import sys,os; HT_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HT_)
OUT_=sys.argv[1] if len(sys.argv)>1 else HT_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
from scenes20c import *
Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z)
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
def back(x,y,a,b,d):
    c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,900,((a,1,0),(b,1,.6),(d,1,1)))))
    for i in range(-2,14):
        for j in range(-1,8): X,Y=i*110+(j%2)*55,j*110; c.drawPath(skia.Path().moveTo(X,Y-30).lineTo(X+22,Y).lineTo(X,Y+30).lineTo(X-22,Y).close(),P("#FFFFFF",.045))
def ger(g,w,h): rc(g,-w/2,-h/2,w/2,-h/6,"#000000"); rc(g,-w/2,-h/6,w/2,h/6,"#FFCE00"); rc(g,-w/2,h/6,w/2,h/2,"#DD0000")      # the fake: the real one is black, red, gold
def hung(q,x,y,h,w,rot=0.,fl=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.drawOval(skia.Rect.MakeLTRB(-w*.72,-h*1.05,w*.72,h*.95),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=rad(0,-h*.1,w*.75,(("#FFD88A",.50,0),("#FFD88A",0,1))))); framef(c,q,0,0,h,None,w=w,fl=fl,glass=.5); c.restore()
def im(q): return lambda g,w,h: g.drawImageRect(pic20(q),skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),SP)
def lens(x,y,r,draw=None):
    c.save(); c.translate(x,y); c.rotate(38); rr(c,r+2,-17,r*1.25,34,17,"#6E3A12",1.); rr(c,r+2,-17,r*1.25,13,7,"#FFFFFF",.22); c.restore(); c.drawCircle(x,y,r,P("#BFE8FF",.30)); draw and (c.save(),c.clipPath(skia.Path().addCircle(x,y,r),skia.ClipOp.kIntersect,True),draw(),c.restore()); c.drawCircle(x,y,r,P("#FFE9B5",1,15)); c.drawCircle(x,y,r+8,P("#7A4A16",1,5)); c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(x-r*.72,y-r*.72,x+r*.72,y+r*.72),200,55),P("#FFFFFF",.75,9))
if V_=="a":
    back(820,250,"#2F6F83","#14394A","#081B28"); G=[("us",532),("br",806),("jp",1080),("gb",532),("de",806),("ca",1080)]
    for i,(q,x) in enumerate(G): hung(q,x,132 if i<3 else 350,150,232,(-2,1.5,2,1.5,-1.5,-2.5)[i],ger if q=="de" else im(q))
    c.drawOval(skia.Rect.MakeLTRB(30,640,380,710),P("#000000",.45)); mth(c,205,690,520,1.3,say=.25,mood=.2,look=(.75,-.1),shock=.55); deer(c,205,690,520,1.3); lens(396,300,62)
    t2("1 IS FAKE!",815,660,190,"#FFE23F",34,"c",-1.5)
elif V_=="b":
    back(760,250,"#2F6F83","#14394A","#081B28"); G=[("us",592),("br",968),("jp",592),("de",968)]
    for i,(q,x) in enumerate(G): hung(q,x,128 if i<2 else 360,166,300,(-2,1.5,1.5,-1.5)[i],ger if q=="de" else im(q))
    c.drawOval(skia.Rect.MakeLTRB(30,640,400,710),P("#000000",.45)); gut(c,215,690,470,1.3,say=.9,mood=-.1,look=(.8,-.2),arms=.9,shock=1.); cap(c,215,690,470,1.3)
    t2("1 IS FAKE!",815,660,190,"#FFE23F",34,"c",-1.5)
else:
    back(640,250,"#2F6F83","#14394A","#081B28"); G=[("us",250),("br",640),("jp",1030),("gb",250),("de",640),("ca",1030)]
    for i,(q,x) in enumerate(G): hung(q,x,118 if i<3 else 345,158,262,(-2,1.,2,1.5,-1.,-2.)[i],ger if q=="de" else im(q))
    t2("1 IS FAKE!",690,668,210,"#FFE23F",36,"c",-1.5); mth(c,120,712,300,1.3,say=.2,mood=.2,look=(.7,-.5),shock=.5); deer(c,120,712,300,1.3)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
