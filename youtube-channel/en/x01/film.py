"""Twelve cutting puzzles from easy to impossible: the long 3D video. Parts p01–p11 are the Shorts again, wide and with a clock; p00 intro, p12 circle into square, p13 end."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wide import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper()),m
(S69,m69),(S70,m70),(S71,_),(S72,_),(S75,_),(S76,_),(S78,_),(S79,_),(S80,_),(S84,_),(S85,_)=[short(n) for n in("s69","s70","s71","s72","s75","s76","s78","s79","s80","s84","s85")]
def placed(c,*a,**k): c.save(); c.translate(58+245-540*.6,Wide.Y0+78-240*.6); c.scale(.6,.6); text(c,*a,**k); c.restore()      # rows of numbers go into the left column
m69.text=m70.text=placed
class P01(Wide,S72):
    SRC="s72"; NR=1; LEVEL="EASY"; BEATS={**S72.BEATS,"fair":("w","So, here"),"ten":("x","With ten")}
    def draw(s,c,t):
        a=e(t,s.can,.25)*(1-sm(t,s.one-.15,.2)); s.title(c,["8 equal pieces with just","*3 straight cuts?*"],200,96,a)
        for ti,en,q in((s.one+.35,s.two+.25,"2 pieces"),(s.two+.35,s.side+.75,"4 pieces"),(s.side+.85,s.wait-.1,"8 pieces!")): g=pop(t,ti,.3)*(1-sm(t,en,.15)); s.title(c,[f"*{q}*"],250,130,min(1,g),max(.01,g))
        a=e(t,s.wait,.25)*(1-sm(t,s.fair-.1,.2)); s.title(c,["Only half got *cherries!*"],205,112,a)
        a=e(t,s.fair,.25)*(1-sm(t,s.cuts-.35,.2)); s.title(c,["*The fair way*"],250,120,a)
        for i,(q,ti) in enumerate((("1 cut: *2*",s.cuts+.2),("2 cuts: *4*",s.b4-.1),("3 cuts: *8*",s.b8-.1),("10 cuts: *1,024*",s.ten+.2))): a=e(t,ti,.25); s.lines(c,[q],s.Y0+i*104,84,a)
class P02(Wide,S75):
    SRC="s75"; NR=2; LEVEL="EASY"; ZOOM=2.3; BEATS={**S75.BEATS,"five":("x","And with five")}
    def tagp(s,c,s_,x,y,sz,*a):
        if y==430: x,y=130+(x-290)/250*170,724
        super().tagp(c,s_,x,y,sz,*a)
    def also(s,c,t): a=e(t,s.five,.25); s.lines(c,["5 cuts: *16 pieces*"],s.Y0+260,76,a)
class P03(Wide,S69):
    SRC="s69"; NR=3; LEVEL="EASY"; LOW=95
    def tagp(s,c,s_,x,y,sz,*a): super().tagp(c,s_,s.free(540,0)[0] if x==540 else x,y,sz,*a)
class P04(Wide,S78):
    SRC="s78"; NR=4; LEVEL="MEDIUM"
    def title(s,c,L,*a,**k): super().title(c,[L[0].split(":")[0]+":",L[0].split(":  ")[1]] if L[0][:6]=="Night " else L,*a,**k)
    def moon(s,c,x,y,r,on,z=1.): super().moon(c,92+(x-212)/100*68,s.Y0+250,r*.95,on,z)
class P05(Wide,S84): SRC="s84"; NR=5; LEVEL="MEDIUM"
class P06(Wide,S80):
    SRC="s80"; NR=6; LEVEL="MEDIUM"; SY=.018
    def tagp(s,c,s_,x,y,sz,*a): super().tagp(c,s_,s.an("pink")[0] if s_=="almost!" else x,y,sz,*a)
class P07(Wide,S70): SRC="s70"; NR=7; LEVEL="HARD"
class P08(Wide,S85): SRC="s85"; NR=8; LEVEL="HARD"; SY=.025
class P09(Wide,S79):
    SRC="s79"; NR=9; LEVEL="HARD"
    def tagp(s,c,s_,x,y,sz,*a):
        if y==1240: x,y=s.free(x,y)
        super().tagp(c,s_,x,y,sz,*a)
class P10(Wide,S71): SRC="s71"; NR=10; LEVEL="EXTREME"
class P11(Wide,S76):
    SRC="s76"; NR=11; LEVEL="EXTREME"
    def tagp(s,c,s_,x,y,sz,*a):
        if s_[:3]=="lap": x,y=s.an("bead"); y-=66
        super().tagp(c,s_,x,y,sz,*a)
class P12(Wide,Real):
    """round table into a square: with a saw it cannot work, as dust it can"""
    NR=12; LEVEL="IMPOSSIBLE"; ZOOM=2.0; HOLD={"a":.75,"w":1.0,"x":.7,"y":1.5}
    BEATS=dict(round=("q","the table is"),sq=("q","a perfect"),cuts=("a","Cut it"),put=("a","and put"),almost=("a","Almost"),easy=("a","a square would"),look=("a","But look"),bumpy=("a","bumpy"),more=("w","So, take"),n16=("w","Sixteen"),n32=("w","Thirty"),small=("w","The bumps"),never=("w","but they never"),cant=("w","And they can't"),curve=("w","Whenever"),rnd=("w","a round edge"),hollow=("w","the matching"),partner=("w","no partner"),y63=("w","In nineteen"),imp=("w","impossible"),
        tarski=("x","But Alfred"),anyp=("x","What if"),wild=("x","So wild"),years=("x","For sixty"),y90=("x","Then, in"),who=("x","Miklosh"),works=("x","It works"),slide=("x","You only"),turn=("x","You don't"),howmany=("y","How many"),zeros=("y","with fifty"),earth=("y","atoms in"),so=("y","So, circle"),imps=("y","Impossible"),poss=("y","Possible"))
    def draw(s,c,t):
        T=lambda L,y,z,a_,b_,g=0: s.title(c,L,y,z,(e(t,a_,.25) if not g else min(1,pop(t,a_,.35)))*(1-sm(t,b_,.18)),1. if not g else max(.01,pop(t,a_,.35)))
        T(["Round table,","*square table?*"],200,110,s.sq-.3,s.cuts-.4); T(["Almost a *rectangle!*"],200,104,s.almost,s.look-.1); T(["A *bumpy* edge!"],200,110,s.bumpy,s.more-.1,1); T(["*16* slices"],200,120,s.n16-.05,s.n32-.12); T(["*32* slices"],200,120,s.n32,s.small-.05); T(["The bumps *never* go away"],200,104,s.never,s.cant-.05)
        T(["Every cut makes *a pair*"],200,104,s.curve+.3,s.partner-.7); A=s.an; g=lambda t0,t1: pop(t,t0,.3)*(1-sm(t,t1,.2))
        s.tagp(c,"round",*A("lo"),76,YEL,g(s.rnd,s.partner-.7)); s.tagp(c,"hollow",*A("hi"),76,"#7FD4FA",g(s.hollow,s.partner-.7)); s.tagp(c,"no partner!",*A("tab"),84,RED,g(s.partner+.1,s.y63-.1),"#FFFFFF")
        T(["*1963:*","with a saw"],200,104,s.y63,s.tarski-.1); T(["*impossible!*"],345,118,s.imp-.05,s.tarski-.1,1)
        T(["*1925:*","Tarski asks"],200,104,s.tarski+.1,s.years-.1); T(["*Any* pieces?"],345,104,s.anyp,s.years-.1); T(["*65 years:*","nobody knows"],200,104,s.years,s.y90-.1); T(["*1990:*","Miklós Laczkovich"],200,104,s.y90,s.slide-.1); T(["*It works!*"],345,124,s.works-.05,s.slide-.1,1); T(["Only *slide,*","*no turning*"],200,110,s.slide,s.howmany-.1)
        a=max(e(t,s.anyp+1.2,.4)*(1-sm(t,s.works-.2,.2)),0)*.8; [text(c,q,58,980+i*42,34,"#DCE6FF",a,600,"l",out=6) for i,q in enumerate(("Only a picture: nobody can","draw the real pieces."))]
        T(["How many *pieces?*"],200,104,s.howmany,s.so-.1); a=1-sm(t,s.so-.1,.18)
        if t>s.zeros-.75 and a>0:      # a one and fifty zeros, written out
            n=int(max(0,min(50,(t-s.zeros+.35)/1.15*50))); w="1"+"0"*n; full="1"+"0"*50; y=s.Y0+330
            for r in range(5):
                z=full[max(0,r*12-9):r*12+3]; k=len(w[max(0,r*12-9):r*12+3]); G=[z[max(0,i-3):i] for i in range(len(z),0,-3)][::-1]; X=58; m=0
                for q in G:
                    v=q[:max(0,min(len(q),k-m))]; m+=len(q)
                    if v: text(c,v,X,y+r*76,66,YEL if r==0 and X==58 else "#FFFFFF",a,800,"l",out=9)
                    X+=tw("000",66)+22
        s.tagp(c,"atoms in the Earth",min(1590,A("glo")[0]),A("glo")[1]-30,60,"#FFFFFF",g(s.earth+.45,s.so-.1))
        for ti,q,ok,y in((s.imps,"with a saw",0,s.Y0+40),(s.poss,"with math",1,s.Y0+190)):
            a=pop(t,ti,.35)
            if a<=0: continue
            c.save(); c.translate(110,y+50); c.scale(a,a); c.drawCircle(0,0,50,P("#63D471" if ok else RED)); p=skia.Path(); 
            if ok: p.moveTo(-22,2); p.lineTo(-6,20); p.lineTo(24,-18)
            else: p.moveTo(-18,-18); p.lineTo(18,18); p.moveTo(18,-18); p.lineTo(-18,18)
            c.drawPath(p,P("#FFFFFF",1,13)); c.restore(); text(c,q,184,y+76,78,"#FFFFFF" if not ok else YEL,min(1,a),800,"l",out=11)
    def sounds(s):
        o=[(s.cuts+.13*i,"clack",1500.+150*i,.6,0) for i in range(4)]+[(s.put+.10*i,"mar",note(5+i),.34,-.5+.14*i) for i in range(8)]+[(s.n16-.15+.05*i,"mar",note(8+i%8),.22,-.5+.06*i) for i in range(16)]+[(s.n32-.15+.025*i,"mar",note(11+i%8),.16,-.5+.03*i) for i in range(32)]
        o+=[(s.curve+.45+.11*i,"clack",1700. if i%2 else 2100.,.5,-.3) for i in range(5)]+[(s.rnd,"mar",note(9),.4,-.3),(s.hollow,"mar",note(7),.4,-.3),(s.partner+.1,"thud",62.,.9,.3)]+[(s.y63+.9+.12*i,"clack",1300. if i%2 else 1700.,.5,.4) for i in range(int(max(0,(s.imp-s.y63-1.0)/.12)))]+[(s.imp-.02,"thud",55.,1.,.3)]
        o+=[(s.works-1.7+.055*i,"mar",note(4+i%12),.15,-.6+.04*i) for i in range(30)]+[(s.works+.12*i,"bell",note(9+2*i),.34,0) for i in range(4)]+[(s.slide+.12+.09*i,"mar",note(6+i%8),.2,.5-.05*i) for i in range(16)]+[(s.zeros-.35+.046*i,"mar",note(12+i%5),.13,-.6) for i in range(25)]+[(s.earth+.3,"bell",note(6),.4,.5),(s.imps,"thud",60.,.8,0),(s.poss,"bell",note(11),.4,0),(s.poss+.12,"bell",note(14),.4,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.put-.05,"whoosh"),(s.cant-.05,"whoosh"),(s.anyp-.1,"whoosh"),(s.works-1.7,"whoosh"),(s.works-.02,"ding"),(s.slide+.1,"whoosh"),(s.turn+.05,"whoosh"),(s.earth+.2,"whoosh")]
ASKED=dict(p01=3.,p02=4.5,p03=6.8,p04=3.,p05=4.,p06=8.,p07=4.,p08=3.,p09=4.,p10=3.,p11=3.5,p12=3.); SOLVED=dict(p01=15.8,p02=22.5,p03=20.5,p04=28.,p05=24.,p06=32.6,p07=24.5,p08=26.,p09=17.5,p10=23.5,p11=24.,p12=65.3)
class Wall(Wide,Real):
    """intro and end: pictures of the other parts, alone or as a wall of twelve"""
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
        col=LV[PARTS[k].LEVEL]; c.save(); c.translate(x,y); c.scale(g,g); b=skia.Rect.MakeXYWH(-w/2,-h/2,w,h); z=skia.RRect.MakeRectXY(b,22,22); c.save(); c.clipRRect(z,True); c.drawImageRect(s._s[q],b,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None); c.restore(); c.drawRRect(z,P(col,1,9)); rr(c,-w/2-6,-h/2-6,84 if i>8 else 66,62,20,col); text(c,str(i+1),-w/2+(36 if i>8 else 27),-h/2+42,46,"#10182E",1,800,"c")
        if ok>0: c.translate(w/2-34,h/2-34); c.scale(ok,ok); c.drawCircle(0,0,40,P("#0B142B",.5)); c.drawCircle(0,0,36,P("#63D471")); p=skia.Path(); p.moveTo(-16,1); p.lineTo(-4,14); p.lineTo(18,-13); c.drawPath(p,P("#FFFFFF",1,10))
        c.restore()
    def back(s,c): p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,520),1200,[C4("#26407F",1),C4("#0B142B",1)])); c.drawPaint(p)
    def top(s,c,t,L):
        for q,a,b in L: g=pop(t,a,.35)*(1-sm(t,b,.18)); g>0 and (c.save(),c.translate(960,126),c.scale(g,g),s.center(c,q),c.restore())
    def center(s,c,q,f=104):
        A=[(p,j%2) for j,p in enumerate(q.split("*")) if p]; X=-sum(tw(p,f) for p,_ in A)/2
        for p,h in A: text(c,p,X,28,f,YEL if h else "#FFFFFF",1,800,"l",out=12); X+=tw(p,f)
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(bagel=("q","One cut"),rings=("q","two linked"),paper=("q","turns this paper",-.45),star=("q","a perfect"),last=("q","And the last"),open_=("q","open for"),twelve=("a","Twelve"),easy=("a","from easy"),imp=("a","to impossible"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]
        if t<s.paper: u=t/s.paper; s.full(c,"p11",15.6+u*6.6); s.left(c); s.title(c,["*1 cut:*","2 linked rings"],200,120,e(t,.10,.2)*(1-sm(t,s.paper-.15,.12)))
        elif t<s.last: u=(t-s.paper)/(s.last-s.paper); s.full(c,"p08",float(np.interp(u,(0,.34,.48,.80,1),(15.1,16.6,18.2,19.9,20.5)))); s.left(c); s.title(c,["*1 cut:*","a perfect star"],200,120,e(t,s.paper+.05,.2)*(1-sm(t,s.last-.15,.12)))
        elif t<s.twelve-.05: s.full(c,"p12",57.4+(t-s.last)*1.15); s.left(c); s.title(c,["Open for","*65 years!*"],200,120,e(t,s.last+.05,.2))
        else:
            s.back(c); [s.tile(c,i,ASKED,pop(t,s.twelve+.05+(s.imp+.25-s.twelve)*i/11,.3)) for i in range(12)]; s.top(c,t,[("*12* cutting puzzles",s.twelve,s.how-.1),("How many can you *solve?*",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(s.twelve+.05+(s.imp+.25-s.twelve)*i/11,"mar",note(5+i),.34,-.5+.33*(i%4)) for i in range(12)]+[(s.rings,"bell",note(9),.35,0),(s.star,"bell",note(11),.35,0),(s.open_,"thud",58.,.9,0),(s.how+.05,"bell",note(12),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.paper-.12,"whoosh"),(s.last-.12,"whoosh"),(s.twelve-.15,"whoosh")]
class P13(Wall):
    HOLD={"q":.15,"a":1.7}; BEATS=dict(crumb=("q","and not a"),how=("q","How many"),write=("q","Write it"),home=("a","And if you"),bagel=("a","start with"))
    def frame(s,c,t):
        s._T=[]
        z=sm(t,s.bagel-.55,.5)
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/11,.3)) for i in range(12)]; s.top(c,t,[("*12* puzzles, no crumb left",.05,s.how-.1),("How many did *you* solve?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.bagel-.55)])
        if z>0:      # tile 11 grows until it fills the picture
            w,h=436,245; x,y=52+2*(w+24),212+2*(h+26); im,r=s.still("p11",22.2+(t-s.bagel)*.9,0); a=1-z; q=skia.Rect.MakeLTRB(x*a,y*a,(x+w)*a+1920*z,(y+h)*a+1080*z); W,H=r.width(),r.height(); r=skia.Rect.MakeLTRB(W*.14*a,H*.07*a,W,H*(.93*a+z)); c.drawImageRect(im,r,q,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None)
            if z>=1: s.left(c); s.title(c,["Try it at home:","*1 bagel,*","*1 cut*"],200,120,e(t,s.bagel,.3))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/11,"mar",note(5+i),.34,-.5+.33*(i%4)) for i in range(12)]+[(s.how,"bell",note(9),.35,0),(s.bagel,"bell",note(12),.4,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.bagel-.55,"whoosh"),(s.bagel+.6,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12,p13=P13)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="times":
        z=0
        for k,P_ in PARTS.items(): p=P_(f"{D}/{k}"); print(k,p.NR,p.LEVEL,round(p.total,1),"starts",f"{int(z)//60}:{int(z)%60:02}",{q:round(v,1) for q,v in p.b.items() if q in("cd","go","total")}); z+=p.total
        print(round(z,1),"s")
    elif m=="part": [PARTS[k](f"{D}/{k}").part() for k in sys.argv[2:]]
    elif m=="join": join([P_(f"{D}/{k}") for k,P_ in PARTS.items()],D+"/x01.mp4")
    elif m=="look": P_=PARTS[sys.argv[2]](f"{D}/{sys.argv[2]}"); P_.strip(P_.out+"/test.png",[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]),int(sys.argv[5])); print(P_.out+"/test.png")
    else: k=sys.argv.pop(2); sys.argv[1]=m; PARTS[k](f"{D}/{k}").cli()
