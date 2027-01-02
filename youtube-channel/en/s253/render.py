"""One car brakes from 70, one from 100: how fast is the crash?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; GR="#46D58C"; RD="#FF4D5E"; YL="#FFC93C"
V7=9.0; DW=9.2; DS=DW-.28; V10=V7*100/70; AC=V7*V7/(2*DS); VW=math.sqrt(V10**2-2*AC*DW); TW=(V10-VW)/AC; D2=7.; S2=D2-.25; U2=6.4; U3=9.6; A2=U2*U2/(2*S2); UW=math.sqrt(U3**2-2*A2*D2); TW2=(U3-UW)/A2
class S253(Real):
    BEATS=dict(one=("q","One car does seventy"),hun=("q","the other one"),brk=("q","Both brake"),stp=("q","The first one"),fst=("q","How fast does"),a_=("a","At seventy-one"),eny=("w","Brakes take"),sqr=("w","And energy grows"),twi=("w","you carry twice"),whe=("w","When the first"),hlf=("w","still has half"),sty=("x","Same in your"),twe=("x","One car does twenty"),thi=("x","The other one does"),hit=("x","and still hits"))
    HOLD={"q":1.62,"a":1.15,"w":1.0,"x":2.3}; SUBT="a_"; SUBD=.3; DISP=()
    def times_(s):
        TB=s.brk+.66; TR=s.a_-.04; R0=s.whe+.05; H2=s.hlf+.30; T20=s.twe+.10; T30=s.hit+.02-TW2; return TB,TR,TR+TW,s.eny-.40,R0,H2,s.sty-.34,T20,T30,T30+TW2
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; TB,TR,H1,C1,R0,H2,C2,T20,T30,H3=s.times_()
        s.title(c,["How fast is","*the crash?*"],196,118,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(C1-.08); s.title(c,["At *71* miles","an hour!"],176,112,min(1,g),.8+.2*g)
        s.title(c,["Brakes eat *energy,*","not speed"],196,110,e(t,s.eny,.2)*off(s.sqr-.14)); s.title(c,["Energy grows with","*speed × speed*"],196,110,e(t,s.sqr,.2)*off(s.twi-.14)); g=pop(t,s.twi,.25)*off(s.whe-.14); s.title(c,["*Twice* as much!"],236,118,min(1,g),.8+.2*g); s.title(c,["Same road, same brakes:","*same energy* gone"],196,104,e(t,s.whe,.2)*off(s.hlf-.14)); g=pop(t,s.hlf,.25)*off(C2-.1); s.title(c,["*Half* of it","is still left!"],196,118,min(1,g),.8+.2*g)
        s.title(c,["Same in","*your street*"],196,118,e(t,s.sty,.2)*off(s.twe-.14)); s.title(c,["*20* stops","just in time"],196,116,e(t,s.twe,.2)*off(s.thi-.14)); s.title(c,["And *30?*"],236,124,e(t,s.thi,.2)*off(s.hit-.12)); g=pop(t,s.hit,.25); s.title(c,["Still hits","at *22!*"],196,126,min(1,g),.8+.2*g)
        # speeds on the cars
        def tag(n,v,col,al,z=70,dx=0):
            if al>0: x,y=A(n); s.tagp(c,v,x+dx,y-52,z,col,al,DARK if col==YL else "#FFFFFF")
        if t<C1:
            v7=70 if t<TB else max(0,70*(1-(t-TB)*AC/V7)); al=e(t,s.one+.5,.2)
            if t>=1.32: tag("y","%d"%round(v7),YL,al*off(TR-.1))
            if t<TR: tag("r","100" if t<s.fst-.05 else "?",RD,e(t,max(1.45,s.hun+.3),.2) if t<s.fst-.05 else pop(t,s.fst,.25),70 if t<s.fst-.05 else 100)
            elif t<H1: tag("r","%d"%round(100-(t-TR)*AC/V10*100),RD,1.)
            else: g=pop(t,H1,.25); tag("r","71!",RD,min(1,g)*off(C1-.1),110*min(1.1,.7+.3*g))
        elif t<C2:
            u=0. if t<R0 else min(1.,max(0.,(t-R0)/(H2-R0))); k=.12; u=(u*u/(2*k) if u<k else u-k/2)/(1-k/2)
            if t<H2: tag("y","%d"%round(math.sqrt(4900*(1-u))),YL,e(t,s.eny,.2)); tag("r","%d"%round(math.sqrt(10000-4900*u)),RD,e(t,s.eny,.2))
            else: tag("y","0",YL,off(C2-.1)); g=pop(t,H2,.25); tag("r","71",RD,min(1,g)*off(C2-.1),104)
            # the energy of both cars, in two columns
            f=sm(t,s.sqr+.15,1.7); al=e(t,s.eny+.5,.3)*off(C2-.1)
            for x,full,v,col,lab in((98,4900,4900*(1-u),YL,"70 × 70"),(982,10000,10000-4900*u,RD,"100 × 100")):
                H=620; yb=1330; h=H*full/10000; x,yb=s.upr(x,yb)
                rr(c,x-46,yb-H,92,H,20,"#0B142B",.55*al); hh=max(0.,H*v/10000*f)
                if hh>6: rr(c,x-40,yb-hh,80,hh,min(14,hh/2),col,al)
                if full<10000 and t>s.sqr+1.6: rr(c,x-46,yb-h-3,92,6,3,"#FFFFFF",.9*al)
                z=46; w_=tw(lab,z,800); xx=min(max(x,w_/2+14),s.W-14-w_/2); text(c,lab,xx,yb+56,z,"#FFFFFF",al*e(t,s.sqr+.2,.2),800,"c",out=9)
                num="{:,}".format(int(round(v*f/100.)*100)) if t>s.sqr+.15 else ""
                if num: w_=tw(num,52,800); xx=min(max(x,w_/2+14),s.W-14-w_/2); text(c,num,xx,yb-H-22,52,col,al,800,"c",out=9)
            g=pop(t,s.twi+.1,.25)*off(s.whe-.05)
            if g>0: s.tagp(c,"2×",*s.upr(848,1000),110,RD,min(1,g),"#FFFFFF")
            g=pop(t,s.hlf+.15,.25)*off(C2-.1)
            if g>0: s.tagp(c,"½ left",*s.upr(838,930),70,RD,min(1,g),"#FFFFFF")
        else:
            v2=20*(1 if t<T20 else max(0,1-(t-T20)*A2/U2)); tag("y","%d"%round(v2),YL,e(t,C2+.1,.2))
            if t<H3: tag("r","%d"%round(30 if t<T30 else 30*(1-(t-T30)*A2/U3)),RD,e(t,C2+.1,.2))
            else: g=pop(t,H3,.25); tag("r","22!",RD,min(1,g)*off(T-2.5,.2),110*min(1.1,.7+.3*g))
        al=e(t,TB-.45,.2)*off(TB+1.5)
        if al>0: x,y=A("ln"); s.tagp(c,"brake!",x,y,62,"#FFFFFF",al,DARK)
    def sounds(s):
        rg=random.Random(7); TB,TR,H1,C1,R0,H2,C2,T20,T30,H3=s.times_(); o=[]
        def eng(a,b,f,v,p): 
            x=a
            while x<b: o.append((x,"wood",f+10*rg.random(),v,p)); x+=.075
        def screech(a,b,v,p): 
            x=a
            while x<b: o.append((x,"tick",2600+900*rg.random(),v*(1-.5*(x-a)/max(.1,b-a)),p)); x+=.022
        def bang(T,v): 
            o.extend([(T,"thud",60.,1.2*v,.3),(T+.01,"thud",95.,1.*v,.3),(T+.02,"clack",330.,.8*v,.3)]+[(T+.04+.055*i+.02*rg.random(),"wood",150+170*rg.random(),.55*v*math.exp(-i*.10),rg.uniform(-.1,.7)) for i in range(18)])
        eng(.05,TB,92.,.16,-.3); eng(.4,TB,128.,.15,.35); screech(TB,TB+1.9,.20,-.3); o+=[(TB,"soft",note(3),.4,0),(s.one+.5,"mar",note(4),.34,-.3),(max(1.45,s.hun+.3),"mar",note(8),.36,.3),(TB+1.98,"soft",note(6),.4,-.3),(TB+2.1,"bell",note(9),.28,-.3),(s.fst,"mar",note(7),.34,.3),(s.cd,"bell",note(3),.2,0)]
        o+=[(s.a_,"bell",note(9),.34,0)]; screech(TR,H1,.26,.3); bang(H1,1.); o+=[(H1+.45,"bell",note(11),.3,.2),(H1+.58,"bell",note(13),.28,.2)]
        o+=[(s.eny+.5,"soft",note(4),.3,0)]+[(s.sqr+.15+.105*i,"mar",note(1+i*.9),.20,-.4 if i%2 else .4) for i in range(16)]+[(s.twi+.1,"bell",note(12),.36,.3)]; screech(R0,H2,.10,0.); o+=[(R0+(H2-R0)*i/14,"mar",note(15-i),.16,0) for i in range(14)]; bang(H2,.9); o+=[(s.hlf+.15,"bell",note(11),.32,.3)]
        eng(C2,T20,86.,.14,-.3); screech(T20,T20+1.8,.15,-.3); o+=[(T20+1.9,"bell",note(8),.28,-.3)]; eng(T30-.25,T30,100.,.18,.3); screech(T30,H3,.20,.3); bang(H3,.9)
        return o+[(s.hit+.55,"bell",note(13),.34,0),(s.hit+.68,"bell",note(15),.26,.2)]
    def __init__(s,d): super().__init__(d); TB,TR,H1,C1,R0,H2,C2,T20,T30,H3=s.times_(); s.UI+=[(.02,"whoosh"),(TB-.3,"whoosh"),(C1,"whoosh"),(C2,"whoosh"),(T30-.15,"whoosh")]
if __name__=="__main__": S253(D).cli()
