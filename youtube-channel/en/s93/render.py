"""Thirteen pieces of a donut with three straight cuts."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S93(Real):
    SUBT="thirteen"
    CUT=(); FY=0
    BEATS=dict(most=("q","What's the most"),three=("q","with just three"),six=("a","Six?"),nine=("a","Nine?"),no=("a","No."),thirteen=("a","It's thirteen"),trick=("w","The trick"),tilt=("w","tilt the knife"),cross=("w","so that all"),fourth=("x","With a fourth"),most4=("x","you could even"))
    HOLD={"a":1.9,"w":.9,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; th=s.thirteen
        a=e(t,-1,.25)*(1-sm(t,s.six-.1,.2)); s.title(c,["3 straight cuts:","*how many pieces?*"],185,108,a); s.timer(c,t,372)
        for k,a0,a1 in(("6",s.six,s.nine),("9",s.nine,s.no)):
            g=pop(t,a0+.05,.28)*(1-sm(t,a1-.1,.12)); s.title(c,[f"*{k}* pieces?"],205,132,min(1,g),max(.01,g))
        T0=th+.75; n=0 if t<T0 else min(13,1+int((t-T0)/.115)); g=pop(t,T0-.1,.3)*(1-sm(t,s.trick-.1,.2))
        if n: s.title(c,[f"*{n}*"+(" pieces!" if n==13 else "")],205,132,min(1,g),max(.01,g))
        for i in range(n):
            x,y=A(f"n{i+1}"); g=pop(t,T0+.115*i,.22)*(1-sm(t,s.trick-.35,.15)); s.tagp(c,str(i+1),x,y,40 if i<9 else 32,YEL,g)
        if t<s.trick: a=e(t,T0+13*.115+.15,.25)*(1-sm(t,s.trick-.25,.2)); s.title(c,["Yes, crumbs count!"],1478,62,a)
        a=e(t,s.trick,.25)*(1-sm(t,s.cross+.45,.2)); s.title(c,["The trick:","*tilt the knife*"],185,112,a)
        a=e(t,s.cross+.6,.25)*(1-sm(t,s.fourth-.15,.2)); s.title(c,["All 3 cuts cross","*inside the dough*"],185,112,a)
        a=e(t,s.fourth,.25); g=pop(t,s.most4+.75,.3); s.title(c,["And with *4* cuts?"]+(["*24 pieces!*"] if g>0 else []),185,118,a)
    LAND=((.35,110.,.55),(.60,145.,.2))
    def sounds(s):
        T0=s.thirteen+.75; k=[s.tilt+.02+.5*i for i in range(3)]
        return [(s.three+.05+.4*i+.2,"soft",300.+40*i,.25,0.) for i in range(3)]+[(s.six+.03,"wood",150.,.6,0.),(s.nine+.03,"wood",165.,.6,0.),(s.no,"soft",140.,.4,0.)]+[(T0+.115*i,"mar",note(i),.42,-.3+.05*i) for i in range(13)]+[(x+.26,"wood",170.+15*i,.55,0.) for i,x in enumerate(k)]+[(s.cross+.95,"mar",note(9),.5,-.2),(s.most4+.78,"mar",note(7),.5,0.),(s.most4+.90,"mar",note(11),.45,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.thirteen-.02,"whoosh"),(s.trick-.4,"whoosh"),(s.cross+.5,"ding")]
if __name__=="__main__": S93(D).cli()
