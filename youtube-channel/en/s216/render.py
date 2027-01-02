"""Level two: which of six glasses gets full first? One of them empties itself."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S216(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(tap_=("q","Open the tap"),which=("q","Which glass"),two=("a","Number two"),no=("a","No."),starts=("a","Its pipe"),lower=("a","so all"),three=("w","Number three"),then=("w","And then"),siph=("w","That bent"),four_=("x","Number four"),five=("x","and five"),full=("x","So number six"))
    HOLD={"q":3.05,"a":.05,"w":.05,"x":1.9}; SUBT="full"; SUBD=.75
    DISP=[("Level two!","Level 2!"),("Number two?","Number 2?"),("Number three","Number 3"),("Number four","Number 4"),("and five","and 5"),("number six","number 6")]
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; L_,R_=A("l"),A("r"); k=(R_[0]-L_[0])/256; T6=s.full+.72
        for n in range(1,7):
            x,y=A(f"n{n}"); g=pop(t,.05+.09*n,.3); hot=n==6 and t>T6; dead=(n==2 and t>s.no+.15) or (n==5 and t>s.five+.25) or (n==1 and t>s.lower+.9) or (n==3 and t>s.then+.9) or (n==4 and t>s.four_+1.)
            if g>0: g*=1-sm(y,1290,90) if t>s.two-.4 and t<s.full+1.9 and not hot else 1
            if g>.25: c.save(); c.translate(x,y); z=g*k*(1.25+.10*math.sin(7*(t-T6)) if hot else 1); c.scale(z,z); text(c,str(n),0,36,104,YEL if hot else "#FFFFFF",.62 if dead else 1,900,"c",out=13); c.restore()
        a=e(t,-1,.25)*(1-sm(t,s.two-.35,.2)); s.title(c,["Level 2: which glass","gets *full first?*"],200,100,a,1+.05*pop(t,s.which,.3)); s.timer(c,t,372)
        def one(L,b,en,size=100): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,250,size,min(1,g),max(.01,g))
        one(["Glass 2? *Too high!*"],s.no-.05,s.lower-.05); one(["All of it to *glass 3*"],s.lower,s.three+.35); one(["*Almost* full..."],s.three+.5,s.then); one(["It *empties itself!*"],s.then+.15,s.siph-.02); one(["A bent pipe: *a siphon*"],s.siph+.05,s.four_-.05); one(["Glass 4? *Runs off!*"],s.four_,s.five-.05); one(["Glass 5? *Blocked!*"],s.five,s.full-.02); one(["*Glass 6* is first!"],s.full+.05,1e9,112)
        for n,b,en in(("k1",s.no,s.lower-.1),("k2",s.five+.25,s.full)): x,y=A(n); g=pop(t,b,.25)*(1-sm(t,en-.1,.2)); g>0 and s.markp(c,False,x,y,min(1,g),17,46*k*g)
        x,y=A("bend"); s.tagp(c,"siphon",x,y-78*k,50*k,"#101C4A",pop(t,s.siph+.25,.3)*(1-sm(t,s.four_+.3,.2)),"#FFFFFF")
        x,y=A("half4"); s.tagp(c,"half",x-64*k,y-70*k,46*k,"#101C4A",pop(t,s.four_+.45,.3)*(1-sm(t,s.five+.1,.2)),"#FFFFFF")
    def sounds(s):
        T0=s.go-.05; TB=s.no+.95; TC=TB+.60; TS=s.then+.35; TF=TS+.42; TH=TF+1.75; T6=TH+.72; TG=s.full+.72; o=[(.05+.09*n,"mar",note(2+2*n),.30,(-.1,.0,-.5,.4,.0,.4,-.5)[n]) for n in range(1,7)]
        o+=[(.35+.80*i+.34+.45,"mar",note(9+(i%2)*2),.34,0) for i in range(int((T0-.9)/.80))]; o+=[(T0-.3,"clack",700.,.4,0)]+[(T0+.25+.055*i,"soft",note(4+(i*7)%9),.13,.3*math.sin(i)) for i in range(int((s.full+1.1-T0)/.055))]
        o+=[(s.no,"wood",140.,.8,-.3),(s.no+.08,"wood",105.,.6,-.3)]+[(TB+.09*i,"mar",note(9-i),.24,.2) for i in range(7)]+[(TC+.2+.22*i,"mar",note(1+i//2),.20+.005*i,.25) for i in range(int((TS-TC-.2)/.22))]
        o+=[(TS+.05+.065*i,"mar",note(12-i%9),.24,.1) for i in range(18)]+[(TS+1.3+.13*i,"mar",note(9-i),.18,.2) for i in range(9)]+[(TH+.09*i,"mar",note(8-i),.22,-.2) for i in range(7)]
        o+=[(s.five+.25,"wood",140.,.8,.3),(s.five+.33,"wood",105.,.6,.3)]+[(s.full-.3+.13*i,"mar",note(3+i),.24,-.25) for i in range(7)]+[(TG+.10*i,"bell",note(9+2*i),.34,-.1) for i in range(4)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.10,"whoosh"),(s.then+.3,"whoosh"),(s.full+.70,"ding")]
if __name__=="__main__": S216(D).cli()
