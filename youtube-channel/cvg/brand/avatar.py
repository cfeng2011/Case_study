"""Countries vs Gravity: the profile picture (the Earth falls). python3 avatar.py OUT.png"""
import sys,os,math,numpy as np,skia
B=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[B+"/../../en/x09",B+"/../../en"]
import globe9 as G
W=1024; s=skia.Surface(W,W); c=s.getCanvas(); P=lambda col,**k: skia.Paint(AntiAlias=True,Color=col,**k); H=lambda h,a=255: skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),a)
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,W*.60),W*.80,[H("#FFC93C"),H("#FF8A1F"),H("#F0471E")],[0,.55,1])))
def streak(x,y0,y1,w,a): c.drawLine(x,y0,x,y1,P(skia.ColorSetARGB(a,255,255,255),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
for x,y0,y1,w,a in((150,250,520,26,235),(262,70,330,30,245),(392,30,190,26,235),(512,-40,135,32,245),(640,20,185,26,235),(764,80,335,30,245),(876,240,500,26,235)): streak(x,y0,y1,w,a)
cx,cy,R=512,600,372
c.drawCircle(cx,cy,R+22,P(H("#1B1246")))                                                     # dark outline
c.drawCircle(cx,cy,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((cx-120,cy-150),R*1.55,[H("#57C7FF"),H("#1E86F0"),H("#0B4FC0")],[0,.55,1])))
c.save(); c.clipPath(skia.Path().addCircle(cx,cy,R),doAntiAlias=True)
M=G.turn(G.ll(24,14),roll=-10); land=skia.Path(); land.setFillType(skia.PathFillType.kWinding)
for p in range(len(G.WHO)):
    q=G.PTS[G.OFF[p]:G.OFF[p+1]]@M.T
    if q[:,2].max()<=0: continue
    x,y,z=q.T; r=np.hypot(x,y); k=np.where(z<0,1/np.maximum(r,1e-6),1.); X,Y=cx+x*k*R,cy-y*k*R; land.addPoly([skia.Point(float(a),float(b)) for a,b in zip(X,Y)],True)
c.drawPath(land,P(H("#1FA84A"),Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join)); c.drawPath(land,P(H("#43D264")))
c.drawCircle(cx,cy,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((cx-130,cy-170),R*1.7,[skia.ColorSetARGB(70,255,255,255),skia.ColorSetARGB(0,255,255,255),skia.ColorSetARGB(110,10,8,60)],[0,.45,1]))); c.restore()
for sx in(-1,1):                                                                             # eyes: wide open, looking down
    ex,ey=cx+sx*128,cy-62; c.drawOval(skia.Rect.MakeXYWH(ex-104,ey-128,208,256),P(H("#1B1246"))); c.drawOval(skia.Rect.MakeXYWH(ex-88,ey-112,176,224),P(H("#FFFFFF"))); c.drawCircle(ex-sx*8,ey+50,52,P(H("#1B1246"))); c.drawCircle(ex-sx*8-17,ey+32,17,P(H("#FFFFFF")))
    b=skia.Path(); b.moveTo(ex-88,ey-160+(-sx*26)); b.quadTo(ex,ey-214,ex+88,ey-160+(sx*26)); c.drawPath(b,P(H("#1B1246"),Style=skia.Paint.kStroke_Style,StrokeWidth=30,StrokeCap=skia.Paint.kRound_Cap))
m=skia.Rect.MakeXYWH(cx-92,cy+92,184,212); c.drawOval(m.makeOutset(16,16),P(H("#1B1246"))); c.drawOval(m,P(H("#7A1230"))); c.save(); c.clipPath(skia.Path().addOval(m),doAntiAlias=True); c.drawOval(skia.Rect.MakeXYWH(cx-78,cy+220,156,130),P(H("#FF6B7F"))); c.restore()
s.makeImageSnapshot().save(sys.argv[1],skia.kPNG)
