"""Did NASA spend millions on a pen while the Russians used a pencil?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; CY="#8DEBFA"
class S244(Real):
    BEATS=dict(russ=("q","The Russians"),pcl=("q","just used"),true_=("q","True"),a_=("a","Nope"),myth=("a","a myth"),firs=("w","At first"),tips=("w","But the tips"),floa=("w","floated around"),burn=("w","And a pencil"),comp=("w","So a pen company"),paid=("w","and paid for"),buys=("x","NASA bought"),two39=("x","two dollars"),sovi=("x","And the Soviet"),hund=("x","Ordered a"))
    HOLD={"q":1.62,"a":.95,"w":.9,"x":2.3}; SUBT="a_"; SUBD=.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["NASA paid *millions*","for a space pen …"],196,96,e(t,1.36,.2)*off(s.russ-.06)); s.title(c,["… and the Russians","*used a pencil?*"],196,98,e(t,s.russ,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.firs-.2); s.title(c,["*It's a myth!*"],236,132,min(1,g),.8+.2*g)
        s.title(c,["NASA used","*pencils, too!*"],196,116,e(t,s.firs,.25)*off(s.tips-.06)); s.title(c,["But the *tips*","broke off"],196,116,e(t,s.tips,.25)*off(s.floa-.06)); s.title(c,["… and *floated*","around"],196,116,e(t,s.floa,.25)*off(s.burn-.06)); g=pop(t,s.burn,.25)*off(s.comp-.08); s.title(c,["And pencils *burn!*"],236,110,min(1,g),.8+.2*g)
        s.title(c,["A *pen company*","made a space pen"],196,102,e(t,s.comp,.25)*off(s.paid-.06)); s.title(c,["… and *paid for it*","all by itself"],196,104,e(t,s.paid,.25)*off(s.buys-.1))
        s.title(c,["NASA's price:"],236,110,e(t,s.buys,.2)*off(s.sovi-.06)); s.title(c,["And the","*Soviet Union?*"],196,112,e(t,s.sovi,.2)*off(s.hund-.05)); g=pop(t,s.hund,.25); s.title(c,["Ordered *100!*"],236,130,min(1,g),.8+.2*g)
        for k,T,T2,w,col,fg in(("gold",1.45,s.a_-.1,"$ $ $","#57C785",DARK),("pc",s.pcl,s.a_-.1,"pencil",YEL,DARK),("price",s.two39-.05,s.sovi-.1,"$2.39","#FFFFFF","#E0233A")):
            g=pop(t,T,.3)*off(T2); x,y=A(k); g>0 and s.tagp(c,w,x,y,110 if k=="price" else 64,col,min(1,g),fg)
        g=pop(t,s.myth-.1,.2)*off(s.firs-.2)
        if g>0: s.markp(c,False,540,1180,min(1,g),26,120)
    def sounds(s):
        rg=random.Random(6); BRK=s.tips+.30; o=[(.2+.33*i,"bell",note([9,11,12,11][i%4]),.16,-.4) for i in range(6)]+[(s.russ,"soft",note(3),.3,.4),(s.pcl,"wood",320.,.5,.4),(s.true_,"bell",note(7),.26,0),(s.a_,"wood",170.,.8,0),(s.a_+.02,"soft",note(0),.5,0),(s.myth,"bell",note(2),.3,0)]
        o+=[(s.firs,"soft",note(5),.3,0)]+[(BRK+.12*i,"clack",1400.+180*i,.7,-.3+.3*i) for i in range(3)]+[(BRK+.45+.12*i,"tick",1900.+160*i,.4,.3-.3*i) for i in range(3)]+[(s.floa+.16*i,"mar",note([7,5,8,6,9][i%5]),.20,(-.4,.4)[i%2]) for i in range(8)]+[(s.burn,"thud",110.,.5,.4)]+[(s.burn+.05+.07*i,"tick",rg.uniform(500,1100),.16,.4) for i in range(22)]
        o+=[(s.comp+.35,"bell",note(9),.34,0),(s.comp+.47,"bell",note(12),.3,0),(s.paid,"soft",note(4),.3,0),(s.two39,"bell",note(11),.34,.3),(s.sovi,"soft",note(3),.3,0)]+[(s.hund-.1+.035*i,"tick",rg.uniform(1300,2900),.20,rg.uniform(-.5,.5)) for i in range(46)]+[(s.hund+.05,"bell",note(13),.34,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.firs-.3,"whoosh"),(s.comp-.3,"whoosh"),(s.hund-.3,"whoosh")]
import random
if __name__=="__main__": S244(D).cli()
