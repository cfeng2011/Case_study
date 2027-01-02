"""All the cables of an elevator snap. How far do you fall?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
SN=(.35,.62,.86,1.08)
class S225(Real):
    BEATS=dict(flo=("q","You're on floor"),howf=("q","How far"),a_=("a","Just a few"),powr=("w","It works without"),comp=("w","and without a computer"),fall=("w","The falling elevator"),thin=("w","a thin rope"),spin=("w","and the rope spins"),fast=("w","Too fast"),swng=("w","Two weights"),lock=("w","and lock it"),stop_=("w","The rope stops"),wedg=("w","and pulls two"),brak=("w","So your own"),hold=("x","And if"),fail=("x","but the brake"),up_=("x","Then an almost"),ups=("x","falls up"))
    HOLD={"q":2.15,"a":.75,"w":.55,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.45); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        for i,T in enumerate(SN): s.ping(c,t,T,*A(f"b{i}"),i)
        s.ping(c,t,s.lock,*A("tip"),1,1.6); s.ping(c,t,s.lock,*A("tip2"),2,1.6)
        s.title(c,["*Floor 30*"],236,136,e(t,s.flo,.2)*off(s.howf-.1)); s.title(c,["How far","do you *fall?*"],196,118,e(t,s.howf,.25)*off(s.go+.05)); s.timer(c,t,372)
        for a,b,k in((s.go+.30,s.go+.72,1.),(s.wedg+.10,s.wedg+1.0,2.4)): s.sparks(c,t,a,b,k)
        # how far?
        g=e(t,s.a_+.05,.3)*off(s.fall-.35)
        if g>0: x0=A("f0")[0]-10; y0=A("f0")[1]; y1=A("f1")[1]; x=min(1000,A("s1")[0]+105); c.drawLine(x0,y0,x0+(1066-x0)*g,y0,P("#FFFFFF",.95*g,9)); s.arrow(c,x,y0+8,x,y0+(y1-y0)*g,YEL,g,18)
        s.title(c,["Just","*a few feet!*"],176,110,e(t,s.a_,.2)*off(s.powr-.1),.8+.2*pop(t,s.a_,.3)); g=pop(t,s.a_+.55,.3)*off(s.fall-.35); g>0 and s.tagp(c,"about 1 meter",868,A("f1")[1]+62,50,YEL,g)
        s.title(c,["No power!"],236,124,e(t,s.powr,.2)*off(s.comp-.06)); s.title(c,["No power!","*No computer!*"],196,112,e(t,s.comp,.2)*off(s.fall-.1))
        s.title(c,["A thin *rope*"],236,112,e(t,s.fall+.2,.25)*off(s.spin-.1)); s.title(c,["… spins","a *wheel*"],196,112,e(t,s.spin,.25)*off(s.fast-.1)); s.title(c,["*Too fast?*"],236,128,e(t,s.fast,.2)*off(s.swng-.08)); s.title(c,["The weights","*swing out*"],196,112,e(t,s.swng,.25)*off(s.lock-.05)); g=pop(t,s.lock+.1,.3)*off(s.stop_-.1); s.title(c,["*Locked!*"],236,136,min(1,g),max(.01,g))
        s.title(c,["The rope","*stops …*"],196,112,e(t,s.stop_,.25)*off(s.wedg-.05)); s.title(c,["… and pulls","two *wedges* in"],196,106,e(t,s.wedg,.25)*off(s.brak-.1)); s.title(c,["Your own fall","*is the brake!*"],196,106,e(t,s.brak,.25)*off(s.hold-.1))
        s.title(c,["Cables hold,","brake fails?"],196,112,e(t,s.hold,.25)*off(s.ups-.1)); s.title(c,["It falls","*UP!*"],196,136,e(t,s.ups,.2),.7+.3*pop(t,s.ups,.3))
        g=e(t,s.thin-.1,.25)*off(s.spin+.1); x,y=A("rp"); g>0 and s.arrow(c,x-150,y-70,x-30,y-10,YEL,g,20)
        g=pop(t,s.ups+.55,.3); x,y=A("cw"); g>0 and s.tagp(c,"heavier!",min(s.W-180,x-30),y-10,50,YEL,g)
        g=e(t,s.ups+.1,.3); x,y=A("car"); g>0 and s.arrow(c,x-330,y+90,x-330,y+90-230*g-14*math.sin(t*9),YEL,g,26)
    def ping(s,c,t,T,x,y,i,z=1.):
        """a cable snaps: flash and short rays"""
        u=(t-T)/.30
        if not 0<=u<1: return
        for k in range(9): a=k*math.tau/9+i; r0=(18+90*u)*z; r1=r0+46*z*(1-u); c.drawLine(x+r0*math.cos(a),y+r0*math.sin(a),x+r1*math.cos(a),y+r1*math.sin(a),P(("#FFFFFF",YEL)[k%2],1-u,10*(1-u)+2))
        c.drawCircle(x,y,34*(1-u),P("#FFFFFF",.9*(1-u)))
    def sparks(s,c,t,a,b,k):
        """sparks at both rails while the wedges grab"""
        if not a<=t<=b+.35: return
        for n,w in(("s0",-1),("s1",1)):
            x,y=s.an(n); rg=random.Random(int(a*100)+w)
            for i in range(70):
                T=a+(b-a)*i/70; u=(t-T)/.32
                if 0<=u<1: d=rg.uniform(-.95,.95); v=rg.uniform(380,820)*k**.5; px=x+d*v*u*.55; py=y-v*u*1.0+420*u*u; q=.055; qx=x+d*v*(u-q)*.55; qy=y-v*(u-q)+420*(u-q)**2; c.drawLine(qx,qy,px,py,P(("#FFF3B0","#FFC21F","#FF8A1F")[i%3],1-u*u,(11 if k>1 else 9)*(1-u)+2))
    def sounds(s):
        rg=random.Random(2); o=[(T,"clack",(1900.,1600.,2100.,1400.)[i],.95,(-.3,-.1,.1,.3)[i]) for i,T in enumerate(SN)]+[(T+.02,"mar",note((9,7,5,2)[i]),.40,0) for i,T in enumerate(SN)]
        for a,b,k in((s.go+.30,s.go+.72,9),(s.wedg+.10,s.wedg+1.0,16)): o+=[(a+(b-a)*i/k,"tick",rg.uniform(1500,3200),.40,(-.4,.4)[i%2]) for i in range(k)]
        o+=[(s.go+.64,"thud",70.,1.,0),(s.go+.66,"clack",420.,.8,0),(s.a_+.02,"mar",note(7),.34,0),(s.a_+.14,"mar",note(9),.34,0),(s.a_+.26,"bell",note(11),.34,0)]+[(x+.07*i,"wood",150.+20*i,.38,(-.3,0,.3)[i]) for x in(s.a_+.86,s.a_+1.31,s.brak+.86,s.brak+1.31) for i in range(3)]
        o+=[(s.powr+.28,"clack",800.,.55,0),(s.powr+.40,"tick",1200.,.4,0),(s.powr+.52,"clack",700.,.55,0)]+[(s.fall-.30+.04*i,"tick",2100.-60*i,.32,0) for i in range(8)]
        u=0; T=s.fall+.3
        while T<s.lock-.05: o.append((T,"tick",1300.+500*(T-s.fall)/(s.lock-s.fall),.16+.30*(T-s.fall)/(s.lock-s.fall),0)); T+=max(.055,.34*(1-.9*((T-s.fall)/(s.lock-s.fall))**.8))
        o+=[(s.lock,"thud",95.,1.,0),(s.lock+.005,"clack",950.,1.,0),(s.lock+.05,"bell",note(0),.34,0),(s.wedg+.95,"thud",80.,.9,0),(s.wedg+.96,"clack",500.,.7,0),(s.brak+.1,"mar",note(7),.32,0),(s.brak+.22,"mar",note(9),.32,0),(s.brak+.34,"mar",note(11),.32,0)]
        return o+[(s.fail+.45,"clack",600.,.6,0),(s.fail+.47,"thud",110.,.6,0)]+[(s.up_+.10+.17*i,"soft",note(i),.26,0) for i in range(13)]+[(s.ups+.60,"wood",160.,.6,.4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go-.02,"whoosh"),(s.fall-.32,"whoosh"),(s.spin-.35,"whoosh"),(s.wedg-.25,"whoosh"),(s.brak+.02,"whoosh"),(s.hold-.2,"whoosh"),(s.ups-.1,"whoosh")]
if __name__=="__main__": S225(D).cli()
