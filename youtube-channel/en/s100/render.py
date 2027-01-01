"""You step back from the mirror: do you see more of yourself?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S100(Real):
    SUBT="no"
    CUT=(("why","end"),); FY=-1125
    BEATS=dict(you=("q","You see"),green=("q","down to the"),back=("q","Now you take"),more=("q","Do you see"),no=("a","No!"),still=("w","It's still"),far=("w","no matter"),half=("w","To see all"),tall=("w","half as tall"),try_=("w","Go and"),why=("x","Here's why"),feet=("x","You see your"),stays=("x","And halfway"))
    HOLD={"a":1.2,"w":1.7,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.no-.1,.2)); s.title(c,["You take a step back.","*Do you see more?*"],185,100,a); s.timer(c,t,372)
        xl,yl=A("bl"); xr,yr=A("br"); g=pop(t,s.green+.1,.3)*(1-sm(t,s.half-.1,.2)); s.tagp(c,"green",(xl+xr)/2,yl+(xr-xl)*.07+62,58,"#3FC46E",g,"#FFFFFF")
        g=pop(t,s.no+.02,.3)*(1-sm(t,s.still-.1,.2)); s.title(c,["*No!*"],215,170,min(1,g),max(.01,g))
        a=e(t,s.still,.25)*(1-sm(t,s.half-.1,.2)); s.title(c,["Still *green*"]+(["at *any* distance"] if t>s.far else []),185,112,a)
        a=e(t,s.half,.25)*(1-sm(t,s.try_-.1,.2)); s.title(c,["To see all of you:"]+(["*half your height*"] if t>s.tall else []),185,104,a)
        g=pop(t,s.try_,.3)*(1-sm(t,s.why-.1,.2)); s.title(c,["*Try it!*"],205,150,min(1,g),max(.01,g))
    def sounds(s):
        o=[(s.no+.25+.30*i,"thud",95.+10*(i%2),.5,(-.2,.2)[i%2]) for i in range(5)]+[(s.far-.15+.30*i,"thud",95.+10*(i%2),.5,(-.2,.2)[i%2]) for i in range(5)]+[(s.far+1.6+.30*i,"thud",95.+10*(i%2),.5,(-.2,.2)[i%2]) for i in range(5)]
        return o+[(s.half+1.0+.09*i,"mar",note(12-i),.28,0.) for i in range(10)]+[(s.green+.1,"mar",note(8),.4,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.no+.05,"whoosh"),(s.half+1.9,"ding")]
if __name__=="__main__": S100(D).cli()
