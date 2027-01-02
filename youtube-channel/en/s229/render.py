"""How does a sewing machine tie the top thread and the bottom thread together?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
RED,BLU="#FF4455","#5B97FF"
class S229(Real):
    BEATS=dict(belo=("q","one from below"),how_=("q","How does a"),a_=("a","It pulls"),whol=("a","the whole"),tip=("w","The needle has"),push=("w","It pushes"),back=("w","When it goes"),litt=("w","a little loop"),grab=("w","A spinning hook"),arou=("w","and pulls it"),only=("w","That only works"),tigh=("w","Then the loop"),one_=("w","one stitch"),fact=("x","A machine"),thou=("x","a thousand"))
    HOLD={"q":1.62,"a":1.1,"w":.8,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["How do the 2 threads","*get tied?*"],196,104,e(t,s.how_,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.tip-.12); s.title(c,["Around the","*whole spool!*"],162,96,min(1,g),.8+.2*g)
        s.title(c,["The hole is","*at the tip*"],196,112,e(t,s.tip,.25)*off(s.push-.1)); s.title(c,["Down through","*the cloth*"],196,112,e(t,s.push,.25)*off(s.back-.1)); s.title(c,["Back up:","*a loop* stays"],196,112,e(t,s.back,.25)*off(s.grab-.1)); s.title(c,["The hook","*grabs* the loop"],196,112,e(t,s.grab,.25)*off(s.arou-.08)); s.title(c,["… and pulls it","*all the way around*"],196,104,e(t,s.arou,.25)*off(s.only-.1)); s.title(c,["The spool","*just sits there!*"],196,112,e(t,s.only,.25)*off(s.tigh-.1)); s.title(c,["Pull it *tight* …"],236,112,e(t,s.tigh,.25)*off(s.one_-.08)); g=pop(t,s.one_,.3)*off(s.fact-.1); s.title(c,["*1 stitch!*"],236,136,min(1,g),.75+.25*g)
        s.title(c,["At home: *1,000*","times a minute!"],196,112,e(t,s.fact,.25))
        # which thread is which, and the question mark on the cover
        g=off(s.a_-.12,.12)
        if g>0:
            x,y=A("q"); k=1+.05*math.sin(t*5); text(c,"?",x,y+120*k,360*k,YEL,g,800,"c")
        s.title(c,["1 from *above* …"],236,112,e(t,1.36,.2)*off(s.belo-.05)); s.title(c,["… 1 from *below*"],236,112,e(t,s.belo,.2)*off(s.how_-.1))
        q=pop(t,s.belo,.3)*off(s.a_-.12)
        if q>0: x,y=A("pnl"); s.tagp(c,"blue thread",x+235,y+40,46,BLU,q,"#FFFFFF")
        g=e(t,s.tip+.1,.25)*off(s.push+.15)
        if g>0: x,y=A("eye"); s.arrow(c,x-260,y-70,x-44,y-8,YEL,g,19)
        g=e(t,s.litt-.15,.25)*off(s.grab-.05)
        if g>0: x,y=A("loop"); s.arrow(c,x-270,y-90,x-56,y-14,YEL,g,19)
        g=e(t,s.only+.15,.25)*off(s.tigh-.2)
        if g>0: x,y=A("bob"); q=14*math.sin(t*11); [s.arrow(c,x+d*(250+q),y,x+d*(330+q),y,YEL,g,17) for d in(-1,1)]
    def sounds(s):
        o=[]; T=np.arange(0,s.cd-.1,1/1.5); o+=[(x+.20,"clack",620.,.55,0) for x in T]+[(x+.52,"wood",300.,.40,.1) for x in T]
        o+=[(s.a_+.03,"mar",note(7),.36,0),(s.a_+.16,"mar",note(9),.36,0),(s.a_+.29,"bell",note(12),.36,0),(s.a_+.70,"clack",620.,.5,0)]+[(s.a_+1.0+.10*i,"soft",note(5+i),.24,(-.4,-.3,-.1,.1,.3,.4,.3,.1)[i]) for i in range(8)]+[(s.a_+2.3,"wood",300.,.5,0)]
        o+=[(s.tip+.12,"mar",note(8),.34,0),(s.push+.55,"clack",620.,.5,0),(s.push+.58,"wood",200.,.5,0)]+[(s.back+.35+.12*i,"soft",note(4+i),.24,.1) for i in range(6)]+[(s.grab+.45,"clack",1400.,.6,.1),(s.grab+.5,"mar",note(9),.34,0)]
        o+=[(s.arou+.15+.16*i,"soft",note(3+i),.26,-.4+.1*i) for i in range(9)]+[(s.only+.25+.30*i,"wood",260.+30*(i%2),.50,(-.2,.2)[i%2]) for i in range(6)]+[(s.tigh+.25+.09*i,"soft",note(6+i),.26,.3-.03*i) for i in range(9)]+[(s.one_+.03,"wood",300.,.7,0),(s.one_+.05,"bell",note(9),.34,0),(s.one_+.18,"bell",note(13),.34,0)]
        return o+[(x,"clack",620.+40*(i%3),.42,0) for i,x in enumerate(np.arange(s.fact+.1,s.total-.6,.25))]+[(x+.12,"wood",300.,.30,.1) for x in np.arange(s.fact+.1,s.total-.6,.25)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.a_-.05,"whoosh"),(s.tip-.45,"whoosh"),(s.push+.1,"whoosh"),(s.grab+.8,"whoosh"),(s.tigh+.3,"whoosh"),(s.fact-.35,"whoosh")]
if __name__=="__main__": S229(D).cli()
