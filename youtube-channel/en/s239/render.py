"""A ball comes out of a curved tube: does it keep curving, go straight on or swing outward?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; COL=("#FF9ACB","#FFE14D","#7CF5BE")
class S239(Real):
    BEATS=dict(whic=("q","Which way"),A_=("q","A:"),B__=("q","B:"),C_=("q","C:"),a_=("a","B!"),ever=("a","every single"),insi=("w","Inside the tube"),push=("w","the wall keeps"),only=("w","That's the only"),outh=("w","But out here"),noth=("w","Nothing pushes"),bend=("w","so nothing"),moon=("x","It's the same"),grav=("x","Gravity keeps"),turn=("x","Turn gravity"),flie=("x","and the Moon flies"))
    HOLD={"q":1.62,"a":1.15,"w":1.0,"x":1.9}; SUBT="ever"; SUBD=.5; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); p1=t<s.moon-.16; w1=t>s.insi-.12
        s.title(c,["Which way will","*the ball go?*"],176,110,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.insi-.2); s.title(c,["*Straight* on!"],236,128,min(1,g),.8+.2*g)
        s.title(c,["The wall pushes","*sideways*"],196,108,e(t,s.push-.15,.25)*off(s.only-.06)); s.title(c,["The *only reason*","it turns"],196,108,e(t,s.only,.25)*off(s.outh-.06)); s.title(c,["Out here:","*no wall!*"],196,112,e(t,s.outh,.25)*off(s.noth-.06)); s.title(c,["Nothing bends","*its path*"],196,112,e(t,s.noth+.05,.25)*off(s.moon-.25))
        s.title(c,["Same with","*the Moon*"],196,112,e(t,s.moon,.25)*off(s.grav-.06)); s.title(c,["*Gravity* pulls it","around us"],196,106,e(t,s.grav,.25)*off(s.turn-.06)); g=pop(t,s.turn,.3)*off(s.flie-.1); s.title(c,["Gravity *off?*"],236,122,min(1,g),.8+.2*g); s.title(c,["It flies away","*straight!*"],196,112,e(t,s.flie-.1,.25))
        if p1 and not w1:
            for i,(k,T) in enumerate((("A",s.A_),("B",s.B__),("C",s.C_))):
                g=pop(t,T,.3)*off(s.insi-.25); 
                if i!=1: g*=off(s.a_+.1,.25)
                else: g*=1+.35*pop(t,s.a_,.3)*off(s.a_+.7,.3)
                if g>0: x,y=A(k); x=min(max(x,70),1010); s.tagp(c,k,x+(122*sm(t,s.a_-.05,.25) if i==1 else 0),y-44,82*min(1.35,g),COL[i],min(1,g),DARK)
        if not p1:
            g=pop(t,s.grav,.3)*off(s.turn+.50,.12); x,y=A("earth")
            if g>0: s.tagp(c,"gravity: on",x,y-288,58,"#7CF5BE",min(1,g),DARK)
            g=pop(t,s.turn+.62,.25)*off(s.total-2.5,.2)
            if g>0: s.tagp(c,"gravity: off",x,y-288,58,"#FF4D5E",min(1,g),"#FFFFFF")
    def sounds(s):
        ro=lambda a,b,f=900,v=.16:[(x,"tick",f*(1+.25*(x-a)/(b-a)),v,0) for x in np.arange(a,b,.055)]; la=lambda T:[(T,"thud",120.,.7,-.3)]+ro(T+.1,T+1.5)+[(T+1.5,"clack",620.,.6,.1)]
        o=la(.05)+[(1.80,"bell",note(5),.2,0),(s.A_,"mar",note(4),.36,-.3),(s.B__,"mar",note(6),.36,0),(s.C_,"mar",note(8),.36,.3),(s.a_,"bell",note(12),.38,0),(s.a_+.1,"clack",700.,.7,0)]+la(s.a_+.40)+la(s.ever+.25)
        o+=[(s.insi,"bell",note(4),.2,0)]+ro(s.insi,s.outh-.1,600,.10)+[(s.push+(s.outh-s.push-.3)*i/6,"mar",note(3+i),.30,-.3+.1*i) for i in range(7)]+[(s.outh-.1,"clack",620.,.8,.1),(s.outh,"bell",note(9),.28,0),(s.bend,"bell",note(11),.3,0)]
        return o+[(s.moon,"bell",note(2),.26,0),(s.moon+.12,"bell",note(6),.2,.2),(s.grav,"mar",note(5),.3,0),(s.turn+.60,"clack",380.,.95,0),(s.turn+.62,"thud",110.,.7,0),(s.flie,"bell",note(13),.32,.2),(s.flie+.4,"bell",note(15),.2,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.06,"whoosh"),(s.a_,"whoosh"),(s.insi-.2,"whoosh"),(s.moon-.22,"whoosh"),(s.flie-.1,"whoosh")]
if __name__=="__main__": S239(D).cli()
