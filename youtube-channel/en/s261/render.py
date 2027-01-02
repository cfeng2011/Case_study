"""The two tiny holes of a pen: one of them can save a life"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"
class S261(Real):
    BEATS=dict(one_=("q","and one of them"),whi=("q","Which one"),la=("q","A, or"),lb=("q","B?"),a_=("a","It's A"),cap=("a","the hole in"),lot=("w","Lots of"),bre=("w","And if you"),air_=("w","air can still"),anb=("w","And B"),ink=("w","That one keeps"),out_=("w","Ink goes out"),inn=("w","so air has"),fam=("x","One famous"),nin=("x","nineteen"),doe=("x","Does yours"))
    HOLD={"q":1.62,"a":.7,"w":.9,"x":2.3}; SUBT="a_"; SUBD=-.1; DISP=()
    def pulse(s,c,x,y,t,T,col=YEL,k=1.,ry=1.):
        """two rings that grow out of a small hole"""
        for d in(0,.35):
            u=((t-T-d)%.9)/.9
            if t>T+d: c.save(); c.translate(x,y); c.scale(1,ry); c.drawCircle(0,0,(24+62*u)*k,P(col,(1-u)*.95,11)); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,C3,C4=s.lot-.14,s.anb-.14,s.fam-.14
        if t<C2:
            xa,ya=A("ha"); xb,yb=A("hb"); (t<s.la or t>s.a_ or s.cd<t) and t<C2 and s.pulse(c,xa,ya,t,.02,YEL if t<s.a_ else GR,1.15,.55); t<s.a_ and s.pulse(c,xb,yb,t,.45,YEL)
            for q,x,y,a,d in(("A",xa,ya,s.la,-1),("B",xb,yb,s.lb,1)):
                g=pop(t,a,.25)*(off(s.a_-.05,.12) if q=="B" else off(C2-.05,.1)); ok=q=="A" and t>=s.a_
                if g>0: X=x+d*(-1 if q=="A" else 1)*(330 if q=="A" else 360); s.arrow(c,X-80,y-(6 if q=="A" else 0),x+62,y-(2 if q=="A" else 0),GR if ok else YEL,min(1,g),16); s.tagp(c,q,X,y-6,92*(1+.18*pop(t,s.a_,.25)*ok),GR if ok else YL,g,DARK)
        s.title(c,["One can *save*","*your life!*"],190,118,e(t,1.36,.2)*off(s.whi-.14)); s.title(c,["Which one:","*A or B?*"],190,124,e(t,s.whi,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(C2-.06); s.title(c,["*A:* in the cap!"],240,120,min(1,g),.8+.2*g)
        s.title(c,["Many people","*chew* their pens"],190,108,e(t,s.lot,.2)*off(s.bre-.14)); s.title(c,["Breathe in","*the cap?!*"],190,124,e(t,s.bre,.2)*off(s.air_-.14)); g=pop(t,s.air_,.25)*off(C3-.06); s.title(c,["*Air* still","gets through!"],190,120,min(1,g),.8+.2*g)
        s.title(c,["And *B?*"],240,150,e(t,s.anb,.2)*off(s.ink-.13)); s.title(c,["Keeps the","*ink flowing*"],190,122,e(t,s.ink,.2)*off(s.out_-.14)); g=pop(t,s.out_,.25)*off(s.inn-.14); s.title(c,["*Ink* goes out …"],240,122,min(1,g),.8+.2*g); g=pop(t,s.inn,.25)*off(C4-.06); s.title(c,["… *air* comes in!"],240,118,min(1,g),.8+.2*g)
        if C2<=t<C3 and t>s.air_-.05:
            # the breath: lines that run into the hole and out again
            x1,y1=A("tip"); xa,ya=A("air"); dx,dy=xa-x1,ya-y1; L=math.hypot(dx,dy); ux,uy=-1.,.10; S_=(t-s.air_)/.92; into=int(S_)%2==0; f=S_%1; aa=min(1,f*7,(1-f)*5)*off(C3-.05,.1)
            for i,(h,bend,ln,ph) in enumerate(((-150,60,430,.0),(-62,-26,470,.10),(28,34,450,.04),(112,-50,430,.13),(190,40,380,.02))):
                u=min(1,max(0,f*1.25-ph)); u=u if into else 1-u; p0=np.array([x1-ln,y1+h]); p2=np.array([x1,y1]); p1=np.array([x1-ln*.45,y1+h*.95+bend]); Q_=lambda v:(1-v)**2*p0+2*(1-v)*v*p1+v*v*p2; a_=max(0,u-.34); b_=min(1,u+.10); w=[Q_(a_+(b_-a_)*k/16) for k in range(17)]
                if b_-a_>.02 and aa>0:
                    pa=skia.Path(); pa.moveTo(*map(float,w[0])); [pa.lineTo(*map(float,q)) for q in w[1:]]; [c.drawPath(pa,P(col,al*aa,wd)) for col,al,wd in((DARK,.75,20),("#FFFFFF",1.,11))]
        if C3<=t<C4:
            x,y=A("gap"); g=pop(t,s.anb+.1,.25)*off(s.out_-.14)
            if g>0: q=9*math.sin(t*7); s.arrow(c,x+190+q,y,x+30+q,y,YEL,min(1,g),20); s.tagp(c,"B",x+240+q,y,84,YL,g,DARK)
            g=pop(t,s.out_+.02,.25)*off(s.inn-.12)
            if g>0: x,y=A("nib"); q=12*math.sin(t*9); s.arrow(c,x+235,y-210+q,x+235,y+20+q,"#5C8BFF",min(1,g),28)
            g=pop(t,s.inn+.05,.25)*off(C4-.1)
            if g>0: x,y=A("gap"); s.tagp(c,"air",min(x+190,s.W-90),y-120,68,"#BFEBFF",g,DARK)
        s.title(c,["One *famous* pen …"],236,110,e(t,s.fam,.2)*off(s.nin-.50)); s.title(c,["… since *1991*"],236,128,e(t,s.nin-.36,.2)*off(s.doe-.13)); g=pop(t,s.doe,.25); s.title(c,["Does *yours*","have one?"],190,124,min(1,g),.8+.2*g)
        if t>=C4:
            x,y=A("ha"); s.pulse(c,x,y,t,C4,YEL,1.15,.58)
            if t>s.doe+.4: x,y=A("hl"); s.pulse(c,x,y,t,s.doe+.4,YEL,.8,.55)
            g=pop(t,s.doe+.45,.25)
            if g>0: x,y=A("hr"); s.tagp(c,"no hole",min(x-10,s.W-150),y-84,50,RD,g,"#FFFFFF")
    def sounds(s):
        o=[(.27,"thud",105.,.9,0),(.28,"clack",420.,.45,0),(.74,"thud",120.,.6,0),(.45,"mar",note(7),.3,.2),(.05,"mar",note(11),.3,-.2),(s.la,"mar",note(6),.38,-.3),(s.lb,"mar",note(9),.38,.3),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2),(s.a_+.42,"thud",110.,.7,0)]
        x=s.lot; 
        while x<s.bre-.1: o.append((x,"clack",520+60*((int(x*10))%3),.22,.1)); x+=.30
        o+=[(s.bre+.03,"clack",900.,.6,.1),(s.bre+.54,"thud",150.,.8,0),(s.bre+.55,"clack",330.,.6,0),(s.air_+.08,"bell",note(15),.22,-.1),(s.air_+.98,"bell",note(17),.18,-.1)]
        o+=[(s.anb+.1,"mar",note(8),.34,.2),(s.ink,"soft",note(5),.28,0),(s.out_+.02,"mar",note(5),.36,0),(s.out_+.14,"mar",note(3),.34,0),(s.inn,"mar",note(8),.36,.3),(s.inn+.14,"mar",note(12),.34,.2)]+[(s.inn+.1+.12*i,"tick",1500+90*(i%5),.16,.5-.05*i) for i in range(12)]
        return o+[(s.nin-.35,"bell",note(8),.30,0),(s.nin+.33,"thud",115.,.6,0),(s.doe,"bell",note(11),.34,0),(s.doe+.14,"bell",note(14),.28,.2),(s.doe+.24,"thud",110.,.5,-.4),(s.doe+.42,"thud",115.,.5,.4),(s.doe+.48,"wood",150.,.4,.4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.lot-.14,"whoosh"),(s.bre+.02,"whoosh"),(s.anb-.14,"whoosh"),(s.fam-.14,"whoosh"),(s.doe-.16,"whoosh")]
if __name__=="__main__": S261(D).cli()
