"""The hook on a tape measure is loose: broken, or on purpose?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S223(Real):
    BEATS=dict(brok=("q","So, is"),nope=("a","Nope"),purp=("a","It's loose"),slid=("w","It slides exactly"),thic=("w","as it is thick"),edge=("w","Hook it over"),outw=("w","it slides out"),insi=("w","and zero is on the inside"),wall_=("w","Push it against"),inw=("w","it slides in,"),outs=("w","and zero is on the outside"),both=("w","Right both"),hamm=("x","But hammer"),now_=("x","and now it"),alwa=("x","one of the two"))
    HOLD={"q":1.62,"a":.45,"w":.45,"x":1.2}; SUBT="purp"; SUBD=.55
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["So is it","*broken?*"],196,124,e(t,s.brok,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.nope,.3)*off(s.purp-.08); s.title(c,["*Nope!*"],256,210,min(1,g),max(.01,g))
        s.title(c,["Loose *on purpose!*"],236,112,e(t,s.purp,.25)*off(s.slid-.1))
        s.title(c,["It slides …"],236,112,e(t,s.slid,.25)*off(s.thic-.28,.13))
        g=e(t,s.thic,.25)*off(s.edge-.1); s.title(c,["… as far as","it is *thick!*"],196,112,g)
        g=pop(t,s.thic+.55,.3)*off(s.edge-.15); x,y=A("l1"); s.tagp(c,"Perfect fit!",x+200,y+250,54,YEL,g)
        s.title(c,["Hook it over","an edge"],196,112,e(t,s.edge,.25)*off(s.outw-.08)); s.title(c,["Pull: it","slides *out*"],196,112,e(t,s.outw,.25)*off(s.wall_-.1))
        s.title(c,["Push it","against a wall"],196,112,e(t,s.wall_,.25)*off(s.inw-.08)); s.title(c,["Push: it","slides *in*"],196,112,e(t,s.inw,.25)*off(s.both-.08))
        s.title(c,["*Right*","both times!"],196,124,e(t,s.both,.25)*off(s.hamm-.1),1+.06*pop(t,s.both+.1,.3))
        s.title(c,["Hammer it","*tight?*"],196,124,e(t,s.hamm,.25)*off(s.now_-.08)); s.title(c,["*Now* it's","broken!"],196,124,e(t,s.now_,.25))
        for a,b,w,ok in((s.insi,s.wall_-.12,"4",True),(s.outs,s.hamm-.1,"4",True),(s.now_+.55,99,"3.7",False)): s.measure(c,t,a,b,w,ok)
    def measure(s,c,t,a,b,w,ok):
        """the length between the two edges, and what the tape says"""
        g=e(t,a,.35)*(1-sm(t,b,.15))
        if g<=0: return
        (x0,y0),(x1,y1),(u0,v0),(u1,v1)=[s.an(k) for k in("mz","mf","uz","uf")]; col=YEL if ok else "#FF3B4E"; xm=x0+(x1-x0)*g; y=y0
        for x,v in((x0,v0),(x1,v1)):
            if x<=xm+1: [c.drawLine(x,v-34,x,y+46,P(k,g,q)) for k,q in(("#05080F",17),(col,8))]
        s.arrow(c,x0+20,y,max(x0+60,xm-10),y,col,g,11); s.arrow(c,x1-20,y,min(x1-60,x0+10+(x1-x0)*(1-g)),y,col,g,11); p=pop(t,a+.30,.3)*(1-sm(t,b,.15)); z=pop(t,a+.62,.25)
        if p>0: q=tw(w,76)+56+(84 if z>.05 else 0)*min(1,z); c.save(); c.translate((x0+x1)/2,y+2); c.scale(p,p); rr(c,-q/2,-54,q,108,40,"#0B142B"); text(c,w,-q/2+28,27,76,"#FFFFFF",1,800,"l"); z>.05 and s.markp(c,ok,q/2-54,0,min(1,z),15,25*z); c.restore()
    def sounds(s):
        T=[.12,.36,.60,.84,1.30,1.54,2.05,2.29]+[s.cd+x for x in(.35,.60,1.15,1.40)]+[s.nope+.10,s.nope+.32,s.purp+.25,s.purp+.47]; hit=[s.hamm+x for x in(.42,.80,1.16)]
        o=[(a+.03,"clack",(1250.,980.)[i%2],.62 if i<8 else .42,-.1) for i,a in enumerate(T)]+[(s.nope+.02,"mar",note(7),.34,0),(s.nope+.14,"mar",note(9),.34,0),(s.nope+.26,"mar",note(11),.34,0)]
        o+=[(s.slid+.30+.07*i,"soft",note(3+i),.28,0) for i in range(8)]+[(s.thic+.50,"clack",1400.,.5,0),(s.thic+.55,"bell",note(9),.34,0),(s.thic+.66,"bell",note(13),.30,0)]
        o+=[(s.edge+.56,"wood",170.,.7,0),(s.outw+.04,"clack",1100.,.8,-.2),(s.insi+.62,"bell",note(8),.34,0),(s.insi+.72,"bell",note(12),.30,0),(s.wall_+.62,"wood",150.,.7,0),(s.inw+.04,"clack",900.,.9,-.2),(s.outs+.62,"bell",note(8),.34,0),(s.outs+.72,"bell",note(12),.30,0)]
        o+=[(s.both+.05+.08*i,"mar",note(7+2*i),.30,-.2+.13*i) for i in range(4)]+[(h,"thud",95.,.95,0) for h in hit]+[(h+.005,"clack",700.,.85,0) for h in hit]
        return o+[(s.now_+.34,"wood",120.,.9,-.3),(s.now_+1.17,"mar",note(2),.42,0),(s.now_+1.33,"mar",note(0),.42,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.brok-.2,"whoosh"),(s.edge-.05,"whoosh"),(s.wall_-.2,"whoosh"),(s.hamm-.15,"whoosh"),(s.now_-.25,"whoosh")]
if __name__=="__main__": S223(D).cli()
