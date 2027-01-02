"""A perfect strike: the ball touches only four pins"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5CC8FF"
class S269(Real):
    BEATS=dict(fal=("q","All ten pins"),hom=("q","But how many"),oa=("q","A, all ten"),ob=("q","B, seven"),oc=("q","or C"),a_=("a","C, just"),n1=("w","One, three"),n3=("w","three, five"),n5=("w","five, and"),n9=("w","nine"),res=("w","The pins do"),c1=("w","One hits two"),c2=("w","two hits four"),c3=("w","and four hits"),dom=("w","like dominoes"),aim=("x","So don't aim"),ded=("x","dead center"),stu=("x","and four pins"))
    HOLD={"q":1.62,"a":.5,"w":.6,"x":2.5}; SUBT="a_"; SUBD=-.10; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=54; W_=tw(w,f,800)+118; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-50,W_+12,100,50,DARK,a); rr(c,-W_/2,-44,W_,88,44,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-38,76,76,38,DARK if ok else YL,a); text(c,q,-W_/2+44,20,56,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+98,19,f,DARK,a,800,"l",out=0); c.restore()
    def num(s,c,n,x,y,k,col,a=1.):
        """number in a small disc over a pin"""
        if a<=0 or k<=0: return
        r=33*k; c.drawCircle(x,y,r+6,P(DARK,a)); c.drawCircle(x,y,r,P(col,a)); text(c,str(n),x,y+17*k,46*k,DARK,a,900,"c",out=0)
    def chain(s,c,i,j,g,col,a,w=15):
        if g<=0 or a<=0: return
        (x0,y0),(x1,y1)=s.an("g%d"%i),s.an("g%d"%j); g=min(1,g); s.arrow(c,x0,y0,x0+(x1-x0)*g,y0+(y1-y0)*g,col,a,w)
    def draw(s,c,t):
        s.shade(c,0,430,.58); s.shade(c,1920,1330,.46); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,CR,CX=s.a_-.12,s.res-.10,s.aim-.14; RE=s.hom+1.05
        s.title(c,["All *ten* fall!"],236,128,e(t,1.40,.2)*off(s.hom-.06)); s.title(c,["How many does the","ball really *touch?*"],190,106,e(t,s.hom+.10,.2)*off(s.go-.02)); s.timer(c,t,372)
        for i,(q,w,T0) in enumerate((("A","all ten",s.oa),("B","seven",s.ob),("C","just four",s.oc))): s.opt(c,q,w,235,1170+112*i,pop(t,T0,.25),0,off(C2-.05,.05))
        g=pop(t,s.a_,.25)*off(s.n1-.12); s.title(c,["*C:* just four!"],240,136,min(1,g),.8+.2*g)
        cnt=[(s.n1,1),(s.n3,3),(s.n5,5),(s.n9,9)]; hit={n:a for a,n in cnt}
        if s.n1-.1<=t<CR+.45:
            for k,(a,n) in enumerate(cnt): b=cnt[k+1][0] if k<3 else CR-.02; g=pop(t,a-.02,.2)*(t<b-.02 if k<3 else off(CR-.06,.08)); s.title(c,["*"+"  ".join("1359"[:k+1])+"*"+(" …" if k<3 else "  *!*")],244,160,min(1,g),.88+.12*g)
        g=pop(t,s.res,.25)*off(s.c1-.14); s.title(c,["The *pins* do","the rest!"],190,122,min(1,g),.8+.2*g)
        s.title(c,["*1* hits *2* …"],236,124,e(t,s.c1,.15)*off(s.c2-.12,.1)); s.title(c,["*2* hits *4* …"],236,124,e(t,s.c2,.15)*off(s.c3-.12,.1)); s.title(c,["*4* hits *7* …"],236,124,e(t,s.c3,.15)*off(s.dom-.12,.1)); g=pop(t,s.dom,.25)*off(CX-.05); s.title(c,["Like *dominoes!*"],236,124,min(1,g),.8+.2*g)
        k=e(t,s.hom-.30,.15)*off(s.hom+.95,.15)*(.55+.45*(math.sin(t*14)>0))
        if k>0:
            for i in(0,1): p=skia.Path(); x,y=s.upr(110+92*i,520); p.moveTo(x-46,y); p.lineTo(x+40,y-52); p.lineTo(x+40,y+52); p.close(); c.drawPath(p,P(DARK,k,18)); c.drawPath(p,P("#FFFFFF",k))
        if C2<=t<CX:
            a0=e(t,C2+.25,.2)*off(s.dom+.20,.15)
            for n in range(1,11):
                x,y=A("p%d"%n); on=t<CR+.45 and n in hit and t>=hit[n]; z=1+.55*(1-sm(t,hit.get(n,1e9),.35)) if on else 1.; s.num(c,n,x,y-14,z,YL if on else "#FFFFFF",a0)
            a=off(s.dom+.45,.2); q=CR+.95
            if t>q:
                for i,j,T0 in((1,2,s.c1+.14),(2,4,s.c2+.14),(4,7,s.c3+.14)): s.chain(c,i,j,sm(t,T0,.28),YL,a,20)
                for i,j,T0 in((3,6,s.c2+.05),(5,8,s.c2+.62),(6,10,s.c3-.05)): s.chain(c,i,j,sm(t,T0,.28),BL,a*.9,13)
        s.title(c,["So don't aim","for the *middle!*"],190,118,e(t,s.aim,.2)*off(s.ded-.14)); s.title(c,["*Dead center* …"],236,118,e(t,s.ded,.2)*off(s.stu-.14)); g=pop(t,s.stu,.25); s.title(c,["… and *four* pins","usually stay up!"],190,112,min(1,g),.8+.2*g)
    def sounds(s):
        R=random.Random(7); crash=lambda a,k,n=22: [(a,"thud",120.,.9*k,0)]+[(a+.01+.048*i+R.uniform(0,.04),("clack","wood","clack")[i%3],R.uniform(260,520),.62*k*math.exp(-i*.085),R.uniform(-.6,.6)) for i in range(n)]
        o=[(.05,"wood",70.,.30,0),(.16,"wood",72.,.32,0)]+crash(.29,1.)+[(s.fal+.2+.1*i,"wood",R.uniform(150,260),.30,R.uniform(-.5,.5)) for i in range(4)]; RE=s.hom+1.05
        o+=[(s.hom-.30+.075*i,"clack",300+22*i,.30,R.uniform(-.5,.5)) for i in range(16)]+[(RE-.02,"wood",180.,.45,0)]
        o+=[(s.oa,"mar",note(7),.38,-.3),(s.ob,"mar",note(9),.38,0),(s.oc,"mar",note(11),.38,.3),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2)]
        for i,a in enumerate((s.n1,s.n3,s.n5,s.n9)): o+=[(a-.02,"clack",300.,.6,0),(a+.02,"bell",note(9+2*i),.34,0)]
        o+=[(s.res+.30+.05*i,"clack",320+30*i,.24,0) for i in range(11)]
        for i,a in enumerate((s.c1,s.c2,s.c3)): o+=[(a+.42,"clack",330.-20*i,.7,-.2-.2*i),(a+.44,"mar",note(9+2*i),.32,-.2*i)]
        o+=crash(s.dom+.10,.7,14)+[(s.aim+.1+.15*i,"wood",70.+i,.3,0) for i in range(7)]+crash(s.ded+.05,.9,16)+[(s.stu+.05+.11*i,"mar",note(12+i),.3,(-.3,.3,-.5,.5)[i]) for i in range(4)]+[(s.stu+.85+.11*i,"mar",note(12+i),.24,(-.3,.3,-.5,.5)[i]) for i in range(4)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.a_-.12,"whoosh"),(s.res+.3,"whoosh"),(s.aim-.14,"whoosh")]
if __name__=="__main__": S269(D).cli()
