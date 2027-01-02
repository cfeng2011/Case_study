"""A bicycle wheel on a rope, by one end of its axle: does it fall when it spins?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
RD,GR="#FF3B4E","#5BE38B"
class S201(Real):
    SUBT="no"; SUBD=1.0; BY=408; FY=0; HOLD={"a":1.3,"w":.55,"x":1.9}
    BEATS=dict(hook=("q","by just"),spin=("q","Spin it"),let=("q","let go"),fall=("q","Does it"),no=("a","No"),walk=("a","and slowly"),wo=("w","Without"),grav=("w","gravity"),but=("w","But a"),push=("w","turns every"),quart=("w","by a quarter"),so=("w","So the push"),side=("w","becomes a"),earth=("x","The Earth"),axis=("x","Its axis"),round=("x","One round"),years=("x","twenty-six"))
    def draw(s,c,t):
        s.shade(c,0,430,.52); s.shade(c,1920,1330,.42); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Will a *spinning* wheel","on a rope *fall down?*"],185,96,-1,s.go-.05); s.timer(c,t,372)
        T(["*No!* It stays up ..."],205,118,s.no-.05,s.walk-.12,1); T(["... and *walks*","in a *circle*"],185,112,s.walk,s.wo-.4); T(["Without the spin,","gravity *tips it over*"],185,98,s.wo-.1,s.but-.25); T(["With spin, every push","*turns by 90°*"],185,98,s.but,s.so-.2); T(["Push *down* becomes","push *sideways*"],185,106,s.so,s.earth-.4); T(["The *Earth* does it, too!"],205,100,s.earth-.1,s.axis-.12); T(["Its axis slowly","walks in a *circle*"],185,108,s.axis,s.years-.15); T(["One round takes","*26,000 years!*"],185,112,s.years,s.total+1)
        if t<s.go:
            x,y=A("hook"); k=pop(t,s.hook-.05,.3)*(1-sm(t,s.spin-.15,.15))
            if k>0: q=skia.Paint(Color4f=C4(YEL,min(1,k)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12); c.drawCircle(x,y,74*k,q)
        k=pop(t,s.grav-.02,.3)*(1-sm(t,s.but-.35,.15))
        if k>0: x,y=A("hub"); s.arrow(c,x,y,x,y+290*k,RD,min(1,k),34)
        if s.but-.1<t<s.earth-.3:
            x,y=A("hub"); k=pop(t,s.push-.02,.3); q=sm(t,s.quart+.05,.55); L=285; g=1-sm(t,s.side+.9,.3)
            if k>0:
                if q>0:
                    s.arrow(c,x,y,x,y+L,RD,.30*g,30); p=skia.Paint(Color4f=C4(YEL,.95*g),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeCap=skia.Paint.kRound_Cap); c.drawArc(skia.Rect.MakeLTRB(x-L-44,y-L-44,x+L+44,y+L+44),90,90*q,False,p); a=math.radians(90+90*q); ax,ay=x+(L+44)*math.cos(a),y+(L+44)*math.sin(a); d=a+math.pi/2; w=skia.Path(); w.moveTo(ax+34*math.cos(d),ay+34*math.sin(d)); [w.lineTo(ax+30*math.cos(d+z),ay+30*math.sin(d+z)) for z in(2.1,-2.1)]; w.close(); c.drawPath(w,skia.Paint(Color4f=C4(YEL,.95*g),AntiAlias=True))
                a=math.radians(90+90*q); s.arrow(c,x,y,x+L*k*math.cos(a),y+L*k*math.sin(a),mix(RD,GR,q) if False else (GR if q>.5 else RD),min(1,k)*g,34)
        k=pop(t,s.axis+.1,.3)*(1-sm(t,s.years+1.75,.2))
        if k>0 and t>s.earth:
            w=max(0.,t-(s.axis-.05))/(s.years+1.3-s.axis+.05); w=min(1.,w-.10*(1-math.exp(-w/.10))*(1-min(1,w))); x,y=A("rc"); s.tagp(c,f"{int(round(260*w))*100:,} years",540 if s.W<1081 else x,y-104,72,YEL,k)
    def sounds(s):
        rng=np.random.default_rng(3); o=[(.22,"clack",620.,.5,0.),(.24,"wood",230.,.6,0.),(.55,"clack",800.,.22,0.),(s.hook,"mar",note(4),.4,0.)]; o+=[(s.spin+d+.10,"soft",2400.,.35,0.) for d in(0.,.34,.68)]
        o+=[(s.spin+.3+.055*i,"tick",2400.+60*(i%3),.10,0.) for i in range(int((s.go-s.spin-.3)/.055))]+[(s.go+.05*i,"tick",2400.+60*(i%3),.09,0.) for i in range(int((s.wo-.35-s.go)/.05))]; o+=[(s.go+.02,"clack",1100.,.4,.2)]+[(s.go+.5+.52*i,"mar",note((0,2,4,7,9,7,4,2)[i%8]+2),.25,.5*math.cos(i*.7)) for i in range(8)]
        o+=[(s.grav+.42,"thud",110.,.7,0.),(s.grav+.44,"clack",600.,.5,0.),(s.push,"mar",note(3),.45,0.),(s.quart+.1,"mar",note(6),.35,-.1),(s.quart+.3,"mar",note(8),.35,-.2),(s.quart+.55,"bell",note(10),.35,-.3),(s.side+.05,"bell",note(9),.3,-.3)]; o+=[(s.axis+.25+.42*i,"mar",note((0,2,4,5,7,9,11,12,14)[i%9]),.24,.5*math.cos(i*.7)) for i in range(int((s.total-1.-s.axis)/.42))]; return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.03,"whoosh"),(s.spin+.02,"whoosh"),(s.spin+.36,"whoosh"),(s.spin+.70,"whoosh"),(s.no-.05,"ding"),(s.wo-.28,"whoosh"),(s.but-.16,"whoosh"),(s.earth-.28,"whoosh")]
if __name__=="__main__": S201(D).cli()
