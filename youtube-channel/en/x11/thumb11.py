"""thumbnail.png for x11: the USA is 49 % underwater and afraid, Germany is already gone, somebody with a crown sits on the last rock; python3 thumb11.py [OUT]"""
import sys,os; H11_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H11_)
OUT_=sys.argv[1] if len(sys.argv)>1 else H11_+"/thumbnail.png"; V_=sys.argv[2] if len(sys.argv)>2 else "a"; sys.argv=["film.py"]
import film as _f; from scenes11c import *
from orbs import face
s=_f.Rising(H11_); Z=2; W_,H_=1280,720; z=surf(W_*Z,H_*Z); c=z.getCanvas(); c.scale(Z,Z); s.m0=Z; rg=np.random.default_rng(7)
def t2(a,x,y,f,col,o=20,al="l",rot=0.): c.save(); c.translate(x,y); c.rotate(rot); text(c,a,0,0,f,col,1,900,al,out=o); c.restore()
c.drawRect(skia.Rect.MakeWH(W_,H_),grad0((0,0),(0,430),("#1A2C9E","#3F7CF0","#FFC27A")))
for x,y,r,k,a in((1062,300,520,"#FFE08A",.75),(1062,300,210,"#FFFFFF",.8),(200,60,520,"#3B2BD0",.45)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
[c.drawLine(1062+230*math.cos(w),300+230*math.sin(w),1062+900*math.cos(w),300+900*math.sin(w),P("#FFF6D8",.10,46)) for w in np.linspace(-PI,0,13)]
yw=415.
# the last rock
c.save(); c.translate(1062,yw+70); c.scale(.72,.74); p=skia.Path().moveTo(-360,60).lineTo(-250,-90).lineTo(-196,-104).lineTo(-120,-236).lineTo(-70,-250).lineTo(0,-330).lineTo(70,-252).lineTo(116,-240).lineTo(190,-110).lineTo(262,-84).lineTo(360,60).close(); c.drawPath(p,P("#FFFFFF",1,16)); c.drawPath(p,P("#5A6688")); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPath(skia.Path().moveTo(0,-340).lineTo(34,-220).lineTo(6,-120).lineTo(60,-20).lineTo(40,90).lineTo(400,90).lineTo(400,-340).close(),P("#3A4464")); c.drawPath(skia.Path().moveTo(-300,-340).lineTo(300,-340).lineTo(300,-150).lineTo(150,-168).lineTo(104,-120).lineTo(52,-200).lineTo(0,-130).lineTo(-52,-204).lineTo(-104,-120).lineTo(-150,-172).lineTo(-300,-150).close(),P("#F6FBFF")); c.restore(); c.restore()
x,y,r=1062,166,84; c.drawCircle(x,y,r+9,P("#FFFFFF")); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=rad(x-r*.35,y-r*.4,r*1.5,(("#FFF3A8",1,0),("#FFC21F",1,.5),("#E07A00",1,1))))); text(c,"?",x,y+44,126,"#FFFFFF",1,900,out=18); crown(c,x+4,y-76,120,1.,6)
u=IX9["us"]
# the USA: exactly half
X,Y,R=318,yw-22,236; c.drawCircle(X,Y,R+9,P("#FFFFFF")); flag(c,fl9(u),X,Y,R,roll=-.04,yaw=.34,pitch=.20,vn=.8); face(c,X,Y-20,R*1.02,look=(.55,.85),mood=-1.,brow=1.,say=.75,big=1.28)
[c.drawPath(skia.Path().moveTo(X+a_,Y+b_).quadTo(X+a_-13,Y+b_+26,X+a_,Y+b_+34).quadTo(X+a_+13,Y+b_+26,X+a_,Y+b_).close(),P("#DFF6FF")) for a_,b_ in((-196,-150),(206,-128),(-150,-212))]
water(c,-20,W_+20,yw,H_+10,.8,.70,13.,"#2FA4F0","#062B7A"); [c.drawLine(x_,y_,x_+w_,y_,P("#DFF6FF",.35,5)) for x_,y_,w_ in((700,470,60),(880,520,90),(1130,500,70),(230,690,70),(640,540,50),(1180,590,60))]
for j,(x_,r_) in enumerate(((106,15),(78,9),(122,7),(560,13),(584,8))): c.drawCircle(x_,yw+60+28*(j%3),r_,P("#E8FAFF",.9,4))
# 49 %
t2("49%",590,352,158,"#FFFFFF",27); 
t2("50% = DELETED!",W_/2,662,149,"#FFD23F",28,"c",-2)
o=surf(W_,H_); o.getCanvas().drawImageRect(z.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); o.makeImageSnapshot().save(OUT_,skia.kPNG); print(OUT_,os.path.getsize(OUT_)//1024,"KB")
