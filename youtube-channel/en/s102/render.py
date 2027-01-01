"""A finger in the water: the balance tips although nobody touches the glass."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S102(Real):
    SUBT="down"
    CUT=(("how_","end"),)
    BEATS=dict(two=("q","Two glasses"),dip=("q","You dip"),without=("q","without"),what=("q","What happens"),down=("a","The left"),push=("w","The water"),so=("w","So your"),hard=("w","just as"),try_=("w","Try it"),how_=("x","How hard"))
    HOLD={"a":1.6,"w":1.7,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.down-.1,.2)); s.title(c,["Dip a finger in.","*Does the scale tip?*"],185,104,a); s.timer(c,t,372)
        L=("left down","nothing","left up")
        for i,k in enumerate(L): g=pop(t,s.what+.05+.18*i,.3)*(1-sm(t,s.down-.1,.15)); s.tagp(c,k,(215,540,865)[i],1385,50,"#FFFFFF",g)
        g=pop(t,s.down+.35,.3)*(1-sm(t,s.push-.1,.2)); s.title(c,["*It goes down!*"],205,128,min(1,g),max(.01,g))
        x,y=A("tip"); g0,g1=A("g0")
        a=e(t,s.push+.3,.3)*(1-sm(t,s.try_-.1,.2)); s.arrow(c,x+112,y+40,x+112,y+40-190*min(1,max(.05,(t-s.push-.3)/.5)),"#FFFFFF",a,20)
        a=e(t,s.so+.3,.3)*(1-sm(t,s.try_-.1,.2)); s.arrow(c,g0-118,g1-30,g0-118,g1-30+200*min(1,max(.05,(t-s.so-.3)/.5)),YEL,a,20)
        a=e(t,s.push,.25)*(1-sm(t,s.try_-.1,.2)); s.title(c,["Water pushes *up*"]+(["Finger pushes *down*"] if t>s.so else []),185,102,a)
        g=pop(t,s.try_,.3)*(1-sm(t,s.how_-.1,.2)); s.title(c,["Try it on a","*kitchen scale!*"],185,112,min(1,g),max(.01,g))
    def sounds(s):
        return [(s.two+.1,"mar",note(6),.35,-.4),(s.two+.3,"mar",note(6),.35,.4)]+[(s.what+.05+.18*i,"mar",note(7+i),.34,-.4+.4*i) for i in range(3)]+[(s.down+.10,"soft",note(2),.6,-.4),(s.down+.14,"clack",500.,.3,-.4),(s.down+.20,"clack",720.,.2,-.4),(s.down+.62,"thud",120.,.5,-.3),(s.down+.64,"wood",190.,.4,-.3)]+[(s.push+.3+.07*j,"mar",note(5+j),.26,-.3) for j in range(5)]+[(s.so+.3+.07*j,"mar",note(9-j),.26,-.3) for j in range(5)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.dip-.1,"whoosh"),(s.down+.4,"ding")]
if __name__=="__main__": S102(D).cli()
