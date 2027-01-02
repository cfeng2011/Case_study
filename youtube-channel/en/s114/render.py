"""Three slides: the curve wins, the shortest way comes last."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from slides import *
class S114(Real):
    SUBT="wins"; SUBD=1.0; HOLD={"a":2.25,"b":.60,"w":.30,"x":1.8}
    BEATS=dict(same=("q","Same start"),str_=("q","One slide is"),ste_=("q","one is steep"),cur_=("q","one is curved"),who=("q","Who gets"),ready=("a","Ready"),set_=("a","set"),gate=("a","go!"),wins=("b","The curve"),last_=("b","And the"),slow=("w","The straight"),steep2=("w","The steep"),long2=("w","but then"),curve2=("w","The curve is"),mix=("w","best mix"),nos=("x","No other"))
    def runs(s):
        if "_rr" not in s.__dict__:
            g1=s.gate; T=s.wins+.05-g1; W_=[Way(k) for k in("straight","curve","steep")]; g=(W_[1].tf/T)**2; R=[Ride(w,g,.46) for w in W_]; g2=s.slow-.25; s._rr=(g1,g2,R,Film([(g2,0.),(s.steep2,.34*T),(s.curve2,.74*T),(s.mix+.35,1.0*T),(s.nos+.15,1.20*T)]))
        return s._rr
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; g1,g2,R,F=s.runs()
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Same start, same finish:","*which slide is fastest?*"],185,100,a); s.timer(c,t,372)
        for k,b,n in(("Ready",s.ready,s.set_),("Set",s.set_,s.gate),("Go!",s.gate,s.gate+.8)): g=pop(t,b,.2)*(1-sm(t,n-.06,.08)); s.title(c,["*"+k+"*"],235,170,min(1,g),max(.01,g))
        for i,(k,b) in enumerate((("straight",s.str_),("curved",s.cur_),("steep",s.ste_))): x,y=A(f"k{i}"); g=pop(t,b,.25)*(1-sm(t,s.go-.05,.15)); s.tagp(c,k,x+(60,40,40)[i],y+(-70,20,20)[i],46,("#FFFFFF",YEL,"#FFFFFF")[i],g)
        for i,(k,y_) in enumerate((("3rd",-16),("1st",-16),("2nd",-16))):
            x,y=A(f"t{i}"); g=pop(t,g1+R[i].tf,.25)*(1-sm(t,g2-.80,.1))+pop(t,F.when(R[i].tf),.25)*(t>g2); s.tagp(c,k,x+(34,0,-34)[i],y+y_,50,YEL if i==1 else "#FFFFFF",g)
        g=pop(t,s.wins,.3)*(1-sm(t,s.last_-.1,.15)); s.title(c,["The *curve* wins!"],215,140,min(1,g),max(.01,g))
        g=pop(t,s.last_,.3)*(1-sm(t,s.slow-.15,.15)); s.title(c,["The *shortest* way","comes last!"],185,112,min(1,g),max(.01,g))
        for L,b,z in((["*Straight:* picks up","speed slowly"],s.slow,s.steep2),(["*Steep:* fast at once,","but a long way"],s.steep2,s.curve2),(["*Curve:*","the best mix"],s.curve2,s.nos),(["No other shape","is *faster!*"],s.nos,1e9)): g=pop(t,b,.3)*(1-sm(t,z-.1,.15)); s.title(c,L,185,108,min(1,g),max(.01,g))
        for i in range(3):
            x,y=A(f"v{i}"); u,w=A(f"w{i}"); a=e(t,g2+.35,.3)*(1-sm(t,F.when(R[i].tf)+.02,.12))
            if a>0 and math.hypot(u-x,w-y)>24: s.arrow(c,x,y,u,w,(("#FFFFFF",YEL,"#FFFFFF")[i]),a,20)
    def sounds(s):
        g1,g2,R,F=s.runs(); o=[(.14+.20*i,"thud",130.+20*i,.45,-.3+.2*i) for i in range(3)]+[(.15+.20*i,"soft",note(1+2*i),.35,-.3+.2*i) for i in range(3)]+[(s.ready,"mar",note(4),.45,0.),(s.set_,"mar",note(4),.45,0.),(s.gate,"mar",note(11),.5,0.),(s.gate,"clack",900.,.4,-.4)]+[(b,"mar",note(k),.28,-.2) for b,k in((s.str_,6),(s.ste_,4),(s.cur_,9))]
        for W_,v,on in((lambda u:g1+u,1.,g2-.8),(F.when,.7,1e9)):
            for i,r in enumerate(R):
                te,tf=W_(r.te),W_(r.tf)
                if te<on: o+=[(te,"thud",120.+30*i,.5*v,.5),(te+.02,"soft",note(2+i),.4*v,.5)]
                o.append((tf,"bell" if i==1 else "mar",note((7,13,9)[i]),.34*v,.3)); d=0.
                while d<r.e-.3:
                    d+=.42; tt=W_(float(np.interp(d,r.w.Q,r.T)))
                    if tt<on: o.append((tt,"tick",(420.,560.,690.)[i],(.03+.06*d/r.e)*v,-.4+.8*d/r.e))
        w1=g1+R[1].tf; o+=[(w1+.95,"wood",300.,.35,.3),(w1+1.4,"wood",330.,.35,.3),(s.nos,"mar",note(14),.3,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.gate,"whoosh"),(s.slow-.80,"whoosh")]
if __name__=="__main__": S114(D).cli()
