"""One jump on five worlds"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
G=(24.79,9.81,1.62,.62); V0=math.sqrt(2*9.81*.5)
class S128(Real):
    THINK=1.5; FY=0; CAPY=1590; SUBT="nev"; SUBD=1.5; HOLD={"a":.35,"b":.55,"c":2.7}
    BEATS=dict(where=("q","Where"),jup=("a","Jupiter"),ear=("a","Earth"),moon=("a","The Moon"),plu=("b","Pluto"),feet=("b","Twenty-six"),ten=("b","and ten"),com=("c","And on"),nev=("c","You never"))
    def draw(s,c,t):
        s.shade(c,0,430,.40); s.shade(c,1920,1380,.40); A=s.an; J=s.go+.25; U=t-J
        s.title(c,["Same jump,","*5 worlds*"],185,140,1-sm(t,s.where-.14,.12)); g=pop(t,s.where,.25)*(1-sm(t,J-.15,.12)); s.title(c,["Where do you","*NEVER* come back?"],185,122,min(1,g),max(.01,g)); s.timer(c,t,372)
        g=pop(t,J,.25)*(1-sm(t,s.com-.14,.12)); T=min(U,2*V0/G[3]); s.title(c,[f"*{max(0,T):.1f}* seconds"],235,140,min(1,g),max(.01,g))
        for i,k in enumerate(("Jupiter","Earth","Moon","Pluto","comet")): x,y=A(f"n{i}"); a=1-sm(t,s.nev-.45,.15); a>0 and text(c,k,x,y+12,46,YEL if i==4 and s.com<t else "#FFFFFF",a,800,"c",out=8)
        for i,(k,m,b) in enumerate((("8 in","20 cm",s.jup),("20 in","50 cm",s.ear),("10 ft","3 m",s.moon),("26 ft","8 m",s.feet))):
            x,y=A(f"a{i}"); g=pop(t,b,.25); a=1-sm(t,s.nev-.45,.15)
            if g>0 and a>0: s.tagp(c,k,x,y-46,50,YEL,g*a); text(c,m,x,y+18,38,"#FFFFFF",min(1,g)*a,800,"c",out=8)
        g=pop(t,s.com,.25)*(1-sm(t,s.nev-.14,.12)); s.title(c,["And on *this comet?*"],235,124,min(1,g),max(.01,g)); g=pop(t,s.nev,.25); s.title(c,["You *never*","come back!"],180,112,min(1,g),max(.01,g)); x,y=A("ye"); s.tagp(c,"Bye!",x+190,y-170,72,"#FFFFFF",pop(t,s.nev+1.05,.25))
    def sounds(s):
        J=s.go+.25; o=[(J,"soft",note(3),.5,-.6+.3*i) for i in range(5)]
        for i,g in enumerate(G): L=J+2*V0/g; o+=[(L,"thud",150.-15*i,.65 if i==3 else .5,-.6+.3*i),(L+.01,"wood",240.+30*i,.25,-.6+.3*i)]
        o+=[(J+1.01*i,"tick",1.,.5,0.) for i in range(1,10)]+[(s.jup+.1,"mar",note(3),.25,-.6),(s.ear+.1,"mar",note(5),.25,-.3),(s.moon+.1,"mar",note(8),.25,0.),(s.feet+.05,"mar",note(11),.28,.3)]
        return o+[(s.nev+.15+.17*i,"bell",note(n),.25,.3-.1*i) for i,n in enumerate((14,12,11,9,7,5))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.22,"whoosh"),(s.nev-.35,"whoosh")]
if __name__=="__main__": S128(D).cli()
