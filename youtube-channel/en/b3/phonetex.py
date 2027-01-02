"""the screen of the phone that is thrown in the air: a smiling face, so that front and back can't be mixed up. python3 phonetex.py"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.path.insert(0,D+"/../..")
import skia,math
from lib import font
tw=lambda s,z,w: font(z,w).measureText(s)
W,H=620,1280; s=skia.Surface(W,H); c=s.getCanvas(); K=lambda h,a=1.: skia.Color4f(*[int(h[i:i+2],16)/255 for i in(1,3,5)],a)
c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(W,H)],[skia.Color(0x4A,0x3A,0xFF),skia.Color(0xD1,0x3B,0xFF),skia.Color(0xFF,0x5C,0x8A),skia.Color(0xFF,0xB3,0x3D)],[0,.45,.75,1.])))
for x,y,r,a in((120,1120,210,.16),(560,330,170,.14),(430,980,130,.12)): c.drawCircle(x,y,r,skia.Paint(Color4f=K("#FFFFFF",a),AntiAlias=True))
p=skia.Paint(Color4f=K("#FFFFFF"),AntiAlias=True); t="12:34"; w=tw(t,170,700); c.drawString(t,W/2-w/2,300,font(170,700),p)
c.drawRoundRect(skia.Rect.MakeXYWH(W/2-85,42,170,40),20,20,skia.Paint(Color4f=K("#0B1020"),AntiAlias=True))      # camera
for d in(-1,1): c.drawOval(skia.Rect.MakeXYWH(W/2+d*120-42,560,84,150),p)
q=skia.Paint(Color4f=K("#FFFFFF"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=38,StrokeCap=skia.Paint.kRound_Cap); c.drawArc(skia.Rect.MakeXYWH(W/2-190,560,380,380),25,130,False,q)
c.drawRoundRect(skia.Rect.MakeXYWH(W/2-110,H-52,220,14),7,7,p)
s.makeImageSnapshot().save(D+"/tex/phone_front.png",skia.kPNG); print("phone_front.png")
