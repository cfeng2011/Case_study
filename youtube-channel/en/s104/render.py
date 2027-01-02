"""Jump through a postcard: cut it in, out, in, out and once along the middle."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S104(Real):
    SUBT="pull"; SUBD=2.0; FY=-1125
    BEATS=dict(hole=("q","Can you"),big=("q","big"),jump=("q","jump"),yes=("a","Yes"),in1=("a","in,"),then_=("a","Then"),middle=("a","middle"),pull=("a","pull"),one=("w","It's"),long_=("w","long"),cut2=("x","Cut a real"),six=("x","six"),even=("x","Even"))
    HOLD={"a":3.2,"w":.9,"x":2.1}
    def cuts(s): i0=s.yes+.85; return i0,(s.then_-.15-i0)/11,s.then_+.25,s.middle+.45
    def line(s,c,a,b,f):
        """dashed cut from a to b, drawn up to the part f"""
        if f<=0: return
        x0,y0=a; x1,y1=b; x1,y1=x0+(x1-x0)*f,y0+(y1-y0)*f
        for col,w,al in(("#05080F",13,.55),("#FFFFFF",7,1.)): p=P(col,al,w); p.setPathEffect(skia.DashPathEffect.Make([17,13],0)); c.drawLine(x0,y0,x1,y1,p)
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Can you *jump*","through a postcard?"],185,104,a); s.timer(c,t,372)
        g=pop(t,s.yes-.05,.3)*(1-sm(t,s.yes+.55,.2)); s.title(c,["*Yes!*"],205,160,min(1,g),max(.01,g))
        g=pop(t,s.yes+.75,.3)*(1-sm(t,s.pull-.15,.2)); n=1 if t<s.then_ else 5; s.title(c,["*Cut* like this"] if n<5 else ["once along the *middle*"],200,104 if n<5 else 92,min(1,g),max(.01,g))
        if t<s.pull+.05 and t>s.yes+.5:
            i0,dt,m0,m1=s.cuts()
            for k in range(1,12):
                f=(t-i0)/dt-(k-1); f=max(0,min(1,f))
                if k%2: s.line(c,A(f"l{k}"),A(f"h{k}"),min(1,max(0,(f-.16)/.68)))
                else:
                    (x,yh),(_,ym)=A(f"h{k}"),A(f"m{k}"); yl=A(f"l{k}")[1]; yt=A(f"t{k}")[1]; s.line(c,(x,yt),(x,ym),min(1,f/.37)); s.line(c,(x,yh),(x,yl),min(1,max(0,(f-.63)/.37)))
            s.line(c,A("ma"),A("mb"),max(0,min(1,(t-m0)/(m1-m0))))
        g=pop(t,s.pull,.3)*(1-sm(t,s.pull+1.5,.2)); s.title(c,["*Pull!*"],205,150,min(1,g),max(.01,g))
        g=pop(t,s.pull+1.9,.3)*(1-sm(t,s.one-.1,.2)); s.title(c,["*It fits!*"],205,150,min(1,g),max(.01,g))
        g=pop(t,s.one,.3)*(1-sm(t,s.cut2-.1,.2)); s.title(c,["Still *one piece*","of paper"],185,112,min(1,g),max(.01,g))
        g=pop(t,s.cut2,.3); L=["A real postcard:","*6 feet* around!"] if t>s.six-.05 else ["A real postcard:"]; s.title(c,L,185,108,min(1,g),max(.01,g))
    def sounds(s):
        i0,dt,m0,m1=s.cuts(); o=[(.27,"thud",120.,.8,0.),(.28,"clack",520.,.35,0.),(.69,"soft",note(1),.45,0.)]
        for k in range(11): o+=[(i0+k*dt+.03,"tick",900.+60*(k%2),.40,-.35+.07*k),(i0+k*dt+.09,"clack",1150.+70*(k%2),.24,-.35+.07*k)]
        o+=[(m0+(m1-m0)*j/5,"clack",1050.,.26,.3-.12*j) for j in range(6)]+[(m0+(m1-m0)*j/5-.05,"tick",880.,.36,.3-.12*j) for j in range(6)]; J=(s.pull+2.30,s.one+.35,s.cut2+.9)
        for i,j in enumerate(J): o+=[(j,"soft",note(5+i),.5,0.),(j+.53,"mar",note(9+2*i),.45,0.),(j+1.,"thud",115.+12*i,.55,(0,.3,-.3)[i])]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.pull+.05,"whoosh"),(s.pull+2.3,"whoosh"),(s.one+.35,"whoosh"),(s.cut2+.9,"whoosh"),(s.yes,"ding")]
if __name__=="__main__": S104(D).cli()
