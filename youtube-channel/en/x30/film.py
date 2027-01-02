"""Eleven secrets of things at home: a long 3D ladder. p00 is the opening, p12 the end; p01 to p11 are the Shorts again, wide, with a clock."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wall import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S223,S259,S258,S227,S237,S235,S232,S229,S249,S225,S248=[short(n) for n in("s223","s259","s258","s227","s237","s235","s232","s229","s249","s225","s248")]
More.OF=11; H=lambda S,**k:{**S.HOLD,"q":4.15,**k}      # four seconds to think
class Home(More):
    """the tags stay until the end: a film has no card for tomorrow"""
    def draw(s,c,t): s.endat(c,t,1e9)
class P01(Home,S223): SRC="s223"; NR=1; LEVEL="EASY"; HOLD=H(S223)
class P02(Home,S259): SRC="s259"; NR=2; LEVEL="EASY"; HOLD=H(S259)
class P03(Home,S258): SRC="s258"; NR=3; LEVEL="EASY"; ZOOM=2.26; SY=.050; HOLD=H(S258)
class P04(Home,S227): SRC="s227"; NR=4; LEVEL="MEDIUM"; SX=-.18; HOLD=H(S227)
class P05(Home,S237): SRC="s237"; NR=5; LEVEL="MEDIUM"; HOLD=H(S237)
class P06(Home,S235): SRC="s235"; NR=6; LEVEL="MEDIUM"; HOLD=H(S235)
class P07(Home,S232): SRC="s232"; NR=7; LEVEL="HARD"; ZOOM=2.42; SY=.050; HOLD=H(S232)
class P08(Home,S229): SRC="s229"; NR=8; LEVEL="HARD"; SX=-.19; HOLD=H(S229)
class P09(Home,S249): SRC="s249"; NR=9; LEVEL="HARD"; HOLD=H(S249)
class P10(Home,S225): SRC="s225"; NR=10; LEVEL="EXTREME"; HOLD=H(S225)
class P11(Home,S248): SRC="s248"; NR=11; LEVEL="IMPOSSIBLE"; HOLD=H(S248); BEATS={**S248.BEATS,"spa":("w","that's already")}
ASKED=dict(p01=.8,p02=4.,p03=5.,p04=1.6,p05=6.5,p06=5.,p07=5.5,p08=5.,p09=4.,p10=5.,p11=1.3)
SOLVED=dict(p01=24.,p02=26.3,p03=21.9,p04=26.5,p05=37.,p06=14.,p07=31.,p08=13.,p09=27.,p10=33.,p11=12.5)
TQ=[.12,.36,.60,.84,1.30,1.54,2.05,2.29]      # when the hook clicks in part 1
def tri(u): u%=2; return .05+.95*min(u,2-u)      # there and back again: the hook keeps on clicking
N_=11; Wall.COLS=4; Wall.GRID=(52,232,436,245,24,26); Wall.DIR=D
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(use_=("q","You use"),tap_=("q","But do you know"),key_=("q","Which key"),zip_=("q","And how you"),ele=("a","Eleven secrets"),impo=("a","impossible"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]
        if t<s.tap_-.05: s.full(c,"p04",.35+t*1.2); s.left(c); s.title(c,["Your home has","*11 secrets!*"],200,116,1.)
        elif t<s.key_-.05: s.full(c,"p01",.10+(t-s.tap_)*1.0); s.left(c); s.title(c,["Why is the","hook *loose?*"],200,116,e(t,s.tap_,.2)*(1-sm(t,s.key_-.2,.12)))
        elif t<s.zip_-.05: s.full(c,"p03",1.2+(t-s.key_)*1.0); s.left(c); s.title(c,["Which key","*opens it?*"],200,116,e(t,s.key_,.2)*(1-sm(t,s.zip_-.2,.12)))
        elif t<s.ele-.05: s.full(c,"p02",.45+(t-s.zip_)*1.0); s.left(c); s.title(c,["Open it","*without cutting?*"],200,116,e(t,s.zip_,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.ele+.05+(s.impo+.25-s.ele)*i/(N_-1),.3)) for i in range(N_)]; s.top(c,t,[("*11* secrets in your home",s.ele,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(.12,"bell",note(5),.3,-.2),(.30,"bell",note(9),.3,.2),(s.tap_+.1,"bell",note(6),.3,0),(s.key_+.1,"bell",note(8),.3,0),(s.zip_+.1,"bell",note(10),.3,0)]+[(s.tap_+q-.10,"clack",900.-120*(i%2),.35,0) for i,q in enumerate(TQ)]+[(s.ele+.05+(s.impo+.25-s.ele)*i/(N_-1),"mar",note(4+i),.34,-.5+.33*(i%4)) for i in range(N_)]+[(s.how+.05,"bell",note(13),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.tap_-.12,"whoosh"),(s.key_-.12,"whoosh"),(s.zip_-.12,"whoosh"),(s.ele-.15,"whoosh")]
class P12(Wall):
    HOLD={"q":.15,"a":2.2}; BEATS=dict(allo=("q","and all of"),how=("q","How many"),write=("q","Write it"),nxt=("a","And now go"),wig=("a","and wiggle"),does=("a","Does yours"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.nxt-.45,.5); T1=tri(.85*max(0,t-s.nxt))
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/(N_-1),.3)) for i in range(N_)]; s.top(c,t,[("*11* secrets, 1 *home!*",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.nxt-.45)])
        if z>0: s.zoom(c,0,T1,z)
        if z>=1: s.left(c); s.title(c,["Get a","*tape measure!*"],200,112,e(t,s.nxt+.25,.3)*(1-sm(t,s.does-.1,.12))); s.title(c,["Does *your*","hook move?"],200,112,e(t,s.does,.2))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/(N_-1),"mar",note(4+i),.34,-.5+.33*(i%4)) for i in range(N_)]+[(s.how,"bell",note(9),.35,0),(s.nxt,"bell",note(7),.3,0),(s.wig,"bell",note(9),.3,0),(s.does+.1,"bell",note(11),.35,0),(s.does+.24,"bell",note(13),.35,0)]+[(t/30,"clack",900.-120*(i%2),.22,0) for i,t in enumerate(x for x in range(int(s.nxt*30)+4,int(s.total*30)-20) if any((tri(.85*(x/30-s.nxt))-q)*(tri(.85*((x+1)/30-s.nxt))-q)<=0 for q in TQ[:4]))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.nxt-.45,"whoosh"),(s.does,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11,p12=P12); Wall.PARTS=PARTS
if __name__=="__main__": cli(__file__,PARTS,"x30")
