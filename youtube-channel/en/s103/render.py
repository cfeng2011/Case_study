"""Let go of a slinky: the bottom floats until the top arrives."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S103(Real):
    SUBT="arr"; FY=175; SLOWAT=(865,760)
    BEATS=dict(what=("q","What falls"),top_=("q","The top"),bot_=("q","The bottom"),both_=("q","Or both"),tp=("a","The top"),floats=("a","floats"),arr=("a","arrives"),thats=("w","That's"),up=("w","pulls the bottom"),grav=("w","exactly"),quarter=("x","For a"),know=("x","doesn't"))
    HOLD={"a":1.9,"w":1.0,"x":2.0}
    def real(s,t):
        """seconds since the release, the same clock as in the scene"""
        import importlib.util
        if not hasattr(s,"_cl"):
            T=.26069; s._cl=lambda t: 0
            A0=s.go+.15; A1=s.arr+.30; B0=s.quarter+.75; B1=s.total-1.55; s._cl=lambda t: min(1,max(0,(t-A0)/(A1-A0)))*T if t<s.thats-.15 else (min(1,max(0,(t-B0)/(B1-B0)))*T if t>s.quarter+.5 else .1733)
        return s._cl(t)
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["What falls *first?*"],200,118,a); s.timer(c,t,372)
        for i,(k,b) in enumerate((("top",s.top_),("bottom",s.bot_),("both",s.both_))): g=pop(t,b,.3)*(1-sm(t,s.go-.1,.15)); s.tagp(c,k,(215,540,865)[i],1385,54,"#FFFFFF",g)
        g=pop(t,s.tp,.3)*(1-sm(t,s.floats-.15,.15)); s.title(c,["*The top!*"],200,140,min(1,g),max(.01,g))
        g=pop(t,s.floats-.05,.3)*(1-sm(t,s.thats-.1,.2)); s.title(c,["The bottom *floats!*"],200,112,min(1,g),max(.01,g))
        run=s.go+.1<t<s.thats-.2 or t>s.quarter+.6
        g=pop(t,s.go+.15,.3)*(1-sm(t,s.thats-.2,.15))+pop(t,s.quarter+.6,.3)*(t>s.quarter+.5)
        if g>0: x,y=s.SLOWAT; c.save(); c.translate(x,y); c.scale(min(1,g),min(1,g)); rr(c,-132,-78,264,150,34,"#0B142B",.85); text(c,"slow motion",0,-32,36,"#9FC3FF",1,700,"c"); text(c,f"{s.real(t):.2f} s",0,42,66,YEL,1,800,"c"); c.restore()
        bx,by=A("botl"); tx,ty=A("topl"); rx,ry=A("botr")
        g=(pop(t,s.go+.3,.3)*(1-sm(t,s.arr+.25,.15)) if t<s.thats-.2 else pop(t,s.quarter+.8,.3)*(1-sm(t,s.total-1.6,.15)))
        if g>0: p=P("#FFFFFF",.9*min(1,g),6); p.setPathEffect(skia.DashPathEffect.Make([20,16],0)); c.drawLine(bx-70,ry+6,rx+70,ry+6,p); s.tagp(c,"top",tx-85,ty,46,"#FFFFFF",min(1,g)); s.tagp(c,"bottom",bx-105,by-26,46,YEL,min(1,g))
        x0,y0=A("bot"); a=e(t,s.up+.1,.3)*(1-sm(t,s.quarter-.15,.15)); s.arrow(c,x0-78,y0+6,x0-78,y0+6-210*min(1,max(.05,(t-s.up-.1)/.5)),"#FFFFFF",a,22)
        a=e(t,s.grav+.1,.3)*(1-sm(t,s.quarter-.15,.15)); s.arrow(c,x0+78,y0-6,x0+78,y0-6+210*min(1,max(.05,(t-s.grav-.1)/.5)),YEL,a,22)
        a=e(t,s.up,.25)*(1-sm(t,s.quarter-.1,.15)); s.title(c,["Spring pulls *up*"]+(["Gravity pulls *down*"] if t>s.grav else []),185,98,a)
        g=pop(t,s.quarter,.3); s.title(c,["The bottom","*doesn't know!*"] if t>s.know else ["For *1/4 second...*"],185 if t>s.know else 200,112,min(1,g),max(.01,g))
    def sounds(s):
        import numpy as np
        x=np.linspace(0,1,2001); tt=np.sqrt(4/9.81*(x**2/2-x**3/3)); T=tt[-1]; o=[(b+.05,"mar",note(7+i),.34,-.4+.4*i) for i,b in enumerate((s.top_,s.bot_,s.both_))]
        for a,b in((s.go+.15,s.arr+.30),(s.quarter+.75,s.total-1.55)): o+=[(a-.05,"clack",340.,.4,0.)]+[(a+(b-a)*float(np.interp(i/18,x,tt))/T,"tick",700.+45*i,.20+.012*i,(-1)**i*.15) for i in range(1,19)]+[(b+(.2367)/.30,"thud",120.,.7,0.),(b+.2367/.30+.03,"clack",420.,.45,0.),(b+.2367/.30+.22,"clack",560.,.25,.1)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.thats-.1,"whoosh"),(s.quarter-.1,"whoosh"),(s.tp+.1,"ding")]
if __name__=="__main__": S103(D).cli()
