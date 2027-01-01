"""draws both sides of a party dollar (fantasy money)"""
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../.."]
import enlib,lib,skia
from lib import *
W_,H_=1560,664
def base(bg,ink,light):
    f=surf(W_,H_); c=f.getCanvas(); c.clear(skia.ColorSetRGB(*(int(bg[i:i+2],16) for i in(1,3,5)))); rr(c,34,34,W_-68,H_-68,26,ink,1,10); rr(c,58,58,W_-116,H_-116,16,ink,.55,4)
    for k in range(26):      # fine waves like on real money
        p=skia.Path()
        for i in range(0,W_-130,8): x=65+i; y=H_/2+math.sin(i/58+k*.24)*(40+k*8.4)*math.sin(i/(W_-130)*math.pi)**.5; p.moveTo(x,y) if i==0 else p.lineTo(x,y)
        c.drawPath(p,skia.Paint(Color=skia.ColorSetARGB(70,*(int(light[i:i+2],16) for i in(1,3,5))),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3))
    return f,c
f,c=base("#CDEBC9","#2F7D4F","#2F7D4F")
for x,y in((150,205),(W_-150,205),(150,H_-85),(W_-150,H_-85)): text(c,"1",x,y,165,"#1F6B40",1,800,"c")
c.drawOval(skia.Rect.MakeXYWH(W_/2-205,70,410,524),skia.Paint(Color=skia.ColorSetRGB(245,252,240),AntiAlias=True)); c.drawOval(skia.Rect.MakeXYWH(W_/2-205,70,410,524),skia.Paint(Color=skia.ColorSetRGB(47,125,79),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=10))
c.drawCircle(W_/2,390,128,skia.Paint(Color=skia.ColorSetRGB(255,205,46),AntiAlias=True)); p=skia.Path(); p.moveTo(W_/2-98,312); p.lineTo(W_/2+98,312); p.lineTo(W_/2+18,118); p.close(); c.drawPath(p,skia.Paint(Color=skia.ColorSetRGB(61,139,255),AntiAlias=True)); rr(c,W_/2-116,290,232,46,23,"#FFFFFF"); c.drawCircle(W_/2+18,118,30,skia.Paint(Color=skia.ColorWHITE,AntiAlias=True))
for d in(-46,46): c.drawCircle(W_/2+d,378,32,skia.Paint(Color=skia.ColorWHITE,AntiAlias=True)); c.drawCircle(W_/2+d+6,382,17,skia.Paint(Color=skia.ColorSetRGB(11,16,32),AntiAlias=True))
p=skia.Path(); p.addArc(skia.Rect.MakeXYWH(W_/2-52,388,104,80),25,130); c.drawPath(p,skia.Paint(Color=skia.ColorSetRGB(90,22,38),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap))
text(c,"ONE",390,330,104,"#1F6B40",1,800,"c"); text(c,"PARTY",390,410,62,"#1F6B40",1,700,"c"); text(c,"DOLLAR",W_-390,370,76,"#1F6B40",1,800,"c"); f.makeImageSnapshot().save(D+"/../b3/tex/bill.png",skia.kPNG)
g,c=base("#8FCB97","#1F6B40","#EAF7E6"); rr(c,W_/2-330,190,660,284,40,"#EAF7E6",.95); text(c,"ONE",W_/2,412,230,"#1F6B40",1,800,"c")
for x in(190,W_-190): text(c,"1",x,410,230,"#EAF7E6",1,800,"c")
g.makeImageSnapshot().save(D+"/../b3/tex/billb.png",skia.kPNG)
h=surf(780,664); q=h.getCanvas(); [q.drawImageRect(a.makeImageSnapshot(),skia.Rect.MakeXYWH(0,i*332,780,332),skia.SamplingOptions(skia.CubicResampler.Mitchell())) for i,a in enumerate((f,g))]; h.makeImageSnapshot().save(os.environ["WORK"]+"/s106/bill.png",skia.kPNG)
