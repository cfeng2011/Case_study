"""Eleven car secrets: a long 3D ladder about one single object. p00 is the opening, p12 the end; p01 to p11 are the Shorts again, wide, with a clock."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wall import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S257,S256,S254,S241,S251,S234,S109,S240,S255,S253,S252=[short(n) for n in("s257","s256","s254","s241","s251","s234","s109","s240","s255","s253","s252")]
More.OF=11; H=lambda S,**k:{**S.HOLD,"q":4.15,**k}      # four seconds to think
class Car(More):
    """the tags stay until the end: a film has no card for tomorrow"""
    def draw(s,c,t): s.endat(c,t,1e9)
class P01(Car,S257): SRC="s257"; NR=1; LEVEL="EASY"; HOLD=H(S257)
class P02(Car,S256): SRC="s256"; NR=2; LEVEL="EASY"; HOLD=H(S256)
class P03(Car,S254):
    SRC="s254"; NR=3; LEVEL="EASY"; ZOOM=2.40; SY=.045; HOLD=H(S254)
    def tagp(s,c,k,x,y,*a,**q): super().tagp(c,k,*((1180,1000) if k.startswith("worn-out") else (x,y)),*a,**q)
class P04(Car,S241): SRC="s241"; NR=4; LEVEL="MEDIUM"; HOLD=H(S241)
class P05(Car,S251): SRC="s251"; NR=5; LEVEL="MEDIUM"; HOLD=H(S251)
class P06(Car,S234): SRC="s234"; NR=6; LEVEL="MEDIUM"; HOLD=H(S234)
class P07(Car,S109): SRC="s109"; NR=7; LEVEL="HARD"; HOLD=H(S109)
class P08(Car,S240): SRC="s240"; NR=8; LEVEL="HARD"; HOLD=H(S240)
class P09(Car,S255): SRC="s255"; NR=9; LEVEL="HARD"; ZOOM=2.28; SY=.040; HOLD=H(S255)
class P10(Car,S253): SRC="s253"; NR=10; LEVEL="EXTREME"; HOLD=H(S253)
class P11(Car,S252): SRC="s252"; NR=11; LEVEL="IMPOSSIBLE"; HOLD=H(S252)
ASKED=dict(p01=7.,p02=3.6,p03=7.,p04=4.5,p05=5.,p06=7.,p07=7.5,p08=2.,p09=3.5,p10=7.,p11=8.2)
SOLVED=dict(p01=13.5,p02=28.,p03=12.6,p04=13.5,p05=20.5,p06=25.5,p07=25.5,p08=17.5,p09=24.5,p10=16.,p11=26.5)
N_=11; Wall.COLS=4; Wall.GRID=(52,232,436,245,24,26); Wall.DIR=D
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(you=("q","You sit"),dots=("q","But do you know"),belt=("q","How your seat belt"),pres=("q","And what happens"),ele=("a","Eleven car"),impo=("a","impossible"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]; a=s._p["p01"]; b=s._p["p02"]; d=s._p["p05"]; g=s._p["p06"]
        if t<s.dots-.05: s.full(c,"p01",.10+t*1.2); s.left(c); s.title(c,["Your car has","*11 secrets!*"],200,116,1.)
        elif t<s.belt-.05: s.full(c,"p02",b.cd-2.3+(t-s.dots)*1.05); s.left(c); s.title(c,["Why these","*black dots?*"],200,116,e(t,s.dots,.2)*(1-sm(t,s.belt-.2,.12)))
        elif t<s.pres-.05: s.full(c,"p05",d.fas-.55+(t-s.belt)*.9); s.left(c); s.title(c,["How does the","*belt* know?"],200,116,e(t,s.belt,.2)*(1-sm(t,s.pres-.2,.12)))
        elif t<s.ele-.05: s.full(c,"p06",g.brk-.9+(t-s.pres)*1.0); s.left(c); s.title(c,["Gas and brake","*together?*"],200,116,e(t,s.pres,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.ele+.05+(s.impo+.25-s.ele)*i/(N_-1),.3)) for i in range(N_)]; s.top(c,t,[("*11* car secrets",s.ele,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(.12,"bell",note(5),.3,-.2),(.30,"bell",note(9),.3,.2),(s.dots+.1,"bell",note(6),.3,0),(s.belt+.1,"bell",note(8),.3,0),(s.belt+.75,"clack",480.,.7,0),(s.belt+.78,"thud",110.,.8,0),(s.pres+.1,"bell",note(10),.3,0)]+[(s.pres+.1+.055*i,"wood",70.+1.6*i,.22,0) for i in range(int((s.ele-s.pres-.3)/.055))]+[(s.ele+.05+(s.impo+.25-s.ele)*i/(N_-1),"mar",note(4+i),.34,-.5+.33*(i%4)) for i in range(N_)]+[(s.how+.05,"bell",note(13),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.dots-.12,"whoosh"),(s.belt-.12,"whoosh"),(s.pres-.12,"whoosh"),(s.ele-.15,"whoosh")]
class P12(Wall):
    HOLD={"q":.15,"a":2.2}; BEATS=dict(allo=("q","and all of"),how=("q","How many"),write=("q","Write it"),nxt=("a","And the next"),look_=("a","look at the fuel"),whi=("a","Which way"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.nxt-.45,.5); q=s._p["p01"]; T1=q.a_+.95+.30*max(0,t-s.nxt); T1=min(T1,q.poi-.2)
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/(N_-1),.3)) for i in range(N_)]; s.top(c,t,[("*11* secrets, 1 *car!*",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.nxt-.45)])
        if z>0: s.zoom(c,0,T1,z)
        if z>=1: s.left(c); s.title(c,["Look at *your*","fuel gauge!"],200,112,e(t,s.nxt+.4,.3)*(1-sm(t,s.whi-.1,.12))); s.title(c,["Which way does","your *arrow* point?"],200,108,e(t,s.whi,.2))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/(N_-1),"mar",note(4+i),.34,-.5+.33*(i%4)) for i in range(N_)]+[(s.how,"bell",note(9),.35,0),(s.nxt,"bell",note(7),.3,0),(s.look_,"bell",note(9),.3,0),(s.whi+.1,"bell",note(11),.35,0),(s.whi+.24,"bell",note(13),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.nxt-.45,"whoosh"),(s.whi,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12); Wall.PARTS=PARTS
if __name__=="__main__": cli(__file__,PARTS,"x29")
