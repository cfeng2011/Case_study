"""How does the gas pump know that the tank is full?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; CY="#8DEBFA"
class S241(Real):
    BEATS=dict(soho=("q","So how does"),know=("q","when it's full"),a_=("a","It breathes"),stra=("a","a straw"),tiny=("w","There's a tiny"),whil=("w","While the gas"),suck=("w","the nozzle keeps"),butw=("w","But when the gas"),nomo=("w","no more air"),pull=("w","The suction"),skin=("w","a thin skin"),spri=("w","a spring"),clic=("w","and click"),off_=("w","It's off"),nose=("x","No sensor"),ifit=("x","And if it"),spla=("x","Then a splash"))
    HOLD={"q":1.62,"a":1.15,"w":.95,"x":1.9}; SUBT="a_"; SUBD=-.2; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Nobody looks","*inside your tank*"],196,104,e(t,1.36,.2)*off(s.soho-.06)); s.title(c,["How does the pump know","when it's *full?*"],190,88,e(t,s.soho,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.tiny-.2); s.title(c,["It has a *straw!*"],236,118,min(1,g),.8+.2*g)
        s.title(c,["A *tiny hole*","at the tip"],196,112,e(t,s.tiny,.25)*off(s.whil-.06)); s.title(c,["It keeps","*sucking in air*"],196,110,e(t,s.whil,.25)*off(s.butw-.06)); s.title(c,["Gas covers","the hole …"],196,112,e(t,s.butw,.25)*off(s.nomo-.06)); g=pop(t,s.nomo,.3)*off(s.pull-.1); s.title(c,["*No more air!*"],236,124,min(1,g),.8+.2*g)
        s.title(c,["Suction pulls up","*a thin skin*"],196,106,e(t,s.pull,.25)*off(s.spri-.06)); s.title(c,["A *spring* lets go"],236,112,e(t,s.spri,.2)*off(s.clic-.05)); g=pop(t,s.clic,.25)*off(s.nose-.25); s.title(c,["*Click!*"],236,150,min(1,g),.8+.2*g)
        s.title(c,["No sensor,","*no computer!*"],196,112,e(t,s.nose,.25)*off(s.ifit-.06)); s.title(c,["Clicks *too early?*"],236,108,e(t,s.ifit,.25)*off(s.spla-.06)); g=pop(t,s.spla,.3); s.title(c,["A *splash* covered","the hole!"],196,106,min(1,g),.8+.2*g)
        g=pop(t,s.soho,.3)*off(s.a_-.05)
        if g>0: x,y=A("qm"); s.tagp(c,"?",x,y,110*g,YEL,1.,DARK)
        g=pop(t,s.stra,.3)*off(s.tiny-.3)
        if g>0: x,y=A("str"); s.arrow(c,x-170,y-150,x-16,y-18,CY,min(1,g),15); s.tagp(c,"straw",x-215,y-200,66,CY,min(1,g),DARK)
        g=pop(t,s.tiny+.25,.3)*off(s.nomo-.1)
        if g>0: x,y=A("hole"); s.arrow(c,x-215,y+195,x-34,y+20,"#FFFFFF",min(1,g),15); s.tagp(c,"hole",x-250,y+235,60,"#FFFFFF",min(1,g),DARK)
        g=pop(t,s.skin,.3)*off(s.clic-.05)
        if g>0: x,y=A("mem"); s.arrow(c,x-210,y-240,x-40,y-22,"#FF9ACB",min(1,g),15); s.tagp(c,"thin skin",x-250,y-290,58,"#FF9ACB",min(1,g),DARK)
        g=pop(t,s.spri,.3)*off(s.nose-.3)
        if g>0: x,y=A("spr"); s.arrow(c,x+112,y-215,x+12,y-58,YEL,min(1,g),15); s.tagp(c,"spring",x+130,y-260,58,YEL,min(1,g),DARK)
        g=pop(t,s.spla+.55,.25)*off(s.total-2.5,.2)
        if g>0: x,y=A("hole"); s.tagp(c,"click!",x-270,y-60,78,YEL,min(1,g),DARK)
    def sounds(s):
        gl=lambda a,b,v=.12:[(x,"soft",note(-4+(i*5)%4),v,-.1) for i,x in enumerate(np.arange(a,b,.16))]; T1=s.clic+.02; T2=s.spla+.42
        o=[(.05,"wood",260.,.45,0)]+gl(.1,T1)+[(s.soho,"bell",note(7),.24,0),(s.a_,"bell",note(11),.36,0),(s.stra,"mar",note(8),.34,0),(s.tiny,"bell",note(5),.2,0)]+[(s.whil+.18*i,"tick",1500+120*(i%5),.16,-.2) for i in range(int((s.nomo-s.whil)/.18))]+[(s.butw,"soft",note(2),.3,0),(s.nomo,"bell",note(3),.3,0),(s.nomo+.02,"wood",200.,.5,0)]
        o+=[(s.pull+.1+.13*i,"mar",note(2+i),.24,0) for i in range(int((s.clic-s.pull-.1)/.13))]+[(T1,"clack",900.,1.,.1),(T1+.01,"thud",170.,.9,.1),(T1+.07,"clack",560.,.5,.1),(s.off_,"bell",note(12),.34,0)]
        return o+gl(s.nose,T2)+[(s.nose,"bell",note(4),.2,0),(s.ifit,"bell",note(7),.24,0),(s.spla+.05,"soft",note(6),.35,-.1),(s.spla+.2,"soft",note(9),.3,.1),(T2+.16,"clack",900.,1.,.1),(T2+.17,"thud",170.,.8,.1),(s.spla+1.1,"bell",note(13),.3,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.tiny-.3,"whoosh"),(s.pull-.3,"whoosh"),(s.nose-.3,"whoosh"),(s.ifit-.25,"whoosh")]
if __name__=="__main__": S241(D).cli()
