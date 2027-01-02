"""The paint of a sharpened pencil ends in a wave. Is the sharpener broken?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
class S228(Real):
    BEATS=dict(wave=("q","ends in a wave"),isy=("q","Is your"),a_=("a","No, it's"),six=("w","A pencil has"),stic=("w","so its edges"),cuts=("w","The sharpener cuts"),more=("w","it takes off"),sixw=("w","Six sides"),rond=("x","A round pencil"),strl=("x","a straight line"),thre=("x","And a pencil with"),gian=("x","Three giant"))
    HOLD={"q":1.62,"a":.8,"w":.8,"x":1.6}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Is the sharpener","*broken?*"],196,112,e(t,s.isy,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.six-.12); s.title(c,["No: *perfect!*"],236,128,min(1,g),max(.01,g))
        s.title(c,["*6* flat sides"],236,120,e(t,s.six+.05,.25)*off(s.stic-.08)); s.title(c,["The edges","*stick out*"],196,112,e(t,s.stic,.25)*off(s.cuts-.1)); s.title(c,["A round *cone* …"],236,112,e(t,s.cuts,.25)*off(s.more-.55)); s.title(c,["… cuts more paint","*at the edges*"],196,104,e(t,s.more-.45,.25)*off(s.sixw-.08))
        g=pop(t,s.sixw,.3)*off(s.rond-.1); s.title(c,["6 sides =","*6 waves!*"],196,118,min(1,g),.8+.2*g)
        s.title(c,["Round: a","*straight* line"],196,112,e(t,s.rond,.25)*off(s.thre-.1)); s.title(c,["And with","*3 sides?*"],196,118,e(t,s.thre,.25)*off(s.gian-.08)); g=pop(t,s.gian,.3); s.title(c,["*3 giant*","waves!"],196,128,min(1,g),.75+.25*g)
        for T,k,w,col in((s.strl+.25,"r0","0","#FFFFFF"),(s.strl+.05,"h0","6","#FFFFFF"),(s.gian+.15,"t0","3",YEL)): g=pop(t,T,.3); x,y=A(k); g>0 and s.tagp(c,w,x,y+60,76,col,g,"#0B142B")
        s.chips(c,t,s.cuts+.45,s.sixw-.1)
    def chips(s,c,t,a,b):
        """shavings: yellow paint and wood"""
        if not a<=t<=b+.6: return
        (xt,yt),(xw,yw)=s.an("tip"),s.an("wav"); rg=random.Random(9)
        for i in range(70):
            T=a+(b-a)*i/70; u=(t-T)/.58; q=(T-a)/(b-a); f,vx,vy,z=rg.random(),rg.uniform(-420,420),rg.uniform(120,420),rg.random()
            if 0<=u<1: X=xt+(xw-xt)*f+vx*.35+vx*u; Y=yt+(yw-yt)*(.15+.85*q)*f-vy*u+1100*u*u; c.save(); c.translate(X,Y); c.rotate(z*360+u*600); rr(c,-17,-5,34,10,4,("#F3C58F","#FFC21F","#E0A262")[i%3],1-u**3); c.restore()
    def sounds(s):
        rg=random.Random(3); o=[(.25+.5*i,"soft",note(3+2*(i%4)),.24,0) for i in range(6)]+[(s.a_+.02,"mar",note(7),.36,0),(s.a_+.14,"mar",note(9),.36,0),(s.a_+.26,"bell",note(11),.36,0)]+[(x,"wood",150.,.40,q) for x,q in((s.a_+.61,-.3),(s.a_+1.01,-.3),(s.a_+.71,.3),(s.a_+1.11,.3))]
        o+=[(s.six+.33,"thud",100.,.9,0),(s.six+.34,"wood",230.,.8,0)]+[(s.stic+.07*i,"mar",note(4+i),.28,-.3+.12*i) for i in range(6)]+[(T,"tick",rg.uniform(900,1700),.30,(-.3,.3)[i%2]) for i,T in enumerate(np.arange(s.cuts+.40,s.sixw-.1,.062))]
        o+=[(s.sixw+.02+.10*i,"mar",note(5+i),.30,-.3+.12*i) for i in range(6)]
        for T in(s.rond-.25,s.thre-.20): o+=[(T+.34,"thud",105.,.8,0),(T+.35,"wood",240.,.7,0)]+[(T+.45+.06*i,"tick",rg.uniform(900,1700),.24,0) for i in range(16)]
        return o+[(s.strl+.27,"bell",note(7),.32,-.4),(s.gian+.05,"mar",note(7),.34,.3),(s.gian+.20,"mar",note(9),.34,.3),(s.gian+.35,"bell",note(12),.36,.3),(s.gian+.71,"wood",150.,.4,-.1),(s.gian+1.11,"wood",150.,.4,.1)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.isy-.1,"whoosh"),(s.six-.3,"whoosh"),(s.stic-.4,"whoosh"),(s.cuts-.2,"whoosh"),(s.rond-.4,"whoosh")]
if __name__=="__main__": S228(D).cli()
