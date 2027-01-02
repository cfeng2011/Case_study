"""Head-on crash at 50 each: like a wall at 50 or at 100?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#46D58C"
class S255(Real):
    BEATS=dict(cras=("q","Two cars crash"),each=("q","each at fifty"),wal=("q","Is that like"),hun=("q","or at a hundred"),a_=("a","At fifty"),mid=("w","Look at the middle"),bot=("w","Both cars push"),nob=("w","so nobody"),jus=("w","It's just like"),ech=("w","Each car goes"),cru=("w","and crumples"),par=("x","And if you hit"),jst=("x","That's like a wall"))
    HOLD={"q":1.62,"a":1.35,"w":1.75,"x":2.3}; SUBT="a_"; SUBD=-.42; DISP=()
    def hits(s): return dict(T1=s.cras+.36,T2=s.a_+.22,C1=s.mid-.16,TS0=s.bot-.10,TS1=s.nob+.55,C2=s.ech-.10,T4=s.ech+1.02,T5=s.cru+1.28,C3=s.par-.16,T6=s.par+1.42,T7=s.jst+1.05)
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; H=type("H",(),s.hits())
        s.title(c,["Like hitting a wall","at *50* or at *100?*"],196,110,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(H.C1-.08); s.title(c,["Like a wall at *50!*"],236,112,min(1,g),.8+.2*g)
        s.title(c,["Look at","*the middle*"],196,122,e(t,s.mid,.2)*off(s.bot-.14)); s.title(c,["Both push","*equally hard*"],196,122,e(t,s.bot,.2)*off(s.nob-.14)); s.title(c,["Nobody gets past","*this line*"],196,112,e(t,s.nob,.2)*off(s.jus-.14)); g=pop(t,s.jus,.25)*off(H.C2-.06); s.title(c,["Just like","*a wall!*"],196,128,min(1,g),.8+.2*g)
        s.title(c,["From *50*","to *zero*"],196,122,e(t,s.ech+.05,.2)*off(s.cru-.14)); g=pop(t,s.cru,.25)*off(H.T5-.10); s.title(c,["*Same* speed,","*same* damage"],196,116,min(1,g),.8+.2*g); g=pop(t,H.T5+.05,.25)*off(H.C3-.1); s.title(c,["*100* is","way worse!"],196,122,min(1,g),.8+.2*g)
        s.title(c,["Hit a *parked car*","at 50?"],196,112,e(t,s.par,.2)*off(s.jst-.14)); g=pop(t,s.jst,.25); s.title(c,["Like a wall","at *25!*"],196,124,min(1,g),.8+.2*g)
        def tag(n,v,col,al,z=62,dy=0,dx=0):
            if al>0 and n in s._A: x,y=A(n); s.tagp(c,v,min(max(x+dx,80),s.W-80),y-20+dy,z,col,al,DARK if col in(YL,GR,"#FFFFFF") else "#FFFFFF")
        wide=not(H.C1<=t<H.C2); end=off(T-2.5,.2)
        # lane 1
        if t<H.C1:
            if t<s.a_-.05 and t>.02: z_="50" if t<H.T1+.05 else "0"; al=e(t,1.36,.15) if t>H.T1+.05 else 1.; tag("a","50",YL,al*off(s.a_-.15)); tag("b","50",RD,al*off(s.a_-.15))
            if t>=s.a_: tag("a","50",YL,1.); tag("b","50",RD,1.)
        elif t<H.C2:
            (x0,y0),(x1,_)=A("am"),A("bm"); u=sm(t,s.bot+.15,.35)*off(s.jus-.1); xm,ym=A("z0")
            if u>0: y=y0+20; s.arrow(c,xm-330,y,xm-330+210*u,y,YEL,u,20); s.arrow(c,xm+330,y,xm+330-210*u,y,YEL,u,20)
            g=e(t,s.mid+.25,.3)*off(s.jus-.05)
            if g>0:
                P_=P("#FFE36B",g,10); P_.setPathEffect(skia.DashPathEffect.Make([26,18],0)); c.drawLine(xm,ym-10,xm,ym-470*g,P_)
        elif t<H.C3:
            v=50 if t<H.T4 else max(0,round(50*(1-(t-H.T4)/.22))); al=e(t,H.T4-.55,.15); al*=off(s.cru-.02); tag("a","%d"%v,YL,al); tag("b","%d"%v,RD,al); tag("c","%d"%v,YL,al)
            g=e(t,s.cru+.05,.3)*off(H.C3-.1)
            if g>0:
                (xa,ya),(xc,yc),(xz,y0),(_,y1)=A("ar"),A("cr"),A("z0"),A("z1"); P_=P("#FFFFFF",g,7); P_.setPathEffect(skia.DashPathEffect.Make([18,13],0)); yt=ya-250; yb=yc+6
                for x in(xa-4,xz): c.drawLine(x,yt,x,yt+(yb-yt)*g,P_)
                ym=(ya+yc)/2-132; s.arrow(c,xa+90,ym+16,xa+8,ym+16,YEL,g,13); s.arrow(c,xz-90,ym+16,xz-8,ym+16,YEL,g,13)
        else:
            al=e(t,H.T6-.52,.12); tag("a","50" if t<H.T6 else "25" if t<H.T6+.45 else "0",YL,al*(end if t>T-3 else 1)); g=pop(t,s.par+.25,.25)*off(H.T6-.02)
            if g>0: x,y=A("e"); s.tagp(c,"parked",x,y-20,58,"#FFFFFF",min(1,g),DARK)
        # lanes 2 and 3
        if t<H.C1:
            g=pop(t,s.wal+1.0,.25)
            if t<s.a_: 
                if g>0: x,y=A("w1"); s.tagp(c,"50?",x+205,y+150,86,YL,min(1,g),DARK)
                g=pop(t,s.hun+.25,.25)
                if g>0: x,y=A("w2"); s.tagp(c,"100?",x+215,y+150,86,RD,min(1,g),"#FFFFFF")
            else:
                g=pop(t,s.a_+.1,.25); x,y=A("w1"); s.tagp(c,"50!",x+205,y+150,100,GR,min(1,g),DARK); s.markp(c,True,x+345,y+150,min(1,g),13,34); x,y=A("w2"); a=1.-.25*sm(t,s.a_,.3); s.tagp(c,"100?",x+215,y+150,86,RD,a,"#FFFFFF")
        elif t>=H.C2 and t<H.C3:
            x,y=A("w1"); s.tagp(c,"50",x+205,y+150,86,YL,1.,DARK); x,y=A("w2"); g=pop(t,H.T5+.02,.25); s.tagp(c,"100",x+215,y+150,86+22*min(1.1,g)*(t>H.T5),RD,1.,"#FFFFFF")
            if t>H.T5-.45: tag("d","100" if t<H.T5 else "0",RD,1.)
        elif t>=H.C3:
            x,y=A("w2"); s.tagp(c,"100",x+215,y+150,86,RD,.75*(end if t>T-3 else 1),"#FFFFFF"); g=pop(t,s.jst+.55,.25)*(end if t>T-3 else 1)
            if g>0: x,y=A("w1"); s.tagp(c,"25!",x+205,y+150,100,GR,min(1,g),DARK)
            if t>H.T7-.7: tag("c","25" if t<H.T7 else "0",YL,(end if t>T-3 else 1))
    def sounds(s):
        rg=random.Random(4); H=type("H",(),s.hits()); o=[]
        def eng(a,b,f,v,p):
            x=a
            while x<b: o.append((x,"wood",f+14*rg.random(),v,p)); x+=.065
        def bang(T,v,p=0.): o.extend([(T,"thud",55.,1.35*v,p),(T+.01,"thud",88.,1.1*v,p),(T+.015,"clack",290.,.9*v,p),(T+.04,"clack",430.,.6*v,p)]+[(T+.05+.05*i+.03*rg.random(),"tick",1700+2100*rg.random(),.34*v*math.exp(-i*.11),rg.uniform(-.5,.5)) for i in range(22)]+[(T+.06+.06*i,"wood",120+120*rg.random(),.5*v*math.exp(-i*.3),p) for i in range(8)])
        eng(.01,H.T1,96.,.26,0); bang(H.T1,1.); o+=[(1.38,"mar",note(5),.3,0),(s.wal+1.0,"mar",note(7),.38,.2),(s.hun+.25,"mar",note(10),.42,.2),(s.cd,"bell",note(3),.2,0)]
        eng(s.a_-.15,H.T2,104.,.26,-.3); bang(H.T2,.95,-.2); o+=[(s.a_+.12,"bell",note(9),.36,.2),(s.a_+.28,"bell",note(11),.28,.2)]
        o+=[(s.mid+.25,"soft",note(4),.36,0),(s.bot+.2,"mar",note(5),.34,-.4),(s.bot+.32,"mar",note(5),.34,.4)]+[(H.TS0+(H.TS1-H.TS0)*i/26,"wood",150-2.6*i+30*rg.random(),.30,-.2 if i%2 else .2) for i in range(26)]+[(H.TS0+(H.TS1-H.TS0)*(i+.5)/26,"tick",1500+900*rg.random(),.10,0) for i in range(26)]+[(s.nob+.9,"bell",note(8),.28,0),(s.jus+.05,"thud",80.,.8,0),(s.jus+.1,"bell",note(10),.32,0)]
        eng(H.T4-.7,H.T4,96.,.24,0); bang(H.T4,1.05); o+=[(s.cru+.1,"mar",note(7),.34,-.3),(s.cru+.22,"mar",note(7),.34,.3)]; eng(H.T5-.8,H.T5,150.,.34,-.3); bang(H.T5,1.45,-.1); o+=[(H.T5+.3,"bell",note(2),.34,0)]
        o+=[(s.par+.25,"soft",note(6),.34,.3)]; eng(H.T6-.6,H.T6,96.,.24,-.3); bang(H.T6,.8); o+=[(H.T6+.1+.05*i,"tick",2500+600*rg.random(),.10*(1-i/12),.2) for i in range(12)]; eng(H.T7-.7,H.T7,78.,.2,-.3); bang(H.T7,.55,-.2)
        return o+[(s.jst+.55,"bell",note(12),.34,.1),(s.jst+.68,"bell",note(14),.26,.2)]
    def __init__(s,d): super().__init__(d); H=type("H",(),s.hits()); s.UI+=[(.02,"whoosh"),(H.C1,"whoosh"),(H.C2,"whoosh"),(H.C3,"whoosh")]
if __name__=="__main__": S255(D).cli()
