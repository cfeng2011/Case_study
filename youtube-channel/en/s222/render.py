"""One straight cut through a rolled-up sausage: how many pieces?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S222(Real):
    BEATS=dict(tria=("q","three pieces"),saus=("q","And this"),strt=("q","One straight cut, right"),mid_=("q","right through"),howm=("q","How many"),elev=("a","Eleven"),evry=("w","Every time"),onem=("w","you get one"),tenx=("w","And it crosses"),roll=("x","So just"),work=("x","and one cut"))
    HOLD={"q":1.55,"a":1.25,"w":.55,"x":1.2}; SUBT="evry"; SUBD=.35
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        g=e(t,-1,.25)*(1-sm(t,s.saus-.12,.15)); s.title(c,["1 straight cut:","*3 pieces!*"],196,112,g,1+.05*pop(t,s.tria,.3))
        g=e(t,s.saus,.25)*(1-sm(t,s.howm-.1,.15)); s.title(c,["And this","*sausage?*"] if t<s.strt-.05 else ["1 *straight* cut","through the middle"],196,112 if t<s.strt-.05 else 104,g)
        g=e(t,s.howm,.25)*(1-sm(t,s.go-.02,.15)); s.title(c,["How many","*pieces?*"],196,118,g); s.timer(c,t,372)
        k=max(0,min(11,int((t-s.go-.42)/.085)+1)) if t>s.go+.42 else 0; g=pop(t,s.go+.30,.3)*(1-sm(t,s.evry-.1,.2))
        if k: s.title(c,[f"*{k} pieces!*" if k>1 else "*1 piece*"],236,150,min(1,g),max(.01,g)*(1+.10*max(0,1-abs(t-s.go-1.36)/.2)))
        for j in range(11):
            g=pop(t,s.go+.42+.085*j,.2)*(1-sm(t,s.evry-.2,.15)); x,y=A(f"p{j}")
            if g>0: s.num(c,x,y,str(j+1),g)
        g=e(t,s.evry,.25)*(1-sm(t,s.tenx-.05,.15)); s.title(c,["Each crossing:","*1 more piece*"],190,104,g,1+.05*pop(t,s.onem,.3))
        k=max(0,min(10,int((t-s.tenx-.02)/.115)+1)); g=e(t,s.tenx,.2)*(1-sm(t,s.roll-.1,.15)); s.title(c,[f"{max(1,k)} crossing"+("s" if k>1 else ""),f"*{max(1,k)+1} pieces*"],196,112,g,1+.08*(k==10)*max(0,1-abs(t-s.tenx-1.2)/.25))
        g=e(t,s.roll,.25); s.title(c,["Roll it up!"] if t<s.work-.05 else ["*1 cut* does","the work of *10*"],196,116,g)
    def num(s,c,x,y,n,g):
        c.save(); c.translate(x,y); c.scale(g,g); c.drawCircle(0,0,39,P("#0B142B")); c.drawCircle(0,0,33,P(YEL)); text(c,n,0,15,44 if len(n)<2 else 40,"#0B142B",1,800,"c"); c.restore()
    def sounds(s):
        o=[(.62,"wood",150.,.9,0),(.66,"clack",900.,.5,0)]+[(s.tria-.05+.10*i,"bell",note(8+2*i),.24,-.2+.2*i) for i in range(3)]+[(s.saus-.12+.05*i,"soft",note(9-i),.30,0) for i in range(6)]+[(s.saus+.28,"wood",120.,.8,0),(s.mid_,"clack",1500.,.35,0)]
        o+=[(s.go+.10,"wood",140.,1.,0),(s.go+.14,"clack",800.,.6,0)]+[(s.go+.42+.085*i,"mar",note(1+i),.34,-.3+.06*i) for i in range(11)]+[(s.go+1.40+.06*i,"bell",note(9+2*i),.26,-.2+.13*i) for i in range(4)]
        return o+[(s.evry+.55,"bell",note(6),.3,0)]+[(s.tenx+.02+.115*i,"bell",note(4+i),.26,-.4+.08*i) for i in range(10)]+[(s.roll+.07*i,"soft",note(5+i),.3,0) for i in range(7)]+[(s.work+.05,"mar",note(9),.34,0),(s.work+.15,"mar",note(11),.34,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.42,"whoosh"),(s.saus-.2,"whoosh"),(s.go-.05,"whoosh"),(s.go+1.38,"ding"),(s.roll-.1,"whoosh")]
if __name__=="__main__": S222(D).cli()
