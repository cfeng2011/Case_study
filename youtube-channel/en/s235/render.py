"""60-watt and 100-watt bulb in series: which one is brighter?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"
class S235(Real):
    BEATS=dict(swit=("q","Switch them on"),whic=("q","Which one"),a_=("a","The sixty"),hund=("a","The hundred"),look=("w","The hundred has"),thik=("w","thicker wire"),easy=("w","so current gets"),home=("w","At home"),more=("w","so the hundred lets"),here=("w","But here"),both=("w","both get"),thin=("w","And the thin"),squz=("w","harder to squeeze"),hotb=("w","much hotter"),unsc=("x","Now unscrew"),dark=("x","Both go dark"),thwy=("x","That's why"),dead=("x","one dead bulb"),kill=("x","could kill"))
    HOLD={"q":1.62,"a":.80,"w":.8,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def lev(s,t):
        """brightness of the four bulbs, like in scene.py"""
        out=sm(t,s.unsc+.15,.95); pw=t>=s.a_+.02 and out<.30; L=0. if not pw else min(1,(t-s.a_)/.14)*(1-.93*sm(t,s.look-.15,.35)*(1-sm(t,s.here+.15,.6)*.82)); L=L if t<s.thin or not pw else max(L,.35+.75*sm(t,s.hotb-.25,.45)); return .95*L,.05*L,.42,.55+.45*sm(t,s.more-.1,.4)
    def halo(s,c,x,y,r,a,col=(255,196,120)):
        if a<=.004: return
        q=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kScreen); f=lambda k:skia.Color(*col,int(255*min(1,a*k))); q.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r,[f(1.),f(.42),f(.13),f(0.)],[0.,.22,.55,1.])); c.drawCircle(x,y,r,q)
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); main=not(s.home-.16<=t<s.here-.16); L=s.lev(t)
        for i,k in enumerate(("f0","f1") if main else ("h0","h1")):
            x,y=A(k); b=L[i if main else i+2]; s.halo(c,x,y,150+520*b,min(.95,.30+.75*b) if b>.1 else 3.2*b,(255,200,128) if b>.1 else (255,90,30))
        s.title(c,["Both on the","*same wire*"],196,100,e(t,1.36,.2)*off(s.swit-.06)); s.title(c,["*Switch on!*"],236,120,e(t,s.swit,.2)*off(s.whic-.06)); s.title(c,["Which one","is *brighter?*"],176,112,e(t,s.whic,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.look-.1); s.title(c,["The *60!*"],236,144,min(1,g),.8+.2*g)
        s.title(c,["100 W:","*thicker wire*"],196,112,e(t,s.look,.25)*off(s.easy-.05)); s.title(c,["Current gets through","*easily*"],196,98,e(t,s.easy,.25)*off(s.home-.2))
        s.title(c,["At home: each has","*its own line*"],196,100,e(t,s.home,.25)*off(s.more-.06)); s.title(c,["100 W: more current,","*brighter!*"],196,98,e(t,s.more,.25)*off(s.here-.2)); s.title(c,["Here: both get","the *same current*"],196,104,e(t,s.here,.25)*off(s.thin-.06))
        s.title(c,["Thin wire:","*hard to get through*"],196,98,e(t,s.thin,.25)*off(s.hotb-.25)); g=pop(t,s.hotb-.2,.3)*off(s.unsc-.1); s.title(c,["*Much hotter!*"],236,124,min(1,g),.8+.2*g)
        s.title(c,["Unscrew *one*"],236,116,e(t,s.unsc,.25)*off(s.dark-.05)); g=pop(t,s.dark,.3)*off(s.thwy-.2); s.title(c,["*Both* go dark!"],236,120,min(1,g),.8+.2*g); s.title(c,["Old Christmas lights:"],236,92,e(t,s.thwy,.25)*off(s.dead-.05)); g=pop(t,s.dead,.3); s.title(c,["1 dead bulb:","*all dark!*"],196,112,min(1,g),.8+.2*g)
        if main and not(s.thin-.1<t<s.unsc-.15):
            for k,tx,T in(("s0","60 W",.0),("s1","100 W",.0)): x,y=A(k); s.tagp(c,tx,x,y+8,60,YEL if k=="s0" else "#8FD3FF",off(s.total-2.5,.2) if t<1e5 else 1.,DARK)
        if not main:
            for k,tx in(("t0","60 W"),("t1","100 W")): x,y=A(k); s.tagp(c,tx,x,y,60,YEL if k=="t0" else "#8FD3FF",1.,DARK)
        g=pop(t,s.hund,.3)*off(s.look-.15)
        if g>0: x,y=A("g1"); s.tagp(c,"barely glows",x-20,y-26,50,"#FF8A5C",min(1,g),DARK)
        g=pop(t,s.thik-.1,.3)*off(s.home-.25)
        if g>0:
            for k,tx,col in(("f0","thin",YEL),("f1","thick","#8FD3FF")): x,y=A(k); s.tagp(c,tx,x,y+120,54,col,min(1,g),DARK)
        a=e(t,1.5,.3)*off(s.a_+.1); text(c,"old-school bulbs with a glowing wire",540,1420,36,"#FFFFFF",.8*a,600,"c")
    def sounds(s):
        hum=lambda a,b,f=120,v=.10:[(x,"wood",f,v,0) for x in np.arange(a,b,.07)]; ds=lambda a,b,v=.16,f=1500:[(x,"tick",f+120*(i%3),v,0) for i,x in enumerate(np.arange(a,b,.24))]
        o=[(.03+.085*i,"tick",1500-60*i,.34,-.3 if i%2 else .3) for i in range(9)]+[(.74,"clack",430.,.7,-.3),(.92,"clack",470.,.7,.3),(s.swit,"bell",note(5),.24,0),(s.whic,"bell",note(7),.24,0),(s.a_-.02,"clack",520.,.95,0),(s.a_,"thud",110.,.6,0),(s.a_+.08,"mar",note(8),.38,-.3),(s.a_+.20,"mar",note(10),.38,-.3),(s.a_+.33,"bell",note(13),.38,-.3),(s.hund+.1,"soft",note(-3),.35,.3),(s.look,"bell",note(6),.22,0),(s.thik,"mar",note(3),.30,.3)]+ds(s.easy-.2,s.home-.2)
        o+=[(s.more,"mar",note(9),.32,.3),(s.more+.14,"bell",note(12),.30,.3)]+ds(s.home,s.more)+ds(s.more,s.here-.2,.20,1700)+ds(s.here,s.unsc-.1)+[(s.hotb-.1,"bell",note(13),.34,0),(s.hotb+.04,"mar",note(10),.30,0)]
        o+=[(s.unsc+.15+.085*i,"tick",900+90*i,.34,.3) for i in range(9)]+[(s.unsc+.48,"clack",400.,.9,0),(s.dark,"soft",note(-6),.45,0),(s.thwy-.05,"bell",note(10),.20,-.2),(s.thwy+.08,"bell",note(12),.20,.2),(s.dead+.25,"clack",1500.,.8,0),(s.dead+.30,"tick",2400.,.6,0),(s.kill-.02,"thud",95.,.8,0),(s.kill+.1,"soft",note(-5),.45,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.home-.22,"whoosh"),(s.here-.22,"whoosh"),(s.thwy-.3,"whoosh")]
if __name__=="__main__": S235(D).cli()
