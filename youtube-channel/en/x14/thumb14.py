"""thumbnail.png for x14: the black hole with knife and fork, flags on their way into his mouth; python3 thumb14.py [OUT] [VERSION]"""
import sys,os; H14_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H14_)
OUT_=sys.argv[1] if len(sys.argv)>1 else H14_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
from scenes14c import *
s=SceneC(); s.setup(); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
def fl(q,x,y,w,rot,t=0.,amp=.045): c.save(); c.translate(x,y); c.rotate(rot); rr(c,-w/2-6,-w*.375-6,w+12,w*.75+12,8,"#FFFFFF") if False else None; cloth(c,q,0,0,w,t,amp); c.restore()
c.drawRect(skia.Rect.MakeWH(W_,H_),lin(0,0,W_,H_,(("#5E0B4E",0),("#2A1B86",.50),("#0A1550",1))))
for x,y,r,k,a in((320,330,700,"#FF4FA0",.80),(1010,420,620,"#2FA8FF",.50)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
bx,by=322.,352.; rg=np.random.default_rng(4)
for i in range(46): a=rg.uniform(0,6.283); r0,r1=rg.uniform(360,540),rg.uniform(600,1150); c.drawLine(bx+r0*math.cos(a),by+r0*math.sin(a)*.8,bx+r1*math.cos(a),by+r1*math.sin(a)*.8,P("#FFFFFF",rg.uniform(.05,.18),rg.uniform(2,6)))
bx,by=300.,372.
bob(c,bx,by,222.,1.1,look=(.8,-.1),gulp=1.25,brow=.0 if V_=="a" else -.35,big=1.15,hot=1.5,tools=0.)
fork(c,120,592,300,-28.)
fl("in",1146,604,238,14,.3); fl("ph",1186,362,212,-12,1.2); fl("br",944,636,214,-9,2.); fl("id",734,652,172,12,.8); fl("pk",566,596,124,34,.4); fl("gb",490,520,84,58,1.)
fl("us",862,404,436,-9,1.7,.05); X,Y=742,320; [c.drawCircle(X,Y,112,P(k,1,w)) for k,w in(("#050818",30),("#FF2D2D",18))]
t2("GOT A STAR?",852,134,126,"#FFE23F",26,"c",-4)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
