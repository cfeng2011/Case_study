"""Nine pegs, four lines, and even three."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S83(Real):
    SUBT="alln"
    CUT=(("thick","end"),)
    BEATS=dict(nine=("q","Nine pegs"),one=("q","one string"),can=("q","Can you touch"),stay=("a","Stay inside"),miss=("a","miss one"),dont=("a","So don't"),start=("a","Start here"),past=("a","go past"),down=("a","Then down"),nxt=("a","past the next"),back=("a","Back to"),up=("a","And up"),alln=("w","All nine"),nobody=("w","Nobody"),thick=("x","And because"),three=("x","even three"))
    THINK=2.4; HOLD={"a":.55,"w":.25,"x":1.8}; DISP=[("Nine pegs, one string","9 pegs, 1 string"),("all nine pegs with","all 9 pegs with"),("four straight lines","4 straight lines"),("All nine pegs, four lines","All 9 pegs, 4 lines"),("even three lines","even 3 lines")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.stay-.1,.2)); s.title(c,["Touch *all 9*","with *4 lines?*"],190,112,a); s.timer(c,t,372)
        x,y=A("p4"); s.tagp(c,"missed!",x,y-70,58,RED,pop(t,s.miss,.3)*(1-sm(t,s.dont+.1,.2)),"#FFFFFF")
        a=e(t,s.dont+.35,.25)*(1-sm(t,s.alln-.1,.2)); s.title(c,["Go *outside*","the square!"],190,112,a)
        for i,q in enumerate((s.past+.5,s.nxt+.1,s.back+.35,s.up+.6)): x,y=A(f"l{i}"); s.tagp(c,str(i+1),x,y,54,"#FFFFFF",pop(t,q,.25)*(1-sm(t,s.thick-.1,.2)))
        g=pop(t,s.alln+.05,.35)*(1-sm(t,s.thick-.1,.2)); s.title(c,["*9 of 9!*"],215,150,min(1,g),max(.01,g))
        a=e(t,s.thick+.2,.25); s.title(c,["Thick pegs:"],190,108,a); g=pop(t,s.three,.35); s.title(c,["*just 3 lines!*"],318,124,min(1,g),max(.01,g))
        for i,q in enumerate((s.thick+1.1,s.thick+1.95,s.thick+2.8)): x,y=A(f"m{i}"); s.tagp(c,str(i+1),x,y,54,"#FFFFFF",pop(t,q,.25))
    LAND=((0.27,210.,.28),(0.31,222.,.28),(0.34,234.,.28),(0.38,246.,.28),(0.41,258.,.28),(0.45,270.,.28),(0.48,282.,.28),(0.52,294.,.28),(0.55,306.,.28))
    def sounds(s):
        k=s.cd-.35; o=[(k+.62*i+.05+.27*j,"mar",note(3+i+j),.36,-.3+.2*i) for i in range(4) for j in range(2)]+[(s.miss,"wood",160.,.8,0.)]
        for a,d,f in((s.past,.72,3),(s.down+.25,.9,5),(s.back,.5,7),(s.up,.7,9)): o+=[(a+d*j/3,"mar",note(f+j),.45,-.2+.2*j) for j in range(3)]
        return o+[(s.past+.40,"clack",900.,.5,-.3),(s.nxt+.32,"clack",950.,.5,.4)]+[(s.thick+.45+.29*j,"mar",note(4+j),.42,-.3+.07*j) for j in range(9)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.dont+.05,"whoosh"),(s.alln+.05,"ding"),(s.thick-.05,"whoosh"),(s.thick+3.0,"ding")]
if __name__=="__main__": S83(D).cli()
