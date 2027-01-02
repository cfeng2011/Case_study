"""Borromean rings: no two of the three are linked, and still they cannot be pulled apart."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
RED,GLD,BLU="#FF5A66","#FFC93C","#62BEFF"
class S182(Real):
    SUBT="fall"; SUBD=1.5; HOLD={"a":1.6,"w":.5,"x":1.5}
    BEATS=dict(any=("q","Take any"),notl=("q","they are not"),canyou=("q","So, can"),noway=("a","No way"),cut=("a","But cut"),one=("a","one ring"),fall=("a","fall apart"),why=("w","It's like"),rps=("w","rock, paper"),rb=("w","Red goes"),bg=("w","blue goes"),gr=("w","and gold"),four=("x","with four"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Can you pull these","*3 rings* apart?"],185,112,-1,s.go-.1); s.timer(c,t,372)
        T(["*NO WAY!*"],205,150,s.noway,s.cut-.1,1); T(["Cut *1 ring* ..."],205,130,s.cut,s.one+.05); T(["*ALL 3* fall apart!"],205,118,s.fall-.1,s.why-.45,1)
        T(["Like *rock, paper,*","*scissors*"],185,116,s.why-.1,s.rb-.1); 
        for p,q,cp,cq,a,b in(("Red","blue",RED,BLU,s.rb-.05,s.bg-.1),("Blue","gold",BLU,GLD,s.bg-.05,s.gr-.1),("Gold","red",GLD,RED,s.gr-.05,s.four-.45)):
            g=e(t,a,.22)*(1-sm(t,b,.14))
            if g>0: s.three(c,((p,cp),(" goes around ","#FFFFFF"),(q,cq)),205,92,g)
        for i in range(3): b=s.any+.02+1.14*i; g=pop(t,b+.34,.22)*(1-sm(t,b+.98,.12)); s.tagp(c,"not linked!",540,1180,60,YEL,g)
        T(["Would it work","with *4 rings?*"],185,120,s.four-.3,s.total+1)
    def three(s,c,P_,y,z,g):
        """one line in several colours, lettered like the titles"""
        w=sum(tw(p,z) for p,_ in P_); z=z*min(1,1000/w); w=sum(tw(p,z) for p,_ in P_)
        x=540-w/2
        for p,col in P_: text(c,p,x,y,z,col,g,800,"l",out=11); x+=tw(p,z)
    def sounds(s):
        o=[(.06+.155*i,"clack",330.+45*(i%3),.55-.05*i,.25*(-1)**i) for i in range(6)]
        for i in range(3): b=s.any+.02+1.14*i; o+=[(b+.12,"soft",note(3+2*i),.34,-.3+.3*i),(b+.36,"bell",note(5+2*i),.18,-.3+.3*i),(b+.80,"soft",note(5+2*i),.26,-.3+.3*i)]
        for i in range(5): b=s.noway+.05+.35*i; o.append((b,"clack",360.+30*(i%3),.5*.8**i,.2*(-1)**i)) if b<s.cut-.2 else None
        sn=s.one+.10; o+=[(sn,"clack",1100.,.7,.4),(sn+.02,"bell",1250.,.35,.4),(sn+.05,"clack",500.,.4,.3)]
        for b,sx,p in((sn+.16+.50+.62,-.6,0),(sn+.62+.62,0.,2),(sn+.95+.62,.6,4)): o+=[(b,"clack",300.+40*p,.7,sx),(b,"bell",note(4+p),.34,sx),(b+.34,"clack",330.+40*p,.35,sx)]
        o+=[(s.why-.45+.05*j,"soft",900.*2**(-j/7),.14,0.) for j in range(12)]
        return o+[(s.rb,"bell",note(4),.3,-.4),(s.bg,"bell",note(6),.3,.4),(s.gr,"bell",note(8),.3,0.),(s.four+.1,"bell",note(9),.3,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.why-.45,"whoosh"),(s.fall,"ding"),(s.four-.1,"whoosh")]
if __name__=="__main__": S182(D).cli()
