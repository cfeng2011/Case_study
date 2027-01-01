"""nickel face for the ant film -> en/b3/tex/nickel.png"""
import skia,math,os
T=os.path.dirname(os.path.abspath(__file__))+"/../b3/tex/"; f=skia.Surface(1024,1024); c=f.getCanvas(); c.clear(skia.Color(190,196,204)); P=lambda col,w=0: skia.Paint(Color=col,AntiAlias=True,**({"Style":skia.Paint.kStroke_Style,"StrokeWidth":w} if w else {}))
c.drawCircle(512,512,470,P(skia.Color(226,231,238),26)); c.drawCircle(512,512,440,P(skia.Color(160,166,176),10)); F=lambda z: skia.Font(skia.Typeface("DejaVu Sans",skia.FontStyle.Bold()),z); g=F(430); w=g.measureText("5¢"); [c.drawString("5¢",512-w/2+d,660+d,g,P(k)) for d,k in((8,skia.Color(120,126,138)),(0,skia.Color(240,244,250)))]
for word,a0,s in(("ONE NICKEL",-math.pi/2,1),("5 GRAMS",math.pi/2,-1)):
    g=F(92); W=[g.measureText(q) for q in word]; tot=sum(W)+12*(len(word)-1); R=352 if s>0 else 410; a=a0-s*tot/2/R
    for q,w in zip(word,W): a+=s*w/2/R; c.save(); c.translate(512+R*math.cos(a),512+R*math.sin(a)); c.rotate(math.degrees(a)+90*s); c.drawString(q,-w/2+4,4,g,P(skia.Color(120,126,138))); c.drawString(q,-w/2,0,g,P(skia.Color(244,247,252))); c.restore(); a+=s*(w/2+12)/R
f.makeImageSnapshot().save(T+"nickel.png",skia.kPNG)
# windows for the city: a tile of 3 x 3 windows on a white wall (the wall color comes from the material)
f=skia.Surface(512,512); c=f.getCanvas(); c.clear(skia.Color(255,255,255))
for i in range(3):
    for j in range(3): c.drawRoundRect(skia.Rect.MakeXYWH(i*512/3+38,j*512/3+34,512/3-76,512/3-60),10,10,P([skia.Color(120,160,205),skia.Color(146,186,226),skia.Color(255,226,150)][(i*2+j*j+i*j)%3 if (i,j)!=(1,2) else 2]))
f.makeImageSnapshot().save(T+"windows.png",skia.kPNG)
