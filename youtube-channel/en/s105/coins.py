"""draws the faces of a quarter and a dime (own design, no real portrait)"""
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../.."]
import enlib,lib,skia
from lib import *
def coin(big,name,out,n):
    q=900; f=surf(q,q); c=f.getCanvas(); c.clear(skia.ColorSetRGB(203,209,218)); g=skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(360,320),640,[skia.ColorSetRGB(238,241,246),skia.ColorSetRGB(190,197,208)]),AntiAlias=True); c.drawCircle(450,450,449,g); c.drawCircle(450,450,424,skia.Paint(Color=skia.ColorSetRGB(120,128,142),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    for i in range(n):
        a=i*math.tau/n; p=skia.Path(); x,y=450+374*math.cos(a),450+374*math.sin(a)
        for j in range(10): r=24 if j%2==0 else 10; b=a+j*math.pi/5; X,Y=x+r*math.cos(b),y+r*math.sin(b); p.moveTo(X,Y) if j==0 else p.lineTo(X,Y)
        p.close(); c.drawPath(p,skia.Paint(Color=skia.ColorSetRGB(112,120,135),AntiAlias=True))
    for d,col in((7,"#F7F9FC"),(0,"#4B5468")): text(c,big,450+d*.0-d*.6,565-d*.6,330,col,1,800,"c")
    text(c,name,450,690,92,"#566077",1,800,"c"); f.makeImageSnapshot().save(D+"/../b3/tex/"+out,skia.kPNG); return f
coin("25¢","QUARTER","quarter.png",16); coin("10¢","DIME","dime.png",12)
f=surf(1000,920); c=f.getCanvas(); c.clear(skia.ColorSetRGB(38,98,240))
for j in range(12):
    for i in range(13): c.drawCircle(i*80+40*(j%2),j*80,11,skia.Paint(Color=skia.ColorSetRGB(150,190,255),AntiAlias=True))
f.makeImageSnapshot().save(D+"/../b3/tex/origami.png",skia.kPNG)
