"""How many squares are there on a 4 x 4 waffle? And after somebody ate a corner?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S213(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(six=("a","Sixteen?"),look_=("a","Look again"),two=("a","Two by two"),nine=("a","That's nine"),three=("w","Then three"),four=("w","four more"),whole=("w","Plus"),sumn=("x","Sixteen"),s9=("x","nine,"),s4=("x","four and"),s1=("x","one."),thirty=("x","That's thirty"),eats=("x","And if"),left_=("x","How many"))
    HOLD={"q":3.05,"a":.75,"w":.55,"x":1.9}; SUBT="thirty"; SUBD=.25
    DISP=[("Two by two","2 x 2"),("nine more","9 more"),("three by three","3 x 3"),("four more","4 more"),("Sixteen","16"),("nine,","9,"),("four and one","4 and 1"),("thirty","30")]
    def count(s,t):
        B0,BD=s.six-.02,.062; T2=s.two+.05; D2=(s.nine+.95-T2)/9; T3=s.three+.05; D3=.42
        L=[B0+BD*i+.26 for i in range(16)]+[T2+D2*i+.05 for i in range(9)]+[T3+D3*i+.05 for i in range(4)]+[s.whole+.05]; n=sum(t>=b for b in L); return n,(t-max([b for b in L if b<=t],default=-9))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.six-.3,.2)); s.title(c,["How many squares","*on this waffle?*"],200,108,a,1+.05*math.sin(5*t)*(t>s.cd)*.4); s.timer(c,t,372)
        def one(L,b,en,y=250,size=112): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["*16* small ones?"],s.six-.05,s.two-.05); one(["2 x 2: *9 more!*"],s.two,s.three-.05); one(["3 x 3: *4 more!*"],s.three,s.whole); one(["The whole thing: *+1*"],s.whole,s.sumn-.05,250,100)
        p=["16"]+["+ 9"]*(t>s.s9-.05)+["+ 4"]*(t>s.s4-.05)+["+ 1"]*(t>s.s1-.05)
        if s.sumn-.05<t<s.eats+.05: one([" ".join(p)+(" = *30!*" if t>s.thirty+.15 else "")],s.sumn-.05,s.eats,250,112)
        one(["1 corner eaten:","*how many now?*"],s.eats+.35,1e9,182,98)
        n,u=s.count(t); x,y=A("low"); g=pop(t,s.six+.15,.3)*(1-sm(t,s.eats+.1,.2))
        if g>0 and n: s.tagp(c,str(n),x,y-34,(92 if n<30 else 112+6*math.sin(8*t))*(1+.18*max(0,1-u/.12)),YEL if n==30 else "#FFFFFF",g)
        x,y=A("cor"); g=pop(t,s.left_,.3); g>.2 and text(c,"?",x,y+40,150*g*(1+.06*math.sin(6*t)),YEL,1,900,"c",out=14)
    def sounds(s):
        B0,BD=s.six-.02,.062; T2=s.two+.05; D2=(s.nine+.95-T2)/9; T3=s.three+.05; D3=.42; E=s.eats+.15
        return [(.05,"wood",300.,.4,0)]+[(B0+BD*i+.26,"mar",note(1+i%8+i//8*2),.30,((i%4)-1.5)*.25) for i in range(16)]+[(T2+D2*i,"tick",1500.,.5,((i%3)-1)*.3) for i in range(9)]+[(T2+D2*i,"mar",note(4+i),.28,((i%3)-1)*.3) for i in range(9)]+[(T3+D3*i,"mar",note(6+2*i),.36,((i%2)-.5)*.5) for i in range(4)]+[(s.whole+.05,"bell",note(9),.35,0)]+[(s.thirty+.12+.09*i,"bell",note(8+2*i),.34,0) for i in range(4)]+[(E,"soft",420.,.4,.3)]+[(E+.66+.21*i,"wood",[260.,210.][i%2],.5,.35) for i in range(5)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.eats+.15,"whoosh"),(s.thirty+.1,"ding")]
if __name__=="__main__": S213(D).cli()
