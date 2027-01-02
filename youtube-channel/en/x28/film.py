"""Ten pencil secrets: a long 3D ladder about one single object. p00 is the opening, p11 the end; p01 to p10 are the Shorts again, wide, with a clock and a few more facts."""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); E_=os.path.dirname(D); sys.path.insert(0,E_+"/b3")
from wall import *
def short(n): q=iu.spec_from_file_location("r_"+n,f"{E_}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())
S242,S228,S246,S238,S245,S233,S226,S247,S244,S243=[short(n) for n in("s242","s228","s246","s238","s245","s233","s226","s247","s244","s243")]
More.OF=10; H=lambda S,**k:{**S.HOLD,"q":4.15,**k}      # four seconds to think
class P01(More,S242): SRC="s242"; NR=1; LEVEL="EASY"; ZOOM=2.35; SY=.045; HOLD=H(S242)
class P02(More,S228): SRC="s228"; NR=2; LEVEL="EASY"; HOLD=H(S228)
class P03(More,S246):
    SRC="s246"; NR=3; LEVEL="EASY"; HOLD=H(S246)
    def also(s,c,t): text(c,"Only with a small battery,",58,985,38,"#FFFFFF",.95*e(t,s.a_+.5,.3),700,"l",out=8); text(c,"never with a wall socket!",58,1031,38,"#FFFFFF",.95*e(t,s.a_+.5,.3),700,"l",out=8)
class P04(More,S238): SRC="s238"; NR=4; LEVEL="MEDIUM"; HOLD=H(S238)
class P05(More,S245):
    SRC="s245"; NR=5; LEVEL="MEDIUM"; HOLD=H(S245); BEATS={**S245.BEATS,"mile":("x","In another"),"four":("x","almost four")}
    def draw(s,c,t):
        if not s.mile-.1<t<s.ever-.08: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["And *1 line*","from one pencil?"],s.mile,s.four-.06,z=108); s.bigt(c,t,["Almost","*4 miles!*"],s.four,s.ever-.2,z=124)
    def sounds(s): return super().sounds()+[(s.mile,"bell",note(7),.28,0),(s.four+.1,"bell",note(12),.35,0)]
class P06(More,S233): SRC="s233"; NR=6; LEVEL="MEDIUM"; HOLD=H(S233)
class P07(More,S226): SRC="s226"; NR=7; LEVEL="HARD"; HOLD=H(S226)
class P08(More,S247):
    SRC="s247"; NR=8; LEVEL="HARD"; ZOOM=2.26; HOLD=H(S247,x=1.6); BEATS={**S247.BEATS,"squa":("x","A square pencil"),"whow":("x","But who wants")}
    def draw(s,c,t):
        if t<s.squa-.1: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["*Square* pencils","save even more wood!"],s.squa,s.whow-.08,z=108); s.bigt(c,t,["But who wants to","*hold* that?"],s.whow,z=112)
    def sounds(s): return super().sounds()+[(s.squa,"bell",note(8),.3,0),(s.whow+.2,"bell",note(4),.3,0)]
class P09(More,S244):
    SRC="s244"; NR=9; LEVEL="EXTREME"; HOLD=H(S244,x=1.6); BEATS={**S244.BEATS,"upth":("x","So how does"),"gas":("x","Gas pushes")}
    def markp(s,c,ok,x,y,*a): super().markp(c,ok,*(s.upr(x,y) if (x,y)==(540,1180) else (x,y)),*a)
    def draw(s,c,t):
        if t<s.upth-.1: return super().draw(c,t)
        s.calm(c,t); s.bigt(c,t,["So how does it","write *in space?*"],s.upth,s.gas-.08,z=108); s.bigt(c,t,["*Gas* pushes","the ink out!"],s.gas,z=120)
    def sounds(s): return super().sounds()+[(s.upth,"bell",note(6),.3,0),(s.gas+.1,"bell",note(12),.35,0)]
class P10(More,S243): SRC="s243"; NR=10; LEVEL="IMPOSSIBLE"; ZOOM=2.62; SY=-.035; HOLD=H(S243)
ASKED=dict(p01=5.5,p02=3.6,p03=7.,p04=7.,p05=4.5,p06=4.5,p07=7.,p08=3.9,p09=8.5,p10=1.)
SOLVED=dict(p01=23.6,p02=28.6,p03=20.,p04=36.8,p05=22.,p06=31.,p07=30.,p08=21.5,p09=32.4,p10=24.8)
Wall.COLS=4; Wall.GRID=(52,232,436,245,24,26); Wall.DIR=D
class P00(Wall):
    HOLD={"q":.05,"a":.55}; BEATS=dict(dri=("q","drills a hole"),howq=("q","So how"),wire=("q","Can you draw"),stan=("q","And can it"),tenn=("a","Ten pencil"),easy=("a","from easy"),impo=("a","impossible"),how=("a","How many"),lets=("a","Let's go"))
    def frame(s,c,t):
        s._T=[]; a=s._p["p07"]; b=s._p["p03"]; d=s._p["p10"]
        if t<s.wire-.05: s.full(c,"p07",max(.05,a.dri-s.dri+t)); s.left(c); s.title(c,["Nobody *drills*","a hole!"],200,112,e(t,.10,.2)*(1-sm(t,s.howq-.10,.12))); s.title(c,["How does the *lead*","get inside?"],200,112,e(t,s.howq,.2)*(1-sm(t,s.wire-.2,.12)))
        elif t<s.stan-.05: s.full(c,"p03",b.cd-2.0+(t-s.wire)*1.1); s.left(c); s.title(c,["Can you draw","*a wire?*"],200,116,e(t,s.wire,.2)*(1-sm(t,s.stan-.2,.12)))
        elif t<s.tenn-.05: s.full(c,"p10",.35+(t-s.stan)*1.05); s.left(c); s.title(c,["Stand on its","own *tip?*"],200,116,e(t,s.stan,.2))
        else: s.back(c); [s.tile(c,i,ASKED,pop(t,s.tenn+.05+(s.impo+.25-s.tenn)*i/9,.3)) for i in range(10)]; s.top(c,t,[("*10* pencil secrets",s.tenn,s.how-.1),("How many does your *gut* get?",s.how+.05,s.total+1)])
        s.column(c,t); s.wipe(c,t)
    def wipe(s,c,t): t>1 and super().wipe(c,t)
    def sounds(s): return [(.10+.045*i,"tick",900.+37*(i%7),.24,-.1) for i in range(int((s.dri+.2)/.045))]+[(s.dri+.30,"clack",300.,.7,0),(s.howq,"bell",note(6),.3,0),(s.wire+.1,"bell",note(8),.3,0),(s.stan+.1,"bell",note(10),.3,0)]+[(s.tenn+.05+(s.impo+.25-s.tenn)*i/9,"mar",note(4+i),.34,-.5+.33*(i%4)) for i in range(10)]+[(s.how+.05,"bell",note(13),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.wire-.12,"whoosh"),(s.stan-.12,"whoosh"),(s.tenn-.15,"whoosh")]
class P11(Wall):
    HOLD={"q":.15,"a":2.2}; BEATS=dict(allw=("q","and all of"),how=("q","How many"),write=("q","Write it"),now=("a","And now"),find=("a","Can you find"),line_=("a","the line between"))
    def frame(s,c,t):
        s._T=[]; z=sm(t,s.now-.45,.5); q=s._p["p07"]; T7=q.line_+.35+.25*max(0,t-s.now)*.5
        if z<1: s.back(c); [s.tile(c,i,SOLVED,1.,pop(t,.35+(s.how-.6)*i/9,.3)) for i in range(10)]; s.top(c,t,[("*10* secrets, 1 *pencil!*",.05,s.how-.1),("How many did your *gut* get?",s.how,s.write-.05),("Write it in the *comments!*",s.write+.02,s.now-.45)])
        if z>0: s.zoom(c,6,min(T7,q.total-.1),z)
        if z>=1:
            A=q.plate(min(T7,q.total-.1))[1]; g=e(t,s.line_-.1,.6); s.left(c); s.title(c,["Look at *your*","pencil's end!"],200,112,e(t,s.now,.3)*(1-sm(t,s.find-.1,.12))); s.title(c,["Can you see the *line?*"],200,116,e(t,s.find,.2))
            if g>0:
                M=[tuple(v*16/9 for v in A[f"m{i}"]) for i in range(4)]; k=1+.25*math.sin(t*7)
                for (x0,y0),(x1,y1) in((M[1],M[0]),(M[2],M[3])): c.drawLine(x0,y0,x0+(x1-x0)*g,y0+(y1-y0)*g,P(YEL,.45,34*k,blur=10)); c.drawLine(x0,y0,x0+(x1-x0)*g,y0+(y1-y0)*g,P("#FFF3B0",.95,9))
        s.column(c,t); t<1 and s.wipe(c,t)
    def sounds(s): return [(.35+(s.how-.6)*i/9,"mar",note(4+i),.34,-.5+.33*(i%4)) for i in range(10)]+[(s.how,"bell",note(9),.35,0),(s.now,"bell",note(7),.3,0),(s.line_,"bell",note(11),.35,0),(s.line_+.14,"bell",note(13),.35,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.now-.45,"whoosh"),(s.find,"ding")]
PARTS=dict(p00=P00,p01=P01,p02=P02,p03=P03,p04=P04,p05=P05,p06=P06,p07=P07,p08=P08,p09=P09,p10=P10,p11=P11); Wall.PARTS=PARTS
if __name__=="__main__": cli(__file__,PARTS,"x28")
