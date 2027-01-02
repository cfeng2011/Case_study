"""Can you fill this cup to the top? The greedy cup of Pythagoras."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S215(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(half_=("q","Half full"),more=("q","But a little"),runs=("a","It runs out"),every=("a","Everything"),inside=("w","Inside"),below=("w","As long"),nothing=("w","nothing"),over=("x","But once"),falls=("x","it falls"),pulls=("x","and pulls"),greedy=("x","So don't"))
    HOLD={"q":3.05,"a":1.0,"w":.35,"x":1.75}; SUBT="greedy"; SUBD=.5
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; k=(A("r")[0]-A("l")[0])/251
        a=e(t,-1,.25)*(1-sm(t,s.runs-.3,.2)); s.title(c,["Can you fill this cup","*to the top?*"],200,104,a,1+.05*pop(t,s.more,.3)); s.timer(c,t,372)
        x,y=A("half"); g=pop(t,s.half_+.3,.3)*(1-sm(t,s.runs-.4,.2)); g>0 and s.tagp(c,"half",x+78*k,y,48*k,"#FFFFFF",g)
        def one(L,b,en,y=250,size=100): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["It runs out *below!*"],s.runs,s.every-.02); one(["*Everything* is gone!"],s.every,s.inside-.2,250,100); one(["Inside: *a bent tube*"],s.inside,s.below+.1,250,100); one(["Below the bend:","*nothing happens*"],s.below+.2,s.over-.05,200,100); one(["Over the bend: *whoosh!*"],s.over+.35,s.pulls-.05,250,88); one(["It pulls *all* of it along"],s.pulls,s.greedy-.1,250,88); one(["Don't be *greedy!*"],s.greedy,1e9,250,116)
        a=e(t,s.inside+.55,.3)*(1-sm(t,s.greedy-.4,.2))
        if a>0:
            (x0,y0),(x1,y1)=A("lineL"),A("lineR"); p=skia.Paint(Color4f=C4("#101C4A",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap,PathEffect=skia.DashPathEffect.Make([22,20],0)); c.drawLine(x0,y0,x1,y0,p); s.tagp(c,"the bend",x0+118,y0-58,42*k,"#101C4A",pop(t,s.inside+.7,.3)*(1-sm(t,s.greedy-.4,.2)),"#FFFFFF")
    def sounds(s):
        S1,E1=s.runs-.02,s.every+.80; S2,E2=s.over+.66,s.greedy+.05; P=((.35,s.half_+.50),(s.runs-.95,S1+.40),(s.inside+.45,s.nothing-.1),(s.over-.05,S2+.40)); o=[(.05,"wood",300.,.4,0)]
        for j,(a,b) in enumerate(P): n=int((b-a-.3)/.07); o+=[(a+.35+.07*i,"mar",note(1+int(i*6/max(1,n))+(i%2)),.17,.25) for i in range(n)]      # pouring: higher and higher
        for S_,E_ in((S1,E1),(S2,E2)): o+=[(S_+.28+.045*i,"soft",[520.,610.,470.,700.][i%4],.26,(-.2,.2)[i%2]) for i in range(int((E_-S_)/.045))]+[(E_+.15+.16*i,"mar",note(3-i),.3,0) for i in range(3)]
        o+=[(s.inside+.1,"bell",note(8),.35,0),(s.nothing+.1,"wood",300.,.4,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.runs+.1,"whoosh"),(s.falls-.1,"whoosh")]
if __name__=="__main__": S215(D).cli()
