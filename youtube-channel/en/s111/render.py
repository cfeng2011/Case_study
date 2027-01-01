"""Two marbles: the track with the dip is longer, and faster."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from track import *
class S111(Real):
    SUBT="wins"; SUBD=.9; HOLD={"a":1.5,"w":.35,"x":1.7}
    BEATS=dict(marbles=("q","Two marbles"),same=("q","Same start"),dip_=("q","But one"),which=("q","Which"),ready=("a","Ready"),set_=("a","set"),gate=("a","go!"),top_=("a","The top one"),look=("a","But look"),wins=("a","It wins"),why=("w","Why"),rolls=("w","In the dip"),loses=("w","On the way"),ahead=("w","far ahead"),longer=("x","The longer"))
    def runs(s):
        if "_rr" not in s.__dict__: T=[Track(True),Track(False)]; g1,g2=s.gate,s.why+.10; a=pull(T[0],s.wins+.10-g1,.36); R=[Roll(q,a,.36) for q in T]; s._rr=(g1,g2,R,Replay(g2,s.rolls+.15,s.ahead+.25,R[0].tf))
        return s._rr
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; g1,g2,r1,rp=s.runs()
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Short track or *long track:*","which marble wins?"],185,100,a); s.timer(c,t,372)
        for k,b,n in(("Ready",s.ready,s.set_),("Set",s.set_,s.gate),("Go!",s.gate,s.gate+.8)): g=pop(t,b,.2)*(1-sm(t,n-.06,.08)); s.title(c,["*"+k+"*"],235,170,min(1,g),max(.01,g))
        for i,(k,b) in enumerate((("long way",s.dip_+.1),("short way",s.same+.1))): x,y=A(f"t{i}"); g=pop(t,b,.25)*(1-sm(t,s.gate-.1,.15)); s.tagp(c,k,x+(-10,70)[i],y-(20,34)[i],44,(YEL,"#FFFFFF")[i],g)
        for i in range(2): x,y=A(f"t{i}"); g=pop(t,g1+r1[i].tf,.25)*(1-sm(t,g2-.72,.1)); s.tagp(c,("1st","2nd")[i],x,y-26,54,YEL if i==0 else "#FFFFFF",g)
        g=pop(t,s.wins,.3)*(1-sm(t,s.why-.15,.15)); s.title(c,["The *long way* wins!"],205,120,min(1,g),max(.01,g))
        g=pop(t,s.rolls,.3)*(1-sm(t,s.loses-.1,.15)); s.title(c,["Down the dip:","it gets *faster*"],185,108,min(1,g),max(.01,g))
        g=pop(t,s.loses,.3)*(1-sm(t,s.longer-.1,.15)); s.title(c,["Same speed again,","but *far ahead*"],185,108,min(1,g),max(.01,g))
        g=pop(t,s.longer,.3); s.title(c,["The *longer* way","is faster!"],185,112,min(1,g),max(.01,g))
        for i in range(2):
            x,y=A(f"v{i}"); u,w=A(f"w{i}"); a=e(t,g2+.45,.3)*(1-sm(t,rp.when(r1[0].tf)+.05,.15))
            if a>0 and math.hypot(u-x,w-y)>26: s.arrow(c,x,y,u,w,(YEL,"#FFFFFF")[i],a,20)
            g=pop(t,rp.when(r1[i].tf),.25); x,y=A(f"t{i}"); s.tagp(c,("1st","2nd")[i],x,y-26,54,YEL if i==0 else "#FFFFFF",g)
    def sounds(s):
        g1,g2,r1,rp=s.runs(); o=[(s.ready,"mar",note(4),.45,0.),(s.set_,"mar",note(4),.45,0.),(s.gate,"mar",note(11),.5,0.),(s.gate,"clack",900.,.4,-.3),(s.marbles,"wood",260.,.4,-.2),(s.marbles+.22,"wood",320.,.4,-.1)]
        for W,v in((lambda u:g1+u,1.),(rp.when,.7)):
            for i,r in enumerate(r1):
                o+=[(W(r.te),"thud",120.+40*i,.45*v,.4),(W(r.tf),"bell" if i==0 else "mar",note(13-4*i),.34*v,.3)]; d=0.; T=np.arange(len(r.Q))*r.h
                while d<r.e-.4: d+=.55; o.append((W(float(np.interp(d,r.Q,T))),"tick",(430.,610.)[i],(.05+.07*d/r.e)*v,-.3+.6*d/r.e))
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.why-.45,"whoosh")]
if __name__=="__main__": S111(D).cli()
