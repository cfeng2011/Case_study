"""The cake that never dries out: cut the middle out, push the rest together (Nature, 1906)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S209(Real):
    LAND=((.30,105.,.7),)
    BEATS=dict(alone=("q","just for"),day=("q","One piece"),how=("q","How do"),dries=("q","never dries"),notl=("a","Not like"),every=("a","Every slice"),two=("a","two open"),cuts=("w","Two cuts"),mid=("w","the middle"),take=("w","Take out"),push=("w","push the"),closed=("w","Closed"),tomo=("x","Tomorrow"),turnit=("x","turn it"),again=("x","do it again"),trick=("x","This trick"),nature=("x","Nature"),y06=("x","nineteen"))
    HOLD={"a":.95,"w":.95,"x":1.9}; SUBT="closed"; SUBD=.30
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.notl-.1,.2)); s.title(c,["How do you cut it, so","it *never dries out?*"],200,92,a,1+.05*pop(t,s.dries,.3)); s.timer(c,t,372)
        for i,(q,col) in enumerate(zip(("MON","TUE","WED","THU","FRI"),("#FFD23F","#7ED957","#4FC3F7","#FF8FC7","#FFA94D"))): g=pop(t,s.day+.12*i,.3)*(1-sm(t,s.notl-.25+.03*i,.15)); s.tagp(c,q,172+168*i,1392+8*(i%2),46,col,g)
        g=pop(t,s.notl,.3)*(1-sm(t,s.every-.08,.15)); s.title(c,["*Not* like this!"],250,122,min(1,g),max(.01,g))
        g=pop(t,s.every,.35)*(1-sm(t,s.cuts-.25,.2)); s.title(c,["2 *open* sides"],250,124,min(1,g),max(.01,g))
        for i in(0,1): g=pop(t,s.two+.15*i,.3)*(1-sm(t,s.cuts-.55,.15)); x,y=A(f"o{i}"); s.tagp(c,"dry!",x+(-235,235)[i],y+120,60,"#FF6B5E",g)
        g=e(t,s.cuts-.1,.25)*(1-sm(t,s.take-.1,.15)); s.title(c,["2 cuts through","the *middle*"],200,108,g)
        g=e(t,s.take,.2)*(1-sm(t,s.closed-.08,.15)); s.title(c,["Take the middle out,","*push* the rest together"],200,84,g)
        g=pop(t,s.closed,.35)*(1-sm(t,s.tomo-.1,.15)); s.title(c,["*Closed!*"],250,140,min(1,g),max(.01,g)); s.markp(c,True,905,222,g,18,38) if g>.02 else None
        g=e(t,s.tomo,.2)*(1-sm(t,s.trick-.1,.15)); s.title(c,["Next day: turn it,","*and do it again*"],182,98,g)
        g=e(t,s.trick,.25); s.title(c,["An idea from","*120 years ago*"],200,108,g)
    def sounds(s):
        k1,k2,c1,c2,d1,d2=s.notl-.12,s.notl+.28,s.cuts+.30,s.cuts+.78,s.again+.16,s.again+.52
        o=[(k,"clack",1250.,.45,0) for k in(k1,k2,c1,c2,d1,d2)]+[(k+.03,"wood",150.,.5,0) for k in(k1,k2,c1,c2,d1,d2)]+[(s.day+.12*i,"mar",note(3+i),.28,-.4+.2*i) for i in range(5)]
        o+=[(s.every+.35+.11*i,"clack",700.+60*i,.16,0) for i in range(10)]+[(s.two+.15*i,"soft",note(2-i),.4,(-.3,.3)[i]) for i in(0,1)]
        o+=[(s.take+.62,"mar",note(7),.3,0),(s.push+.26,"thud",120.,.6,0),(s.d2_ if hasattr(s,"d2_") else d2+.86,"thud",120.,.55,0)]+[(s.closed+.1*i,"bell",note(6+2*i),.28,0) for i in range(3)]+[(s.trick+.75,"wood",130.,.5,0)]+[(s.nature+.1*i,"bell",note(7+2*i),.24,0) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.every-.15,"whoosh"),(s.cuts-.5,"whoosh"),(s.take-.1,"whoosh"),(s.closed,"ding"),(s.turnit-.1,"whoosh"),(s.again+.62,"whoosh"),(s.trick+.25,"whoosh")]
if __name__=="__main__": S209(D).cli()
