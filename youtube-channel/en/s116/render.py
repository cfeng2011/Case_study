"""The loop: 125% of its height."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
import loop as K
PCT=(50,100,115,125.3)
class S116(Real):
    THINK=.05; SUBT="yes"; SUBD=1.2; HOLD={"q":.65,"b":2.65,"c":2.35,"d":2.35,"e":.25,"x":1.5}
    BEATS=dict(how=("q","How high"),b0=("b","As high"),c0=("c","Fifteen"),d0=("d","Twenty"),yes=("e","Yes"),top_=("e","At the top"),quart=("e","That takes"),coast=("x","Real"),fric=("x","because"))
    def runs(s):
        if "_rr" not in s.__dict__:
            R=[K.run(c) for c in PCT]; T0=[.35,s.b0+.80,s.c0+.95,s.d0+1.05]; s._rr=(R,T0,[T0[0]+1.95,T0[1]+R[1]["hit"][0][0]+.15,T0[2]+R[2]["hit"][0][0]+.15,T0[3]+R[3]["done"]])
        return s._rr
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; R,T0,res=s.runs(); E_=s.out_times=[s.b0-.05,s.c0-.05,s.d0-.05,1e9]
        a=e(t,-1,.25)*(1-sm(t,s.b0-.20,.15)); s.title(c,["How high must you start","to survive *the loop?*"],185,104,a)
        for i,(k,b,z) in enumerate(((["*100%*","as high as the loop"],s.b0,s.c0),(["*115%*","still not enough?"],s.c0,s.d0),(["*125%*","a quarter higher"],s.d0,s.yes))): g=pop(t,b,.25)*(1-sm(t,z-.15,.12)); s.title(c,k,195,124,min(1,g),max(.01,g))
        for k,b,z in((["*125%* of the","loop's height!"],s.yes,s.top_),(["At the top, you","still need *speed*"],s.top_,s.quart),(["That takes *a quarter*","more height"],s.quart,s.coast),(["Real coasters: *even","higher* (friction)"],s.coast,1e9)): g=pop(t,b,.3)*(1-sm(t,z-.1,.15)); s.title(c,k,185,108,min(1,g),max(.01,g))
        x1,y1=A("h1"); x0,y0=A("lt"); a=e(t,s.b0+.1,.25)*(1-sm(t,s.c0-.2,.15))
        if a>0: P_=skia.Paint(Color4f=C4(YEL,.95*a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap); P_.setPathEffect(skia.DashPathEffect.Make([22,20],0)); u=min(1,(t-s.b0-.1)/.4); c.drawLine(x1,y1,x1+(x0-x1)*u,y1+(y0-y1)*u,P_)
        s.board(c,t,[(k,b,r,i==3) for i,(k,b,r) in enumerate(zip(("50%","100%","115%","125%"),(.15,s.b0,s.c0,s.d0),res))])
        a=e(t,s.top_+.2,.25)*(1-sm(t,s.quart-.15,.2)); x,y=A("v0"); u,w=A("v1")
        if a>0 and math.hypot(u-x,w-y)>20: s.arrow(c,x,y,u,w,YEL,a,20)
    def sounds(s):
        R,T0,res=s.runs(); E_=[s.b0,s.c0,s.d0,s.yes+.5]; o=[]
        for i,(r,t0) in enumerate(zip(R,T0)):
            o.append((t0,"clack",900.,.35,-.5)); P=r["P"]; d=0.
            for k in range(0,len(P),6):
                d+=abs(P[k][5])*6/600
                if d>.42 and P[k][4]!=1 and t0+k/600<E_[i]: d=0.; o.append((t0+k/600,"tick",430.+14*abs(P[k][5])**1.3,.03+.012*abs(P[k][5]),float(np.clip(P[k][0]/4,-.6,.6))))
            for h,v in r["hit"]:
                if t0+h<E_[i] and v>.3: o+=[(t0+h,"thud",150.,min(.75,.16*v),.1),(t0+h,"wood",240.,min(.6,.11*v),.1)]
            if i<3: o+=[(res[i],"mar",note(3),.34,0.),(res[i]+.14,"mar",note(1),.34,0.)]
        o+=[(res[3]+.09*k,"bell",note(n),.30,.1*k-.1) for k,n in enumerate((8,10,12,15))]; o+=[(b,"mar",note(8+i),.25,-.4) for i,b in enumerate((s.b0,s.c0,s.d0))]; end=s.b["total"]; o+=[(end-1.12+.45*k,"wood",300.+30*k,.35,.3) for k in range(2)]
        return o
    def __init__(s,d): super().__init__(d); R,T0,res=s.runs(); s.UI+=[(a+.15,"whoosh") for a in T0]+[(s.yes+.45,"whoosh")]
if __name__=="__main__": S116(D).cli()
