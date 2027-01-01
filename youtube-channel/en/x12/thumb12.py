"""thumbnail.png for x12: India alone in one jar, as heavy as a whole heap of countries in the other; python3 thumb12.py [OUT] [VERSION]"""
import sys,os; H12_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H12_)
OUT_=sys.argv[1] if len(sys.argv)>1 else H12_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
import film as _f; from scenes12c import *
from orbs import face
s=_f.Scale(H12_); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z
def t2(a,x,y,f,col,o=20,al="c",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
c.drawRect(skia.Rect.MakeWH(W_,H_),lin(0,0,0,H_,(("#2A0F6E",0),("#5A22C8",.55),("#1B0A4A",1))))
for x,y,r,k,a in((300,330,520,"#FF9A3C",.75),(985,330,520,"#3FA2FF",.80)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
# the scale: India down, the heap up
px,py=640.,92.; L_=372.; th=-.155
def jar_(x,y,k,bb,hh,top):
    p=jarpath_(x,y,bb,hh)
    if not top: c.drawPath(p,P("#DDE6FF",.16)); return
    c.drawPath(p,P("#FFFFFF",.95,9)); c.drawPath(p,P(k,.9,4)); c.drawLine(x-bb+26,y-hh+30,x-bb+26,y+10,P("#FFFFFF",.55,12)); rr(c,x-bb-16,y-hh-13,2*bb+32,26,13,"#FFFFFF"); rr(c,x-bb-12,y-hh-9,2*bb+24,18,9,"#FFC93A")
def jarpath_(x,y,bb,hh): p=skia.Path(); p.moveTo(x-bb,y-hh); p.lineTo(x-bb,y); p.arcTo(skia.Rect.MakeLTRB(x-bb,y-bb,x+bb,y+bb),180,-180,False); p.lineTo(x+bb,y-hh); return p
J_=[]
for z_ in(-1,1): X,Y=px+z_*L_*math.cos(th),py+z_*L_*math.sin(th); J_.append((X,Y))
BB_=236.; HH_=120.; Cn=[(J_[0][0]-28,J_[0][1]+300),(J_[1][0]+28,J_[1][1]+322)]
for (X,Y),(cx,cy) in zip(J_,Cn): [(c.drawLine(X,Y,cx+m*BB_,cy-HH_,P("#1A1030",1,13)),c.drawLine(X,Y,cx+m*BB_,cy-HH_,P("#FFD23F",1,7))) for m in(-1,1)]
c.drawLine(px,py,px,H_+40,P("#1A1030",1,46)); c.drawLine(px,py,px,H_+40,P("#FFB51F",1,34)); c.drawLine(px-7,py,px-7,H_+40,P("#FFE58A",1,8))
c.drawLine(*J_[0],*J_[1],P("#1A1030",1,46)); c.drawLine(*J_[0],*J_[1],P("#FFB51F",1,34)); c.drawLine(J_[0][0],J_[0][1]-7,J_[1][0],J_[1][1]-7,P("#FFE58A",1,8)); c.drawCircle(px,py,46,P("#1A1030")); c.drawCircle(px,py,38,P("#FFC93A")); [(c.drawCircle(X,Y,26,P("#1A1030")),c.drawCircle(X,Y,18,P("#FFC93A"))) for X,Y in J_]
[jar_(x,y,k,BB_,HH_,0) for (x,y),k in zip(Cn,(ORA,BLU))]
# India
R=212.; X,Y=Cn[0][0],Cn[0][1]+BB_-R-4; u=IX9["in"]; c.drawCircle(X,Y,R+8,P("#FFFFFF")); flag(c,fl9(u),X,Y,R,roll=-.06,yaw=.10,pitch=.12,vn=.8); face(c,X,Y-34,R*1.05,look=(.75,-.30),mood=.9,brow=-.9,big=1.25); belt(c,X,Y+R*.60,R/172,1.)
# the heap: the real balls of the physics, drawn bigger
q=SIM["small"]; Q=q.at(tTIP+1.2); pos=Q[5]; jx=jars(Q[0])[1]; f_=BB_/BB; x0,y0=Cn[1]
for i in sorted(range(1,len(q.c)),key=lambda i:-q.r[i]):
    x,y,an=(float(v) for v in pos[i]); xx,yy=x0+(x-jx[0])*f_,y0+(y-jx[1])*f_; r=float(q.r[i])*f_; s.orb(c,q.c[i],xx,yy,r*1.03,3.,an*.25,look=(-.8,.1),mood=.9,brow=-.3) if r>4 else None
[jar_(x,y,k,BB_,HH_,1) for (x,y),k in zip(Cn,(ORA,BLU))]
t2("vs",640,430,190,"#FFFFFF",36,"c",-5); t2("HOW MANY?",885,694,86,"#FFD23F",28,"c",-3)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
