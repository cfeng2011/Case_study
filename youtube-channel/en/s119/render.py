"""1, 64 or 4,096 gold balls: the same gold."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S119(Real):
    SUBT="tie"; SUBD=1.3; HOLD={"a":2.5,"b":.75,"w":.30,"x":1.8}
    BEATS=dict(keep=("q","You can keep"),which=("q","Which one"),melt_=("a","Let's melt"),tie=("b","It's a tie"),pct=("b","Fifty"),every=("w","Every ball"),fills=("w","And a ball"),small=("w","no matter"),mill=("x","So a million"),one_=("x","than one"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["You can keep *one* box:","which has the *most gold?*"],185,96,a); s.timer(c,t,372)
        for i,(k,b) in enumerate((("1 ball",.35),("64 balls",.75),("4,096 balls",1.15))): x,y=A(f"b{i}"); g=pop(t,b,.25); s.tagp(c,k,x,y+52,44,"#FFFFFF",g)
        g=pop(t,s.melt_,.3)*(1-sm(t,s.tie-.1,.12)); s.title(c,["Let's *melt it!*"],215,140,min(1,g),max(.01,g))
        g=pop(t,s.tie,.3)*(1-sm(t,s.pct-.05,.12)); s.title(c,["It's a *tie!*"],215,160,min(1,g),max(.01,g))
        g=pop(t,s.pct,.3)*(1-sm(t,s.every-.1,.15)); s.title(c,["Always *52%* full"],215,140,min(1,g),max(.01,g))
        x0,y0=A("e0"); x1,y1=A("e1"); a=e(t,s.tie+.1,.3)*(1-sm(t,s.every-.65,.2))
        if a>0:
            P_=skia.Paint(Color4f=C4("#FFFFFF",.95*a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap); P_.setPathEffect(skia.DashPathEffect.Make([22,18],0)); u=sm(t,s.tie+.1,.5); c.drawLine(x0,y0,x0+(x1-x0)*u,y1,P_)
            for i in range(3): x,y=A(f"l{i}"); g=pop(t,s.pct+.1*i,.25)*(1-sm(t,s.every-.65,.2)); s.tagp(c,"52%",x,y-54,48,YEL,g)
        for L,b,z in((["Every ball sits in","*its own cube*"],s.every,s.fills),(["A ball fills *52%*","of its cube"],s.fills,s.mill),(["1,000,000 tiny balls","= *1 big ball*"],s.mill,1e9)): g=pop(t,b,.3)*(1-sm(t,z-.1,.15)); s.title(c,L,185,106,min(1,g),max(.01,g))
        for i in range(2): x,y=A(f"c{i}"); g=pop(t,s.fills+.35+.25*i,.25)*(1-sm(t,s.mill-.1,.15)); s.tagp(c,"52%",x,y,50 if i==0 else 50,YEL,g)
        x,y=A("c2"); g=pop(t,s.small+.1,.25)*(1-sm(t,s.mill-.1,.15)); s.tagp(c,"52%",x,y,50,YEL,g)
    def sounds(s):
        o=[(b,"mar",note(k),.30,p) for b,k,p in((.35,5,-.4),(.75,7,0.),(1.15,9,.4))]+[(s.tie,"mar",note(11),.45,0.)]+[(s.pct+.1*i,"bell",note(9+2*i),.28,-.3+.3*i) for i in range(3)]
        o+=[(s.melt_+.5+.13*i,"soft",note([1,4,2,6,3,5,0][i%7]),.22+.01*i,(-.5,.3,0.,.5,-.2)[i%5]) for i in range(25)]; o+=[(s.fills+.35+.25*i,"wood",330.+40*i,.35,-.3+.3*i) for i in range(2)]+[(s.small+.1,"wood",420.,.35,.3),(s.mill,"mar",note(12),.3,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.melt_+.2,"whoosh"),(s.every-.55,"whoosh")]
if __name__=="__main__": S119(D).cli()
