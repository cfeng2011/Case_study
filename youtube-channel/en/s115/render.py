"""Three starting heights on the same curve: always a tie."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from plan import *
class S115(Real):
    SUBT="tie"; SUBD=1.15; HOLD={"a":2.0,"b":.55,"w":.50,"x":1.55}
    BEATS=dict(same3=("q","Three identical"),one_=("q","One starts"),mid=("q","one in the"),low=("q","one almost"),who=("q","Who gets"),ready=("a","Ready"),set_=("a","set"),gate=("a","go!"),tie=("b","It's a tie"),all3=("b","All three"),higher=("w","A higher start"),steeper=("w","But it's steeper"),faster=("w","so you get"),curve_=("w","On this curve"),cancel=("w","it cancels"),exactly=("w","exactly"),start_=("x","Start anywhere"),like=("x","like"),tie2=("x","a tie"))
    def runs(s):
        if "_rr" not in s.__dict__: s._rr=plan(s.b)
        return s._rr
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; P=s.runs(); g1,g2,g3,T=P["g1"],P["g2"],P["g3"],P["T"]; ph=g1+T
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Same slide, different starts:","*who gets down first?*"],185,96,a); s.timer(c,t,372)
        for k,b,n in(("Ready",s.ready,s.set_),("Set",s.set_,s.gate),("Go!",s.gate,s.gate+.8)): g=pop(t,b,.2)*(1-sm(t,n-.06,.08)); s.title(c,["*"+k+"*"],235,170,min(1,g),max(.01,g))
        for i,(k,b) in enumerate((("top",s.one_),("middle",s.mid),("almost down",s.low))): x,y=A(f"t{i}"); g=pop(t,b,.25)*(1-sm(t,s.go-.05,.15)); s.tagp(c,k,x+(110,120,150)[i],y+(70,60,40)[i],44,("#FFFFFF",YEL,"#FFFFFF")[i],g)
        for i in range(3):
            x,y=A(f"t{i}"); g=pop(t,ph+.10,.22)*(1-sm(t,ph+PHOTO+.25,.15))+pop(t,P["F2"].when(T),.22)*(t>g2)*(1-sm(t,g3-.80,.1))+pop(t,P["F3"].when(P["T3"]),.22)*(t>g3); s.tagp(c,"1st",x+(34,0,-34)[i],y-16,50,YEL,g)
        g=pop(t,ph,.25)*(1-sm(t,g2-.60,.15)); s.title(c,["It's a *tie!*"],215,160,min(1,g),max(.01,g))
        for L,b,z in((["Higher start:","*longer* way"],s.higher,s.steeper),(["... but *steeper*","and *faster*"],s.steeper,s.curve_),(["On this curve, it","*cancels out*"],s.curve_,s.start_),(["Start *anywhere:*","always a tie!"],s.start_,1e9)): g=pop(t,b,.3)*(1-sm(t,z-.1,.15)); s.title(c,L,185,108,min(1,g),max(.01,g))
        for i in range(3):
            x,y=A(f"v{i}"); u,w=A(f"w{i}"); a=e(t,g2+.35,.3)*(1-sm(t,P["F2"].when(T)+.02,.12))
            if a>0 and math.hypot(u-x,w-y)>24: s.arrow(c,x,y,u,w,(("#FFFFFF",YEL,"#FFFFFF")[i]),a,20)
        for f0 in(ph,P["F2"].when(T)):      # the finish photo
            a=(1-sm(t,f0+.02,.28))*(t>=f0-.02)*(1. if f0==ph else .6)
            if a>0: c.drawRect(skia.Rect.MakeWH(3000,3000),skia.Paint(Color4f=skia.Color4f(1,1,1,.85*a)))
    def sounds(s):
        P=s.runs(); g1,g2,g3,T=P["g1"],P["g2"],P["g3"],P["T"]; ph=g1+T; o=[(.14+.20*i,"thud",130.+20*i,.45,-.3+.2*i) for i in range(3)]+[(.15+.20*i,"soft",note(1+2*i),.35,-.3+.2*i) for i in range(3)]+[(s.ready,"mar",note(4),.45,0.),(s.set_,"mar",note(4),.45,0.),(s.gate,"mar",note(11),.5,0.),(s.gate,"clack",900.,.4,-.4)]+[(b,"wood",300.+40*i,.35,-.3+.2*i) for i,b in enumerate((s.one_+.33,s.mid+.33,s.low+.33))]
        for W_,R,v,on in((P["F1"].when,P["R"],1.,g2-.7),(P["F2"].when,P["R"],.6,g3-.8),(P["F3"].when,P["R3"],.9,1e9)):
            for i,r in enumerate(R):
                te=W_(r.te); d=r.w.q0
                if te<on: o+=[(te,"thud",120.+30*i,.45*v,.5)]
                while d<r.e-.3:
                    d+=.42; tt=W_(float(np.interp(d,r.w.Q,r.T)))
                    if tt<on: o.append((tt,"tick",(420.,560.,690.)[i],(.03+.06*d/r.e)*v,-.4+.8*d/r.e))
            f=W_(R[0].tf); o+=[(f+.05*k,"mar",note(n),.34*v,p) for k,(n,p) in enumerate(((9,-.2),(11,0.),(13,.2)))]
        o+=[(ph,"clack",2600.,.5,0.),(ph+.05,"clack",1500.,.35,0.)]
        return o
    def __init__(s,d): super().__init__(d); P=s.runs(); s.UI+=[(s.gate,"whoosh"),(P["g2"]-.60,"whoosh"),(P["g3"]-.70,"whoosh"),(P["g3"],"whoosh")]
if __name__=="__main__": S115(D).cli()
