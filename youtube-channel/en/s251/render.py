"""Why does a seat belt lock when you move fast?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; GR="#46D58C"; RD="#FF4D5E"
class S251(Real):
    BEATS=dict(slo=("q","Lean forward"),lets=("q","lets you"),fas=("q","Do it fast"),lck=("q","and it locks"),how=("q","How does"),a_=("a","With a"),fly=("a","flies outward"),spo=("w","Your belt is"),mov=("w","Move slowly"),spr=("w","a spring"),but=("w","But move fast"),thr=("w","throws it out"),tee=("w","right into"),loc=("w","Locked"),cra=("x","And in a crash"),wei=("x","A little weight"),lkk=("x","and locks"),noc=("x","No computer"))
    HOLD={"q":1.62,"a":.95,"w":1.0,"x":2.3}; SUBT="a_"; SUBD=.3; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; CA=s.a_-.06; on1=t<CA
        s.title(c,["How does your","*seat belt know?*"],196,114,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        if on1:
            x,y=A("me")
            g=pop(t,s.lets-.05,.2)*off(s.fas-.10)
            if g>0: s.tagp(c,"slow: OK",x-40,y-86,66,GR,min(1,g),DARK)
            g=pop(t,s.fas+.24,.18)*off(s.how-.10)
            if g>0: s.tagp(c,"LOCKED!",x-40+5*math.sin(t*60)*max(0,1-(t-s.fas-.24)/.5),y-86,72,RD,min(1,g),"#FFFFFF")
            g=pop(t,s.how+.15,.2)*off(s.go,.05)
            if g>0: x,y=A("ret"); s.tagp(c,"?",x,y-6+6*math.sin(t*5),120,YEL,min(1,g),DARK)
        g=pop(t,s.a_,.25)*off(s.spo-.34); s.title(c,["A little *lever*","flies out!"],176,112,min(1,g),.8+.2*g)
        s.title(c,["Your belt is","on a *spool*"],196,116,e(t,s.spo,.2)*off(s.mov-.16)); s.title(c,["*Slow:* the spring","holds it in"],196,110,e(t,s.mov,.2)*off(s.but-.16)); s.title(c,["*Fast:* the spin","throws it out …"],196,110,e(t,s.but,.2)*off(s.tee-.12)); s.title(c,["… into the *teeth*"],236,110,e(t,s.tee+.04,.2)*off(s.loc-.14)); g=pop(t,s.loc,.22)*off(s.cra-.42); s.title(c,["*LOCKED!*"],240,150,min(1,g),.8+.2*g)
        s.title(c,["And in a *crash?*"],236,112,e(t,s.cra-.25,.2)*off(s.wei-.22)); s.title(c,["A *weight* swings","forward …"],196,114,e(t,s.wei-.05,.2)*off(s.lkk-.12)); s.title(c,["… and *locks it,*","too!"],196,118,e(t,s.lkk+.03,.18)*off(s.noc-.24)); g=pop(t,s.noc,.25); s.title(c,["No *computer*","needed!"],196,122,min(1,g),.8+.2*g)
        al=e(t,s.spr-.05,.2)*off(s.but-.25,.12)
        if al>0: x,y=A("spr"); s.tagp(c,"spring",x,y-70,58,"#FFFFFF",al,DARK)
        al=e(t,s.wei+.10,.2)*off(s.lkk-.15,.12)
        if al>0: x,y=A("wg"); s.tagp(c,"weight",x+215,y+10,58,"#FFFFFF",al,DARK)
        # the belt is pulled out: an arrow along the strap
        for a,b,col,n in((s.mov+.1,s.but-.25,GR,"slow"),(s.but+.05,s.loc+.0,RD,"fast")):
            al=e(t,a,.2)*off(b,.12)
            if al>0: (x0,y0),(x1,y1)=A("st0"),A("st1"); k=(10 if n=="slow" else 22)*math.sin(t*(5 if n=="slow" else 16)); s.arrow(c,x0+105,y0-k,x1+105,y1-k,col,al,18); s.tagp(c,n,x0+112,y0+62,58,col,al,DARK if n=="slow" else "#FFFFFF")
    def sounds(s):
        rg=random.Random(7); CA=s.a_-.06; TL1,TL2=s.fly+.42,s.tee+.42; HIT=s.cra+.42; lock=lambda T,v=.9,p=0.: [(T,"clack",700.,v,p),(T+.012,"clack",1250.,.55*v,p),(T,"thud",110.,.6*v,p)]
        o=[(.25+.11*i,"tick",1500.+20*i,.16,.3) for i in range(11)]+[(1.70+.05*i,"tick",1900.,.10,.3) for i in range(7)]+[(s.lets,"bell",note(8),.24,-.2)]
        for T in(s.fas+.24,s.lck+.14,s.lck+.54,s.cd+1.19): o+=lock(T,.95,.3)
        o+=[(s.cd,"bell",note(3),.2,0),(s.a_,"bell",note(9),.34,0)]+[(s.a_+.1+.13*i,"tick",1300.,.14,0) for i in range(6)]+[(s.fly+.05*i,"tick",1500.+60*i,.20,0) for i in range(8)]+lock(TL1,1.)+[(TL1+.1,"bell",note(11),.3,0)]
        x=s.mov-.2
        while x<s.but: o.append((x,"tick",1250.,.13,0)); x+=.24
        x=s.but+.1; d=.20
        while x<TL2-.02: o.append((x,"tick",1400.+150*(.2-d)*10,.20,0)); x+=d; d=max(.045,d*.86)
        o+=[(s.spr,"mar",note(6),.3,0),(s.thr,"mar",note(8),.3,0),(s.thr+.12,"mar",note(10),.3,0)]+lock(TL2,1.1)+[(s.loc,"bell",note(11),.34,0),(s.loc+.13,"bell",note(13),.28,0)]
        o+=[(x,"wood",90.+20*rg.random(),.22,.5-.8*(x-s.cra+.3)) for x in np.arange(s.cra-.3,HIT,.05)]+[(HIT,"thud",58.,1.2,-.2),(HIT,"thud",84.,.9,-.2),(HIT+.02,"clack",300.,.9,-.2),(HIT+.05,"clack",520.,.5,-.2)]+lock(HIT+.08,.6,.2)+[(HIT+.25+.09*i,"bell",note(9+i%4),.10,-.3+.15*i) for i in range(5)]
        o+=[(s.wei+.72,"thud",70.,.8,0),(s.wei+.80,"mar",note(5),.34,-.4),(s.wei+.98,"mar",note(7),.34,-.4)]+lock(s.lkk+.10,1.)+[(s.lkk+.2,"bell",note(11),.28,0),(s.noc,"bell",note(11),.32,0),(s.noc+.14,"bell",note(13),.30,0),(s.noc+.28,"bell",note(15),.26,.2)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(.28,"whoosh"),(s.fas+.15,"whoosh"),(s.a_-.06,"whoosh"),(s.spo-.35,"whoosh"),(s.mov-.4,"whoosh"),(s.cra-.38,"whoosh"),(s.wei-.14,"whoosh"),(s.noc-.16,"whoosh")]
if __name__=="__main__": S251(D).cli()
