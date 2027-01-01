"""Twelve physics puzzles from easy to 140 years unsolved: the second long 3D ladder. Parts p01 to p11 are the Shorts again, wide, with a clock and the full explanation; p12 the sprinkler that sucks (s177), p00 opening, p13 end."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wide import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S100=[short(n) for n in("s110","s102","s111","s103","s109","s116","s107","s114","s115","s129","s127","s177")]; S110,S102,S111,S103,S109,S116,S107,S114,S115,S129,S127,S177=S100; PNK="#FF6FA0"; LV["140 YEARS"]="#C77DFF"
class Low(Wide):
    """tags that stand at a fixed place at the bottom of the upright picture move to the same place of the wide one"""
    ROW=1000
    def tagp(s,c,s_,x,y,sz,*a):
        if y in(1385,1400): x=s.free(x,0)[0]; y=s.ROW
        super().tagp(c,s_,x,y,sz,*a)
class P01(Wide,S110): SRC="s110"; NR=1; LEVEL="EASY"; HOLD={**S110.HOLD,"w":.9}
class P02(Low,S102):
    SRC="s102"; NR=2; LEVEL="EASY"; BEATS={**S102.BEATS,"place":("x","that your finger")}
    def draw(s,c,t):
        super().draw(c,t); s.title(c,["How hard?"],185,112,e(t,s.how_,.25)*(1-sm(t,s.place-.1,.15))); g=pop(t,s.place,.3); s.title(c,["As if it were","*a finger of water!*"],185,112,min(1,g),max(.01,g)); t>s.place+.3 and s.arrow(c,s.an("wf")[0]+150,s.an("wf")[1]-90,s.an("wf")[0]+22,s.an("wf")[1]-12,YEL,e(t,s.place+.3,.25),16)
class P03(Wide,S111): SRC="s111"; NR=3; LEVEL="EASY"
class P04(Low,S103): SRC="s103"; NR=4; LEVEL="MEDIUM"; SLOWAT=(1500,620)
class P05(Low,S109):
    SRC="s109"; NR=5; LEVEL="MEDIUM"; ROW=1015
    def arrow(s,c,x0,y0,x1,y1,*a):
        if y0==y1==1300: x0,x1=s.free(x0,0)[0],s.free(x1,0)[0]; y0=y1=935
        super().arrow(c,x0,y0,x1,y1,*a)
class P06(Wide,S116):
    SRC="s116"; NR=6; LEVEL="MEDIUM"; HOLD={**S116.HOLD,"q":4.15}
    def board(s,c,t,L,*a,**k): c.save(); c.translate(134,470); super().board(c,t,L,*a,**k); c.restore()
class P07(Low,S107):
    SRC="s107"; NR=7; LEVEL="HARD"; BEATS={**S107.BEATS,"noch":("x","Then nothing")}
    def draw(s,c,t): super().draw(c,t); s.title(c,["A *wooden* anchor?"],185,112,e(t,s.wood_,.25)*(1-sm(t,s.noch-.1,.15))); g=pop(t,s.noch,.3); s.title(c,["It floats.","*No change* at all!"],185,112,min(1,g),max(.01,g))
    def sounds(s): return super().sounds()+[(s.wood_+.30,"wood",240.,.6,.3),(s.wood_+1.40,"soft",note(5),.5,.3),(s.noch,"bell",note(9),.3,0.)]
class P08(Wide,S114): SRC="s114"; NR=8; LEVEL="HARD"; HOLD={**S114.HOLD,"x":1.2}
class P09(Wide,S115): SRC="s115"; NR=9; LEVEL="HARD"
class P10(Wide,S129): SRC="s129"; NR=10; LEVEL="EXTREME"
class P11(Wide,S127):
    SRC="s127"; NR=11; LEVEL="EXTREME"; PANEL=(322,400,.62)
    def tagp(s,c,s_,x,y,sz,*a):
        x=s.free(540,0)[0] if x==540 else x
        if y>1000: x+=215; y=1000      # the lower end of the hole is close to the edge of the wide picture
        super().tagp(c,s_,x,y,sz,*a)
class P12(Wide,S177):
    """the whole story: Mach says no, Feynman's bottle bursts, everybody sees something else, and in 2024 it floats"""
    SRC="s177"; NR=12; LEVEL="140 YEARS"; THINK=5.; HOLD={"a":1.5,"w":4.4,"x":1.1,"y":2.0}
    BEATS=dict(spin_=("q","and that makes"),tank=("q","Now put"),suck=("q","and suck"),which=("q","Which way"),same=("q","The same"),other=("q","The other"),none_=("q","Or not"),mach=("a","In eighteen"),no_=("a","not at all"),feyn=("a","Around nineteen"),nothing=("a","Nothing"),harder=("a","So he pushed"),harder2=("a","And harder"),bang=("a","exploded",.10),
        others=("w","Others"),one_=("w","Some saw"),other_=("w","some the other"),nix=("w","and some saw"),float_=("w","Then, in"),floats=("w","let the"),turned=("w","And it turned"),other2=("w","The other way"),slow=("w","But fifty"),inside=("x","Look inside"),arms=("x","The water shoots"),dont=("x","But the two"),miss=("x","They just"),pushes=("x","And that pushes"),moon=("y","So, people"),expl=("y","before anybody"))
    def draw(s,c,t):
        A=s.an; T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Water shoots *out:*","it spins *this way*"],200,104,.5,s.tank-.1); T(["Now *suck* the","water *in*"],200,110,s.tank+.1,s.which-.1); T(["Which way does it *spin?*"],200,110,s.which,s.mach-.15)
        for k,w,b,col in(("aS","same way?",s.same,YEL),("aO","other way?",s.other,PNK),("no","not at all?",s.none_,"#FFFFFF")): x,y=A(k); g=pop(t,b,.25)*(1-sm(t,s.mach-.1,.15)); s.tagp(c,w,x,y+(66 if k!="no" else 0),56,col,g)
        T(["*1883:*","Ernst Mach"],200,110,s.mach,s.feyn-.1); T(["*\"Not at all!\"*"],345,112,s.no_-.05,s.feyn-.1,1)
        T(["*About 1940:*","young Richard Feynman"],200,104,s.feyn,s.bang-.05); T(["Nothing ..."],345,104,s.nothing-.05,s.harder-.1); T(["*Harder!*"],345,112,s.harder,s.harder2-.05,1); T(["*HARDER!*"],345,126,s.harder2,s.bang-.05,1); T(["*BANG!*"],200,190,s.bang,s.others-.15,1)
        T(["Everybody sees","something *different*"],200,104,s.others,s.float_-.1)
        for i,(w,b,col) in enumerate((("this way!",s.one_,YEL),("nothing",s.nix,"#FFFFFF"),("that way!",s.other_,PNK))): x,y=A(f"m{i}"); s.tagp(c,w,x,y-36,56,col,pop(t,b,.25)*(1-sm(t,s.float_-.1,.1)))
        T(["*2024:*","New York"],200,110,s.float_,s.turned-.1); T(["Let it *float!*"],345,110,s.floats,s.turned-.1,1); T(["*It turns!*"],200,128,s.turned,s.other2-.05,1); T(["*The other way!*"],200,120,s.other2,s.slow-.05,1); T(["*50 times* slower"],200,120,s.slow,s.inside-.1,1); s.speed(c,t,s.slow+1.45,s.inside-.1)
        T(["Look *inside*"],200,120,s.inside,s.dont-.1,1); T(["They don't meet","*head-on*"],200,110,s.dont,s.miss-.1); T(["They *miss*","each other"],200,116,s.miss,s.pushes-.1); T(["... and *push* it around!"],200,112,s.pushes,s.moon-.1); s.inner(c,t,s.arms-.4,s.moon)
        T(["*1969:*","on the Moon"],200,112,s.moon,s.total+1); T(["*2024:* the","garden sprinkler"],345,108,s.expl,s.total+1); s.speed(c,t,s.moon+.5,s.total+1)
    def sounds(s):
        r=np.random.default_rng(5); o=s.water_sounds(.35,s.tank-.1)+[(s.tank+.42,"thud",82.,.9,0.),(s.tank+.44,"clack",420.,.4,-.3)]+[(s.tank+.6+.07*i,"mar",note(3+i),.16,-.4+.06*i) for i in range(13)]+[(s.suck+.25*i,"wood",150.+12*(i%3),.2,.4) for i in range(int((s.mach-s.suck)/.25))]+[(s.same,"mar",note(9),.36,.4),(s.other,"mar",note(6),.36,-.4),(s.none_,"mar",note(7),.36,0.)]
        o+=[(s.no_,"thud",70.,.6,0.)]; t=s.feyn+.3
        while t<s.bang-.1: k=sm(t,s.harder-.1,1.5); o.append((t,"wood",170.+60*k,.30+.25*k,-.5)); t+=.72-.42*k      # the pump
        o+=s.water_sounds(s.feyn+.2,s.bang,.12)+[(s.bang,"thud",46.,1.,0.),(s.bang+.02,"thud",78.,.9,0.),(s.bang+.03,"clack",300.,.7,0.)]+[(s.bang+.02+.9*float(u)**2,"bell",float(1800*2**(u2*1.6)),.10*float(1-u*.7),float(p)) for u,u2,p in zip(r.random(46),r.random(46),r.uniform(-.8,.8,46))]
        o+=[(s.one_,"mar",note(9),.35,-.4),(s.other_,"mar",note(5),.35,.4),(s.nix,"mar",note(7),.35,0.),(s.floats,"soft",note(3),.5,0.)]+[(s.turned+.05+.10*i,"mar",note(13-i),.24,.3-.08*i) for i in range(7)]+[(s.slow+1.45,"bell",note(8),.25,0.)]
        o+=[(s.miss+.05*i,"mar",note(8+i),.20,-.4) for i in range(6)]+[(s.miss+.32+.05*i,"mar",note(8+i),.20,.4) for i in range(6)]+[(s.pushes,"soft",note(2),.6,0.),(s.moon+.9,"bell",note(11),.3,.4),(s.expl,"bell",note(7),.3,-.3)]; return o
    def __init__(s,d): Wide.__init__(s,d); s.UI=[u for u in s.UI if u[1]=="tick"]+[(s.tank-.05,"whoosh"),(s.feyn-.1,"whoosh"),(s.others-.1,"whoosh"),(s.float_-.1,"whoosh"),(s.turned,"ding"),(s.inside-.1,"whoosh"),(s.moon-.1,"whoosh")]
ASKED=dict(p01=3.,p02=4.,p03=5.,p04=3.,p05=4.,p06=4.,p07=4.,p08=5.,p09=6.,p10=3.5,p11=3.,p12=3.); SOLVED=dict(p01=15.,p02=16.,p03=18.,p04=16.,p05=18.,p06=26.,p07=18.,p08=18.,p09=20.,p10=16.,p11=20.,p12=60.)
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
    HOLD={"q":.05,"a":.55}; BEATS=dict(wrong_=("q","flies the wrong"),spring=("q","A spring"),hang=("q","hangs"),last=("q","And a garden"),open_=("q","a hundred"),twelve=("a","Twelve"),easy=("a","from easy"),imp=("a","to almost"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]; b=s._p["p05"]; d=s._p["p04"]; g=s._p["p12"]
        if t<s.spring-.05: s.full(c,"p05",b.go-.35+t); s.left(c); s.title(c,["A balloon goes","*the wrong way*"],200,112,e(t,.10,.2)*(1-sm(t,s.spring-.2,.12)))
        elif t<s.last-.05: u=(t-s.spring+.05)/(s.last-s.spring); s.full(c,"p04",d.go+.1+u*(d.arr+.1-d.go)); s.left(c); s.title(c,["A spring *hangs*","*in the air*"],200,112,e(t,s.spring,.2)*(1-sm(t,s.last-.2,.12)))
        elif t<s.twelve-.05: v=s.twelve-.05-s.last; k=(t-s.last+.05)/v; s.full(c,"p12",.6+(t-s.last) if k<.34 else g.feyn+.8+(t-s.last) if k<.62 else g.bang-.35+(k-.62)*v); s.left(c); s.title(c,["*140 years*","of trouble"],200,120,e(t,s.open_-.05,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.twelve+.05+(s.imp+.25-s.twelve)*i/11,.3)) for i in range(12)]; s.top(c,t,[("*12* physics puzzles",s.twelve,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(s.twelve+.05+(s.imp+.25-s.twelve)*i/11,"mar",note(5+i),.34,-.5+.33*(i%4)) for i in range(12)]+[(s.wrong_,"bell",note(9),.35,0),(s.hang,"bell",note(11),.35,0),(s.last+(s.twelve-.05-s.last)*.62+.30,"thud",52.,1.,0),(s.how+.05,"bell",note(12),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.spring-.12,"whoosh"),(s.last-.12,"whoosh"),(s.twelve-.15,"whoosh")]
class P13(Wall):
    HOLD={"q":.15,"a":1.9}; BEATS=dict(form=("q","and not a"),how=("q","How many"),write=("q","Write it"),home=("a","And if you"),ride=("a","take it"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.home-.45,.5); b=s._p["p05"]
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/11,.3)) for i in range(12)]; s.top(c,t,[("*12* puzzles, no formula",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.home-.45)])
        if z>0:      # tile 5 grows until it fills the picture
            w,h=436,245; x,y=52,212+(h+26); im,r=s.still("p05",b.go-.6+(t-s.home+.45)*.8,0); a=1-z; q=skia.Rect.MakeLTRB(x*a,y*a,(x+w)*a+1920*z,(y+h)*a+1080*z); W,H=r.width(),r.height(); r=skia.Rect.MakeLTRB(W*.14*a,H*.07*a,W,H*(.93*a+z)); c.drawImageRect(im,r,q,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None)
            if z>=1: s.left(c); s.title(c,["Try it:","*take a balloon*","*for a ride*"],200,112,e(t,s.home,.3))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/11,"mar",note(5+i),.34,-.5+.33*(i%4)) for i in range(12)]+[(s.how,"bell",note(9),.35,0),(s.home,"bell",note(12),.4,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.home-.45,"whoosh"),(s.ride,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12,p13=P13)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="times":
        z=0
        for k,P_ in PARTS.items(): p=P_(f"{D}/{k}"); print(k,p.NR,p.LEVEL,round(p.total,1),"starts",f"{int(z)//60}:{int(z)%60:02}",{q:round(v,1) for q,v in p.b.items() if q in("cd","go","total")}); z+=p.total
        print(round(z,1),"s")
    elif m=="part": [PARTS[k](f"{D}/{k}").part() for k in sys.argv[2:]]
    elif m=="join": join([P_(f"{D}/{k}") for k,P_ in PARTS.items()],D+"/x23.mp4")
    elif m=="look": P_=PARTS[sys.argv[2]](f"{D}/{sys.argv[2]}"); P_.strip(P_.out+"/test.png",[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]),int(sys.argv[5])); print(P_.out+"/test.png")
    else: k=sys.argv.pop(2); sys.argv[1]=m; PARTS[k](f"{D}/{k}").cli()
