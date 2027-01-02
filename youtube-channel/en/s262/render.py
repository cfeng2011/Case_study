"""A hole through a moon of cheese: who is first in the middle, the one from the top or the one from halfway down?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; BL="#7CC0FF"; PK="#FF9EC2"; T4=48.; VM=2116.      # minutes to the middle, top speed in mph (cheddar, as big as the real Moon)
class S262(Real):
    BEATS=dict(hol_=("q","right through"),top_=("q","You jump"),frd=("q","your friend"),who=("q","Who gets"),a_=("a","It's an"),hal=("w","Halfway down"),pul=("w","the cheese pulls"),way=("w","So your friend"),hwa=("w","half the way"),btf=("w","but falls"),spd=("w","half your speed"),wor=("x","And it works"),anw=("x","anywhere"),fort=("x","Always"),fei=("x","forty-eight"))
    HOLD={"q":2.15,"a":1.35,"w":.95,"x":2.5}; SUBT="a_"; SUBD=.05; DISP=()
    def phase(s,t):
        """the same timing as in scene.py"""
        J,E1=s.cd+.62,s.a_+.06; R0=s.hal-.50; F0,F1=s.hwa+.62,s.wor-.42; C4=s.wor-.14; G0,G1=s.anw+.05,s.fei+.30
        if t<J: return 0.
        if t<E1: return (t-J)/(E1-J)
        if t<R0: return 1.
        if t<R0+.42: return 1-sm(t,R0,.42)
        if t<F0: return 0.
        if t<C4: return min(1.,(t-F0)/(F1-F0))
        return 0. if t<G0 else min(1.,(t-G0)/(G1-G0))
    def streaks(s,c,x,y,v,k,seed,t):
        """lines above somebody who falls, longer the faster"""
        if v<.08: return
        rg=random.Random(seed)
        for i in range(7): a,b,d=rg.uniform(-.85,.85),rg.random(),rg.uniform(.6,1.2); L=250*k*v*d; r=(t*2.6*d+b)%1; yy=y-(115+330*r)*k; c.drawLine(x+a*82*k,yy,x+a*82*k,yy-L,P("#FFF7DC",.62*min(1,v*1.6)*math.sin(math.pi*min(1,r*1.15+.02)),8*k))
    def dial(s,c,x,y,m,g):
        """a clock with one hand, and the minutes next to it"""
        c.save(); c.translate(x-190,y); c.scale(g,g); c.drawCircle(0,0,104,P("#FFFFFF",g)); c.drawCircle(0,0,104,P(DARK,g,12)); [c.drawLine(80*math.sin(a),-80*math.cos(a),92*math.sin(a),-92*math.cos(a),P(DARK,g,8)) for a in [k*math.tau/12 for k in range(12)]]
        a=m/60*math.tau; q=skia.Path(); q.moveTo(0,0); q.arcTo(skia.Rect.MakeLTRB(-78,-78,78,78),-90,min(359.9,math.degrees(a)),False); q.close(); c.drawPath(q,P(YEL,g)); c.drawLine(0,0,74*math.sin(a),-74*math.cos(a),P(DARK,g,13)); c.drawCircle(0,0,13,P(DARK,g)); c.restore()
        n=f"{int(m+1e-6)}"; text(c,n,x-40,y+62,176,YEL,g,900,"l"); text(c,"min",x-40+font(176,900).measureText(n)+22,y+62,80,"#FFFFFF",g,800,"l")
    def span(s,c,x,y0,y1,label,g,side):
        """a bracket from the start to the middle with the way next to it"""
        if g<=0: return
        ym=y0+(y1-y0)*min(1,g)
        for col,w in((DARK,20),("#FFFFFF",10)): c.drawLine(x,y0,x,ym,P(col,min(1,g),w)); c.drawLine(x-26,y0,x+26,y0,P(col,min(1,g),w)); g>.95 and c.drawLine(x-26,y1,x+26,y1,P(col,1,w))
        g>.6 and s.tagp(c,label,x+14,(y0+y1)/2,56,"#FFFFFF",min(1.05,(g-.6)*2.5),DARK)
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); p=s.phase(t); v=math.sin(p*math.pi/2) if 0<p<1 and not s.hal-.55<t<s.hwa else 0.; C4=s.wor-.14; J=s.cd+.62; F0=s.hwa+.62; G1=s.fei+.30; x1,y1=A("me"); x2,y2=A("fr")
        if t<C4: s.streaks(c,x1,y1,v,1.,3,t); s.streaks(c,x2,y2,v/2,1.,5,t)
        else: [s.streaks(c,*A(f"f{i}"),v*z0,.8,7+i,t) for i,z0 in enumerate((.5,1.,.25,.75))]
        s.title(c,["A hole","*right through!*"],190,118,e(t,1.36,.2)*off(s.top_-.14)); s.title(c,["*You* start","at the top"],190,118,e(t,s.top_,.2)*off(s.frd-.14)); s.title(c,["Your friend:","*halfway down*"],190,112,e(t,s.frd,.2)*off(s.who-.14)); s.title(c,["Who's first","*in the middle?*"],190,116,e(t,s.who,.2)*off(s.a_-.12)); s.timer(c,t,372)
        g=pop(t,s.top_+.12,.25)*off(J-.02,.1); g>0 and s.tagp(c,"YOU",x1+212,A("t1")[1]-78,58,BL,g,DARK); g=pop(t,s.frd+.12,.25)*off(J-.02,.1); g>0 and s.tagp(c,"FRIEND",x2+245,A("t2")[1]-20,54,PK,g,DARK)
        g=pop(t,s.who+.35,.25)*off(s.hal-.55)
        if g>0: x,y=A("m2"); q=8*math.sin(t*7); s.arrow(c,x+104+q,y,x+22+q,y,YEL,min(1,g),17); s.tagp(c,"MIDDLE",x+206+q,y,44,YEL,g,DARK)
        g=pop(t,s.a_,.25)*off(s.hal-.52); s.title(c,["*Exact tie!*"],240,146,min(1,g),.8+.2*g)
        u=(t-s.a_-.06)/.42
        if 0<=u<1: c.drawRect(skia.Rect.MakeWH(s.W,1920),P("#FFFFFF",.80*(1-u)**2))
        # half the pull, half the way, half the speed
        s.title(c,["Halfway down:","*half the pull!*"],190,114,e(t,s.hal,.2)*off(s.way+.12)); g=e(t,s.pul-.05,.3)*off(s.hwa-.12)
        if g>0 and t<F0: w=10*math.sin(t*8); s.arrow(c,x1,y1+104,x1,y1+104+(330+w)*g,"#FF6A3D",min(1,g),30); s.arrow(c,x2,y2+104,x2,y2+104+(165+w/2)*g,"#FF6A3D",min(1,g),30)
        g=e(t,s.hwa-.08,.35)*off(s.btf+.35)
        if g>0: s.span(c,A("t1")[0]-145,A("t1")[1],A("m1")[1],"1,080 miles",g,-1); s.span(c,A("t2")[0]+165,A("t2")[1],A("m2")[1],"540 miles",g,1)
        s.title(c,["Half the way,"],190,118,e(t,s.hwa,.2)*off(C4-.05,.1)); g=pop(t,s.spd,.25)*off(C4-.05,.1); s.title(c,["*half the speed!*"],190+118*1.12,118,min(1,g),.8+.2*g)
        g=e(t,s.btf+.30,.2)*off(C4-.05,.1)
        if g>0: y=lambda q:min(q,1190); s.tagp(c,f"{round(VM*v/20)*20:,.0f} mph",x1-250,y(y1)-6,58,BL,g,DARK); s.tagp(c,f"{round(VM*v/20)*10:,.0f} mph",x2+250,y(y2)-6,58,PK,g,DARK)
        # from anywhere
        if t>=C4:
            s.title(c,["From *anywhere*","in the hole …"],190,116,e(t,s.wor,.2)*off(s.fort-.28)); g=e(t,s.fort-.22,.2)*off(G1+.06,.1); g>0 and s.dial(c,540,206,T4*p,g); g=pop(t,G1+.10,.25); s.title(c,["Always","*48 minutes!*"],190,128,min(1,g),.8+.2*g)
    def sounds(s):
        J,E1=s.cd+.62,s.a_+.06; F0,F1=s.hwa+.62,s.wor-.42; G0,G1=s.anw+.05,s.fei+.30; C4=s.wor-.14
        o=[(.20,"thud",120.,.6,-.1),(.82,"thud",135.,.4,-.1),(.46,"wood",170.,.4,.2),(s.top_+.46,"wood",170.,.5,-.2),(s.top_+.94,"wood",185.,.35,-.2),(s.top_+.1,"mar",note(7),.30,-.3),(s.frd+.44,"wood",200.,.5,.2),(s.frd+.91,"wood",215.,.35,.2),(s.frd+.1,"mar",note(4),.30,.3),(s.who+.35,"mar",note(9),.34,.1)]
        fall=lambda a,b,k=9,w=.26:[(a+(b-a)*i/k,"soft",note(max(0,10-i)),w,0) for i in range(k)]
        o+=[(J,"clack",420.,.6,-.2),(J+.01,"clack",520.,.5,.2)]+fall(J+.06,E1-.05,8)+[(E1,"clack",900.,.8,-.1),(E1+.07,"clack",640.,.7,.1),(E1+.02,"bell",note(9),.38,0),(E1+.16,"bell",note(13),.30,.2)]+[(s.a_+.64+.42*i,"thud",140.,.35,0) for i in range(3)]
        o+=[(s.hal-.50+.05*i,"tick",1500.+70*i,.30,0) for i in range(8)]+[(s.pul,"soft",note(3),.34,-.2),(s.pul+.12,"soft",note(8),.26,.2),(s.hwa-.05,"mar",note(5),.30,-.3),(s.hwa+.12,"mar",note(10),.30,.3),(F0,"clack",420.,.6,-.2),(F0+.01,"clack",520.,.5,.2)]+fall(F0+.1,F1-.1,12,.22)+[(s.spd,"mar",note(7),.34,.2),(F1,"clack",900.,.7,-.1),(F1+.02,"bell",note(9),.34,0)]
        return o+[(C4+.06+.07*i,"mar",note(5+2*i),.30,(-.3,-.1,.1,.3)[i]) for i in range(4)]+[(G0+.17*i,"tick",1500.+(i%2)*260,.34,0) for i in range(int((G1-G0)/.17))]+[(G1,"bell",note(8),.38,0),(G1+.12,"bell",note(12),.32,-.2),(G1+.24,"bell",note(15),.28,.2),(G1+.02,"thud",110.,.7,0)]+[(G1+.63+.1*i,"thud",130.+12*i,.28,(-.3,-.1,.1,.3)[i]) for i in range(4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.35,"whoosh"),(s.cd+.62,"whoosh"),(s.hal-.5,"whoosh"),(s.hwa+.62,"whoosh"),(s.wor-.14,"whoosh"),(s.anw+.05,"whoosh")]
if __name__=="__main__": S262(D).cli()
