"""A small balloon and a big balloon on one pipe: which way does the air go?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S195(Real):
    SUBT="into"; SUBD=.45; BY=408; FY=0; HOLD={"a":.70,"w":.70,"x":1.5}
    BEATS=dict(onebig=("q","one big"),open_=("q","open the"),which=("q","Which way"),into=("a","Into"),smaller=("a","The small"),know=("w","You know"),first=("w","the first"),squeeze=("w","A small"),most=("w","the most"),pushes=("w","So it pushes"),soap=("x","Soap"),eats=("x","The big one"))
    def draw(s,c,t):
        s.shade(c,0,430,.60); s.shade(c,1920,1330,.45); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Open the valve: which","way does the *air* go?"],185,104,-1,s.go-.05); s.timer(c,t,372)
        T(["Into the *big* one!"],205,122,s.into-.05,s.smaller-.12,1); T(["The small one gets","*even smaller*"],185,110,s.smaller,s.know-.4)
        T(["The first puffs are","the *hardest*"],185,110,s.first-.15,s.squeeze-.35); T(["A small balloon","*squeezes harder*"],185,112,s.squeeze,s.pushes-.12); T(["It pushes its air","to the *big* one"],185,112,s.pushes,s.soap-.4)
        T(["Soap bubbles","do it, *too!*"],185,118,s.soap,s.eats-.15); T(["The big one *eats*","the small one!"],185,110,s.eats,s.total+1)
        x,y=A("pipe"); g=1-sm(t,s.go-.12,.14)
        for b,d,col in((s.which+.05,-1,"#8FD0FF"),(s.which+.30,1,YEL)):
            k=e(t,b,.25)*g
            if k>0: s.arrow(c,x+d*50,y+62,x+d*(50+290*k),y+62,col,k,26)
        k=e(t,s.into-.05,.3)*(1-sm(t,s.know-.45,.15))+e(t,s.pushes+.1,.3)*(1-sm(t,s.soap-.45,.15))
        if k>0: s.arrow(c,x-200,y+62,x-200+420*k,y+62,YEL,min(1,k),30)
        # how hard the skins squeeze: arrows from outside
        k=e(t,s.squeeze+.15,.3)*(1-sm(t,s.pushes-.15,.15))
        if k>0:
            for key,rk,L,w,n,col in(("A","rA",92,18,8,YEL),("B","rB",46,11,8,"#FFFFFF")):
                x,y=A(key); r=abs(A(rk)[0]-x); b=1+.10*math.sin(7*t)
                for i in range(n):
                    a=math.tau*i/n+.2
                    if math.sin(a)>.75: continue      # not where the pipe is
                    p=r+30; s.arrow(c,x+(p+L*k*b)*math.cos(a),y+(p+L*k*b)*math.sin(a),x+p*math.cos(a),y+p*math.sin(a),col,k,w)
    def sounds(s):
        o=[(.15,"mar",note(8),.4,-.4),(s.onebig,"mar",note(4),.45,.4),(s.open_,"wood",600.,.5,0.),(s.which+.05,"mar",note(5),.35,-.3),(s.which+.30,"mar",note(7),.35,.3),(s.go+.05,"wood",760.,.7,0.)]
        rng=np.random.default_rng(3)
        for a,b in((s.go+.2,s.go+2.2),(s.pushes+.1,s.pushes+2.0)): o+=[(a+.045*j,"soft",float(rng.uniform(2400,4200)),.05*math.sin(math.pi*min(1,(.045*j)/(b-a))),.0) for j in range(int((b-a)/.045))]
        o+=[(s.smaller+.6,"bell",note(9),.3,.3),(s.smaller+.75,"bell",note(11),.3,.3)]
        u0,L=s.know-.28+.35,(s.squeeze-.25)-(s.know-.28)-.55
        for a,b,f in((0,.16,1),(.20,.36,1),(.41,.56,1),(.60,.74,.6),(.78,.92,.6)): o+=[(u0+L*a+.05*j,"soft",float(rng.uniform(900,1500)),.10,-.1) for j in range(int(L*(b-a)/.05))]
        o+=[(s.eats-.35+.02+.27*i+.35,"mar",note(12-i),.35,(-.4,.4)[i%2]) for i in range(7)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.into-.05,"ding"),(s.know-.28,"whoosh"),(s.squeeze-.25,"whoosh"),(s.soap-.28,"whoosh")]
if __name__=="__main__": S195(D).cli()
