"""Fourteen kitchen puzzles: the fifth long 3D ladder. p00 is the opening, p15 the end; p01 to p14 are the Shorts again, wide, with a clock and a few more answers."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wall import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S213,S211,S214,S209,S86,S215,S219,S90,S216,S206,S210,S207,S93,S203=[short(n) for n in("s213","s211","s214","s209","s86","s215","s219","s90","s216","s206","s210","s207","s93","s203")]
More.OF=14; RD="#FF3B4E"
class P01(More,S213):
    SRC="s213"; NR=1; LEVEL="EASY"; HOLD={**S213.HOLD,"x":1.4}; BEATS={**S213.BEATS,"ts":("x","Twenty-six"),"every":("x","Every size")}
    def draw(s,c,t):
        if t<s.ts-.1: return super().draw(c,t)
        s.calm(c,t,left_=1e9); s.bigt(c,t,["Every size","*loses 1!*"],s.every-.05,z=116); x,y=s.an("cor"); s.tagp(c,"26",x,y,112,YEL,pop(t,s.ts,.3))
    def sounds(s): return super().sounds()+[(s.ts,"bell",note(12),.35,0)]
class P02(More,S211): SRC="s211"; NR=2; LEVEL="EASY"
class P03(More,S214):
    SRC="s214"; NR=3; LEVEL="EASY"; ZOOM=1.62; SY=-.02; SX=-.095; HOLD={**S214.HOLD,"x":1.5}; BEATS={**S214.BEATS,"steak":("x","And that's"),"pan":("x","metal pan")}
    def draw(s,c,t):
        if t<s.steak-.1: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["Thaw your steak","on *metal!*"],s.steak,z=116)
    def sounds(s): return super().sounds()+[(s.pan,"bell",note(11),.35,0)]
class P04(More,S209):
    SRC="s209"; NR=4; LEVEL="EASY"; HOLD={**S209.HOLD,"x":1.5}; BEATS={**S209.BEATS,"came":("x","It came"),"cousin":("x","a cousin")}
    def tagp(s,c,s_,x,y,sz,*a):
        if s_ in("MON","TUE","WED","THU","FRI"): x,y=s.upr(x,y)
        super().tagp(c,s_,x,y,sz,*a)
    def markp(s,c,ok,x,y,*a): super().markp(c,ok,*((490,308) if (x,y)==(905,222) else (x,y)),*a)
    def draw(s,c,t):
        if t<s.came-.1: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["By a cousin of","*Charles Darwin*"],s.came,z=112)
    def sounds(s): return super().sounds()+[(s.cousin+.3,"bell",note(11),.3,0)]
class P05(More,S86):
    SRC="s86"; NR=5; LEVEL="MEDIUM"; HOLD={**S86.HOLD,"x":1.5}; BEATS={**S86.BEATS,"rem":("x","So remember"),"one18":("x","one eighteen"),"two12":("x","is more than")}
    def draw(s,c,t):
        if t<s.rem-.1: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["1~x~18~inch *beats* 2~x~12~inch"],s.one18-.05,z=112)
    def sounds(s): return super().sounds()+[(s.one18,"mar",note(7),.4,0),(s.two12+.3,"bell",note(11),.35,0)]
class P06(More,S215):
    SRC="s215"; NR=6; LEVEL="MEDIUM"; HOLD={**S215.HOLD,"x":1.5}; BEATS={**S215.BEATS,"say":("x","They say"),"old":("x","two and a half"),"toil":("x","And many")}
    def draw(s,c,t):
        if t<s.say-.1: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["Invented by","*Pythagoras?*"],s.say,s.toil-.1,z=116); s.bigt(c,t,["*Toilets* flush","the same way!"],s.toil,z=112)
    def sounds(s): return super().sounds()+[(s.old,"bell",note(9),.3,0),(s.toil+.4,"bell",note(12),.35,0)]
class P07(More,S219):
    SRC="s219"; NR=7; LEVEL="MEDIUM"; LEG=(885,745,420); HOLD={**S219.HOLD,"x":1.6}; BEATS={**S219.BEATS,"try_":("x","And if you"),"twist":("x","Twist it")}
    def draw(s,c,t):
        if t<s.try_-.05: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["You want exactly 2?"],s.try_+.1,s.twist-.1,z=108); s.bigt(c,t,["*Twist it* first!"],s.twist,z=124)
    def sounds(s): return super().sounds()+[(s.twist+.1,"bell",note(11),.35,0)]
class P08(More,S90): SRC="s90"; NR=8; LEVEL="MEDIUM"
class P09(More,S216): SRC="s216"; NR=9; LEVEL="HARD"; SX=-.095
class P10(More,S206): SRC="s206"; NR=10; LEVEL="HARD"
class P11(More,S210): SRC="s210"; NR=11; LEVEL="HARD"; CARDS=((820,1094,1368),895,.80)
class P12(More,S207): SRC="s207"; NR=12; LEVEL="EXTREME"
class P13(More,S93): SRC="s93"; NR=13; LEVEL="EXTREME"
class P14(More,S203):
    SRC="s203"; NR=14; LEVEL="IMPOSSIBLE"; HOLD={**S203.HOLD,"x":1.9}; BEATS={**S203.BEATS,"tworings":("x","Two rings"),"twice":("x","linked twice")}
    def draw(s,c,t):
        s._t=t
        if t<s.tworings-.1: return super().draw(c,t)
        s.calm(c,t,what=1e9); s.bigt(c,t,["*2 full turns:*","2 rings, linked *twice!*"],s.tworings,z=112)
    def two(s,c,x,y,L,a,z): a*=1-sm(s._t,s.tworings-.2,.2); a>.01 and super().two(c,x,y,L,a,z)
    def sounds(s): return super().sounds()+[(s.twice,"bell",note(12),.35,0)]
ASKED=dict(p01=2.,p02=4.,p03=4.5,p04=4.,p05=4.,p06=4.5,p07=4.5,p08=5.5,p09=4.5,p10=7.,p11=5.5,p12=7.5,p13=3.2,p14=3.)
SOLVED=dict(p01=24.,p02=26.5,p03=24.,p04=20.,p05=25.5,p06=13.,p07=12.3,p08=25.,p09=26.5,p10=14.5,p11=14.2,p12=15.5,p13=15.,p14=22.5)
Wall.COLS=5; Wall.GRID=(60,262,344,194,20,28); Wall.DIR=D
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(turn=("q","turns into a knot"),cup=("q","A cup that"),gree=("q","when you're greedy"),spag=("q","And a spaghetti"),wont=("q","won't break"),fourt=("a","Fourteen"),easy=("a","from easy"),impo=("a","impossible"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]; a=s._p["p14"]; b=s._p["p06"]; d=s._p["p07"]; BRK=d.three-.10
        if t<s.cup-.05: s.full(c,"p14",a.openit-.35+t*1.05); s.left(c); s.title(c,["A bagel","*in a knot?*"],200,112,e(t,.10,.2)*(1-sm(t,s.cup-.2,.12)))
        elif t<s.spag-.05: s.full(c,"p06",b.runs+.15+(t-s.cup)*1.15); s.left(c); s.title(c,["A cup that","*empties itself?*"],200,112,e(t,s.cup,.2)*(1-sm(t,s.spag-.2,.12)))
        elif t<s.fourt-.05: s.full(c,"p07",BRK-(s.wont+.45-t)); s.left(c); s.title(c,["Spaghetti that","*won't break in 2?*"],200,112,e(t,s.spag,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.fourt+.05+(s.impo+.25-s.fourt)*i/13,.3)) for i in range(14)]; s.top(c,t,[("*14* kitchen puzzles",s.fourt,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(s.fourt+.05+(s.impo+.25-s.fourt)*i/13,"mar",note(4+i),.34,-.5+.25*(i%5)) for i in range(14)]+[(s.turn+.2,"bell",note(9),.35,0),(s.gree+.1,"bell",note(11),.35,0),(s.wont+.45,"clack",1500.,.7,0),(s.wont+.48,"bell",note(13),.35,0),(s.how+.05,"bell",note(12),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.cup-.12,"whoosh"),(s.spag-.12,"whoosh"),(s.fourt-.15,"whoosh")]
class P15(Wall):
    HOLD={"q":.15,"a":1.9}; BEATS=dict(allw=("q","and all of"),how=("q","How many"),write=("q","Write it"),home=("a","And if you"),try1=("a","try number"),pcs=("a","How many pieces"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.home-.45,.5); BRK=s._p["p07"].three-.10
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/13,.3)) for i in range(14)]; s.top(c,t,[("*14* puzzles, 1 *kitchen!*",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.home-.45)])
        if z>0: s.zoom(c,6,min(BRK-(s.pcs-.25-t) if t<s.pcs-.25 else BRK+(t-s.pcs+.25)*.8,BRK+3.),z)
        if z>=1: s.left(c); s.title(c,["Try number *7!*"],200,112,e(t,s.home,.3)*(1-sm(t,s.pcs-.1,.12))); s.title(c,["How many *pieces* did you get?"],200,112,e(t,s.pcs,.2))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/13,"mar",note(4+i),.34,-.5+.25*(i%5)) for i in range(14)]+[(s.how,"bell",note(9),.35,0),(s.pcs-.25,"clack",1500.,.8,0),(s.pcs+.1,"bell",note(12),.4,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.home-.45,"whoosh"),(s.try1,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12,p13=P13,p14=P14,p15=P15); Wall.PARTS=PARTS
if __name__=="__main__": cli(__file__,PARTS,"x26")
