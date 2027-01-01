"""thumbnail.png for x13: the hungry black hole behind the rolling countries; python3 thumb13.py [OUT] [VERSION]"""
import sys,os; H13_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H13_)
OUT_=sys.argv[1] if len(sys.argv)>1 else H13_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
from scenes13c import *
from orbs import face,flag,globe
s=SceneC(); s.setup(); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
c.drawRect(skia.Rect.MakeWH(W_,H_),lin(0,0,W_,H_,(("#3B0B5E",0),("#1B1F86",.55),("#0A1550",1))))
for x,y,r,k,a in((330,260,640,"#FF4FA0",.75),(1000,560,560,"#2FA8FF",.55)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
# speed lines towards the mouth
bx,by=318.,262.; rg=np.random.default_rng(4)
for i in range(46): a=rg.uniform(0,6.283); r0,r1=rg.uniform(330,520),rg.uniform(560,1100); c.drawLine(bx+r0*math.cos(a),by+r0*math.sin(a)*.8,bx+r1*math.cos(a),by+r1*math.sin(a)*.8,P("#FFFFFF",rg.uniform(.05,.20),rg.uniform(2,6)))
bob(c,bx,by,188.,1.1,look=(.75,-.55),gulp=1.25,brow=.9,big=1.2,hot=1.6)
def mar(k,x,y,R,look,fear=1.,roll=0.,say=.9): u=IX9[k]; c.drawCircle(x+6,y+12,R+6,P("#02040F",.45)); c.drawCircle(x,y,R+6,P("#FFFFFF")); flag(c,fl9(u),x,y,R,roll=roll,yaw=.10,pitch=.10,vn=.8); face(c,x,y-R*.05,R*1.08,look=look,mood=1-2.1*fear,brow=.95*fear,say=say,big=1.3)
# two belts
def belt_(x0,y0,x1,y1):
    c.drawLine(x0,y0+14,x1,y1+14,P("#02040F",.5,46)); c.drawLine(x0,y0,x1,y1,P("#0A0E26",1,46)); c.drawLine(x0,y0,x1,y1,P("#FFB51F",1,34)); c.drawLine(x0,y0-10,x1,y1-10,P("#FFE58A",1,7)); n=int(math.hypot(x1-x0,y1-y0)/58); a=math.atan2(y1-y0,x1-x0)
    for i in range(n): u=(i+.5)/n; X,Y=x0+(x1-x0)*u,y0+(y1-y0)*u; c.save(); c.translate(X,Y+2); c.rotate(math.degrees(a)); c.drawPath(poly([(-9,-10),(5,0),(-9,10)]),P("#8A4B10",1,7)); c.restore()
belt_(430,566,1330,690)
Yb=lambda x,R: 566+(x-430)*(124/900.)-R-22
for k,x,R,r_ in(("ph",1190,86,.5),("br",1012,80,-.4),("id",842,84,.3),("us",664,82,-.3)): mar(k,x,Yb(x,R),R,(-.85,.45),.9,r_)
mar("in",560,392,80,(-.9,.35),1.,.25,1.); mar("bd",206,604,66,(.35,.95),1.,-.5); mar("gb",430,300,46,(-.9,.1),1.,.9) if V_=="a" else None; mar("pk",66,500,52,(.75,.85),1.,.12)
t2("RUN!",942,258,236,"#FFE23F",42,"c",-5); t2("1 OUT OF 195 ESCAPES",960,372,52,"#FFFFFF",17,"c",-5)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
