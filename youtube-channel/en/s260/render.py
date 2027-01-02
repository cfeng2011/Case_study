"""Not enough wrapping paper: turn the sheet by 45 degrees"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"
class S260(Real):
    BEATS=dict(rea=("q","It doesn't reach"),can=("q","Can you"),a_=("a","Yes"),trn=("a","Just turn"),cor=("w","Now the corners"),one_=("w","One,"),two_=("w","two,",-.20),thr=("w","three,",.10),fou=("w","four",.05),mee=("w","they all meet"),mid=("w","in the middle"),sam=("w","It's still"),frm=("w","But from corner"),sqa=("w","a square is"),fort=("w","forty percent"),sid=("w","than from side"),nrm=("x","The normal way"),big=("x","twice as big"))
    HOLD={"q":1.62,"a":.75,"w":.9,"x":2.5}; SUBT="a_"; SUBD=-.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2=s.sam-.14
        s.title(c,["*10 inches* too short!"],236,92,e(t,1.36,.2)*off(s.can-.16)); s.title(c,["Can you *still*","*wrap it?*"],190,120,e(t,s.can,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.rea-.02,.25)*off(s.can-.14)
        if g>0: x0,y=A("g0"); x1,_=A("g1"); m=(x0+x1)/2; s.arrow(c,m,y,x0+6,y,RD,min(1,g),15); s.arrow(c,m,y,x1-6,y,RD,min(1,g),15); s.tagp(c,"10 in",m,y-74,58,RD,g,"#FFFFFF")
        g=pop(t,s.trn,.25)*off(s.cor-.14); s.title(c,["*Turn* the paper!"],240,122,min(1,g),.8+.2*g)
        s.title(c,["The *corners*","do the work"],190,116,e(t,s.cor,.2)*off(s.one_-.14))
        N=[(s.one_,"1"),(s.two_,"2"),(s.thr,"3"),(s.fou,"4")]
        for i,(a,q) in enumerate(N):
            b=N[i+1][0] if i<3 else s.mee; g=pop(t,a-.02,.2)*off(b-.08,.08); s.title(c,["*%s*"%q],262,210,min(1,g),.7+.3*g); g=pop(t,s.cor+.10+.11*i,.25)*off(a-.06,.1)
            if g>0: x,y=A("c"+q); s.tagp(c," %s "%q,min(max(x,70),s.W-70),y,50,YL,g,DARK)
        g=pop(t,s.mee,.25)*off(C2-.04); s.title(c,["All four meet","*in the middle!*"],190,108,min(1,g),.85+.15*g)
        s.title(c,["The *same* paper"],236,112,e(t,s.sam,.2)*off(s.frm-.16)); s.title(c,["Corner to corner:","*34 inches!*"],190,104,e(t,s.frm,.2)*off(s.fort-.14)); g=pop(t,s.fort,.25)*off(s.nrm-.16); s.title(c,["*40% longer*","than side to side"],190,108,min(1,g),.85+.15*g)
        g=pop(t,s.sam+.50,.25)*off(s.nrm-.14)
        if g>0:
            x0,y0=A("e0"); x1,y1=A("e1"); x,y=A("m"); L=24/math.cos(math.radians(45)*sm(t,s.frm+.05,.80)); s.arrow(c,x,y,x0,y0,YEL,min(1,g),22); s.arrow(c,x,y,x1,y1,YEL,min(1,g),22); s.tagp(c,"%d in"%round(L),x,y,74,YL if L<33.5 else GR,g*(1+.16*sm(t,s.frm+.75,.12)*(1-sm(t,s.frm+.95,.25))),DARK)
        s.title(c,["Normal way:","*34 × 34* inches"],190,104,e(t,s.nrm,.2)*off(s.big-.13)); g=pop(t,s.big,.25); s.title(c,["*Twice*","the paper!"],190,124,min(1,g),.8+.2*g)
        g=pop(t,s.nrm+.35,.25)*off(s.big+.05,.12)
        if g>0: x,y=A("lb"); s.tagp(c,"34 × 34 in",x,y,50,"#FFFFFF",g,DARK)
        g=pop(t,s.nrm+.50,.25)*off(s.big+.1,.15)
        if g>0: x,y=A("m"); s.tagp(c,"24 × 24 in",x,y,54,"#FFFFFF",g,DARK)
        g=pop(t,s.big+.85,.25)
        if g>0: x,y=A("m"); s.tagp(c,"2 ×",x,y,110,YL,g,DARK)
    def sounds(s):
        rg=random.Random(5); rus=lambda a,d,v=.12:[(a+d*i/9,"tick",1300+900*rg.random(),v,-.3+.6*rg.random()) for i in range(10)]
        o=rus(.0,.3,.16)+[(.28,"thud",120.,.8,0),(.29,"clack",260.,.5,0),(.84,"thud",130.,.7,0),(1.26,"thud",130.,.6,0),(s.rea+.02,"bell",note(4),.26,0),(s.can+.20,"thud",95.,.8,0),(s.can+.21,"clack",230.,.4,0),(s.cd+.5,"wood",140.,.35,0),(s.cd+1.3,"wood",130.,.35,0)]
        o+=[(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2)]+rus(s.trn-.03,.45,.16)+[(s.trn+.50,"thud",105.,.9,0)]+[(s.cor+.10+.11*i,"mar",note(4+2*i),.32,-.4+.27*i) for i in range(4)]
        for i,a in enumerate((s.one_,s.two_,s.thr,s.fou)): o+=rus(a-.08,.35,.14)+[(a+.28,"wood",190+24*i,.55,(-.4,.4,0,0)[i]),(a,"mar",note(6+2*i),.42,0)]
        o+=[(s.mee+.04,"bell",note(11),.34,0),(s.mid+.32,"bell",note(13),.34,-.2),(s.mid+.44,"bell",note(16),.30,.2),(s.mid+.33,"clack",700.,.5,0),(s.sam+.50,"mar",note(7),.34,0)]
        o+=[(s.frm+.05+.8*i/10,"tick",900+110*i,.30,-.3+.06*i) for i in range(11)]+[(s.frm+.86,"bell",note(12),.34,0),(s.fort+.02,"mar",note(10),.34,0)]+rus(s.nrm-.05,.4,.16)+[(s.nrm+.64,"thud",90.,.9,0)]+[(s.big+.02+.15*i+.30,"wood",170+22*i,.55,-.4+.27*i) for i in range(4)]+[(s.big+.85,"bell",note(13),.36,0),(s.big+.97,"bell",note(16),.28,.2)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.trn-.05,"whoosh"),(s.sam-.14,"whoosh"),(s.nrm-.10,"whoosh")]
if __name__=="__main__": S260(D).cli()
