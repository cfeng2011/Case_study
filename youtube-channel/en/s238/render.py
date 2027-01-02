"""Two holes of the same size in a sharpener: what is the second one for?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"
class S238(Real):
    BEATS=dict(both=("q","and both"),sowh=("q","So what's"),a_=("a","Hole one"),two_=("a","Hole two"),look=("w","Look inside"),slip=("w","the lead slips"),shav=("w","So the blade"),stay=("w","and the lead stays"),stop=("w","it hits"),swit=("w","Now switch"),inh2=("w","the blade only"),need=("w","into a needle"),diff=("x","Two holes of"),thic=("x","one for thick"),thin=("x","and one for"))
    HOLD={"q":1.62,"a":1.05,"w":1.1,"x":1.9}; SUBT="two_"; SUBD=.5; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); p1=t<s.diff-.16; first=t<s.look-.10
        s.title(c,["Both holes:","*same size!*"],196,112,e(t,s.both-.3,.2)*off(s.sowh-.06)); s.title(c,["So what's the","*second one for?*"],176,108,e(t,s.sowh,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.two_-.06); s.title(c,["Hole 1:","*only the wood*"],196,112,min(1,g),.8+.2*g); g=pop(t,s.two_,.25)*off(s.look-.15); s.title(c,["Hole 2: *only the lead!*"],236,88,min(1,g),.8+.2*g)
        s.title(c,["Look *inside!*"],236,116,e(t,s.look,.2)*off(s.slip-.06)); s.title(c,["The lead slips","*through a gap*"],196,106,e(t,s.slip,.25)*off(s.shav-.06)); s.title(c,["The blade shaves","*only the wood*"],196,104,e(t,s.shav,.25)*off(s.stay-.06)); s.title(c,["The lead","*stays whole*"],196,110,e(t,s.stay,.25)*off(s.stop-.06)); g=pop(t,s.stop,.3)*off(s.swit-.06); s.title(c,["*Stop!*"],236,132,min(1,g),.8+.2*g)
        s.title(c,["Now hole *2*"],236,116,e(t,s.swit,.25)*off(s.inh2-.06)); s.title(c,["The blade touches","*only the lead*"],196,104,e(t,s.inh2,.25)*off(s.need-.2)); g=pop(t,s.need-.1,.3)*off(s.diff-.25); s.title(c,["A *needle!*"],236,132,min(1,g),.8+.2*g)
        s.title(c,["*Different* sizes?"],236,104,e(t,s.diff,.25)*off(s.thic-.3)); s.title(c,["For *thick*","and *thin* pencils!"],196,108,e(t,s.thic-.2,.25))
        if first:
            for i,k in enumerate(("t1","t2")): x,y=A(k); q=1+.3*pop(t,(s.a_,s.two_)[i],.25)*off((s.a_,s.two_)[i]+.5,.3); s.tagp(c,str(i+1),x,y,66*q,"#FFFFFF",1.,DARK)
            g=e(t,s.both-.3,.3)*off(s.a_-.45)
            if g>0:
                r=A("r1")[0]-A("h1")[0]
                for k in("h1","h2"): x,y=A(k); c.drawCircle(x,y,(r+12)*(1+.08*math.sin(max(0,t-s.both)*6)*math.exp(-1.2*max(0,t-s.both))),P(YEL,g,11))
                x=(A("h1")[0]+A("h2")[0])/2; y=A("h1")[1]; text(c,"=",x,y+34,110,YEL,g,800,"c")
        elif p1:
            g=pop(t,s.slip+.1,.3)*off(s.stop-.2)
            if g>0: x,y=A("gap"); s.arrow(c,x+235,y+60,x+52,y+6,"#FFFFFF",min(1,g),13); s.tagp(c,"gap",x+268,y+92,54,"#FFFFFF",min(1,g),DARK)
            g=pop(t,s.shav+.05,.3)*off(s.swit-.3)
            if g>0: x,y=A("bl1"); s.arrow(c,x-110,y+130,x-14,y+26,YEL,min(1,g),13); s.tagp(c,"blade",x-120,y+172,54,YEL,min(1,g),DARK)
            g=pop(t,s.stop,.3)*off(s.swit-.1)
            if g>0: x,y=A("stp"); s.tagp(c,"stop",x+130,y,58,"#FF4D5E",min(1,g),"#FFFFFF")
            g=pop(t,s.inh2+.1,.3)*off(s.diff-.3)
            if g>0: x,y=A("bl2"); s.arrow(c,x-200,y+70,x-26,y+8,YEL,min(1,g),13); s.tagp(c,"blade",x-240,y+104,54,YEL,min(1,g),DARK)
        else:
            a=off(s.total-2.5,.2)
            for k,tx,T,col in(("big","thick",s.thic,"#FF9AA2"),("sml","thin",s.thin,"#8FC4FF")):
                g=pop(t,T,.3)
                if g>0: x,y=A(k); s.tagp(c,tx,x,y-70,64,col,min(1,g),DARK)
    def sounds(s):
        gr=lambda a,b,f=420,v=.26:[(x,"tick",f*3+200*(i%3),v,0) for i,x in enumerate(np.arange(a,b,.085))]+[(x,"wood",f*.6,v*.8,0) for x in np.arange(a,b,.17)]
        o=[(.05,"wood",300.,.5,0),(s.both-.2,"bell",note(5),.24,-.2),(s.both+.05,"bell",note(5),.24,.2),(s.sowh,"bell",note(7),.22,0)]+gr(s.a_+.1,s.two_-.4)+[(s.two_-.38,"clack",500.,.8,-.2)]+gr(s.two_+.5,s.look-.75,700,.2)+[(s.look-.7,"bell",note(12),.36,.2)]
        o+=[(s.look,"bell",note(5),.2,0),(s.slip+.1,"mar",note(5),.28,0)]+gr(s.slip-.2,s.stop+.05,380,.2)+[(s.stop+.09,"clack",420.,.95,0),(s.stop+.1,"thud",150.,.6,0),(s.swit,"bell",note(6),.22,.2)]+gr(s.inh2+.3,s.need+.35,720,.18)+[(s.need+.36,"bell",note(13),.36,0),(s.need+.5,"mar",note(10),.3,0)]
        return o+[(s.diff,"bell",note(4),.2,0),(s.thic+.2,"clack",300.,.9,-.3),(s.thin+.2,"clack",560.,.8,.3)]+gr(s.thic+.35,s.thic+.9,300,.16)+gr(s.thin+.35,s.thin+1.1,520,.14)
    def __init__(s,d): super().__init__(d); s.UI+=[(s.look-.2,"whoosh"),(s.swit-.1,"whoosh"),(s.diff-.22,"whoosh")]
if __name__=="__main__": S238(D).cli()
