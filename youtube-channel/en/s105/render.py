"""A quarter through a hole as big as a dime."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import numpy as np
class S105(Real):
    CUT=(("half","end"),); SUBT="drops"; SUBD=.6
    BEATS=dict(dime_=("q","dime"),can=("q","Can a"),tear=("q","without"),yes=("a","Yes"),fold_=("a","Fold"),inside=("a","inside"),stuck=("a","It's stuck"),lift=("a","Now lift"),drops=("a","drops"),thats=("w","That's"),slot=("w","long"),longer=("w","longer"),wide_=("w","wide"),half=("x","Half"))
    HOLD={"a":1.5,"w":1.9,"x":1.6}
    def dd(s,t):
        if not hasattr(s,"_z"): s._z=np.load(WD+"/s105/sim.npz")
        return s._z
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["A *quarter* through","a *dime*-sized hole?"],185,102,a); s.timer(c,t,372)
        g=pop(t,s.yes-.05,.3)*(1-sm(t,s.fold_-.15,.15)); s.title(c,["*Yes!*"],205,160,min(1,g),max(.01,g))
        g=pop(t,s.fold_,.3)*(1-sm(t,s.stuck-.15,.15)); s.title(c,["1. *Fold* it"],205,130,min(1,g),max(.01,g))
        g=pop(t,s.stuck,.25)*(1-sm(t,s.lift-.1,.15)); s.title(c,["Stuck!"],205,140,min(1,g),max(.01,g))
        g=pop(t,s.lift,.3)*(1-sm(t,s.drops+.2,.15)); s.title(c,["2. *Lift* the ends"],205,112,min(1,g),max(.01,g))
        g=pop(t,s.drops+.35,.3)*(1-sm(t,s.thats-.1,.2)); s.title(c,["*It fits!*"],205,150,min(1,g),max(.01,g))
        g=pop(t,s.thats+.2,.3); s.title(c,["The round hole","becomes a *slot*"] if t<s.longer-.1 else ["The slot is *longer*","than the quarter"],185,104,min(1,g),max(.01,g))
        if t>s.thats+.55:
            (x0,y0),(x1,y1)=A("i0"),A("i1"); g=pop(t,s.thats+.6,.3); gone=sm(t,s.longer+.42,.15); y=max(y0,y1)+26; k=s.slot_(t)
            for col,w in(("#05080F",16),(YEL,8)): p=P(col,.9*min(1,g),w); c.drawLine(x0,y,x1,y,p); c.drawLine(x0,y-20,x0,y+20,p); c.drawLine(x1,y-20,x1,y+20,p)
            s.tagp(c,f"{k:.2f} in",(x0+x1)/2,y+72,60,YEL,g)
            (a0,b0),(a1,b1)=A("ql"),A("qr"); h=g*(1-gone)
            if h>0: s.tagp(c,"0.96 in",(a0+a1)/2,b0-100,50,"#FFFFFF",h)
    def slot_(s,t):
        z=s.dd(t); d,zc=z["d"],z["z"]; KF=int(np.argmax(zc<zc[0]-1.15)); a,b=s.thats+.75,s.longer+.55; k=4+(KF-4)*max(0,min(1,(t-a)/(b-a))) if t<b else min(len(d)-1,KF+(t-b)*30); return float(np.interp(k,np.arange(len(d)),d))
    def sounds(s):
        return [(.33,"clack",900.,.7,0.),(.35,"bell",1700.,.25,0.),(.77,"clack",840.,.6,0.),(.79,"bell",1600.,.2,0.),(s.dime_+.05,"clack",1250.,.35,0.),(s.dime_+1.32,"clack",1500.,.45,-.1),(s.dime_+1.46,"clack",1700.,.3,-.1),(s.can+.72,"clack",620.,.5,0.),(s.can+1.16,"clack",600.,.42,0.),(s.can+1.6,"clack",580.,.3,0.),(s.fold_+.5,"clack",900.,.3,0.),(s.stuck,"wood",300.,.5,0.),(s.stuck+.18,"wood",290.,.35,0.)]+[x for b in(s.drops+.15,s.longer+.55) for x in((b+.05,"soft",note(4),.45,0.),(b+.72,"clack",980.,.65,0.),(b+.95,"clack",1080.,.45,0.),(b+1.15,"clack",1180.,.35,0.),(b+1.28,"clack",1260.,.25,0.))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.inside,"whoosh"),(s.lift,"whoosh"),(s.thats-.05,"whoosh"),(s.drops+.3,"ding")]
if __name__=="__main__": S105(D).cli()
