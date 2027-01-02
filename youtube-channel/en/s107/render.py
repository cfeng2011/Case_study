"""The anchor goes overboard: the water level goes down."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S107(Real):
    CUT=(("wood_","end"),); SUBT="goes"; SUBD=.5
    BEATS=dict(what=("q","What does"),up_=("q","up"),down_=("q","down"),same=("q","stay"),goes=("a","It goes"),board_=("w","On board"),weigh=("w","its weight"),ground=("w","On the ground"),own=("w","its own"),iron=("w","And iron"),wood_=("x","An anchor"))
    HOLD={"a":1.9,"w":1.9,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Anchor *overboard!*","Water level: up or down?"],185,104,a); s.timer(c,t,372)
        for i,(k,b) in enumerate((("up",s.up_),("down",s.down_),("same",s.same))): g=pop(t,b,.25)*(1-sm(t,s.go-.05,.15)); s.tagp(c,k,(250,540,830)[i],1400,56,"#FFFFFF",g)
        g=pop(t,s.goes,.3)*(1-sm(t,s.board_-.1,.2)); s.title(c,["It goes *down!*"],205,128,min(1,g),max(.01,g))
        x,y=A("sm"); _,y1=A("lm"); a=e(t,s.goes+.55,.25)*(1-sm(t,s.board_-.1,.15))
        if a>0: s.tagp(c,"before",x-150,y-52,44,YEL,pop(t,s.goes+.55,.25)*(1-sm(t,s.board_-.1,.15))); s.arrow(c,x+20,y+4,x+20,y+20+(y1-y-24)*min(1,(t-s.goes-.55)/.4),"#FFFFFF",a,15)
        g=pop(t,s.board_+.1,.3)*(1-sm(t,s.ground-.1,.15)); s.title(c,["On board: its *weight*"],205,104,min(1,g),max(.01,g))
        g=pop(t,s.ground+.1,.3)*(1-sm(t,s.iron-.1,.15)); s.title(c,["On the ground: its *size*"],205,96,min(1,g),max(.01,g))
        g=pop(t,s.iron,.3)*(1-sm(t,s.wood_-.15,.15)*(s.W>1080)); s.title(c,["Iron is *7.9 times*","as heavy as water"],185,104,min(1,g),max(.01,g))
        x,y=A("cub"); g=pop(t,s.weigh+.75,.25)*(1-sm(t,s.ground-.05,.15)); s.tagp(c,"as heavy as the anchor",x,y-48,42,YEL,g)
        x,y=A("cub1"); g=pop(t,s.own+.1,.25)*(1-sm(t,s.wood_-.25,.15)*(s.W>1080)); s.tagp(c,"as big as the anchor",x-20,y-50,42,YEL,g)
    def sounds(s):
        o=[(.74,"wood",210.,.7,-.3),(.74,"clack",400.,.45,-.3),(.80,"soft",note(1),.4,-.3)]+[(b,"mar",note(k),.36,p) for b,k,p in((s.up_,9,-.4),(s.down_,5,0.),(s.same,7,.4))]
        for b in(s.go-.05,s.ground-.10): o+=[(b,"wood",240.,.45,-.3),(b+.74,"thud",95.,.75,.3),(b+.75,"soft",note(1),.7,.3),(b+.82,"soft",note(4),.45,.3),(b+1.69,"clack",420.,.45,.3),(b+1.69,"thud",130.,.35,.3)]+[(b+1.0+.13*j,"mar",note(12+j%3),.12,.3) for j in range(4)]
        o+=[(s.board_+.75,"wood",210.,.5,-.3),(s.board_+.75,"clack",400.,.35,-.3)]+[(s.weigh-.1+.085*i,"mar",note(4+i),.30,.3) for i in range(8)]+[(s.own+.1,"bell",note(12),.25,.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.board_,"whoosh"),(s.goes+.05,"ding")]
if __name__=="__main__": S107(D).cli()
