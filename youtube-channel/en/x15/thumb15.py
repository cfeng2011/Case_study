"""thumbnail.png for x15: two guests at the flag party see that they wear the same flag; python3 thumb15.py [OUT] [VERSION]"""
import sys,os; H15_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H15_)
OUT_=sys.argv[1] if len(sys.argv)>1 else H15_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
from scenes15c import *
s=SceneC(); s.setup(); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
c.drawRect(skia.Rect.MakeWH(W_,H_),lin(0,0,W_,H_,(("#7A1068",0),("#3A1CA0",.50),("#0E2A7A",1))))
c.save(); c.translate(0,0); c.scale(W_/1920,W_/1920); dance_floor(c,.02,y0=720.,y1=1090.,seed=5); c.restore()
for x,y,r,k,a in((330,300,620,"#FF4FA0",.70),(960,300,620,"#2FA8FF",.60)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
for i in range(7): x=90+185*i; k=DISCO[i%6]; an=(-.35,.2,-.12,.3,-.25,.12,.38)[i]; p=skia.Path().moveTo(x-5,-20).lineTo(x+5,-20).lineTo(x+math.tan(an+.07)*820,800).lineTo(x+math.tan(an-.07)*820,800).close(); c.drawPath(p,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[C4(k,.40),C4(k,0)])))
A_,B_=("us","lr") if V_=="a" else ("ie","in") if V_=="b" else ("id","mc")
X1_,X2_,Yb=272.,1008.,752.; W0=486.
bob(c,640,372,92.,1.1,look=(0,.1),say=.9,brow=.9,big=1.1,hot=1.4); s.phones(c,640,372,92.)
guest(c,A_,X1_,Yb,W0,.0,0.,look=(1.,.0),shock=1.6,fear=.35,lid=0.,brow=-1.,up=.0,blink=False,rot=-3)
guest(c,B_,X2_,Yb,W0,.0,0.,look=(-1.,.0),shock=1.6,fear=.35,lid=0.,brow=-1.,up=.0,blink=False,rot=3 if V_!="b" else 0)
t2("GOT A TWIN?",640,134,142,"#FFE23F",28,"c",-2)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
