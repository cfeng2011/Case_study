"""The hole in a needle: drill, laser, or stretch a fat pipe?"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
DARK="#0B142B"; GR="#35E08A"
class S273(Real):
    BEATS=dict(hai=("q","two hairs"),how=("q","How do"),oa=("q","A, a tiny"),ob=("q","B, a laser"),oc=("q","or C"),a_=("a","C!"),str_=("a","Stretch"),pul=("w","Pull it"),rng=("w","a ring"),thi=("w","thinner"),hol=("w","its hole"),sm2=("w","Then a smaller"),sm3=("w","and a smaller"),but_=("w","But all"),som=("w","somewhere"),lon=("w","longer"),lo2=("w","and longer"),yar=("w","One yard"),thu=("w","thumb"),bec=("w","becomes"),fou=("w","four miles"),sta=("x","Stand it"),tal=("x","taller"),kil=("x","Kilimanjaro"))
    HOLD={"q":1.62,"a":.45,"w":.45,"x":2.3}; SUBT="a_"; SUBD=.05; BY=1640; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=46; W_=tw(w,f,800)+112; x+=W_/2; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-50,W_+12,100,50,DARK,a); rr(c,-W_/2,-44,W_,88,44,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-38,76,76,38,DARK if ok else YEL,a); text(c,q,-W_/2+44,20,54,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+92,17,f,DARK,a,800,"l",out=0); c.restore()
    def span(s,c,p,q,col,a,w=11,h=34):
        """a measuring line with two ends"""
        if a<=0: return
        (x0,y0),(x1,y1)=p,q; d=math.hypot(x1-x0,y1-y0)+1e-6; nx,ny=-(y1-y0)/d*h,(x1-x0)/d*h; m=((x0+x1)/2,(y0+y1)/2); k=min(1,a); L=lambda z:(m[0]+(z[0]-m[0])*k,m[1]+(z[1]-m[1])*k); (x0,y0),(x1,y1)=L(p),L(q)
        for cc,ww in(("#0B142B",w+12),(col,w)):
            P_=P(cc,min(1,a),ww); P_.setStrokeCap(skia.Paint.kRound_Cap); c.drawLine(x0,y0,x1,y1,P_); c.drawLine(x0-nx,y0-ny,x0+nx,y0+ny,P_); c.drawLine(x1-nx,y1-ny,x1+nx,y1+ny,P_)
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.46); A=s._A; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["A hole as thin","as *2 hairs!*"],190,118,e(t,1.42,.2)*off(s.how-.14)); s.title(c,["How do they","*make* it?"],190,122,e(t,s.how,.2)*off(s.go-.13,.11)); s.timer(c,t,392)
        for i,(q,w,T0) in enumerate((("A","drill",s.oa),("B","laser",s.ob),("C","stretch a pipe",s.oc))): s.opt(c,q,w,(36,290,548)[i],1402,pop(t,T0,.25),0,off(s.a_-.14,.07))
        g=pop(t,s.a_,.25)*off(s.pul-.16); s.title(c,["*C:* *stretch* a *pipe!*"],240,120,min(1,g),.8+.2*g)
        s.title(c,["Pull it through","a ring: *too small!*"],190,112,e(t,s.pul,.2)*off(s.thi-.55)); s.title(c,["The pipe gets","*thinner …*"],190,118,e(t,s.thi-.38,.2)*off(s.hol-.16)); s.title(c,["… and the *hole*","shrinks, too!"],190,118,e(t,s.hol,.2)*off(s.sm2-.16))
        s.title(c,["A *smaller* ring …"],240,118,e(t,s.sm2,.2)*off(s.sm3-.18,.14)); s.title(c,["… and a *smaller* one"],240,104,e(t,s.sm3,.2)*off(s.but_-.16))
        s.title(c,["The steel has to","go *somewhere …*"],190,112,e(t,s.but_+.05,.2)*off(s.lon-.62)); g=pop(t,s.lon-.45,.25)*off(s.yar-.16); s.title(c,["… so it gets","*longer* and *longer!*"],190,108,min(1,g),.85+.15*g)
        s.title(c,["*1 yard* of pipe,","thick as a *thumb …*"],190,110,e(t,s.yar,.2)*off(s.bec-.16)); g=pop(t,s.bec+.10,.25)*off(s.sta-.16); s.title(c,["… becomes almost","*4 miles* of needle!"],190,112,min(1,g),.85+.15*g); g=pop(t,s.sta+.05,.25); s.title(c,["*Taller* than","*Kilimanjaro!*"],190,122,min(1,g),.85+.15*g)
        if s.thi-.3<t<s.sm2 and "ul" in A:
            a=off(s.sm2-.25); s.span(c,A["ul"],A["ur"],"#FFFFFF",pop(t,s.thi-.25,.2)*off(s.hol-.12)); s.span(c,A["vl"],A["vr"],YEL,pop(t,s.thi+.05,.2)*off(s.hol-.12)); s.span(c,A["uhl"],A["uhr"],"#FFFFFF",pop(t,s.hol+.05,.2)*a); s.span(c,A["vhl"],A["vhr"],YEL,pop(t,s.hol+.45,.2)*a)
        if s.yar<t<s.bec-.05 and "y0" in A:
            a=off(s.thu-.5); s.span(c,A["y0"],A["y1"],YEL,e(t,s.yar+.10,.25)*a); x,y=A["y0"]; s.tagp(c,"1 yard",x-130,(A["y0"][1]+A["y1"][1])/2,62,YEL,pop(t,s.yar+.22,.2)*a,DARK); x,y=A["pi"]; s.tagp(c,"same width!",x+20,y-330,62,YEL,pop(t,s.thu+.08,.2)*off(s.bec-.2),DARK)
        if t>s.bec+.15 and "tip" in A:
            x,y=A["tip"]; m=3.785*max(0,min(1,_tip(t,s.bec))); z=off(s.total-2.4,.2); s.tagp(c,f"{m:.1f} miles" if t<s.sta else "3.8 miles",max(190,x),max(y-64,500) if t<s.sta else y-64,56,YEL,pop(t,s.bec+.2,.2),DARK)
            g=e(t,s.sta+.25,.45)
            if g>0:
                x1=A["sum"][0]+150; n=15; X1=x+30+(x1-x-30)*g
                for i in range(n):
                    a0,a1=x+30+(x1-x-30)*i/n,x+30+(x1-x-30)*(i+.55)/n
                    if a1<X1: c.drawLine(a0,y,a1,y,P("#0B142B",.9,15)); c.drawLine(a0,y,a1,y,P(YEL,1.,8))
            if t>s.tal: x,y=A["sum"]; s.tagp(c,"3.7 miles",x+245,y+64,50,"#FFFFFF",pop(t,s.tal+.1,.25),DARK)
    def sounds(s):
        R=random.Random(5); o=[(.02+.19*i,"soft",note(9-i),.22,.1*(-1)**i) for i in range(6)]+[(s.hai+.1,"mar",note(4),.35,0.),(s.how,"wood",300.,.25,0.)]
        o+=[(s.oa+.25+.045*i,"tick",900.+120*(i%2),.16,.2) for i in range(14)]+[(s.oa+.28,"thud",90.,.45,.1)]+[(s.ob+.22+.05*i,"bell",note(19+(i%2)),.05,-.2) for i in range(11)]+[(s.oc+.55,"mar",note(1),.3,0.),(s.oc+.75,"mar",note(3),.3,0.)]
        o+=[(s.a_+.02+.07*i,"bell",note(n),.30,0.) for i,n in enumerate((4,7,11))]+[(s.pul+.15,"thud",62.,.7,0.)]+[(s.pul+.35+.28*i,"wood",150.+22*i,.20,0.) for i in range(13)]+[(s.thi-.25,"mar",note(7),.25,0.),(s.thi+.05,"mar",note(4),.25,0.),(s.hol+.05,"mar",note(7),.25,0.),(s.hol+.45,"mar",note(2),.28,0.)]
        o+=[(s.sm2+.15,"thud",74.,.65,0.),(s.sm3+.15,"thud",88.,.6,0.),(s.but_-.05,"thud",104.,.55,0.)]+[(s.but_+.55+.13*i,"soft",note(2+i//2),.16,.3*(-1)**i) for i in range(24)]+[(s.yar+.1,"wood",260.,.35,-.2),(s.thu+.02,"thud",92.,.45,0.)]
        o+=[(s.bec+.05+.085*i,"bell",note(2+i),.10+.006*i,0.) for i in range(18)]+[(s.fou+.55,"bell",note(21),.28,0.),(s.sta+.05,"thud",70.,.4,0.),(s.kil,"bell",note(16),.3,0.),(s.kil+.12,"bell",note(19),.3,.2)]
        return o
    def __init__(s,d):
        super().__init__(d); s.UI+=[(s.oa-.05,"whoosh"),(s.ob-.05,"whoosh"),(s.a_-.05,"whoosh"),(s.sm2-.05,"whoosh"),(s.but_,"whoosh"),(s.yar-.06,"whoosh"),(s.bec-.06,"whoosh")]
def _tip(t,b): u=max(0,min(1,(t-b+.02)/1.75)); return (u*u*(3-2*u))**1.15
if __name__=="__main__": S273(D).cli()
