"""wrapping paper: gift.png (outside: pink with white dots and yellow stars), giftin.png (inside: white with a pale grid, 10 x 10 squares = 2 inches each)"""
import sys,os,math; D=os.path.dirname(os.path.abspath(__file__)); import skia
def surf(n): return skia.Surface(n,n)
def star(c,x,y,r,col,rot=0.):
    p=skia.Path()
    for i in range(10): a=rot-math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.46; (p.moveTo if i==0 else p.lineTo)(x+q*math.cos(a),y+q*math.sin(a))
    p.close(); k=skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*col)); c.drawPath(p,k); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(r*.25); k.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,k)
n=1600; f=surf(n); c=f.getCanvas(); c.clear(skia.ColorSetRGB(0xFF,0x3F,0x7E)); m=10; q=n/m
for i in range(-1,m+1):
    for j in range(-1,m+1):
        x,y=(i+.5+.5*(j%2))*q,(j+.5)*q
        if (i+2*j)%3==0: star(c,x,y,q*.27,(0xFF,0xD2,0x3F),.3*((i*7+j*3)%5-2))
        else: c.drawCircle(x,y,q*.155,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(255,255,255)))
f.makeImageSnapshot().save(D+"/tex/gift.png",skia.kPNG)
f=surf(n); c=f.getCanvas(); c.clear(skia.ColorSetRGB(0xFF,0xFC,0xF4)); k=skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(0xBF,0xDD,0xEE),StrokeWidth=7)
for i in range(1,m): c.drawLine(i*q,0,i*q,n,k); c.drawLine(0,i*q,n,i*q,k)
f.makeImageSnapshot().save(D+"/tex/giftin.png",skia.kPNG); print("gift.png giftin.png")
