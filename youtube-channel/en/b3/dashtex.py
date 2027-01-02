"""faces of a fuel gauge and a speedometer, and a memo with the pump sign: python3 dashtex.py → tex/dash_fuel.png, tex/dash_speed.png, tex/dash_memo.png"""
import skia,os,math; D=os.path.dirname(os.path.abspath(__file__)); C=lambda h,a=1.: skia.Color4f(int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
TF=skia.Typeface.MakeFromFile(os.path.dirname(os.environ["SC_FONT"])+"/pop/Poppins-ExtraBold.ttf"); P=lambda h,w=0,a=1.: skia.Paint(Color4f=C(h,a),AntiAlias=True,**(dict(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join) if w else {}))
def word(c,s,x,y,z,h): f=skia.Font(TF,z); f.setSubpixel(True); c.drawString(s,x-f.measureText(s)/2,y+z*.35,f,P(h))
def pump(c,x,y,k,h,bg):
    """the sign of a gas pump, its middle at x,y, about 200 k high"""
    c.save(); c.translate(x,y); c.scale(k,k); c.drawRoundRect(skia.Rect.MakeLTRB(-70,-96,38,92),14,14,P(h)); c.drawRoundRect(skia.Rect.MakeLTRB(-50,-74,18,-18),8,8,P(bg)); c.drawRoundRect(skia.Rect.MakeLTRB(-86,78,54,100),8,8,P(h)); p=skia.Path(); p.moveTo(36,0); p.lineTo(52,0); p.quadTo(68,0,68,18); p.lineTo(68,52); p.quadTo(68,72,82,72); p.quadTo(97,72,97,52); p.lineTo(97,-30); p.lineTo(66,-66); c.drawPath(p,P(h,13)); c.restore()
def face():
    s=skia.Surface(1024,1024); c=s.getCanvas(); c.clear(C("#0A1126")); q=skia.Paint(); q.setShader(skia.GradientShader.MakeRadial(skia.Point(512,430),560,[C("#22315F").toColor(),C("#0A1126").toColor()])); c.drawPaint(q); return s,c
def ticks(c,a0,a1,n,sub,r=452):
    for i in range(n*sub+1): a=math.radians(a0+(a1-a0)*i/(n*sub)); b=i%sub==0; L=74 if b else 38; c.drawLine(512+r*math.cos(a),512-r*math.sin(a),512+(r-L)*math.cos(a),512-(r-L)*math.sin(a),P("#FFFFFF",17 if b else 8))
os.makedirs(D+"/tex",exist_ok=True)
s,c=face(); c.drawArc(skia.Rect.MakeLTRB(60,60,964,964),-205,34,False,P("#FF4D5E",26)); ticks(c,205,-25,4,2); word(c,"E",250,640,150,"#FF6B78"); word(c,"F",774,640,150,"#FFFFFF"); word(c,"½",512,210,110,"#C9D6FF"); pump(c,512,790,1.05,"#FFFFFF","#121C3C"); s.makeImageSnapshot().save(D+"/tex/dash_fuel.png",skia.kPNG)
s,c=face(); ticks(c,225,-45,8,4)
for i in range(9): a=math.radians(225-270*i/8); word(c,str(20*i),512+318*math.cos(a),512-318*math.sin(a),82 if i<5 else 74,"#FFFFFF")
word(c,"mph",512,770,70,"#8FA6E6"); s.makeImageSnapshot().save(D+"/tex/dash_speed.png",skia.kPNG)
s=skia.Surface(900,1200); c=s.getCanvas(); c.clear(C("#FFFDF4")); word(c,"MEMO",450,130,150,"#22315F")
for i,w in enumerate((700,640,690)): c.drawRoundRect(skia.Rect.MakeXYWH(100,270+62*i,w,24),12,12,P("#B9C2D8"))
c.drawRoundRect(skia.Rect.MakeLTRB(100,480,800,940),30,30,P("#22315F",9)); pump(c,545,710,1.55,"#22315F","#FFFDF4")
for i,w in enumerate((690,560)): c.drawRoundRect(skia.Rect.MakeXYWH(100,1010+62*i,w,24),12,12,P("#B9C2D8"))
s.makeImageSnapshot().save(D+"/tex/dash_memo.png",skia.kPNG)
