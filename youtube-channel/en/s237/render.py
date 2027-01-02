"""New or used battery? Drop them: the used one bounces. But it isn't empty yet."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"
class S237(Real):
    BEATS=dict(same=("q","They look exactly"),howc=("q","How can you"),a_=("a","Drop them"),bnc=("a","The used"),insi=("w","Inside a new"),grai=("w","tiny grains"),soak=("w","It soaks"),bean=("w","like a beanbag"),asyo=("w","But as you"),cera=("w","a hard ceramic"),grow=("w","The grains grow"),spri=("w","gets springy"),dont=("x","But don't"),long=("x","It bounces"),empt=("x","before it's empty"),only=("x","So a bounce"),notn=("x","it's not new"))
    HOLD={"q":1.62,"a":1.15,"w":1.0,"x":1.9}; SUBT="a_"; SUBD=.9; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); main=t<s.insi-.16 or t>=s.dont-.16
        s.title(c,["*Exactly* the same"],236,104,e(t,s.same,.2)*off(s.howc-.06)); s.title(c,["How can you tell,","*without a gadget?*"],176,98,e(t,s.howc,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.bnc-.06); s.title(c,["*Drop* them!"],236,132,min(1,g),.8+.2*g); g=pop(t,s.bnc,.3)*off(s.insi-.2); s.title(c,["The *used* one bounces!"],236,88,min(1,g),.8+.2*g)
        s.title(c,["New: a *soft paste*","with grains of zinc"],196,96,e(t,s.insi,.25)*off(s.soak-.06)); s.title(c,["*Soaks up* the hit"],236,104,e(t,s.soak,.25)*off(s.asyo-.15)); s.title(c,["Used: zinc turns into","*hard ceramic*"],196,92,e(t,s.asyo,.25)*off(s.grow-.06)); g=pop(t,s.grow,.3)*off(s.dont-.25); s.title(c,["Grains grow together:","*springy!*"],196,92,min(1,g),.8+.2*g)
        s.title(c,["*Don't* throw it away!"],236,92,e(t,s.dont,.25)*off(s.long-.06)); s.title(c,["It bounces *long*","*before it's empty*"],196,98,e(t,s.long,.25)*off(s.only-.06)); g=pop(t,s.only,.3); s.title(c,["Not new,","*but not empty!*"],196,112,min(1,g),.8+.2*g)
        if t<s.a_+.06:
            for k in("n","u"): x,y=A(k); s.tagp(c,"?",x,y+20,76,YEL,1.,DARK)
        g=pop(t,s.a_+.06+.5+.55,.3)*off(s.insi-.3)
        if g>0 and main:
            for k,tx,col in(("nb","new","#8FF0B4"),("ub","used","#FF9AA2")): x,y=A(k); s.tagp(c,tx,x,y+44,64,col,min(1,g),DARK)
        if t>=s.dont-.1:
            a=off(s.total-2.5,.2)
            for k,tx,col in(("nb","new","#8FF0B4"),("ub","used","#FF9AA2")): x,y=A(k); s.tagp(c,tx,x,y+44,64,col,a,DARK)
            g=pop(t,s.dont+.35,.25)*off(s.long-.45)
            if g>0: x,y=A("bin"); s.markp(c,False,x,y,min(1,g),22,62)
        if not main:
            new=t<s.asyo-.12; g=pop(t,(s.grai if new else s.cera)-.1,.3)
            if g>0: x,y=A("gr"); tx="zinc, loose" if new else "ceramic"; s.arrow(c,x+250,y-190,x+20,y-30,YEL if new else "#FFFFFF",min(1,g),14); s.tagp(c,tx,x+ (238 if new else 250),y-225,52,YEL if new else "#FFFFFF",min(1,g),DARK)
            g=pop(t,s.bean-.05,.3)*off(s.asyo-.2)
            if g>0: s.tagp(c,"thud.",290,1180,64,"#8FF0B4",min(1,g),DARK)
            g=pop(t,s.spri+.05,.3)
            if g>0: s.tagp(c,"boing!",290,1180,72,"#FF9AA2",min(1,g),DARK)
    def sounds(s):
        H=s.a_+.06+.5; o=[(.05,"wood",300.,.5,-.3),(.18,"wood",300.,.5,.3),(s.same,"bell",note(4),.22,0),(s.howc,"bell",note(6),.24,0),(H,"thud",80.,1.,-.3),(H+.01,"clack",300.,.55,-.3)]
        def bo(t0,h,e_,p=.3,f=760,n=5):
            r=[(t0,"clack",f,.9,p),(t0+.01,"mar",note(7),.34,p)]; h*=e_; u=0
            for i in range(n): u+=2*math.sqrt(2*h/22.); r+=[(t0+u,"clack",f+60*i,.75-.12*i,p),(t0+u+.01,"mar",note(9+2*i),.30-.05*i,p)]; h*=e_
            return r
        T=math.sqrt(2*.80/22.); o+=bo(H,2.30,.50)+[(s.insi,"bell",note(5),.22,0),(s.grai,"tick",1500,.4,.1),(s.soak+.10+T,"thud",80.,1.,0),(s.asyo,"bell",note(4),.22,0)]+[(s.cera-.2+.13*i,"tick",1300+110*i,.28,0) for i in range(11)]+[(s.grow,"mar",note(8),.30,0)]+bo(s.spri-.55+T,.80,.62,0.,800,5)
        return o+[(s.dont+.20,"thud",150.,.7,.3),(s.dont+.4,"wood",190.,.8,.3),(s.long-.5,"wood",260.,.5,.3),(s.long+.49,"clack",900.,.6,.3),(s.empt-.1,"bell",note(12),.36,.3),(s.empt+.05,"mar",note(9),.32,.3),(s.only,"bell",note(7),.24,0),(s.notn,"bell",note(11),.30,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.insi-.22,"whoosh"),(s.asyo-.2,"whoosh"),(s.dont-.22,"whoosh")]
if __name__=="__main__": S237(D).cli()
