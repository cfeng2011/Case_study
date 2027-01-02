"""the rug of s232, 9 by 16 feet: 3 x 4 fields of 3 by 4 feet, red and blue in turn, so the pattern goes on after one step: python3 rugtex.py → tex/rug9x16.png"""
import skia,os,math; D=os.path.dirname(os.path.abspath(__file__)); K=128; W,H=9*K,16*K; C=lambda h,a=255: skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),a); P=lambda h,s=0: skia.Paint(AntiAlias=True,Color=C(h),Style=skia.Paint.kStroke_Style if s else skia.Paint.kFill_Style,StrokeWidth=s)
RED,BLUE,CR,GO,TE="#C9283E","#1F4690","#FFEFD2","#FFB92E","#2FA79B"; s=skia.Surface(W,H); c=s.getCanvas(); c.clear(C(CR))
def dia(x,y,a,b,p): q=skia.Path(); q.moveTo(x,y-b); q.lineTo(x+a,y); q.lineTo(x,y+b); q.lineTo(x-a,y); q.close(); c.drawPath(q,p)
def petal(x,y,ang,l,w,p): c.save(); c.translate(x,y); c.rotate(ang); q=skia.Path(); q.moveTo(0,0); q.quadTo(w,-l*.5,0,-l); q.quadTo(-w,-l*.5,0,0); q.close(); c.drawPath(q,p); c.restore()
for i in range(3):
    for j in range(4):
        x0,y0=i*3*K,j*4*K; w,h=3*K,4*K; g,o=(RED,BLUE) if (i+j)%2==0 else (BLUE,RED); x,y=x0+w/2,y0+h/2
        c.drawRect(skia.Rect.MakeXYWH(x0,y0,w,h),P(CR)); c.drawRect(skia.Rect.MakeXYWH(x0+12,y0+12,w-24,h-24),P(g)); c.drawRect(skia.Rect.MakeXYWH(x0+30,y0+30,w-60,h-60),P(GO,7))
        for k in range(9): [dia(x0+52+(w-104)*k/8,y_,10,10,P(CR)) for y_ in(y0+52,y0+h-52)]
        for k in range(1,12): [dia(x_,y0+52+(h-104)*k/12,10,10,P(CR)) for x_ in(x0+52,x0+w-52)]
        dia(x,y,118,164,P(CR)); dia(x,y,104,148,P(o)); dia(x,y,84,122,P(GO,6))
        for a in range(8): petal(x,y,a*45,(74 if a%4==0 else 52) if a%2==0 else 46,(30 if a%2==0 else 22),P(CR if a%2==0 else GO))
        c.drawCircle(x,y,17,P(TE)); c.drawCircle(x,y,8,P(CR))
        for sx in(-1,1):
            for sy in(-1,1): X,Y=x+sx*(w/2-84),y+sy*(h/2-92); [petal(X,Y,math.degrees(math.atan2(-sx,sy))+a,54,24,P(CR if a==0 else GO)) for a in(-48,0,48)]; c.drawCircle(X,Y,11,P(TE))
im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); import numpy as np; r=np.random.default_rng(3); n=r.normal(0,5,(H,W,1)); wv=(np.arange(H)%6<1)[:,None,None]*-10+(np.arange(W)%6<1)[None,:,None]*-7; im=im.astype(float); im[...,:3]+=n+wv; os.makedirs(D+"/tex",exist_ok=True); skia.Image.fromarray(np.clip(im,0,255).astype(np.uint8),colorType=skia.kRGBA_8888_ColorType).save(D+"/tex/rug9x16.png",skia.kPNG)
