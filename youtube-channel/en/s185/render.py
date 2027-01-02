"""A bracelet of twenty rubber bands: cut one, and all come off (a Brunnian chain). The same thing happens in knitted tights."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S185(Real):
    SUBT="all_"; SUBD=1.65; FY=0; HOLD={"a":1.35,"w":.55,"x":1.45}
    BEATS=dict(make=("q","make this"),cut1=("q","Cut just"),many=("q","How many"),all_=("a","All twenty"),steel=("w","In a steel"),lose=("w","just one"),but=("w","But here"),no2=("w","no two"),each=("w","Each one"),ends=("w","the ends"),let=("w","Let one"),they=("w","they all"),why=("x","And that's"),hole=("x","one tiny"),ruins=("x","ruins"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Cut *1 band*:","*how many* come off?"],185,108,-1,s.go-.05); s.timer(c,t,372)
        cut=s.go+.05; n=min(20,1+int((t-cut-.06)/.112)) if t>cut else 0
        if 0<n and t<s.steel-.3: u=t-cut-.06-.112*(n-1); z=1+.22*math.exp(-u/.05)*(n<20)+.25*(n==20)*math.exp(-u/.12); s.title(c,["*ALL 20!*"] if n==20 else [f"*{n}*"],250,210 if n==20 else 230,1-sm(t,s.steel-.45,.14),z)
        T(["Steel chain:","you lose *just 1*"],185,108,s.steel-.05,s.but-.12)
        T(["*No two* bands","are linked!"],185,118,s.but+.05,s.each-.12)
        T(["Each one just holds","*2 loose ends*"],185,112,s.each,s.let-.12)
        T(["Let *one* go ..."],205,124,s.let,s.they-.17); T(["*ALL* let go!"],205,140,s.they,s.why-.45,1)
        T(["*1 tiny hole*","ruins your tights"],185,112,s.why-.15,s.total+1)
        if s.lose+.45<t<s.but: x,y=A("link"); s.tagp(c,"1",x+120,y-8,76,YEL,pop(t,s.lose+.48,.25)*(1-sm(t,s.but-.28,.12)))
        if s.no2+.55<t<s.each: x,y=A("b2o"); x0,y0=A("b1o"); s.tagp(c,"not linked!",540,max(y,y0)+230,66,YEL,pop(t,s.no2+.75,.25)*(1-sm(t,s.each-.35,.12)))
        g=sm(t,s.ends-.15,.2)*(1-sm(t,s.let-.05,.15))
        if g>0:
            for i in range(3): b=s.ends-.12+.16*i; q=pop(t,b,.25)*g; x,y=A("e%d"%i); q>0 and s.arrow(c,x,y+185,x,y+70+8*math.sin(6*(t-b)),"#FFFFFF",min(1,q),14)
            x,y=A("e1"); s.tagp(c,"the ends",x,y+245,58,"#FFFFFF",pop(t,s.ends,.25)*g)
    def sounds(s):
        cut=s.go+.05; o=[(-.75+.052*k+.45,"soft",note(k%10),.18,.5*math.cos(k*.314)) for k in range(6,20)]+[(cut-.02,"clack",1100.,.7,0.),(cut+.02,"bell",1250.,.25,0.)]
        sc=[0,2,4,5,7,9,11,12,14,16]; o+=[(cut+.06+.112*k,"mar",262*2**((sc[k%7]+12*(k//7))/12)*(.5 if k//7>1 else 1)*(2 if k//7>1 else 1),.50,-.45*math.sin(k*.314)) for k in range(20)]+[(cut+.06+.112*k+.46,"soft",200.+15*(k%4),.14,-.45*math.sin(k*.314)) for k in range(20)]
        o+=[(s.steel,"clack",420.,.7,-.2),(s.steel+.05,"clack",640.,.5,.2),(s.steel+.26,"clack",520.,.35,0.),(s.lose-.04,"clack",1300.,.7,0.),(s.lose+.44,"clack",700.,.6,.3),(s.lose+.68,"clack",760.,.3,.3)]
        o+=[(s.no2+.05+.1*j,"soft",300.*2**(j/9),.12,0.) for j in range(6)]+[(s.each+.05,"wood",300.,.4,.4)]+[(s.ends-.12+.16*i,"bell",note(4+2*i),.22,-.3+.3*i) for i in range(3)]
        for i in range(4): b=s.let+.30+.26*i; o+=[(b+.05,"mar",note(3+2*i),.5,.45-.3*i),(b+.66,"thud",150.,.35,.45-.3*i)]
        return o+[(s.why-.40+.22,"thud",110.,.6,0.),(s.hole,"clack",900.,.6,0.)]+[(s.hole+.30+.05*j,"tick" if 0 else "clack",1500.-40*j,.16,0.) for j in range(18)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.cut1-.45,"whoosh"),(s.steel-.45,"whoosh"),(s.but-.32,"whoosh"),(s.go+.05+.06+.112*19+.05,"ding"),(s.why-.42,"whoosh")]
if __name__=="__main__": S185(D).cli()
