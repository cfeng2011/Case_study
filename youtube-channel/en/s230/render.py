"""One side of the wheel carries a boat, the other side only water. Which side is heavier?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S230(Real):
    BEATS=dict(just0=("q","The other side"),whic=("q","Which side"),a_=("a","Neither"),same=("a","They weigh"),floa=("w","A floating boat"),exac=("w","exactly its own"),sail=("w","So when it sails"),just=("w","just as much"),scot=("w","That's why"),powe=("w","needs so little"),lift=("w","One lift takes"),eigh=("w","boiling eight"),any_=("x","And it works"),fits=("x","as long as"))
    HOLD={"q":1.62,"a":.9,"w":.8,"x":1.7}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["A *boat* here …"],236,112,e(t,1.36,.2)*off(s.just0-.05)); s.title(c,["… just *water* there"],236,104,e(t,s.just0,.2)*off(s.whic-.08)); s.title(c,["Which side is","*heavier?*"],196,112,e(t,s.whic,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.same-.06); s.title(c,["*Neither!*"],236,150,min(1,g),max(.01,g)); s.title(c,["Same *weight!*"],236,124,e(t,s.same,.25)*off(s.floa-.1))
        s.title(c,["The boat makes","*a hole* in the water"],196,104,e(t,s.floa,.25)*off(s.exac-.08)); s.title(c,["That water weighs","*as much as the boat!*"],196,100,e(t,s.exac,.25)*off(s.sail-.2)); s.title(c,["Boat *in* …"],236,120,e(t,s.sail-.05,.2)*off(s.just-.08)); s.title(c,["Boat *in*,","water *out!*"],196,120,e(t,s.just,.2)*off(s.scot-.1))
        s.title(c,["Falkirk Wheel,","*Scotland*"],196,112,e(t,s.scot,.25)*off(s.lift-.1)); s.title(c,["1 lift ="],236,124,e(t,s.lift,.25)*off(s.eigh-.15)); g=pop(t,s.eigh-.1,.3)*off(s.any_-.1); s.title(c,["1 lift =","*8 hot kettles!*"],196,112,min(1,g)); s.title(c,["*Any* boat …"],236,124,e(t,s.any_,.25)*off(s.fits-.08)); s.title(c,["… as long as","*it fits!*"],196,120,e(t,s.fits,.25))
        # question mark and equals sign at the hub
        x,y=A("hub"); g=pop(t,s.whic-.05,.3)*off(s.a_-.05,.1); z=0
        def disc(w,g,col,fg):
            c.save(); c.translate(x,y); c.scale(g,g); c.drawCircle(0,0,66,P("#0B142B")); c.drawCircle(0,0,57,P(col)); text(c,w,0,34,96,fg,1,800,"c"); c.restore()
        g>0 and disc("?",g,"#FFFFFF","#0B142B"); g=pop(t,s.a_+.1,.35)*off(s.floa-.35,.2); g>0 and disc("=",g,YEL,"#0B142B")
    def sounds(s):
        o=[(.15+.52*i,"soft",note(2+2*(i%3)),.22,(-.3,.3)[i%2]) for i in range(9)]+[(s.a_+.05,"clack",500.,.7,0),(s.a_+.08,"mar",note(7),.36,0),(s.a_+.20,"mar",note(11),.36,0),(s.same+.05,"bell",note(9),.34,0)]+[(x,"wood",150.,.4,q) for x,q in((s.a_+.65,-.4),(s.a_+1.15,-.4),(s.a_+.77,.4),(s.a_+1.27,.4))]
        o+=[(s.floa+.2+.07*i,"soft",note(3+i),.24,-.2) for i in range(8)]+[(s.exac+.10,"thud",85.,.9,-.1),(s.exac+.12,"soft",note(4),.35,0),(s.exac+.25,"bell",note(11),.32,0)]+[(s.sail+.1+.17*i,"soft",note(9-i%5),.24,.1) for i in range(8)]+[(s.just+.1,"mar",note(8),.34,0),(s.just+.22,"mar",note(12),.34,0)]
        o+=[(x,"wood",120.+8*(i%4),.34,0) for i,x in enumerate(np.arange(s.scot+.1,s.eigh,.22))]+[(s.eigh+.10+.10*i,"mar",note(3+i),.32,-.5+.14*i) for i in range(8)]+[(s.eigh+.10+.10*i,"clack",700.+40*i,.36,-.5+.14*i) for i in range(8)]
        return o+[(s.any_+.1+.17*i,"soft",note(7-i%5),.24,0) for i in range(8)]+[(s.fits+.05,"wood",130.,.7,0),(s.fits+.30,"bell",note(12),.34,0),(s.fits+.70,"wood",150.,.4,-.4),(s.fits+.82,"wood",150.,.4,.4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.floa-.3,"whoosh"),(s.sail-.2,"whoosh"),(s.scot-.25,"whoosh"),(s.any_-.3,"whoosh")]
if __name__=="__main__": S230(D).cli()
