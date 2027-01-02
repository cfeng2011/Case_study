"""the face of the spring scale (0..20 lb, 10 at the top) and the label of the weights. python3 scaletex.py"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.path.insert(0,D+"/../..")
import skia,math
from lib import font
K=lambda h,a=1.: skia.Color4f(*[int(h[i:i+2],16)/255 for i in(1,3,5)],a); F=lambda h: skia.Paint(Color4f=K(h),AntiAlias=True); tw=lambda s,z,w: font(z,w).measureText(s)
def txt(c,s,x,y,z,col,w=800): c.drawString(s,x-tw(s,z,w)/2,y+z*.36,font(z,w),F(col))
W=1400; s=skia.Surface(W,W); c=s.getCanvas(); c.clear(K("#FFFDF6")); m=W/2
ang=lambda v: math.radians(-90-135+270*v/20)
for v in range(0,81):
    a=ang(v/4); big=v%20==0; mid=v%4==0; r0,r1=(.46,.62) if big else (.51,.62) if mid else (.56,.62); p=skia.Paint(Color4f=K("#0B1020"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=22 if big else 11 if mid else 6,StrokeCap=skia.Paint.kRound_Cap); c.drawLine(m+m*r0*math.cos(a),m+m*r0*math.sin(a),m+m*r1*math.cos(a),m+m*r1*math.sin(a),p)
for v in(0,5,10,15,20): a=ang(v); txt(c,str(v),m+m*.81*math.cos(a),m+m*.81*math.sin(a),178,"#0B1020")
txt(c,"lb",m,m+m*.46,150,"#7A86A8"); s.makeImageSnapshot().save(D+"/tex/dial20.png",skia.kPNG)
s=skia.Surface(700,700); c=s.getCanvas(); c.clear(K("#FFC928")); c.drawCircle(350,350,322,skia.Paint(Color4f=K("#0B1020"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=16)); txt(c,"10",350,300,330,"#0B1020"); txt(c,"lb",350,520,150,"#0B1020"); s.makeImageSnapshot().save(D+"/tex/w10.png",skia.kPNG); print("dial20.png w10.png")
