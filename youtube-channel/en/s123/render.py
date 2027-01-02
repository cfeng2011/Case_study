"""Everyone on Earth in one box"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S123(Real):
    THINK=.05; SUBT="k4"; SUBD=1.1; BY=436; HOLD={"q":.35,"a":.35,"b":.55,"c":1.1,"d":.9,"e":1.0,"w":1.3}
    BEATS=dict(big=("q","How big"),k0=("a","One person"),k1=("b","A thousand"),k2=("c","A million"),k3=("d","A billion"),all_=("e","all eight"),k4=("e","One kilo"),times_=("w","A thousand"),ten_=("w","only ten"))
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.45); A=s.an; f=min(1,max(0,t/.01+1))
        s.title(c,["Everyone on Earth","in *one box*"],185,122,1-sm(t,s.big-.12,.12)); g=pop(t,s.big,.25)*(1-sm(t,s.k0-.25,.15)); s.title(c,["*How big*","is that box?"],185,140,min(1,g),max(.01,g))
        a=sm(t,.35,.25)*(1-sm(t,s.k0-.35,.15)); (x0,y0),(x1,y1)=A("ea"),A("bm"); a>0 and s.arrow(c,x0-120,y0+125,x1+75,y1-65,YEL,a,18)
        for L,b,z in((["1 person","*0.5 m* (1.6 ft)"],s.k0,s.k1),(["1,000 people","*5 m* (16 ft)"],s.k1,s.k2),(["1 million","*50 m* (164 ft)"],s.k2,s.k3),(["1 billion","*500 m* (1,640 ft)"],s.k3,s.b["all_"]),(["All 8 billion","*1 km* (0.62 miles)"],s.k4-.05,s.times_),(["1,000× the people","= only *10× the size*"],s.times_,1e9)): g=pop(t,b,.25)*(1-sm(t,z-.14,.12)); s.title(c,L,185,126,min(1,g),max(.01,g))
        g=pop(t,s.b["all_"],.25)*(1-sm(t,s.k4-.17,.12)); s.title(c,["All *8 billion*","of us?"],185,140,min(1,g),max(.01,g))
        K_=[s.k1,s.k2,s.k3,s.b["all_"]]
        for j,(k,b) in enumerate(zip(("lamp post","15 floors","Empire State Building","Burj Khalifa"),K_)):
            x,y=A(f"r{j+1}"); z=K_[j+1]-.12 if j<3 else 1e9; g=pop(t,b+(.95 if j<3 else 1.35),.25)*(1-sm(t,z-.1,.1)); w=tw(k,36)+34; s.tagp(c,k,min(x,1062-w/2),y-52,36,"#FFFFFF",g)
    def sounds(s):
        o=[(.28+.058*i,"mar",note((i*3)%8+i//7),.15,-.45+.02*i) for i in range(28)]+[(.28+.058*i,"wood",230.+18*(i*5%9),.16,-.45+.02*i) for i in range(28)]
        for m,k in enumerate((s.k1,s.k2,s.k3)): o+=[(k+.12+.082*j+.12,"wood",210.*1.09**j,.34,-.2+.02*j) for j in range(10)]+[(k+.12+.082*j+.12,"mar",note(j+m),.20,-.3+.06*j) for j in range(10)]+[(k+.95,"mar",note(7+m),.25,.4)]
        a=s.b["all_"]; o+=[(a+.10+.13*i+.17,"wood",200.+22*i,.42,-.2+.05*i) for i in range(1,8)]+[(a+.10+.13*i+.17,"mar",note(i+4),.22,0.) for i in range(1,8)]+[(s.k4+.02+.08*i,"bell",note(n),.30,-.3+.15*i) for i,n in enumerate((7,9,11,14,16))]
        return o+[(s.k0+.25,"thud",130.,.5,-.3),(s.k0+.29,"soft",note(4),.4,-.3),(s.ten_,"mar",note(9),.3,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.b[k]-.12,"whoosh") for k in("k1","k2","k3","all_")]+[(s.k0-.35,"whoosh")]
if __name__=="__main__": S123(D).cli()
