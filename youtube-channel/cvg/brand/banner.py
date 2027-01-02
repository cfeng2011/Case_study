"""Countries vs Gravity: the channel banner, 2560x1440; everything important is inside 1546x423 in the middle. python3 banner.py OUT.png [guides]"""
import sys,os,math,random,numpy as np,skia
B=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[B+"/../../en/b3",B+"/../../en/x09"]
import tiles as TL
W,Hh=2560,1440; s=skia.Surface(W,Hh); c=s.getCanvas(); H=lambda h,a=255: skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),a)
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,Hh/2),1500,[H("#FFC93C"),H("#FF8A1F"),H("#E93F1C")],[0,.5,1])))
R=random.Random(7); CX,CY=W/2,Hh/2; TX,TY=640,190       # half size of the room for the words
for i in range(70):                                       # streaks of the fall
    x=R.uniform(0,W); y=R.uniform(-100,Hh); l=R.uniform(90,260); c.drawLine(x,y,x,y+l,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(R.randint(40,110),255,255,255),Style=skia.Paint.kStroke_Style,StrokeWidth=R.uniform(5,11),StrokeCap=skia.Paint.kRound_Cap))
big="us br au ca ar mx id za fr jp it gb de es tr eg th ph vn ng ua pl se no fi gr kr bd dz cl pe co ke et tz mm my ie nz pt nl dk ch at ro hu cz is cu jm pa ec bo uy py gh ci cm mg zm bg".split()
P=[]; k=0
FIX=dict(br=(598,620),za=(600,826),it=(1962,640),au=(1958,826))      # inside the part that phones show
def free(x,y,r): return all(math.hypot(x-a,y-b)>(r+q)*.80 for a,b,q in P) and not(abs(x-CX)<TX+r*.55 and abs(y-CY-12)<TY+r*.75) and not any(math.hypot(x-a,y-b)<r+112 for a,b in FIX.values())
for code in big:
    try: T=TL.tile(code) if hasattr(TL,"tile") else None
    except Exception as e: print(code,repr(e)[:80]); continue
    A0=TL.Art(code,1.); size=R.uniform(165,225)*(1.25 if k<8 else 1.); kk=size/2/A0.R if hasattr(A0,"R") else .05
    if code in FIX: size=158.; kk=size/2/A0.R
    for _ in range(400):
        if code in FIX: (x,y),r=FIX[code],size*.52; break
        y=CY+R.choice((-1,1))*abs(R.gauss(0,150)) if k<26 else R.uniform(40,Hh-40); x=R.uniform(60,W-60); r=size*.52
        if free(x,y,r): break
    else: continue
    P.append((x,y,r)); k+=1; A=TL.Art(code,kk); a=R.uniform(-38,38); c.save(); c.translate(x,y+10); c.rotate(a); c.drawPath(A.path,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(80,60,10,0),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9))); c.restore()
    c.save(); c.translate(x,y); c.rotate(a); c.drawPath(A.path,skia.Paint(AntiAlias=True,Color=H("#1B1246"),Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeJoin=skia.Paint.kRound_Join)); A.draw(c,lw=3,turn=math.radians(a)); c.restore()
F=os.environ["S"]+"/fonts/pop/"; f=[x for x in os.listdir(F) if "ExtraBold" in x and "Italic" not in x] or [x for x in os.listdir(F) if "Bold" in x and "Italic" not in x]; tf=skia.Typeface.MakeFromFile(F+f[0])
def word(t,x,y,sz,col,st):
    fo=skia.Font(tf,sz); b=skia.TextBlob.MakeFromString(t,fo); w=fo.measureText(t); c.drawTextBlob(b,x-w/2,y,skia.Paint(AntiAlias=True,Color=H("#1B1246"),Style=skia.Paint.kStroke_Style,StrokeWidth=st,StrokeJoin=skia.Paint.kRound_Join)); c.drawTextBlob(b,x-w/2,y,skia.Paint(AntiAlias=True,Color=H(col))); return w
N_=open(B+"/../name.txt").read().split(); N_=N_ if len(N_)>1 else ["Countries","and","Gravity"]; w1=word(N_[0].upper(),CX,CY-18,196,"#FFFFFF",44); w2=word(" ".join(N_[1:-1])+" "+N_[-1].upper(),CX,CY+122,138,"#FFE14A",38); w3=word("195 countries. Real shapes. Real physics.",CX,CY+188,46,"#FFFFFF",20); print("widths",w1,w2,w3,"tiles",k)
if len(sys.argv)>2: g=skia.Paint(Color=skia.ColorRED,Style=skia.Paint.kStroke_Style,StrokeWidth=3); c.drawRect(skia.Rect.MakeXYWH(507,508.5,1546,423),g); c.drawRect(skia.Rect.MakeXYWH(0,508.5,2560,423),g)
s.makeImageSnapshot().save(sys.argv[1],skia.kPNG)
