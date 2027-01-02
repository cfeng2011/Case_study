"""One cut through a bagel, with more and more turns of the knife: what comes after 1, 1½ and 2?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S220(Real):
    LAND=((.30,110.,.55),)
    BEATS=dict(turn=("q","Turn the"),get=("q","and you get"),half=("q","One and a half"),knot=("q","A knot"),two=("q","Two turns"),again=("q","Two rings again"),so=("q","So what"),twohalf=("q","two and a half"),piece=("a","One piece"),star=("a","And it's"),whole_=("w","Whole turns"),addh=("w","Add half"),tied=("w","tied"),three=("x","And with"),seven=("x","the star"))
    HOLD={"q":2.5,"a":1.8,"w":.45,"x":1.2}; SUBT="star"; SUBD=.35
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        def head(a,b,x,y,win=0.):
            g=e(t,a,.22)*(1-sm(t,b-.15,.15)); w=e(t,win,.2) if win else 0.; s.title(c,[x,y if t>=win else "= *?*"],196,108,g,1+.06*pop(t,win,.3)*(1-sm(t,win+.3,.3)) if win else 1)
        head(s.turn-.02,s.half,"*1* turn","= 2 *linked rings!*",s.get); head(s.half-.02,s.two,"*1½* turns","= a *KNOT!*",s.knot); head(s.two-.02,s.so,"*2* turns","= *2 rings* again!",s.again)
        g=e(t,s.so,.25)*(1-sm(t,s.go-.02,.15)); s.title(c,["And with","*2½ turns?*"],196,112,g,1+.05*pop(t,s.twohalf,.3)); s.timer(c,t,372)
        g=e(t,s.go+.03,.25)*(1-sm(t,s.star-.05,.15)); s.title(c,["Still *1 piece* ..."],250,108,g); g=pop(t,s.star+.1,.35)*(1-sm(t,s.whole_-.2,.2)); s.title(c,["*It's a STAR!*"],250,128,min(1,g),max(.01,g))
        g=e(t,s.whole_,.25)*(1-sm(t,s.addh-.05,.15)); s.title(c,["Whole turns:","*always 2 rings*"],196,104,g); g=e(t,s.addh,.25)*(1-sm(t,s.three-.1,.2)); s.title(c,["Half a turn more:","*always a knot*"],196,100,g)
        g=e(t,s.three,.25)*(1-sm(t,s.seven-.02,.12)); s.title(c,["And with","*3½ turns?*"],196,112,g); g=pop(t,s.seven+.1,.35); s.title(c,["3½ turns:","*7 points!*"],196,116,min(1,g),max(.01,g))
        for i,(n,a) in enumerate((("1",s.half),("1½",s.two),("2",s.so))):
            g=pop(t,a+.10,.3)*(1-sm(t,s.go-.10,.2))
            if g>0: x,y=A(f"r{i}"); s.num(c,x,y,n,g)
        for i,n in enumerate(("1 turn","1½ turns","2 turns","2½ turns")):
            g=pop(t,s.whole_+.22+.06*i,.3)*(1-sm(t,s.three-.35,.2)); hot=(i in(0,2) and t<s.addh) or (i in(1,3) and t>=s.addh)
            if g>0: x,y=A(f"q{i}"); s.num(c,x,y,n,g*(1.12 if hot else .92),hot)
        for k,n,a,b in((3,5,s.star+.28,s.whole_-.45),(4,7,s.seven+.38,1e9)):
            P_=[A(f"t{k}{j}") for j in range(n)]; cx=sum(p[0] for p in P_)/n; cy=sum(p[1] for p in P_)/n
            for j,(x,y) in enumerate(sorted(P_,key=lambda p:(math.atan2(p[0]-cx,-(p[1]-cy))+.42)%math.tau)):
                g=pop(t,a+.13*j,.22)*(1-sm(t,b,.15))
                if g>0: s.num(c,x,y+12,str(j+1),g*.86)
    def num(s,c,x,y,n,g,hot=True):
        """a number in a dark disc"""
        c.save(); c.translate(x,y); c.scale(g,g); a=min(1,g); z=54 if len(n)<4 else 46; w=46+(18 if n=="1½" else 0) if len(n)<4 else 24+12.6*len(n)-(6 if "½" in n else 0); c.drawRoundRect(skia.Rect.MakeLTRB(-w,-46,w,46),46,46,P("#0B142B",a)); c.drawRoundRect(skia.Rect.MakeLTRB(-w+7,-39,w-7,39),39,39,P(YEL if hot else "#8C93A8",a)); text(c,n,0,z*.35,z,"#0B142B",a,800,"c"); c.restore()
    def sounds(s):
        o=[(.15+.1*i,"bell",note(8+2*i),.22,-.2+.2*i) for i in range(3)]; C=((s.turn-.05,s.get-.12,16),(s.half+.18,s.knot-.10,10),(s.two+.14,s.again-.10,10),(s.so+.55,s.cd-.10,16),(s.three+.12,s.seven-.14,10))
        for a,b,n in C: o+=[(a-.02,"wood",180.,.45,0)]+[(a+(b-a)*(i+.5)/n,"clack",1250. if i%2 else 1500.,.32,.6*math.sin(math.tau*i/n)) for i in range(n)]
        for k,(a,n) in enumerate(((s.get,3),(s.knot,4),(s.again,4))): o+=[(a+.09*i,"soft",note(4+i+2*k),.32,0) for i in range(6)]+[(a+.35+.09*i,"bell",note(6+2*i+k),.22,0) for i in range(n)]
        v=max(1.,s.star+.55-s.go); o+=[(s.go+.05+.11*i,"soft",note(4+i),.32,0) for i in range(9)]+[(s.go+.35+v*i/16,"mar",note(4+i%8+(i//8)*3),.26,.6*math.sin(math.tau*i/8)) for i in range(17)]+[(s.star+.28+.13*i,"bell",note(7+2*i),.30,-.3+.15*i) for i in range(5)]
        o+=[(s.whole_+.1+.14*i,"mar",note(5+4*i),.35,0) for i in range(2)]+[(s.addh+.1+.14*i,"mar",note(7+4*i),.35,0) for i in range(2)]+[(s.seven+.09*i,"soft",note(5+i),.32,0) for i in range(8)]+[(s.seven+.38+.13*i,"bell",note(6+2*i),.28,-.3+.1*i) for i in range(7)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(x,"whoosh") for x in(s.half-.3,s.two-.32,s.so-.28,s.go,s.whole_-.3,s.three-.3,s.seven-.05)]+[(s.star+.1,"ding"),(s.seven+.1,"ding")]
if __name__=="__main__": S220(D).cli()
