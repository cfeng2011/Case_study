"""How a bowling alley tells the ball from the pins: it doesn't, it only has a gap"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5C8BFF"
class S268(Real):
    BEATS=dict(pns=("q","with all the pins"),onl=("q","But only the ball"),how=("q","How does the machine"),oa=("q","A, a camera"),ob=("q","B, a magnet"),oc=("q","or C"),a_=("a","C, no"),gap=("w","Many machines"),slm=("w","A pin is slim"),thr=("w","so it slips"),fat=("w","But the ball"),grb=("w","So a big wheel"),rol=("w","rolls it up"),blt=("w","and a fast belt"),und=("w","under the lane"),mel=("x","So for this"),isb=("x","even a melon"))
    HOLD={"q":1.62,"a":.55,"w":.55,"x":2.5}; SUBT="a_"; SUBD=-.06; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=54; W_=tw(w,f,800)+118; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-50,W_+12,100,50,DARK,a); rr(c,-W_/2,-44,W_,88,44,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-38,76,76,38,DARK if ok else YL,a); text(c,q,-W_/2+44,20,56,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+98,19,f,DARK,a,800,"l",out=0); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.58); s.shade(c,1920,1330,.46); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); CO,CH,C2,CU,CX,CI=s.onl-.14,s.how-.14,s.a_-.12,s.blt-.14,s.mel-.14,s.isb-.10
        s.title(c,["Ball and pins:","*all gone!*"],190,118,e(t,1.42,.2)*off(CO-.05)); s.title(c,["But only the *ball*","comes back!"],190,112,e(t,s.onl,.2)*off(CH-.05)); s.title(c,["How does it *know?*"],236,112,e(t,s.how,.2)*off(s.go-.02)); s.timer(c,t,372)
        for i,(q,w,T0) in enumerate((("A","a camera",s.oa),("B","a magnet",s.ob),("C","it has no clue",s.oc))): s.opt(c,q,w,470,1120+112*i,pop(t,T0,.25),0,off(C2-.05,.05))
        g=pop(t,s.a_,.25)*off(s.gap-.16); s.title(c,["*C:* no clue!"],240,140,min(1,g),.8+.2*g)
        if C2<=t<s.gap:
            x,y=A("hubp")
            for i,(dx,dy,r) in enumerate(((-255,-215,-16),(0,-330,4),(250,-205,17))):
                g=pop(t,s.a_+.18+.13*i,.25)*off(s.gap-.2,.1)
                if g>0: c.save(); c.translate(x+dx,y+dy+8*math.sin(t*6+i)); c.rotate(r); c.scale(.6+.4*g,.6+.4*g); text(c,"?",0,50,150,YL,min(1,g),900,"c"); c.restore()
        s.title(c,["It just has a *gap!*"],236,108,e(t,s.gap+.1,.2)*off(s.slm-.16))
        if s.gap<=t<s.slm:
            k=e(t,s.gap+.3,.2)*off(s.slm-.15,.12)
            if k>0:
                (x,y0),(x1,y1)=A("g0"),A("g1"); m=(y0+y1)/2; q=6*math.sin(t*9); s.arrow(c,x,m,x,y0+4,YL,k,12); s.arrow(c,x,m,x1,y1-4,YL,k,12); g=pop(t,s.gap+.55,.25)*off(s.slm-.15,.12)
                if g>0: s.tagp(c,"gap",x+140,m+6,62,YL,g,DARK)
        s.title(c,["A pin is *slim* …"],236,116,e(t,s.slm,.2)*off(s.thr-.16)); g=pop(t,s.thr,.25)*off(s.fat-.16); s.title(c,["… it slips *through!*"],236,106,min(1,g),.8+.2*g); g=pop(t,s.fat,.25)*off(s.grb-.16); s.title(c,["The ball is *too fat!*"],236,106,min(1,g),.8+.2*g)
        g=pop(t,s.slm+.35,.25)*off(s.fat-.15,.12)
        if g>0: s.tagp(c,"pin: 4¾ inches",*s.upr(500,1650),60,"#FFFFFF",g,DARK); s.markp(c,True,*s.upr(790,1650),e(t,s.thr+.25,.2)*off(s.fat-.15,.12),15,34)
        g=pop(t,s.fat+.45,.25)*off(s.grb+.25,.12)
        if g>0: s.tagp(c,"ball: 8½ inches",*s.upr(490,1650),60,"#FFFFFF",g,DARK); s.markp(c,False,*s.upr(790,1650),min(1,g),15,34)
        s.title(c,["A *wheel* grabs it …"],236,108,e(t,s.grb,.2)*off(s.rol-.14)); g=pop(t,s.rol,.25)*off(CU-.05); s.title(c,["… and *rolls it up!*"],236,110,min(1,g),.8+.2*g)
        s.title(c,["A fast *belt*","shoots it home …"],190,112,e(t,s.blt,.2)*off(s.und-.16)); g=pop(t,s.und,.25)*off(CX-.05); s.title(c,["… *under* the lane!"],236,108,min(1,g),.8+.2*g)
        if CU+1.0<=t<CX:
            x,y=A("ub"); k=e(t,CU+1.,.15)*off(CX-.1,.08)
            for i in range(9): u=(t*3.1+i*.37)%1; yy=y-95+24*i; l=150+120*((i*.618)%1); x0=x+130+u*420; c.drawLine(x0,yy,x0+l,yy,P("#FFFFFF",.55*k*(1-u),9))
        s.title(c,["So for this","machine …"],190,118,e(t,s.mel,.2)*off(CI-.05)); g=pop(t,s.isb,.25); s.title(c,["… a *melon*","is a *ball!*"],190,124,min(1,g),.8+.2*g)
    def sounds(s):
        R=random.Random(4); o=[(.02,"wood",70.,.30,0),(.12,"wood",72.,.32,0),(.22,"wood",74.,.34,0),(.34,"thud",120.,.9,0)]+[(.35+.05*i+R.uniform(0,.04),("clack","wood","clack")[i%3],R.uniform(260,520),.62*math.exp(-i*.085),R.uniform(-.6,.6)) for i in range(22)]
        o+=[(s.onl-.9+.12*i,"wood",R.uniform(150,260),.34,R.uniform(-.5,.5)) for i in range(6)]+[(s.onl+.18,"soft",note(9),.3,0),(s.onl+.64,"clack",330.,.7,0),(s.onl+.70,"bell",note(13),.26,.2),(s.how+.28,"bell",note(2),.3,-.3),(s.how+.42,"bell",note(4),.26,.3)]
        o+=[(s.oa,"mar",note(7),.38,-.3),(s.ob,"mar",note(9),.38,0),(s.oc,"mar",note(11),.38,.3),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(s.a_,"bell",note(9),.36,0),(s.a_+.18,"mar",note(12),.3,-.3),(s.a_+.31,"mar",note(14),.3,0),(s.a_+.44,"mar",note(16),.3,.3)]
        o+=[(s.gap+.25+.44*i,"bell",note(11),.24,0) for i in range(3)]
        for q in(s.slm-.25,s.slm+.35,s.thr-.05,s.thr+.38,s.thr+.80): o+=[(q+.30,"wood",230.,.34,0),(q+.46,"wood",210.,.30,0),(q+.84,"soft",note(6),.34,0)]
        o+=[(s.fat+.26,"thud",105.,.9,0),(s.fat+.50,"clack",240.,.5,0),(s.fat+.74,"wood",120.,.4,0)]+[(s.grb+.1+.13*i,"soft",note(2+i),.24,.3*i/10) for i in range(10)]
        o+=[(s.blt+.78,"clack",300.,.5,.3)]+[(s.blt+.9+.09*i,"wood",150.+14*i,.24,.3-.05*i) for i in range(12)]
        o+=[(s.mel+.24,"thud",100.,.8,0)]+[(s.mel+.72+.12*i,"soft",note(2+i),.22,.2) for i in range(6)]+[(s.isb+.34,"soft",note(9),.3,0),(s.isb+.60,"clack",300.,.7,0),(s.isb+.95,"wood",130.,.5,.3),(s.isb+1.25,"bell",note(4),.3,.3),(s.isb+1.45,"bell",note(2),.3,.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.onl-.14,"whoosh"),(s.how-.14,"whoosh"),(s.a_-.12,"whoosh"),(s.blt-.14,"whoosh"),(s.mel-.14,"whoosh"),(s.isb-.10,"whoosh")]
if __name__=="__main__": S268(D).cli()
