"""The Earth stops spinning"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S129(Real):
    FY=0; SUBT="its_c"; SUBD=.9; HOLD={"a":.35,"b":1.2,"c":.85,"d":1.9}
    BEATS=dict(who=("q","Who"),opta=("q","A,"),optb=("q","B,"),optc=("q","or C"),equ=("a","On the equator"),mph=("a","a thousand"),now=("a","Right now"),ny=("b","In New York"),mph8=("b","eight hundred"),so_=("b","So when"),dont=("b","you don't"),pole=("c","But on the"),once=("c","you only"),its_c=("c","It's C"),oceans=("d","Oh, and"),too=("d","They keep"))
    def draw(s,c,t):
        s.shade(c,0,430,.40); s.shade(c,1920,1330,.40); A=s.an; T=s.go+.12; aw=s.dont+.05
        s.title(c,["The Earth","*stops spinning!*"],185,126,1-sm(t,s.who-.14,.12)); g=pop(t,s.who,.25)*(1-sm(t,T-.12,.1)); s.title(c,["Who stays","*on their feet?*"],185,128,min(1,g),max(.01,g)); s.timer(c,t,372)
        for i,(k,b) in enumerate((("A",s.opta),("B",s.optb))):
            x,y=A(k); a=pop(t,b,.22)*(1-sm(t,T-.02,.06)) if A(k+"on")[0]>-9 and s.front(k,t) else 0
            if a>0: c.save(); c.translate(x,y+92); c.scale(a,a); text(c,k,0,26,80,"#FFFFFF",1,900,"c",out=11); c.restore()
        x,y=A("C"); a=pop(t,s.optc,.22)*(1-sm(t,T-.02,.06))+pop(t,s.its_c+.1,.25)
        if a>0: c.save(); c.translate(x+122,y+4); c.scale(a,a); text(c,"C",0,28,92,YEL if t>T else "#FFFFFF",1,900,"c",out=11); c.restore()
        for L,b,z,sz,y in((["*STOP!*"],T,T+.62,230,265),(["On the equator you","move *1,000 mph!*"],s.equ,s.ny,112,185),(["In New York:","*800 mph*"],s.ny,s.so_,126,185),(["The ground stops ..."],s.so_,s.dont,104,235),(["... *you don't!*"],s.dont,s.pole-.2,150,235),(["At the North Pole:","*one turn a day*"],s.pole,s.its_c,112,185),(["It's *C!*"],s.its_c,s.oceans,210,255),(["And the oceans?"],s.oceans,s.too,120,235),(["And the oceans?","*They keep going!*"],s.too-.02,1e9,112,185)): g=pop(t,b,.2)*(1-sm(t,z-.12,.1)) if b!=s.too-.02 else e(t,b,.01); s.title(c,L,y,sz,min(1,g),max(.01,g))
        for k,w,b,dy in(("A","1,040 mph",s.mph,0),("B","790 mph",s.mph8,-8)): x,y=A(k); g=pop(t,b,.25)*(1-sm(t,aw+.02,.08)); s.tagp(c,w,x+(-212 if k=="A" else 196),y+dy,50,YEL,g)
        x,y=A("C"); s.tagp(c,"0 mph",x-190,y-10,54,YEL,pop(t,s.pole+.45,.25)*(1-sm(t,s.oceans-.1,.1)))
    def front(s,k,t):
        """is he on our side of the globe? (same numbers as in scene.py)"""
        T=s.go+.12; lo=(-.52 if k=="A" else -.12)+3*math.tau/T*(min(t,T)-T); return math.cos(lo)>.12
    def sounds(s):
        T=s.go+.12; o=[(T,"clack",320.,.9,0.),(T+.01,"thud",80.,.9,0.),(T+.10,"wood",180.,.5,.1),(T+.20,"wood",150.,.35,-.1)]; i=0
        while .2+.365*i<s.cd: o.append((.2+.365*i,"soft",note([2,5,7,5][i%4]),.15,.5*math.sin(i*1.05))); i+=1
        rg=np.random.default_rng(3); a=s.oceans+.05
        return o+[(s.mph,"mar",note(9),.28,-.3),(s.mph8,"mar",note(7),.28,.3),(s.pole+.45,"mar",note(3),.28,0.)]+[(s.its_c+.05+.08*i,"bell",note(n),.28,-.3+.15*i) for i,n in enumerate((7,9,11,14,16))]+[(a+float(rg.uniform(0,2.6)),"mar",note(int(rg.integers(1,9))),.10,float(rg.uniform(-.2,.8))) for _ in range(34)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.dont+.02,"whoosh"),(s.dont+.16,"whoosh"),(s.oceans,"whoosh"),(s.oceans+.7,"whoosh")]
if __name__=="__main__": S129(D).cli()
