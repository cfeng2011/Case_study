"""Seven nights, seven links, one cut."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S78(Real):
    SUBT="now"
    CUT=(("two","end"),)
    BEATS=dict(seven=("q","Seven nights"),chain=("q","All you have"),links=("q","seven links"),pay=("q","and you pay"),cutq=("q","But you may"),which=("q","Which one"),third=("a","The third"),now=("a","Now you have"),two2=("a","two links"),four=("a","and four"),n1=("a","Night one"),n2=("a","Night two"),back=("a","and take the"),n3=("w","Night three"),n4=("w","Night four"),back4=("w","and take the"),every=("w","One, two"),upto=("w","up to seven"),two=("x","With two"),stay=("x","you could"))
    HOLD={"a":.25,"w":1.0,"x":1.5}; DISP=[("Seven nights","7 nights"),("seven links","7 links"),("cut just one link","cut just 1 link"),("have one link","have 1 link"),("two links","2 links"),("and four","and 4"),("Night one","Night 1"),("Night two","Night 2"),("Night three","Night 3"),("Night four","Night 4"),("give the four","give the 4"),("One, two, and four","1, 2, and 4"),("up to seven","up to 7"),("two cuts","2 cuts"),("twenty-three nights","23 nights")]
    def nights(s): return [s.n1+.95,s.n2+.95,s.n3+.95,s.n4+.95,s.every+.72,s.every+1.60,s.every+2.60]
    def moon(s,c,x,y,r,on,z=1.):
        p=skia.Path(); p.addCircle(0,0,r); q=skia.Path(); q.addCircle(r*.52,-r*.30,r*.86); m=skia.Op(p,q,skia.PathOp.kDifference_PathOp); c.save(); c.translate(x,y); c.scale(z,z); c.drawPath(m,P("#05080F",.75,12)); c.drawPath(m,P(YEL if on else "#4A5C93")); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.66); s.shade(c,1920,1330,.50); A=s.an; N=s.nights(); n=sum(t>=q for q in N); a0=1-sm(t,s.two-.2,.25)
        if a0>0:
            for i in range(7):
                g=pop(t,s.seven+.05+.09*i,.3); on=t>=N[i]; k=1+.45*math.exp(-6*(t-N[i])) if on else 1.; g>0 and s.moon(c,512+(i-3)*100,516,27,on,min(1.,g)*k*max(.01,a0))
        for i in range(7):
            a=pop(t,s.links+.02+.10*i,.3)*(1-sm(t,s.third-.1,.2)); x,y=A(f"k{i}"); s.tagp(c,str(i+1),x,y-68,46,"#FFFFFF",a)
        a=1-sm(t,s.cutq-.1,.2); s.title(c,["7 nights, 7 links, *1 cut*"],196,96,a)
        a=e(t,s.cutq,.25)*(1-sm(t,s.third-.1,.2)); s.title(c,["Which link do you *cut*?"],196,100,a); s.timer(c,t,372)
        g=pop(t,s.third+.42,.35)*(1-sm(t,s.now-.1,.2)); s.title(c,["Link *number 3!*"],196,118,min(1,g),max(.01,g))
        for k,x_,q in(("B","1",s.now+.75),("A","2",s.two2+.1),("C","4",s.four+.1)):
            x,y=A(k); g=pop(t,q,.3)*(1-sm(t,s.two-.25,.2)); s.tagp(c,x_,x,y,56,YEL,g)
        a=e(t,s.n1,.2)*(1-sm(t,s.two-.2,.2)); k=min(7,max(1,n+ (0 if n==7 else (1 if t<s.every else 1)))); starts=[s.n1,s.n2,s.n3,s.n4,s.every,s.every+1.0,s.every+2.0]; k=sum(t>=q for q in starts); how=["","1","2","2 + 1","4","4 + 1","4 + 2","4 + 2 + 1"]
        if k and a>0: z=1+.12*math.exp(-8*(t-starts[k-1])); s.title(c,[f"Night {k}:  *{how[k]}*"],196,112,a,z)
        g=pop(t,s.stay+.35,.35); s.title(c,["2 cuts:","*23 nights!*"],200,124,min(1,g),max(.01,g))
        for lab,i,q in(("3",1,.0),("1",3,.12),("6",7,.24),("1",10,.36),("12",17,.48)): x,y=A(f"c{i}"); s.tagp(c,lab,x,y-60,50,YEL,pop(t,s.two+1.0+q,.3))
    def sounds(s):
        o=[(.38,"clack",1900.,.5,0.),(.46,"clack",2300.,.35,.2)]+[(s.seven+.05+.09*i,"mar",note(4+i),.28,-.5+.16*i) for i in range(7)]+[(s.links+.02+.10*i,"mar",note(7+i),.34,-.5+.16*i) for i in range(7)]
        o+=[(s.cutq+.6+.0,"clack",900.,.3,.3),(s.cd+.55,"clack",800.,.3,-.4),(s.cd+1.2,"clack",850.,.3,.5),(s.third+.42,"clack",2600.,.8,-.1),(s.third+.44,"wood",240.,.8,-.1),(s.now+.55,"clack",2100.,.5,0.)]
        for i,q in enumerate(s.nights()): o+=[(q,"bell",note(9+[0,1,2,4,5,6,7][i]),.42,.35),(q+.03,"clack",2000.+90*i,.45,0.)]
        o+=[(s.two+.10+.03*i,"clack",1700.+25*i,.22,-.5+.045*i) for i in range(23)]+[(s.two+1.0+.12*i,"mar",note(7+2*i),.40,-.3+.15*i) for i in range(5)]+[(s.stay+.35,"bell",note(14),.4,.0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.cutq+.1,"whoosh"),(s.third+.42,"ding"),(s.now-.05,"whoosh"),(s.n4+.45,"whoosh"),(s.two-.15,"whoosh")]
if __name__=="__main__": S78(D).cli()
