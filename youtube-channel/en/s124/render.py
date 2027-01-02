"""All the gold ever mined in one box"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S124(Real):
    THINK=.05; SUBT="just"; SUBD=1.5; BY=424; HOLD={"q":.35,"a":.45,"b":.75,"c":.9,"w":1.3}
    BEATS=dict(big=("q","How big"),ton=("a","This little"),car_=("a","As much"),thou=("b","A thousand"),meters=("b","three point"),all_=("c","And all"),just=("c","Just"),every=("w","Every crown"),allof=("w","That's all"))
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.45); A=s.an
        s.title(c,["All the gold ever mined","in *one box*"],185,112,1-sm(t,s.big-.12,.12)); g=pop(t,s.big,.25)*(1-sm(t,s.ton-.25,.15)); s.title(c,["*How big*","is that box?"],185,140,min(1,g),max(.01,g))
        for L,b,z in((["This little cube","weighs *1 ton!*"],s.ton,s.thou),(["1,000 tons","*3.7 m* (12 ft)"],s.thou,s.b["all_"]),(["All the gold","*in history?*"],s.b["all_"],s.just),(["222,600 tons","*22.6 m* (74 ft)"],s.just,s.every),(["Every crown, every coin,","*every wedding ring*"],s.every,1e9)): g=pop(t,b,.25)*(1-sm(t,z-.14,.12)); s.title(c,L,185,126 if L[0][0]!="E" else 100,min(1,g),max(.01,g))
        x,y=A("c1"); g=pop(t,s.ton+.55,.25)*(1-sm(t,s.thou-.15,.12)); s.tagp(c,"37 cm (15 in)",max(190,x+40),y-62,42,"#FFFFFF",g)
        x,y=A("car"); g=pop(t,s.car_,.25)*(1-sm(t,s.thou-.15,.12)); s.tagp(c,"1 ton",x,y-52,48,YEL,g); x0,y0=A("c1"); s.tagp(c,"1 ton",max(150,x0+10),y0-150,48,YEL,g)
        x,y=A("hs"); g=pop(t,s.b["all_"]+1.35,.25); s.tagp(c,"7 floors",min(x,960),y-62,42,"#FFFFFF",g)
    def sounds(s):
        a,h=s.thou+.02,s.b["all_"]+.42; o=[(.03+.062*i,"clack",1500.+190*(i*5%7),.20,-.35+.045*i) for i in range(15)]+[(.99,"bell",note(9),.30,0.),(.99,"wood",260.,.35,0.)]+[(a+.082*j+.12,"clack",900.*1.06**j,.26,-.2+.02*j) for j in range(10)]+[(a+.082*j+.12,"mar",note(j+1),.22,-.3+.06*j) for j in range(10)]+[(h+.15*j+.14,"thud",105.+6*j,.45,0.) for j in range(6)]+[(h+.15*j+.14,"mar",note(2*j+2),.24,-.2+.08*j) for j in range(6)]
        return o+[(s.ton+.26,"thud",85.,.8,-.4),(s.ton+.28,"clack",1300.,.4,-.4),(s.ton+.38,"wood",230.,.4,.4),(s.b["all_"]+1.25,"wood",300.,.3,.4)]+[(s.just+.05+.08*i,"bell",note(n),.28,-.3+.15*i) for i,n in enumerate((7,9,11,14,16))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.ton-.28,"whoosh"),(s.b["all_"]-.08,"whoosh")]
if __name__=="__main__": S124(D).cli()
