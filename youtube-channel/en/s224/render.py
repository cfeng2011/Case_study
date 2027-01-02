"""A hole straight through the Earth: how long is the fall?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
import random; from fall import tunnel
FALL=tunnel(180.); HALF=float(FALL[0][-1]); ARCS=[180.,50.,90.,48.,45.]; MIN=[float(tunnel(a)[0][-1]) for a in ARCS]
class S224(Real):
    BEATS=dict(how0=("q","that goes"),howl=("q","How long"),a_=("a","Thirty-eight"),midw=("w","In the middle"),mph=("w","twenty-two"),back=("w","Then the Earth"),pull=("w","pulls you back"),zero=("w","at zero"),grab=("w","So grab"),miss=("w","or you fall"),wild=("x","And any straight"),lond=("x","London"),race=("x","Forty-two"))
    HOLD={"q":4.4,"a":1.0,"w":.55,"x":2.2}; SUBT="a_"; SUBD=.25; DISP=()
    def clock(s,t):
        """minutes on the clock and speed (km/s), the same timing as in scene.py"""
        H=HALF; j=s.go+.30; e_=s.a_+.12; r0=s.midw-.95; r1=r0+.50; w0=s.midw-.35; c1=s.mph+.62; z1=s.zero+.50; m0=s.miss+.20; m1=s.wild-.05
        m=0. if t<j else H*(t-j)/(e_-j) if t<e_ else H if t<r0 else H*(1-sm(t,r0,r1-r0)) if t<r1 else 0. if t<w0 else H/2*(t-w0)/(c1-w0) if t<c1 else H/2+H/2*(t-c1)/(z1-c1) if t<z1 else H if t<m0 else min(2*H,H+H*(t-m0)/(m1-m0))
        u=m if m<=H else 2*H-m; return m,abs(float(np.interp(u,FALL[0],FALL[2])))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); m,v=s.clock(t)
        s.title(c,["How long until","the *other side?*"],196,112,e(t,s.howl-.15,.25)*off(s.go+.20)); s.timer(c,t,372)
        s.trail(c,t,v)
        # the clock runs during the first fall
        g=e(t,s.go+.30,.2)*off(s.a_-.02); g>0 and s.dial(c,540,206,m,g)
        g=pop(t,s.a_,.3)*off(s.midw-.95); s.title(c,["*38 minutes!*"],236,136,min(1,g),max(.01,g))
        # slow motion: how fast is that?
        x,y=A("me"); g=e(t,s.midw-.1,.25)*off(s.grab-.1); g>0 and s.speed(c,x,y,v,g,t)
        s.title(c,["Fastest in","the *middle!*"],196,112,e(t,s.mph-.12,.25)*off(s.back-.1)); s.title(c,["The Earth","pulls you *back*"],196,112,e(t,s.back,.25)*off(s.zero-.12)); s.title(c,["Other side:","*0 mph!*"],196,112,e(t,s.zero,.25)*off(s.grab-.1))
        g=e(t,s.back+.2,.3)*off(s.zero-.15); yh=y-250; g>0 and s.arrow(c,x,yh,x,yh-190*min(1,g)-16*math.sin(t*9),YEL,g,24)
        s.title(c,["Grab on …"],236,124,e(t,s.grab,.25)*off(s.miss-.08)); s.title(c,["… or fall","*all the way back!*"],196,108,e(t,s.miss,.25)*off(s.wild-.1))
        s.title(c,["*Any* straight tunnel:","*about 40 minutes!*"],196,96,e(t,s.wild,.25))
        for i,(k,w,dx) in enumerate((("lon","London",-120),("nyc","New York",10))): g=pop(t,s.lond+.05+.45*i,.3); x,y=A(k); g>0 and s.tagp(c,w,max(150,x+dx),y+(-50 if i==0 else 104),48,"#FFFFFF",g,"#0B142B")
        [s.tagp(c,f"{MIN[i]:.0f} min",*A(f"m{i}"),54 if i==1 else 44,YEL if i==1 else "#FFFFFF",g,"#0B142B") for i in range(5) for g in[pop(t,s.race+2.5*MIN[i]/HALF-.05,.3)] if g>0]
        g=e(t,1.36,.2)*off(s.howl-.28,.12); s.title(c,["Straight through","*the Earth*"],196,112,g); g>0 and text(c,"(no air inside)",650,388,50,"#FFFFFF",.9*g,700)
    def trail(s,c,t,v):
        """lines in the hole above the falling friend, longer the faster it is"""
        on=e(t,s.go+.5,.2)*(1-sm(t,s.a_-.1,.15)) if t<s.a_+.1 else e(t,s.midw-.2,.3)*(1-sm(t,s.zero,.3))
        if on<=0 or v<.4: return
        x0,y=s.an("hl"); x1=s.an("hr")[0]; W=x1-x0; k=W/278; q=min(1,v/9.9); rg=random.Random(4)
        for i in range(13): a,b,d=rg.uniform(.12,.88),rg.random(),rg.uniform(.6,1.2); L=230*k*q*d; r=((t*2.6*d+b)%1); yy=y-(150+560*r)*k; c.drawLine(x0+a*W,yy,x0+a*W,yy-L,P("#CFE3FF",.55*on*q*math.sin(math.pi*min(1,r*1.15+.02)),9*k))
    def dial(s,c,x,y,m,g):
        """a clock with one hand, and the minutes next to it"""
        c.save(); c.translate(x-190,y); c.scale(g,g); c.drawCircle(0,0,104,P("#FFFFFF",g)); c.drawCircle(0,0,104,P("#0B142B",g,12)); [c.drawLine(80*math.sin(a),-80*math.cos(a),92*math.sin(a),-92*math.cos(a),P("#0B142B",g,8)) for a in [k*math.tau/12 for k in range(12)]]
        a=m/60*math.tau; q=skia.Path(); q.moveTo(0,0); q.arcTo(skia.Rect.MakeLTRB(-78,-78,78,78),-90,min(359.9,math.degrees(a)),False); q.close(); c.drawPath(q,P(YEL,g)); c.drawLine(0,0,74*math.sin(a),-74*math.cos(a),P("#0B142B",g,13)); c.drawCircle(0,0,13,P("#0B142B",g)); c.restore()
        n=f"{int(m)}"; text(c,n,x-40,y+62,176,YEL,g,900,"l"); text(c,"min",x-40+font(176,900).measureText(n)+22,y+62,80,"#FFFFFF",g,800,"l")
    def speed(s,c,x,y,v,g,t):
        """speed next to the friend, in both units"""
        v=0. if v<.06 else v; mph=v*3600/1.609344; k=v*3600; big=f"{round(mph,-2 if mph>150 else 0):,.0f}"; w=max(tw(big,86)+tw(" mph",52),tw("35,700 km/h",42))+56; X=min(x+205,1040-w); c.save(); c.translate(X,y); rr(c,0,-92,w,172,36,BG,.90*g); text(c,big,28,-4,86,YEL,g,900,"l"); text(c,"mph",28+tw(big,86)+22,-4,52,"#FFFFFF",g,800,"l"); text(c,f"{round(k,-2 if k>150 else 0):,.0f} km/h",30,54,42,"#FFFFFF",.85*g,600,"l"); c.restore()
    def sounds(s):
        n=int((s.a_-s.go-.3)/.16); o=[(s.go+.30+.16*i,"tick",1500.+(i%2)*260,.42,0) for i in range(n)]+[(.44,"wood",170.,.6,-.2),(.84,"wood",190.,.4,-.2),(s.a_+.02,"mar",note(7),.36,0),(s.a_+.14,"mar",note(9),.36,0),(s.a_+.26,"bell",note(11),.36,0),(s.a_+.51,"wood",170.,.45,-.2),(s.a_+.92,"wood",150.,.38,-.2)]
        o+=[(s.midw-.95+.05*i,"tick",2100.-60*i,.34,0) for i in range(10)]+[(s.midw-.30+.155*i,"soft",note(i),.20+.02*i,0) for i in range(9)]+[(s.mph+.70+.33*i,"soft",note(max(0,10-i)),.26,0) for i in range(13) if s.mph+.70+.33*i<s.zero]
        o+=[(s.zero+.50,"bell",note(4),.34,0),(s.grab+.42,"wood",165.,.6,-.1)]+[(s.miss+.25+.2*i,"soft",note(i),.24,0) for i in range(11)]+[(s.wild+.10+.12*i,"mar",note(5+2*i),.28,(-.4,.4)[i%2]) for i in range(4)]+[(s.wild+.42+.10*i,"soft",note(9+i),.24,0) for i in range(5)]+[(s.lond+.08,"wood",190.,.5,-.3),(s.lond+.53,"wood",165.,.5,-.3)]
        return o+[(s.race+2.5*m/HALF-.03,"bell",note(k),.34,p) for m,k,p in zip(MIN,(4,12,7,9,11),(0,-.4,.4,-.2,.3))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.how0-.05,"whoosh"),(s.go+.15,"whoosh"),(s.midw-.95,"whoosh"),(s.mph+.35,"whoosh"),(s.miss+.05,"whoosh"),(s.wild-.2,"whoosh"),(s.race,"whoosh")]
if __name__=="__main__": S224(D).cli()
