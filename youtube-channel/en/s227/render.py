"""Is striped toothpaste striped inside the tube, too?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S227(Real):
    BEATS=dict(insd=("q","So is it"),a_=("a","No!"),whit=("a","It's almost"),pipe=("w","a short pipe"),thru=("w","and the white paste"),arou=("w","Around this pipe"),redp=("w","a little red"),sque=("w","Squeeze the tube"),hole=("w","through tiny holes"),evry=("w","Every hole"),othr=("x","Other brands"),side=("x","side by side"),thik=("x","The paste is so"),mixx=("x","they don't mix"))
    HOLD={"q":1.62,"a":.9,"w":.6,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Striped *inside*","the tube, too?"],196,108,e(t,s.insd,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.whit-.06); s.title(c,["*No!*"],256,190,min(1,g),max(.01,g)); s.title(c,["Almost *all white!*"],236,108,e(t,s.whit,.25)*off(s.w0-.1))
        s.title(c,["A short *pipe*"],236,116,e(t,s.pipe-.25,.25)*off(s.thru-.08)); s.title(c,["White goes","*through* it"],196,112,e(t,s.thru,.25)*off(s.arou-.1)); s.title(c,["*Red* sits","around it"],196,112,e(t,s.arou+.1,.25)*off(s.sque-.1)); s.title(c,["*Squeeze!*"],236,140,e(t,s.sque,.2)*off(s.hole-.35),.8+.2*pop(t,s.sque,.3)); s.title(c,["Tiny *holes*"],236,120,e(t,s.hole-.2,.2)*off(s.evry-.1)); s.title(c,["1 hole =","*1 stripe!*"],196,120,e(t,s.evry,.25)*off(s.othr-.1))
        s.title(c,["Other brands:","*side by side*"],196,108,e(t,s.othr,.25)*off(s.thik-.1)); s.title(c,["Too *thick*","to mix!"],196,120,e(t,s.thik,.25))
        # the white paste goes down through the pipe
        g=e(t,s.thru,.3)*off(s.arou-.1)
        if g>0: (x0,y0),(x1,y1)=A("c1"),A("c0"); [s.arrow(c,x0,y0+(y1-y0)*u-45,x0,y0+(y1-y0)*u+45,"#2F7BEA",g*math.sin(math.pi*u),17) for k in range(3) for u in[(t*.75+k/3)%1]]
        g=e(t,s.pipe,.25)*off(s.thru-.05)
        for n,d in(("pl",-1),("pr",1)):
            x,y=A(n); g>0 and s.arrow(c,x+d*230,y-120,x+d*36,y-18,YEL,g,19)
        for n,d in(("rl",-1),("rr_",1)):
            x,y=A(n); q=pop(t,s.redp-.1+.12*(d>0),.3)*off(s.sque-.1); q>0 and s.arrow(c,x+d*60,y-330,x+d*10,y-60,YEL,min(1,q),19)
        g=e(t,s.hole-.1,.25)*off(s.evry-.25)
        for n,d in(("hl",-1),("hr",1)):
            x,y=A(n); g>0 and s.arrow(c,x+d*215,y+8*math.sin(t*9),x+d*30,y,"#FFFFFF",g,19)
    w0=property(lambda s:s.pipe-.25)
    def sounds(s):
        o=[(.1+.28*i,"soft",note(2+(i*3)%5),.20,-.2) for i in range(9)]+[(2.5,"wood",210.,.45,0),(s.a_+.02,"mar",note(4),.36,0),(s.a_+.16,"mar",note(0),.36,0),(s.whit+.05,"bell",note(9),.34,0)]+[(x,"wood",150.,.38,q) for x,q in((s.a_+.71,-.4),(s.a_+1.11,-.4),(s.a_+.81,.4),(s.a_+1.21,.4))]
        o+=[(s.pipe+.02,"mar",note(7),.34,0),(s.pipe+.14,"mar",note(11),.34,0)]+[(s.thru+.2+.24*i,"soft",note(9-i),.22,0) for i in range(7)]+[(s.redp-.08,"wood",230.,.5,-.3),(s.redp+.05,"wood",230.,.5,.3),(s.sque+.1,"thud",90.,.7,0)]
        o+=[(s.hole-.05,"clack",1500.,.55,-.3),(s.hole+.03,"clack",1700.,.55,.3)]+[(s.hole+.3+.26*i,"soft",note(3+(i*2)%6),.22,0) for i in range(12) if s.hole+.3+.26*i<s.othr-.4]+[(s.evry+.35+.11*i,"mar",note(6+i),.28,-.3+.12*i) for i in range(6)]
        return o+[(s.othr+.1+.09*i,"mar",note(3+2*i),.28,(-.3,0,.3)[i%3]) for i in range(3)]+[(s.othr+.7+.26*i,"soft",note(2+(i*3)%7),.22,0) for i in range(10) if s.othr+.7+.26*i<s.thik+.8]+[(s.thik+.95,"wood",200.,.5,0),(s.thik+1.0,"bell",note(11),.34,0),(s.thik+1.56,"wood",150.,.4,-.4),(s.thik+1.66,"wood",150.,.4,.4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.insd-.3,"whoosh"),(s.a_-.04,"whoosh"),(s.pipe-.45,"whoosh"),(s.evry-.35,"whoosh"),(s.othr-.25,"whoosh")]
if __name__=="__main__": S227(D).cli()
