"""Ice on steel and ice on wood: which one melts first?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S214(Real):
    LAND=((1.2,140.,.45),)
    BEATS=dict(steel=("q","One on steel"),wood_=("q","one on wood"),which=("q","Which one"),sit=("a","Sit on them"),feels=("a","feels much"),both_=("a","But both"),same_=("a","exactly"),pulls=("w","pulls the"),pushes=("w","And it pushes"),first_=("x","melts first"),keeps=("x","The wood"))
    HOLD={"q":3.05,"a":.25,"w":.25,"x":1.7}; SUBT="first_"; SUBD=.35
    DISP=[("Two ice cubes","2 ice cubes"),("One on","1 on"),("one on","1 on")]
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; k=(A("r")[0]-A("l")[0])/256
        a=e(t,-1,.25)*(1-sm(t,s.sit-.3,.2)); s.title(c,["Which ice cube","*melts first?*"],200,112,a,1+.05*pop(t,s.which,.3)); s.timer(c,t,372)
        for nm,lab,b in(("S","STEEL",s.steel),("W","WOOD",s.wood_)):
            g=pop(t,b,.3)*(1-sm(t,s.both_-.1,.2))+pop(t,s.first_-.3,.3); x,y=A(nm); g>0 and s.tagp(c,lab,x,y,52*k,"#FFFFFF",min(1.05,g))
        for nm in("S","W"): g=pop(t,s.both_+.1,.3)*(1-sm(t,s.pulls-.35,.2)); x,y=A(nm); g>0 and s.tagp(c,"20°C / 68°F",x,y,48*k,YEL,g)
        g=pop(t,s.feels,.3)*(1-sm(t,s.pushes-.1,.2)); x,y=A("f1"); g>0 and s.tagp(c,"Brrr!",x+10+4*math.sin(50*t),y-215*k,56*k,"#7FD0FF",g)
        def one(L,b,en,y=250,size=104): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["Steel *feels colder*"],s.feels-.1,s.both_); one(["But both are","*exactly the same!*"],s.both_,s.pulls-.35,200,104); one(["Steel *pulls heat* out fast"],s.pulls-.1,s.pushes-.05,250,86); one(["... and *pushes heat* in fast"],s.pushes,s.first_-.35,250,82); one(["Steel: *melted first!*"],s.first_-.25,1e9,250,104)
        x,y=A("c1"); g=pop(t,s.first_+.9,.3); g>0 and s.tagp(c,"gone!",x,y-10*k,62*k,YEL,g)
    def sounds(s):
        M0,M1=s.pushes+.35,s.first_+1.15; o=[(s.steel,"bell",note(9),.55,-.3),(s.steel+.02,"thud",160.,.5,-.3),(s.wood_,"wood",300.,.9,.3),(s.wood_+.02,"thud",150.,.5,.3)]+[(s.cd+.5+.5*i,"mar",note(5+2*(i%2)),.22,(-.3,.3)[i%2]) for i in range(5)]
        o+=[(s.sit+.35,"bell",note(7),.35,-.4),(s.sit+.35,"wood",260.,.6,.4)]+[(s.feels+.07*i,"tick",1900.,.35,-.4) for i in range(16)]+[(s.both_+.1+.1*i,"mar",note(6),.35,(-.3,.3)[i]) for i in range(2)]
        o+=[(s.pulls-.1+.055*i,"mar",note(1+(i*5)%8),.17,-.3) for i in range(30)]+[(s.pushes+.05*i,"mar",note(4+(i*5)%8),.17,-.2) for i in range(int((M1-s.pushes)/.05))]
        o+=[(M0+.2+.17*i+.05*(i%3),"soft",500.+90*(i%4),.22,-.3) for i in range(int((M1-M0)/.17))]+[(s.first_+.9+.1*i,"bell",note(8+2*i),.32,-.2) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.sit-.3,"whoosh"),(s.first_+.3,"ding")]
if __name__=="__main__": S214(D).cli()
