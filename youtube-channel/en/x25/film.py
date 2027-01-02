"""Fourteen physics puzzles that look like magic: the fourth long 3D ladder. p00 is the opening, p15 the end; p01 to p14 are the Shorts again, wide, with a clock and a few more answers."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wall import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S190,S196,S187,S193,S195,S198,S188,S197,S192,S194,S199,S200,S189,S201=[short(n) for n in("s190","s196","s187","s193","s195","s198","s188","s197","s192","s194","s199","s200","s189","s201")]
More.OF=14; RD="#FF3B4E"
class P01(More,S190): SRC="s190"; NR=1; LEVEL="EASY"
class P02(More,S196): SRC="s196"; NR=2; LEVEL="EASY"
class P03(More,S187): SRC="s187"; NR=3; LEVEL="EASY"
class P04(More,S193): SRC="s193"; NR=4; LEVEL="EASY"
class P05(More,S195): SRC="s195"; NR=5; LEVEL="MEDIUM"
class P06(More,S198):
    SRC="s198"; NR=6; LEVEL="MEDIUM"
    def title(s,c,L,*a,**k): super().title(c,[q.replace("10 lb","10~lb") for q in L],*a,**k)
class P07(More,S188): SRC="s188"; NR=7; LEVEL="MEDIUM"
class P08(More,S197): SRC="s197"; NR=8; LEVEL="MEDIUM"
class P09(More,S192):
    SRC="s192"; NR=9; LEVEL="HARD"; HOLD={**S192.HOLD,"x":1.2}; BEATS={**S192.BEATS,"upper":("x","And the upper"),"pull2":("x","Pull that"),"too":("x","and the bike")}
    def draw(s,c,t): s.endat(c,t,s.pull2-.1); s.bigt(c,t,["Pull it *back* ..."],s.pull2-.02,s.too-.12,z=120); s.bigt(c,t,["*Backward*, too!"],s.too-.05,z=130)
    def sounds(s): return super().sounds()+[(s.pull2,"wood",480.,.5,-.2)]+[(s.pull2+.10+.11*j,"tick",1500.+40*(j%3),.20,-.2) for j in range(13)]+[(s.too+.1,"bell",note(9),.35,0.)]
class P10(More,S194):
    SRC="s194"; NR=10; LEVEL="HARD"; HOLD={**S194.HOLD,"x":2.0}; BEATS={**S194.BEATS,"few":("x","And with"),"more":("x","And with"),"enough":("x","the mouse"),"cars":("x","a hundred")}
    def icon(s,c,x,y,k,col):
        """a little car"""
        c.save(); c.translate(x,y); c.scale(k,k); p=skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-26,-9,52,15),6,6)); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-14,-20,29,16),7,7)); c.drawPath(p,P(col)); rr(c,-10,-17,9,8,2,"#BDEBFF"); rr(c,2,-17,9,8,2,"#BDEBFF"); [(c.drawCircle(q,7,6.2,P("#1B2233")),c.drawCircle(q,7,2.4,P("#DDE4EE"))) for q in(-15,15)]; c.restore()
    def draw(s,c,t):
        if t<s.few-.28: return super().draw(c,t)
        T_=[s.few+.45,s.few+1.0,s.few+1.55]; N=(5,23,111); i=sum(t>=q for q in T_); g=pop(t,s.few-.1,.3)
        s.bigt(c,t,["3 *more* turns ..."],s.few,s.enough-.05,z=112); s.bigt(c,t,["The mouse holds","*111 cars!*"],s.enough,z=112)
        x0,y0=s.an("car"); x1,y1=s.an("beam"); W,H=580,500; X,Y=x0-W/2,y1+150; c.save(); c.translate(X+W/2,Y+H/2); c.scale(max(.01,g),max(.01,g)); c.translate(-X-W/2,-Y-H/2); rr(c,X,Y,W,H,44,"#0B142B",.90)
        text(c,("7 turns: 1 car","8 turns: 5 cars","9 turns: 23 cars","10 turns: 111 cars")[i],X+W/2,Y+70,50,YEL,1,800,"c",out=10); C=("#F2404F","#FFC21F","#37A6FF","#5BE38B","#FF8A1F","#C77DFF")
        for j in range(111):
            q=0 if j<1 else T_[0]+.06*(j-1) if j<5 else T_[1]+.4*(j-5)/18 if j<23 else T_[2]+.7*(j-23)/88; k=pop(t,q,.16) if j else 1.
            if k>0: s.icon(c,X+42+(j%12)*45.1,Y+112+(j//12)*40,k*.74,C[(j*5+j//12)%6])
        c.restore()
    def __init__(s,d): super().__init__(d); s.UI+=[(s.few-.28,"whoosh")]
    def sounds(s): return super().sounds()+[(s.few+q,"mar",note(4+2*i),.45,.3) for i,q in enumerate((.45,1.0,1.55))]+[(s.few+.40+.55*i,"wood",300.+30*i,.5,.0) for i in range(3)]+[(s.few+1.6+.035*j,"tick",1700.+50*(j%5),.16,.3) for j in range(20)]+[(s.cars,"bell",note(11),.35,0.)]
class P11(More,S199):
    SRC="s199"; NR=11; LEVEL="HARD"; HOLD={**S199.HOLD,"x":1.9}; BEATS={**S199.BEATS,"even":("x","So when"),"mph":("x","two hundred"),"little":("x","that little"),"wrong":("x","backward at"),"twl":("x","at twelve")}
    def draw(s,c,t):
        s.endat(c,t,s.even-.2); s.bigt(c,t,["Train forward:","*200 mph*"],s.mph,s.little-.1,z=116); s.bigt(c,t,["Edge backward:","*12 mph!*"],s.little,z=116)
        if t>s.even-.28: x,y=s.an("b1"); s.tagp(c,"12 mph",x-20,y+104,60,"#FF8A96",pop(t,s.twl-.05,.25))
    def sounds(s): return super().sounds()+[(s.twl,"bell",note(11),.35,0.)]
class P12(More,S200): SRC="s200"; NR=12; LEVEL="EXTREME"
class P13(More,S189): SRC="s189"; NR=13; LEVEL="EXTREME"
class P14(More,S201):
    SRC="s201"; NR=14; LEVEL="IMPOSSIBLE"; HOLD={**S201.HOLD,"x":2.0}; BEATS={**S201.BEATS,"north":("x","So even"),"today":("x","Today"),"pol":("x","Polaris"),"twelve":("x","In twelve"),"vega":("x","Vega")}
    def draw(s,c,t):
        s.endat(c,t,s.north-.15); s.bigt(c,t,["Even the *North Star*","changes!"],s.north,s.today-.1,z=108); s.bigt(c,t,["Today:","*Polaris*"],s.today,s.twelve-.1,z=120); s.bigt(c,t,["In 12,000 years:","*Vega!*"],s.twelve,z=120)
        if t>s.north-.2:
            for k,a,b in(("pol",s.pol-.05,"Polaris"),("veg",s.vega-.05,"Vega")): x,y=s.an(k); s.tagp(c,b,x+(150 if k=="pol" else -120),y-8,62,YEL if k=="veg" else "#FFFFFF",pop(t,a,.25))
    def sounds(s): return super().sounds()+[(s.north,"mar",note(7),.4,0.),(s.pol,"bell",note(9),.35,.2)]+[(s.twelve+.16*i,"mar",note(3+i),.25,.3-.08*i) for i in range(int((s.vega-s.twelve)/.16))]+[(s.vega,"bell",note(12),.4,-.2)]
ASKED=dict(p01=2.,p02=9.,p03=.5,p04=4.,p05=5.,p06=5.,p07=11.,p08=4.,p09=5.,p10=5.,p11=4.,p12=5.,p13=5.,p14=5.5)
SOLVED=dict(p01=12.5,p02=12.5,p03=11.5,p04=12.,p05=12.5,p06=14.,p07=14.,p08=12.2,p09=12.5,p10=22.5,p11=12.,p12=30.,p13=13.,p14=15.)
Wall.COLS=5; Wall.GRID=(60,262,344,194,20,28); Wall.DIR=D
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(mouse=("q","A mouse"),car=("q","holds a car"),boat=("q","A one-ton"),buck=("q","floats on"),wheel=("q","And a wheel"),fall=("q","doesn't fall"),twelve=("a","Fourteen"),easy=("a","from easy"),insane=("a","impossible"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]; a=s._p["p10"]; b=s._p["p12"]; d=s._p["p14"]
        if t<s.boat-.05: s.full(c,"p10",a.seven2+.25+t); s.left(c); s.title(c,["A *mouse*","holds a *car?*"],200,112,e(t,.10,.2)*(1-sm(t,s.boat-.2,.12)))
        elif t<s.wheel-.05: s.full(c,"p12",b.ton-.72+(t-s.boat)*.9); s.left(c); s.title(c,["A *1-ton boat* on","*one bucket?*"],200,112,e(t,s.boat,.2)*(1-sm(t,s.wheel-.2,.12)))
        elif t<s.twelve-.05: s.full(c,"p14",d.go+.15+(t-s.wheel)*1.1); s.left(c); s.title(c,["A wheel that","*doesn't fall?*"],200,112,e(t,s.wheel,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.twelve+.05+(s.insane+.25-s.twelve)*i/13,.3)) for i in range(14)]; s.top(c,t,[("*14* physics puzzles",s.twelve,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(s.twelve+.05+(s.insane+.25-s.twelve)*i/13,"mar",note(4+i),.34,-.5+.25*(i%5)) for i in range(14)]+[(s.car+.1,"bell",note(9),.35,0),(s.buck+.1,"bell",note(11),.35,0),(s.fall+.1,"bell",note(13),.35,0),(s.how+.05,"bell",note(12),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.boat-.12,"whoosh"),(s.wheel-.12,"whoosh"),(s.twelve-.15,"whoosh")]
class P15(Wall):
    HOLD={"q":.15,"a":1.9}; BEATS=dict(allw=("q","and all of"),how=("q","How many"),write=("q","Write it"),home=("a","And if you"),try1=("a","try number"),outs=("a","But outside"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.home-.45,.5); b=s._p["p03"]
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/13,.3)) for i in range(14)]; s.top(c,t,[("*All of it* is just physics!",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.home-.45)])
        if z>0: s.zoom(c,2,b.go-1.2+max(0.,t-s.home+.45)*(.25 if t<s.outs else .25)+max(0.,t-s.outs)*.75,z)
        if z>=1: s.left(c); s.title(c,["Try number *3!*"],200,112,e(t,s.home,.3)*(1-sm(t,s.outs-.1,.12))); s.title(c,["But *outside*, please!"],200,112,e(t,s.outs,.2))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/13,"mar",note(4+i),.34,-.5+.25*(i%5)) for i in range(14)]+[(s.how,"bell",note(9),.35,0),(s.outs+.1,"bell",note(12),.4,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.home-.45,"whoosh"),(s.try1,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12,p13=P13,p14=P14,p15=P15); Wall.PARTS=PARTS
if __name__=="__main__": cli(__file__,PARTS,"x25")
