"""Six matches, four equal triangles."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S73(Real):
    SUBT="n4"
    CUT=(("twice","stuck"),)
    BEATS=dict(six=("q","Six"),four=("q","Four equal"),can=("q","Can you"),flat=("a","Flat on"),nine=("a","nine"),nobody=("a","But nobody"),bottom=("a","Three on"),up=("a","And three"),n1=("a","One,"),n2=("a","two,"),n3=("a","three,"),n4=("a","four!"),twice=("w","Now every"),side=("w","it's the side"),sixm=("w","Six matches"),twelve=("w","twelve sides"),enough=("w","Exactly"),stuck=("x","Stuck on"),godim=("x","Go up"))
    HOLD={"a":.35,"w":.1,"x":1.5}; DISP=[("Six matches. Four equal","6 matches. 4 equal"),("Six matches, twelve sides","6 matches, 12 sides"),("you'd need nine","you'd need 9"),("enough for four","enough for 4")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.flat-.05,.2)); s.title(c,["*4 equal triangles*","from 6 matches?"],200,104,a,1+.05*pop(t,s.four+.2,.3)); s.timer(c,t,372)
        g=pop(t,s.nine-.02,.3)*(1-sm(t,s.nobody,.2)); s.title(c,["Flat: *9 matches*"],250,116,min(1,g),max(.01,g))
        g=e(t,s.nobody+.1,.25)*(1-sm(t,s.n1-.1,.2)); s.title(c,["Leave the table!"],250,112,g)
        for i in range(4): x,y=A(f"f{i}"); s.tagp(c,str(i+1),x,y+(26 if i==0 else 0),66,("#FFC93C","#FF9BC0","#6FE3D3","#9CC4FF")[i],pop(t,(s.n1,s.n2,s.n3,s.n4)[i],.3)*(1-sm(t,s.twice-.05,.2)))
        g=pop(t,s.n4+.1,.3)*(1-sm(t,s.twice-.05,.2)); s.title(c,["*4 triangles!*"],250,128,min(1,g),max(.01,g))
        g=e(t,s.twice+.2,.25)*(1-sm(t,s.sixm-.1,.2)); s.title(c,["1 match = side of","*2 triangles*"],205,104,g)
        g=e(t,s.sixm,.25)*(1-sm(t,s.stuck+.0,.2)); g and s.title(c,["6 × 2 = *12 sides*"]+(["12 ÷ 3 = *4 triangles*"] if t>s.enough else []),205,104,g)
        g=pop(t,s.godim-.02,.35); s.title(c,["*Think in 3D!*"],250,128,min(1,g),max(.01,g))
    def sounds(s):
        o=[(.30+.07*i,"wood",420.+35*i,.55,-.4+.16*i) for i in range(6)]+[(s.flat+.05*i+.68,"wood",380.+30*i,.45,-.4+.16*i) for i in range(6)]+[(s.nine-.05+.09*i,"mar",note(9+i),.4,0) for i in range(3)]+[(s.nobody+.05+.05*i,"soft",note(4-i),.35,0) for i in range(3)]
        o+=[(s.bottom-.15+.10*i+.62,"wood",330.+40*i,.55,-.3+.3*i) for i in range(3)]+[(s.up+.13*i+.70,"wood",470.+60*i,.55,-.3+.3*i) for i in range(3)]+[(a,"bell",note(8+2*i),.40,(0,-.3,.3,0)[i]) for i,a in enumerate((s.n1,s.n2,s.n3,s.n4))]
        o+=[(s.sixm+.05+.05*i,"mar",note(4+i),.28,-.5+.09*i) for i in range(12)]+[(s.enough+.08+.10*i,"bell",note(8+2*i),.26,0) for i in range(4)]+[(s.godim+.1+.09*i,"bell",note(9+2*i),.28,0) for i in range(4)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.flat-.05,"whoosh"),(s.bottom-.2,"whoosh"),(s.up-.1,"whoosh"),(s.n4+.12,"ding")]
if __name__=="__main__": S73(D).cli()
