"""thumbnail.png for x08: the red A rolls in, and every country with an A is scared; python3 thumb8.py [a|b] [OUT]"""
import sys,os; H8_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H8_); os.environ.setdefault("SC_FONT","")
from show8 import *
from show8 import _L
V_=sys.argv[1] if len(sys.argv)>1 else "a"; Z=2; W_,H_=1280,720; s=surf(W_*Z,H_*Z); c=s.getCanvas(); c.scale(Z,Z); rg=np.random.default_rng(5)
c.drawRect(skia.Rect.MakeWH(W_,H_),grad(0,0,W_,H_,(("#04102E",1,0),("#0E3A7A",1,.5),("#4B1E8E",1,1))))
for x,y,r,k,a in((300,360,620,"#FF4A52",.50),(1000,200,560,"#3BB6FF",.40),(1100,680,420,"#C23BFF",.35)): c.drawRect(skia.Rect.MakeWH(W_,H_),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.35,.5),(k,0,1)))))
[c.drawCircle(float(rg.uniform(0,W_)),float(rg.uniform(0,H_)),float(rg.uniform(.8,2.4)),P("#FFFFFF",float(rg.uniform(.3,.9)))) for _ in range(150)]
def pball(k,x,y,r,look,roll=0.,say=.9,brow=1.,big=1.34): i=IX[k]; c.drawCircle(x,y,r*1.16,skia.Paint(AntiAlias=True,Shader=rad(x,y,r*1.16,(("#9FD4FF",.0,0),("#9FD4FF",.55,.84),("#9FD4FF",0,1))))); flag(c,flagim(i),x,y,r,roll,0,.16,1.12); face(c,x,y,r,look,-1.,0.,big,brow,say,roll=roll)
def drops(x,y,r,n=3,a0=-2.5):
    for i in range(n): a=a0+i*.40; X,Y=x+math.cos(a)*r*1.25,y+math.sin(a)*r*1.25; z=r*.15; c.drawPath(skia.Path().moveTo(X,Y-z*1.7).quadTo(X+z*1.15,Y,X,Y+z*.85).quadTo(X-z*1.15,Y,X,Y-z*1.7).close(),P("#BFEFFF",.95))
def t2(a,x,y,f,col,o=20,al="l"): text(c,a,x,y,f,col,1,900,al,out=o)
def nm(k,x,y,f):
    """the name, every A red, with an outline"""
    u=UP[IX[k]]; L,w=glyphs(u); F=font(f,900); q=P(INK,1,f*.17); q.setStrokeJoin(skia.Paint.kRound_Join); [c.drawString(ch,x+lx*f,y,F,q) for ch,lx,m in L]; [c.drawString(ch,x+lx*f,y,F,P("#FF3B46" if pl(ch)=="A" else "#FFFFFF")) for ch,lx,m in L]; return w*f
BXx,BYy,R=252,372,244; M=turn(.10,-.06)
for i in range(13): u=(i/12-.5)*1.8; X,Y=BXx-R*math.sqrt(max(0,1-u*u))*.98,BYy+u*R; c.drawLine(X,Y,X-R*.8,Y-R*.10,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=8,Shader=skia.GradientShader.MakeLinear([(X,Y),(X-R*.8,Y-R*.1)],[C4("#FFFFFF",.75),C4("#FFFFFF",0)])))
c.drawCircle(BXx,BYy,R*1.13,skia.Paint(AntiAlias=True,Shader=rad(BXx,BYy,R*1.13,(("#FF8A8A",.9,0),("#FF8A8A",.75,.88),("#FF8A8A",0,1)))))
q=surf(1024,1024); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.drawCircle(512,512,440,P("#FFFFFF")); g.drawCircle(512,512,402,P(INK,.9,20)); text(g,"A",512,512+222,620,INK,1,900); im=q.makeImageSnapshot().withDefaultMipmaps(); lball(c,"A",-900,-900,10); b=skia.RuntimeShaderBuilder(_L["e"]); b.setChild("tex",im.makeShader(CL,CL,SP)); b.setUniform("c",skia.V2(BXx,BYy)); b.setUniform("R",float(R)); [b.setUniform(f"a{i}",skia.V3(*[float(v) for v in M[i]])) for i in range(3)]; b.setUniform("ts",skia.V2(1024.,1024.)); b.setUniform("w",float(px(c))); b.setUniform("col",skia.V3(1.,.16,.20)); b.setUniform("ex",1.05); c.drawCircle(BXx,BYy,R*1.02,skia.Paint(Shader=b.makeShader(),AntiAlias=True))
if V_=="a":
    for j,k in enumerate(("in","fr","ca")): y=92+152*j; pball(k,596,y,64,(-.9,.1),roll=(-.10,.12,-.06)[j]); drops(596,y,64,2,-.9); nm(k,684,y+44,120)
    c.save(); c.translate(560,690); c.rotate(-4); t2("GONE!",0,0,200,"#FFD23F",26); c.restore()
else:
    for k,x,y,r in(("us",700,420,104),("in",900,330,80),("fr",900,520,72),("cn",1060,420,84),("br",1210,520,62),("ca",1210,330,66)): pball(k,x,y,r,(-.9,.1),roll=.15*math.sin(x)); drops(x,y,r,3,-1.3)
    t2("HAS AN A?",520,150,140,"#FFFFFF",24); c.save(); c.translate(600,690); c.rotate(-3); t2("GONE!",0,0,160,"#FFD23F",24); c.restore()
o=surf(W_,H_); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W_,H_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); f=sys.argv[2] if len(sys.argv)>2 else H8_+"/thumbnail.png"; o.makeImageSnapshot().save(f,skia.kPNG); print(f,os.path.getsize(f)//1024,"KB")
