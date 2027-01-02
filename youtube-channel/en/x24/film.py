"""Twelve puzzles that look impossible, with rings, ropes, paper and holes: the third long 3D ladder. p00 is the opening, p13 the end; p01 to p12 are the Shorts again, wide, with a clock and the answers to the questions the Shorts leave open."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wide import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S184,S106,S94,S88,S105,S104,S179,S178,S182,S87,S183,S180=[short(n) for n in("s184","s106","s94","s88","s105","s104","s179","s178","s182","s87","s183","s180")]
class More(Wide):
    """adds: answer(beats) – the part after the question that a Short leaves open"""
    def big(s,c,t,L,a,b=1e9,z=116,y=185): g=pop(t,a,.3)*(1-sm(t,b,.15)); s.title(c,L,y,z,min(1,g),max(.01,g))
class P01(More,S184):
    SRC="s184"; NR=1; LEVEL="EASY"; HOLD={**S184.HOLD,"w":1.2,"x":1.6}; BEATS={**S184.BEATS,"edge_":("w","The fourth"),"and_":("x","And how"),"pnt":("x","your pants"),"op3":("x","Three openings"),"two2":("x","two holes")}
    def draw(s,c,t):
        u=s.total; s.total=s.op3-.1-1e-6
        try: super().draw(c,t if t<s.op3-.1 else s.op3-.1)
        finally: s.total=u
        if s.edge_-.1<=t<s.and_-.2: s._T=[]; s.title(c,["The 4th opening","is the *outer edge*"],185,104,e(t,s.edge_-.05,.25)*(1-sm(t,s.and_-.35,.15))); s.arrow(c,1720,640,1530,640,YEL,e(t,s.edge_+.3,.25)*(1-sm(t,s.and_-.4,.1)),22)
        if t>=s.op3-.1: s._T=[]; s.big(c,t,["3 openings ..."],s.op3-.05,s.two2-.1); s.big(c,t,["*2 holes!*"],s.two2-.05,z=150)
    def sounds(s): return super().sounds()+[(s.op3+.14*i,"mar",note(4+i),.34,-.3+.3*i) for i in range(3)]+[(s.two2+.14*i,"bell",note(9+2*i),.3,-.2+.4*i) for i in range(2)]
class P02(More,S106):
    SRC="s106"; NR=2; LEVEL="EASY"; BEATS={**S106.BEATS,"c1":("x","one clip"),"c2":("x","the other one")}
    def draw(s,c,t):
        if t<s.try_-.1: return super().draw(c,t)
        s.big(c,t,["*Try it!*"],s.try_); s.title(c,["Clip 1 holds","the *front 2* layers"],345,92,e(t,s.c1,.25)*(1-sm(t,s.c2-.1,.12))); s.title(c,["Clip 2 holds","the *back 2* layers"],345,92,e(t,s.c2,.25))
class P03(More,S94):
    def elbow(s,c,x,y,g):
        """a pipe with a bend, made of two straight pieces that were cut along the wave"""
        if g<=0: return
        c.save(); c.translate(x,y); c.scale(g,g); rr(c,-180,-165,360,330,40,"#0B142B",.82); p=skia.Path(); p.moveTo(-150,62); p.lineTo(42,62); p.lineTo(42,-135)
        for w,col,d in((96,"#05080F",0),(84,"#7E93B8",0),(40,"#AFC0DC",-10),(14,"#E4ECFA",-20)): c.save(); c.translate(d,d); c.drawPath(p,skia.Paint(Color4f=C4(col,1),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kMiter_Join)); c.restore()
        c.drawLine(0,20,84,104,P("#FF6B5E",1,9)); c.restore()
    SRC="s94"; NR=3; LEVEL="EASY"; BEATS={**S94.BEATS,"pipe":("x","And metalworkers")}
    def draw(s,c,t):
        super().draw(c,t)
        if t>s.pipe-.02: s._T=[]; s.big(c,t,["Same curve: a *pipe*","around a *corner*"],s.pipe,z=104); s.elbow(c,1690,300,pop(t,s.pipe+1.0,.3))
        for i,k in enumerate(("line","zig","wave")):      # the choices, in a column at the right
            g=pop(t,s.edge_+.10+.22*i,.3)*(1-sm(t,s.wave_-.1,.2))
            if g<=0: continue
            c.save(); c.translate(1735,330+215*i); c.scale(g,g); rr(c,-135,-92,270,184,36,"#0B142B",.82); p=skia.Path(); p.moveTo(-95,0)
            if k=="line": p.lineTo(95,0)
            elif k=="zig": [p.lineTo(-95+190*(j+1)/6,(-42 if j%2==0 else 42)) for j in range(6)]
            else: [p.lineTo(-95+190*j/60,-42*math.sin(j/60*math.tau*2)) for j in range(1,61)]
            c.drawPath(p,P("#FFFFFF",1,13)); c.restore()
class P04(More,S88):
    SRC="s88"; NR=4; LEVEL="MEDIUM"; HOLD={**S88.HOLD,"x":1.9}; BEATS={**S88.BEATS,"blue":("x","into the blue")}
    def draw(s,c,t):
        if t<s.why-.3: return super().draw(c,t)
        s.big(c,t,["*Why?*"],s.why-.1,s.turn-.1,z=150); s.big(c,t,["Half a twist:","*red* turns into *blue*"],s.turn,s.so-.1,z=108); s.big(c,t,["Always *one long strip!*"],s.so,z=116)
    def sounds(s): return super().sounds()+[(s.why,"wood",300.,.6,0.)]+[(s.turn+.15+.12*i,"mar",note(2+i%8+i//8),.16,-.4+.8*((i*.12)%1)) for i in range(int((s.so+2.3-s.turn)/.12))]+[(s.so+2.3,"bell",note(11),.35,0.)]
class P05(More,S105):
    SRC="s105"; NR=5; LEVEL="MEDIUM"; BEATS={**S105.BEATS,"q1":("x","The quarter")}
    def draw(s,c,t):
        super().draw(c,t)
        if t<s.half-.05: return
        s._T=[]; s.big(c,t,["Half the edge:","*1.1 inches*"],s.half,s.q1-.05,z=108); s.big(c,t,["The quarter:","*less than 1!*"],s.q1,z=108)
        # the edge of the hole: one half straightens out, next to the quarter
        g=pop(t,s.half+.10,.3); K=330.; r=.705/2*K; L=1.107*K; u=sm(t,s.half+1.15,.9); c.save(); c.translate(1655,300); c.scale(max(.01,g),max(.01,g)); rr(c,-235,-215,470,480,40,"#0B142B",.84)
        c.drawCircle(0,-70,r,P("#7F8DB5",.55,7)); R_=r/max(1e-3,1-u); p=skia.Path(); S_=[L*(j/60-.5) for j in range(61)]; y0=-70+r+(95*u)
        for j,q in enumerate(S_): x,y=(R_*math.sin(q/R_),y0-R_*(1-math.cos(q/R_))) if u<.999 else (q,y0); (p.lineTo if j else p.moveTo)(x,y)
        c.drawPath(p,P(YEL,1,13)); k=pop(t,s.half+2.05,.25); s.tag_(c,"1.1 in",0,y0-34,46,YEL,k); h=pop(t,s.q1+.1,.25); w=.955*K
        if h>0: c.drawLine(-w/2*min(1,h),172,w/2*min(1,h),172,P("#FFFFFF",1,13)); s.tag_(c,"0.96 in",0,232,46,"#FFFFFF",h)
        c.restore()
    def tag_(s,c,w,x,y,f,col,g):
        if g>0: c.save(); c.translate(x,y); c.scale(g,g); text(c,w,0,f*.35-8,f,col,1,800,"c",out=8); c.restore()
    def sounds(s): return super().sounds()+[(s.half+1.15+.08*i,"soft",300.*2**(i/9),.18,.4) for i in range(11)]+[(s.half+2.05,"bell",note(8),.3,.4),(s.q1+.1,"mar",note(5),.35,.4)]
class P06(Wide,S104): SRC="s104"; NR=6; LEVEL="MEDIUM"
class P07(More,S179):
    SRC="s179"; NR=7; LEVEL="HARD"; BEATS={**S179.BEATS,"doit":("x","Make every"),"get":("x","and you get")}
    def __init__(s,d): super().__init__(d); s.QT=s.get-1.0; s.UI+=[(s.get-.37,"whoosh")]
    def draw(s,c,t):
        u=s.total; s.total=s.doit-1.1
        try: super().draw(c,t)
        finally: s.total=u
        s.big(c,t,["Every step:","*4 wide, 3 high*"],s.doit,s.get-.1,z=108); s.big(c,t,["*12 × 12!*"],s.get+.25,z=150); s.title(c,["Same area: 144"],345,92,e(t,s.get+1.3,.25))
        g=pop(t,s.get+.55,.25); s.tagp(c,"12",s.an("f12")[0],s.an("f12")[1]-36,60,YEL,g); s.tagp(c,"12",s.an("f12b")[0]-44,s.an("f12b")[1],60,YEL,g)
    def sounds(s): return super().sounds()+[(s.doit+.15+.23*i,"wood",330.+45*i,.34,-.2+.08*i) for i in range(5)]+[(s.get-.47,"clack",420.,.5,0.),(s.get+.40,"thud",80.,.9,0.),(s.get+.55,"bell",note(11),.35,0.)]
class P08(More,S178):
    SRC="s178"; NR=8; LEVEL="HARD"; HOLD={**S178.HOLD,"x":1.9}; BEATS={**S178.BEATS,"tell":("x","Then cut"),"val":("x","something for")}
    def draw(s,c,t):
        u=s.total; s.total=s.twist-1.3
        try: super().draw(c,t) if t<s.twist-.1 else None
        finally: s.total=u
        s.big(c,t,["*Twist* both rings:","one left, one right"],s.twist,s.tell-.1,z=108); s.big(c,t,["Cut them *again* ..."],s.tell,s.tell+1.25,z=112); s.big(c,t,["*2 linked hearts!*"],s.tell+1.35,z=130)
    def sounds(s): return super().sounds()+[(s.tell-.05+.10*i,"clack",850.+60*(i%3),.34,-.2+.03*i) for i in range(12)]+[(s.tell+1.24+.05*i,"soft",300.*2**(i/8),.24,0.) for i in range(8)]+[(s.tell+1.55,"bell",note(9),.35,-.3),(s.tell+1.70,"bell",note(11),.35,.3),(s.tell+1.85,"bell",note(13),.35,0.)]
class P09(More,S182):
    SRC="s182"; NR=9; LEVEL="HARD"; BEATS={**S182.BEATS,"four":("x","It even"),"brac":("x","Those rubber"),"cut1":("x","cut just one"),"just":("x","just one"),"apart":("x","falls apart")}
    def three(s,c,P_,y,z,g):
        for i,(p,col) in enumerate(P_): text(c,p.strip(),58,s.Y0+82+i*104,92,col,g,800,"l",out=12)
    def draw(s,c,t):
        if t<s.four-.3: return super().draw(c,t)
        s.big(c,t,["Works with *100 loops*,","too!"],s.four,s.brac-.1,z=112); s.big(c,t,["Rubber band *bracelet*"],s.brac,s.cut1-.1,z=112); s.big(c,t,["Cut *just 1* ..."],s.cut1,s.apart-.15,z=116); s.big(c,t,["*ALL 20* come apart!"],s.apart-.05,z=116)
    def sounds(s): b=s.just+.12; return super().sounds()+[(s.four+.5,"soft",240.,.5,0.),(b,"clack",1100.,.7,.4),(b+.02,"bell",1250.,.35,.4)]+[(b+.02+.045*d,"mar",note(3+(2*d)//3),.28,-.45*math.sin(d*.33)) for d in range(20)]+[(b+.75+.05*j,"soft",330.+35*(j%5),.20,-.5+.05*j) for j in range(20)]
class P10(Wide,S87): SRC="s87"; NR=10; LEVEL="EXTREME"
RGY=dict(r="#F0384A",b="#2F86FF",y="#FFC22E")
class P11(More,S183):
    SRC="s183"; NR=11; LEVEL="EXTREME"; BEATS={**S183.BEATS,"bec":("w","Because"),"wob":("w","without the blue"),"ar1":("w","around red"),"ar2":("w","back around red"),"noth":("w","nothing at"),"youc":("x","You can"),"ten_":("x","with ten"),"anyn":("x","any number")}
    def turn_(s,c,k,x,y,r,g=1.,a=1.,n=0):
        """one turn of the string: a letter for the nail, small = one way round, capital = the other way"""
        if g<=0 or a<=0: return
        c.save(); c.translate(x,y); c.scale(g,g); col=RGY[k.lower()]; c.drawCircle(0,0,r+9,P("#0B142B",.80*a)); c.drawCircle(0,0,r,P(col,a)); d=1 if k.islower() else -1; q=r*.56; p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-q,-q,q,q),-90-d*130,d*250); ink="#10182E" if k in "yY" else "#FFFFFF"; c.drawPath(p,P(ink,a,r*.17)); th=math.radians(-90+d*120); ex,ey=q*math.cos(th),q*math.sin(th); tx,ty=-math.sin(th)*d,math.cos(th)*d; w=r*.34; p=skia.Path(); p.moveTo(ex+tx*w*1.15,ey+ty*w*1.15); p.lineTo(ex+ty*w-tx*.2*w,ey-tx*w-ty*.2*w); p.lineTo(ex-ty*w-tx*.2*w,ey+tx*w-ty*.2*w); p.close(); c.drawPath(p,P(ink,a))
        if n: text(c,str(n),-r-20,-r+14,34,"#FFFFFF",a,800,"c",out=9)
        c.restore()
    def draw(s,c,t):
        if t<s.bec-.1: return super().draw(c,t)
        if t<s.x3-.1:
            s.big(c,t,["Without *blue*:"],s.bec,s.noth-.1,z=116); s.big(c,t,["*Nothing* left!"],s.noth,s.x3-.15,z=130); w=sm(t,s.wob+.35,.25); m=sm(t,s.noth-.05,.35)
            for i,k in enumerate("rbRB"):
                g=pop(t,s.bec-.05+.10*i,.3); x=770+i*215; red=k in"rR"; x=x+(0 if not red else (215 if i==0 else -215)*.5*sm(t,s.ar2+.45,.45)) if red else x; x=x if not red else x+((985-x)*m); j=.16*math.sin(math.pi*min(1,max(0,(t-(s.ar1 if i==0 else s.ar2))/.4))) if red else .35*math.sin(math.pi*min(1,max(0,(t-s.wob-.1)/.3))); s.turn_(c,k,x,600,92,g*(1+j)*(1-m if red else 1),1. if red else 1-w)
            u=(t-s.noth-.22)/.5
            if 0<u<1: [c.drawCircle(985+(60+150*u)*math.cos(i*math.tau/12),600+(60+150*u)*math.sin(i*math.tau/12),11*(1-u),P(YEL if i%2 else "#FFFFFF",1-u)) for i in range(12)]
            return
        u=s.total; s.total=s.youc-1.1
        try: super().draw(c,t)
        finally: s.total=u
        s.big(c,t,["*You can!*"],s.youc-.05,s.ten_-.05,z=140); s.big(c,t,["*10 turns!*"],s.ten_,s.anyn-.1,z=140); s.big(c,t,["Works with *any number* of nails!"],s.anyn,z=112)
        for i,k in enumerate("ryRYbyrYRB"): s.turn_(c,k,1640+155*(i%2),270+158*(i//2),60,pop(t,s.ten_-.15+.11*i,.25),1.,i+1)
    def sounds(s): return super().sounds()+[(s.bec-.05+.10*i,"mar",note(5+i),.34,-.3+.2*i) for i in range(4)]+[(s.wob+.15,"clack",420.,.5,.2),(s.ar1,"mar",note(5),.3,-.2),(s.ar2,"mar",note(7),.3,.2),(s.noth+.25,"bell",note(11),.35,0.)]+[(s.ten_-.15+.11*i,"mar",note(3+i),.32,.5) for i in range(10)]
class P12(More,S180):
    SRC="s180"; NR=12; LEVEL="IMPOSSIBLE"; HOLD={**S180.HOLD,"x":1.9}; BEATS={**S180.BEATS,"still":("x","Then it's"),"spot":("x","That one")}
    def draw(s,c,t):
        u=s.total; s.total=s.still-1.1
        try: super().draw(c,t) if t<s.spot-.1 else None
        finally: s.total=u
        s.big(c,t,["*Impossible!*"],s.still+.1,s.spot-.15,z=140); s.big(c,t,["*This one spot* makes all","the difference!"],s.spot,z=108)
        if t>s.spot-.1: x,y=s.an("joint"); g=pop(t,s.spot+.1,.25); s.arrow(c,x-10,y+210,x-4,y+60,YEL,min(1,g),16); s.tagp(c,"joined here!",x-10,y+250,58,YEL,g)
    def sounds(s): return super().sounds()+[(s.still+.1,"thud",70.,.8,0.),(s.spot+.1,"bell",note(11),.35,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.spot-.15,"whoosh")]
ASKED=dict(p01=.6,p02=3.9,p03=5.,p04=4.3,p05=6.,p06=4.5,p07=7.,p08=3.,p09=.5,p10=3.2,p11=.4,p12=3.)      # the picture of every question
SOLVED=dict(p01=26.5,p02=13.5,p03=14.,p04=21.8,p05=17.1,p06=17.,p07=31.6,p08=29.5,p09=29.7,p10=24.,p11=24.6,p12=20.3)
class Wall(Wide,Real):
    """opening and end: pictures of the other parts, alone or as a wall of twelve"""
    THINK=.1; NR=0
    def __init__(s,d): super().__init__(d); s.UI=[u for u in s.UI if u[1]!="tick"]; s._p={k:PARTS[k](f"{D}/{k}") for k in ASKED}; s._s={}; os.environ.get("STILLS") and [setattr(p,"pl",p.out+"/stills") for p in s._p.values()]
    def head(s,*a): pass
    def clock(s,*a): pass
    def still(s,k,t,crop=None):
        im=s._p[k].plate(t)[0]; w,h=im.width(),im.height(); return im,(skia.Rect.MakeXYWH(w*.14,h*.07,w*.86,h*.86) if crop else skia.Rect.MakeWH(w,h))
    def full(s,c,k,t): im,r=s.still(k,t); c.drawImageRect(im,r,skia.Rect.MakeWH(1920,1080),skia.SamplingOptions(skia.CubicResampler.Mitchell()),None)
    def tile(s,c,i,T,g,ok=0.):
        """tile i (0…11) at size g, ok: green mark"""
        if g<=0: return
        k=f"p{i+1:02}"; w,h=436,245; x,y=52+(i%4)*(w+24)+w/2,212+(i//4)*(h+26)+h/2; q=(k,T[k])
        if q not in s._s: im,r=s.still(k,T[k],1); f=surf(w*2,h*2); f.getCanvas().drawImageRect(im,r,skia.Rect.MakeWH(w*2,h*2),skia.SamplingOptions(skia.CubicResampler.Mitchell()),None); s._s[q]=f.makeImageSnapshot()
        col=LV.get(PARTS[k].LEVEL,"#C77DFF"); c.save(); c.translate(x,y); c.scale(g,g); b=skia.Rect.MakeXYWH(-w/2,-h/2,w,h); z=skia.RRect.MakeRectXY(b,22,22); c.save(); c.clipRRect(z,True); c.drawImageRect(s._s[q],b,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None); c.restore(); c.drawRRect(z,P(col,1,9)); rr(c,-w/2-6,-h/2-6,84 if i>8 else 66,62,20,col); text(c,str(i+1),-w/2+(36 if i>8 else 27),-h/2+42,46,"#10182E",1,800,"c")
        if ok>0: c.translate(w/2-34,h/2-34); c.scale(ok,ok); c.drawCircle(0,0,40,P("#0B142B",.5)); c.drawCircle(0,0,36,P("#63D471")); p=skia.Path(); p.moveTo(-16,1); p.lineTo(-4,14); p.lineTo(18,-13); c.drawPath(p,P("#FFFFFF",1,10))
        c.restore()
    def back(s,c): p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,520),1200,[C4("#26407F",1),C4("#0B142B",1)])); c.drawPaint(p)
    def top(s,c,t,L):
        for q,a,b in L: g=pop(t,a,.35)*(1-sm(t,b,.18)); g>0 and (c.save(),c.translate(960,126),c.scale(g,g),s.center(c,q),c.restore())
    def center(s,c,q,f=104):
        A=[(p,j%2) for j,p in enumerate(q.split("*")) if p]; X=-sum(tw(p,f) for p,_ in A)/2
        for p,h in A: text(c,p,X,28,f,YEL if h else "#FFFFFF",1,800,"l",out=12); X+=tw(p,f)
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(post=("q","A postcard"),jump=("q","jump through"),cube=("q","A cube"),thru=("q","goes through"),rings=("q","And two"),apart=("q","come apart"),nocut=("q","without"),twelve=("a","Twelve"),easy=("a","from easy"),insane=("a","insane"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]; a=s._p["p06"]; b=s._p["p10"]; d=s._p["p12"]
        if t<s.cube-.05: s.full(c,"p06",a.pull-.25+t*1.15); s.left(c); s.title(c,["Jump through","*a postcard?*"],200,112,e(t,.10,.2)*(1-sm(t,s.cube-.2,.12)))
        elif t<s.rings-.05: s.full(c,"p10",b.through+.10+(t-s.cube)*.9); s.left(c); s.title(c,["A cube through","*the same cube?*"],200,112,e(t,s.cube,.2)*(1-sm(t,s.rings-.2,.12)))
        elif t<s.twelve-.05: k=(t-s.rings+.05)/(s.twelve-s.rings); s.full(c,"p12",lerp_(d.f1-.3,d.free+.75,k)); s.left(c); s.title(c,["*Unlink* 2 rings,","*no cutting?*"],200,112,e(t,s.rings,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.twelve+.05+(s.insane+.25-s.twelve)*i/11,.3)) for i in range(12)]; s.top(c,t,[("*12* impossible puzzles?",s.twelve,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(s.twelve+.05+(s.insane+.25-s.twelve)*i/11,"mar",note(5+i),.34,-.5+.33*(i%4)) for i in range(12)]+[(s.jump+.1,"bell",note(9),.35,0),(s.thru+.1,"bell",note(11),.35,0),(s.apart+.2,"bell",note(13),.35,0),(s.how+.05,"bell",note(12),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.cube-.12,"whoosh"),(s.rings-.12,"whoosh"),(s.twelve-.15,"whoosh")]
class P13(Wall):
    HOLD={"q":.15,"a":1.9}; BEATS=dict(allw=("q","and all of"),how=("q","How many"),write=("q","Write it"),home=("a","And if you"),try1=("a","try it"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.home-.45,.5); b=s._p["p02"]
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/11,.3)) for i in range(12)]; s.top(c,t,[("*All 12* work!",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.home-.45)])
        if z>0:      # tile 2 grows until it fills the picture
            w,h=436,245; x,y=52+(w+24),212; im,r=s.still("p02",min(b.pull+1.9,b.pull-1.9+(t-s.home+.45)*1.0),0); a=1-z; q=skia.Rect.MakeLTRB(x*a,y*a,(x+w)*a+1920*z,(y+h)*a+1080*z); W,H=r.width(),r.height(); r=skia.Rect.MakeLTRB(W*.14*a,H*.07*a,W,H*(.93*a+z)); c.drawImageRect(im,r,q,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None)
            if z>=1: s.left(c); s.title(c,["Try it:","*1 dollar, 2 clips*"],200,112,e(t,s.home,.3))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/11,"mar",note(5+i),.34,-.5+.33*(i%4)) for i in range(12)]+[(s.how,"bell",note(9),.35,0),(s.home+1.5,"clack",900.,.5,0),(s.home+1.9,"bell",note(12),.4,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.home-.45,"whoosh"),(s.try1,"ding")]
def lerp_(a,b,k): return a+(b-a)*min(1,max(0,k))
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12,p13=P13)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="times":
        z=0
        for k,P_ in PARTS.items(): p=P_(f"{D}/{k}"); print(k,p.NR,p.LEVEL,round(p.total,1),"starts",f"{int(z)//60}:{int(z)%60:02}",{q:round(v,1) for q,v in p.b.items() if q in("cd","go","total")}); z+=p.total
        print(round(z,1),"s")
    elif m=="part": [PARTS[k](f"{D}/{k}").part() for k in sys.argv[2:]]
    elif m=="join": join([P_(f"{D}/{k}") for k,P_ in PARTS.items()],D+"/x24.mp4")
    elif m=="look": P_=PARTS[sys.argv[2]](f"{D}/{sys.argv[2]}"); P_.strip(P_.out+"/test.png",[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]),int(sys.argv[5])); print(P_.out+"/test.png")
    else: k=sys.argv.pop(2); sys.argv[1]=m; PARTS[k](f"{D}/{k}").cli()
