"""The brushes on an escalator: they don't clean shoes, they keep feet away from the gap"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5C8BFF"
class S267(Real):
    BEATS=dict(bru=("q","brushes along"),wha=("q","What are they"),oa=("q","A, clean"),ob=("q","B, clean"),oc=("q","or C"),a_=("a","C, your"),mov=("w","The steps move"),wal=("w","but the wall"),gap=("w","So there's a gap"),grb=("w","and it can grab"),lac=("w","or a lace"),fee=("w","Your foot feels"),awa=("w","and moves away"),pol=("x","So don't polish"),whe=("x","exactly where"))
    HOLD={"q":1.62,"a":.9,"w":.75,"x":2.3}; SUBT="a_"; SUBD=-.06; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=54; W_=tw(w,f,800)+118; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-50,W_+12,100,50,DARK,a); rr(c,-W_/2,-44,W_,88,44,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-38,76,76,38,DARK if ok else YL,a); text(c,q,-W_/2+44,20,56,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+98,19,f,DARK,a,800,"l",out=0); c.restore()
    def spark(s,c,x,y,r,a):
        if a<=0 or r<=0: return
        for g,C in((9,DARK),(0,"#FFF3B0")):
            p=skia.Path(); R=r+g; p.moveTo(x,y-R); q=R*.16
            for dx,dy,ex,ey in((q,-q,R,0),(q,q,0,R),(-q,q,-R,0),(-q,-q,0,-R)): p.quadTo(x+dx,y+dy,x+ex,y+ey)
            p.close(); c.drawPath(p,P(C,a*(.85 if g else 1)))
    def sparks(s,c,t,k):
        x,y=s.an("toe")
        for i,(dx,dy,r0) in enumerate(((-150,-60,44),(40,-120,54),(-70,70,36),(95,40,40),(-10,-30,30))): u=(t*1.5+i*.37)%1; s.spark(c,x+dx,y+dy-26*u,r0*math.sin(math.pi*u),k)
    def draw(s,c,t):
        s.shade(c,0,430,.58); s.shade(c,1920,1330,.46); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; W1,C2,CB,CG,C4=s.wha-.14,s.a_-.12,s.mov-.14,s.gap-.16,s.pol-.14
        if t<W1: s.sparks(c,t,off(W1-.15,.12))
        s.title(c,["What are they *for?*"],236,104,e(t,s.wha,.2)*off(s.go-.02)); s.timer(c,t,372)
        for i,(q,w,T0) in enumerate((("A","clean your shoes",s.oa),("B","clean the steps",s.ob),("C","save your toes",s.oc))): s.opt(c,q,w,470,1150+112*i,pop(t,T0,.25),0,off(C2-.05,.05))
        g=pop(t,s.a_,.25)*off(CB-.06,.05); s.title(c,["*C:* your toes!"],240,132,min(1,g),.8+.2*g)
        s.title(c,["The steps *move* …"],236,112,e(t,s.mov,.2)*off(s.wal-.16)); s.title(c,["… the wall *doesn't*"],236,108,e(t,s.wal,.2)*off(CG-.05))
        if CB<=t<CG:
            k=e(t,s.mov+.1,.2)*off(CG-.1,.08); (x0,y0),(x1,y1)=A("st0"),A("st1"); d=math.hypot(x1-x0,y1-y0)+1e-6; ux,uy=(x1-x0)/d,(y1-y0)/d; q=20*math.sin(t*8)
            s.arrow(c,x0-150+ux*q,y0+uy*q,x0-150+ux*(q+230),y0+uy*(q+230),"#FFFFFF",k,30); g=pop(t,s.wal+.1,.25)*off(CG-.1,.08)
            if g>0: s.tagp(c,"stands still",*s.upr(735,1165),62,YL,g,DARK)
        s.title(c,["So there's","a *gap!*"],190,126,e(t,s.gap+.1,.2)*off(s.grb-.14)); s.title(c,["It can grab","a *soft shoe* …"],190,120,e(t,s.grb,.2)*off(s.lac-.14)); g=pop(t,s.lac,.25)*off(s.fee-.14); s.title(c,["… or a *lace!*"],236,128,min(1,g),.8+.2*g)
        if CG<=t<s.fee-.2:
            k=e(t,s.gap+.25,.2)*off(s.grb+.05,.15)
            if k>0: x,y=A("gap"); q=10*math.sin(t*9); s.arrow(c,x-175+q,y+230-q,x-22+q,y+52-q,YL,k,24)
            k=e(t,s.lac+.12,.2)*off(s.fee-.45,.12)
            if k>0: x,y=A("lacm"); q=10*math.sin(t*9); s.arrow(c,x-60+q*.4,y+330-q,x-8,y+46-q,YL,k,24)
            g=pop(t,CG+.45,.25)*off(s.fee-.5,.12)
            if g>0: s.tagp(c,"without the brush",330,1390,54,"#FFFFFF",g,DARK)
        s.title(c,["Your foot *feels*","the brush …"],190,116,e(t,s.fee,.2)*off(s.awa-.14)); g=pop(t,s.awa,.25)*off(C4-.05); s.title(c,["… and","*moves away!*"],190,126,min(1,g),.8+.2*g)
        s.title(c,["So *don't* polish","your shoes there!"],190,108,e(t,s.pol,.2)*off(s.whe-.14)); g=pop(t,s.whe,.25); s.title(c,["The *gap* is","right there!"],190,122,min(1,g),.8+.2*g)
        if t>=C4:
            s.sparks(c,t,e(t,C4,.1)*off(s.pol+.75,.15)); g=pop(t,s.pol+.55,.25)*off(s.whe-.05,.12)
            if g>0: x,y=A("toe"); s.markp(c,False,x-30,y-10,min(1,g),24,66)
            k=e(t,s.whe+.15,.2)*off(s.whe+1.25,.15)
            if k>0: x,y=A("gap"); q=10*math.sin(t*9); s.arrow(c,x-215+q,y+250-q,x-30+q,y+56-q,YL,k,24)
    def sounds(s):
        rub=lambda a,b: [(x,"tick",1500+300*(i%2),.16,.35) for i,x in enumerate(np.arange(a,b,.165))]; o=rub(.06,s.wha-.1)+[(.10,"bell",note(13),.20,.3),(.62,"bell",note(15),.18,.3),(1.2,"bell",note(14),.18,.3),(s.oa,"mar",note(7),.38,-.3),(s.ob,"mar",note(9),.38,0),(s.oc,"mar",note(11),.38,.3),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2),(s.a_+.4,"mar",note(12),.28,0),(s.a_+.6,"mar",note(14),.28,0)]
        o+=[(s.mov+.02+.22*i,"wood",150.+10*(i%2),.34,-.2) for i in range(3)]+[(s.wal,"thud",110.,.6,.3),(s.gap+.05,"clack",300.,.4,.3),(s.gap+.15,"bell",note(4),.34,0),(s.grb+.40,"clack",220.,.6,.3)]+[(s.grb+.55+.09*i,"tick",500+40*(i%3),.28,.3) for i in range(12)]+[(s.lac-.12,"soft",note(11),.3,.2),(s.lac+.16,"clack",340.,.5,.3)]+[(s.lac+.34+.08*i,"tick",620+40*(i%3),.24,.3) for i in range(6)]
        o+=[(s.fee-.16,"clack",420.,.5,.3)]+rub(s.fee+.05,s.awa+.05)+[(s.awa+.05,"soft",note(9),.34,0),(s.awa+.42,"wood",160.,.5,-.1),(s.awa+.52,"bell",note(13),.28,-.1)]
        return o+rub(s.pol-.1,s.whe-.05)+[(s.pol,"bell",note(6),.3,0),(s.pol+.55,"wood",120.,.6,.2),(s.whe,"bell",note(4),.34,.2),(s.whe+.18,"soft",note(9),.34,0),(s.whe+.60,"wood",160.,.5,-.1),(s.whe+1.35,"bell",note(12),.3,0),(s.whe+1.49,"bell",note(14),.26,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.a_-.12,"whoosh"),(s.mov-.14,"whoosh"),(s.gap-.16,"whoosh"),(s.fee-.44,"whoosh"),(s.pol-.14,"whoosh"),(s.whe-.1,"whoosh")]
if __name__=="__main__": S267(D).cli()
