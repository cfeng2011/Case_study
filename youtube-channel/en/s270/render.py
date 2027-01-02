"""Each domino is 1.5 times as tall as the last: how many from 5 mm to the Empire State Building?"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from row import Row
DARK="#0B142B"; GR="#35E08A"
class S270(Real):
    BEATS=dict(each=("q","Each domino"),half=("q","one and a half"),howm=("q","How many"),tiny=("q","this tiny"),toem=("q","to the Empire"),oa=("q","A, 29"),ob=("q","B, 99"),oc=("q","or C"),a_=("a","A, only"),nsx=("w","Number 16"),door=("w","door"),ntw=("w","Number 20"),hous=("w","house"),ntf=("w","Number 25"),stat=("w","Statue"),lbty=("w","Liberty"),ntn=("w","number 29"),empi=("w","Empire"),grow=("x","Growing"),just=("x","But just"),mor=("x","14 more"),spac=("x","space"))
    HOLD={"q":1.62,"a":.45,"w":.35,"x":2.5}; SUBT="a_"; SUBD=.05; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=58; W_=tw(w,f,800)+124; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-52,W_+12,104,52,DARK,a); rr(c,-W_/2,-46,W_,92,46,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-40,80,80,40,DARK if ok else YEL,a); text(c,q,-W_/2+46,21,58,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+102,21,f,DARK,a,800,"l",out=0); c.restore()
    def blur(s,c,t):
        """fast zoom: the picture is smeared towards the point it shrinks to"""
        d=abs(s.R_.v(t+1/60)-s.R_.v(t-1/60))*.405; same=(t<s.R_.CH)==(t+1/60<s.R_.CH) and (t<s.R_.CA)==(t+1/60<s.R_.CA) and (t-1/60<s.R_.CH)==(t<s.R_.CH) and (t-1/60<s.R_.CA)==(t<s.R_.CA)
        if d<.035 or not same: return
        im,_=s.plate(t); x,y=s._A["O"]; d=min(.30,d)*.55; n=max(9,min(26,int(d*150))); cf=vivid(s.SAT,s.CON)
        for i in range(n): k=1+d*((i+.5)/n-.5); c.save(); c.translate(x,y); c.scale(k,k); c.translate(-x,-y); c.drawImageRect(im,skia.Rect.MakeWH(s.W,s.H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ColorFilter=cf,Alphaf=1/(i+1))); c.restore()
    def draw(s,c,t):
        s.blur(c,t); s.shade(c,0,430,.50); s.shade(c,1920,1330,.46); A=s._A; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Each one: *1.5 ×*","as tall as the last"],190,110,e(t,1.42,.2)*off(s.howm-.10)); s.title(c,["How many from","*this tiny one* …"],190,112,e(t,s.howm,.2)*off(s.toem-.12)); s.title(c,["… to the *Empire","State Building?*"],190,112,e(t,s.toem,.2)*off(s.go-.13,.11)); s.timer(c,t,372)
        if 1.36<t<s.R_.FL[0]+.2:
            g=pop(t,1.62,.25)*off(s.R_.FL[0]-.05); x,y=A["pea"]; s.tagp(c,"a pea",x,y-52,54,"#FFFFFF",g,DARK)
            for i in(1,2,3):
                if "n%d"%(i+1) in A: g=pop(t,s.half-.02+.24*i,.25)*off(s.howm-.10); (x0,y0),(x1,y1)=A["n%d"%i],A["n%d"%(i+1)]; s.tagp(c,"× 1.5",min(x0-6,940),y1-4,58,YEL,g,DARK)
            g=pop(t,s.tiny-.05,.25)*off(s.R_.FL[0]-.05); x,y=A["b1"]; s.tagp(c,"1/5 inch",x,y+84,60,YEL,g,DARK)
        for i,(q,w,T0) in enumerate((("A","29",s.oa),("B","99",s.ob),("C","999",s.oc))): s.opt(c,q,w,205+230*i,1385,pop(t,T0,.25),0,off(s.a_-.14,.07))
        if s.R_.FL[1]<t<s.a_-.15: g=pop(t,s.oa-.05,.3); x,y=A["n29"]; s.tagp(c,"number ?",min(x,850),y-62,62,YEL,g,DARK)
        g=pop(t,s.a_,.25)*off(s.nsx-.14); s.title(c,["*A:* only *29!*"],240,140,min(1,g),.8+.2*g)
        for a,w,b,k,L,ft,T1 in((s.nsx,s.door,s.ntw,16,["Number *16:*","as tall as a *door!*"],"7 feet",.45),(s.ntw,s.hous,s.ntf,20,["Number *20:*","a *house!*"],"36 feet",.50),(s.ntf,s.stat,s.ntn,25,["Number *25:*","almost *Lady Liberty!*"],"276 feet",.90),(s.ntn,s.empi,s.grow,29,["Number *29:*","the *Empire State!*"],"1,398 feet",.75)):
            if not a-.1<=t<b+.2: continue
            o=off(b-.14); s.title(c,[L[0]],190,112,e(t,a,.2)*o); g=pop(t,w-.02,.25)*o; c.save(); s.title(c,["",L[1]],190,112,min(1,g)); c.restore(); g=pop(t,a+T1,.25)*off(b-.30)
            if "n%d"%k in A: x,y=A["n%d"%k]; s.tagp(c,ft,min(x+10,840),max(y-58,470),60,YEL,g,DARK)
        s.title(c,["Growing by *half*","sounds *slow* …"],190,112,e(t,s.grow,.2)*off(s.just-.14))
        if s.just-.1<=t<s.spac+.05:
            n=int(s.R_.n(t)); s.title(c,["Just *14 more* …"],236,124,e(t,s.just,.2)*off(s.mor+.28,.1)); s.title(c,[f"Number *{max(31,n)}* …"],236,124,e(t,s.mor+.30,.1)*off(s.spac+.0,.06))
        g=pop(t,s.spac+.05,.25); s.title(c,["Number *43:*","*in space!*"],190,124,min(1,g),.8+.2*g); g=pop(t,s.spac+.45,.3)*off(s.total-2.6,.2)
        if g>0: x,y=A["n43"]; s.tagp(c,"77 miles",min(x,850),y-58,60,YEL,g,DARK)
    def sounds(s):
        R=random.Random(5); o=[]; R_=s.R_
        def chain(a,b,v=1.):
            last=-9
            for t,k in R_.hits(a,b):
                f=max(64.,1500*.90**k); big=k>=15; o.append((t,"clack" if k<22 else "wood",max(90,f),(.74+.014*k)*v,R.uniform(-.25,.35)))
                if big: o.append((t+.01,"thud",max(46.,150-2.4*k),min(1.1,.34+.026*k)*v,0))
                if t-last>.07: o.append((t,"mar",note((k*2)%17 if k<30 else k-26),.20*v,R.uniform(-.3,.3))); last=t
        chain(0,R_.CH-.05,.9); o+=[(s.half-.02+.24*i,"mar",note(4+2*i),.34,-.2+.2*i) for i in(1,2,3)]+[(s.half-.05+.24*i,"clack",1400-180*i,.22,0) for i in range(4)]+[(s.tiny,"mar",note(14),.34,0),(s.tiny+.3,"mar",note(16),.28,0)]
        for t,k in [(R_.FL[0]+(R_.FL[1]-R_.FL[0])*i/24,i) for i in range(25)]: o.append((t,"tick",700-18*k,.10+.004*k,0))
        o+=[(R_.FL[1]+.02,"thud",70.,.8,0),(s.oa,"mar",note(7),.38,-.3),(s.ob,"mar",note(9),.38,0),(s.oc,"mar",note(11),.38,.3),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2)]
        chain(s.a_,s.total); o+=[(s.empi+.95+.42*i,'wood',74.-5*i,.30,.2) for i in range(5)]+[(s.door+.1,"bell",note(7),.30,-.2),(s.hous+.1,"bell",note(9),.30,0),(s.lbty+.05,"bell",note(11),.30,.1),(s.empi+.57,"bell",note(14),.34,.2),(s.empi+.57,"thud",48.,1.,0),(s.spac+.14,"thud",52.,.9,0),(s.spac+.2,"bell",note(12),.32,0),(s.spac+.34,"bell",note(16),.30,.2),(s.spac+.5,"bell",note(19),.24,-.2)]
        return o
    def __init__(s,d): super().__init__(d); s.R_=Row(s.b); s.UI+=[(s.R_.CH-.1,"whoosh"),(s.R_.FL[0]+.3,"whoosh"),(s.R_.FL[1]-.9,"whoosh"),(s.a_-.05,"whoosh"),(s.ntw+.0,"whoosh"),(s.ntf+.1,"whoosh"),(s.ntn+.05,"whoosh"),(s.mor+.2,"whoosh")]
if __name__=="__main__": S270(D).cli()
