"""Why a steel tape stays straight: the little curve across it, and the same trick with pizza"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5C8BFF"; PK="#FF5FAE"
class S266(Real):
    BEATS=dict(rib=("q","like a ribbon"),pul=("q","pull it out"),stay=("q","it stays"),whi=("q","Why"),oa=("q","A, strong"),ob=("q","B, a little"),a_=("a","B, the"),prs=("w","Press it"),flo=("w","flops right"),crv=("w","But curved"),cant=("w","it can't bend"),unl=("w","unless the"),hat=("w","And steel hates"),piz=("x","It works"),cur2=("x","Curve the slice"),stp=("x","it stops"))
    HOLD={"q":1.62,"a":.9,"w":.75,"x":2.3}; SUBT="a_"; SUBD=-.06; DISP=()
    def bow(s,c,pts,col,a,w=18,both=False):
        """a bent arrow through the points"""
        p=[np.array(q,float) for q in pts]; L=sum(np.linalg.norm(p[i+1]-p[i]) for i in range(len(p)-1)); h=min(46,L*.3); dash=lambda q,r: (q-r)/(np.linalg.norm(q-r)+1e-6); e1,e0=dash(p[-1],p[-2]),dash(p[0],p[1]); q=[v.copy() for v in p]; q[-1]=p[-1]-e1*h*.7
        if both: q[0]=p[0]-e0*h*.7
        P_=skia.Path(); P_.moveTo(*q[0])
        for i in range(1,len(q)-1): m=(q[i]+q[i+1])/2 if i<len(q)-2 else q[i+1]; P_.quadTo(*q[i],*m)
        H=[]
        for v,e_ in((p[-1],e1),(p[0],e0)) if both else ((p[-1],e1),): n=np.array([-e_[1],e_[0]]); T=skia.Path(); T.moveTo(*v); T.lineTo(*(v-e_*h+n*h*.62)); T.lineTo(*(v-e_*h-n*h*.62)); T.close(); H.append(T)
        for g,C in((14,DARK),(0,col)):
            k=P(C,a,w+g); k.setStrokeCap(skia.Paint.kRound_Cap); k.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(P_,k)
            for T in H:
                if g: z=P(C,a,g); z.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(T,z)
                c.drawPath(T,P(C,a))
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0: return
        x,y=s.upr(x,y); f=54; W_=tw(w,f,800)+118; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-50,W_+12,100,50,DARK,a); rr(c,-W_/2,-44,W_,88,44,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-38,76,76,38,DARK if ok else YL,a); text(c,q,-W_/2+44,20,56,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+98,19,f,DARK,a,800,"l",out=0); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; W1,C2,CB,C3,C4=s.whi-.14,s.a_-.12,s.prs-.14,s.crv-.14,s.piz-.14
        s.title(c,["Pull it out:","*it stays straight!*"],190,112,e(t,s.pul-.05,.2)*off(W1-.05)); s.title(c,["*Why?*"],240,170,e(t,s.whi,.2)*off(s.go-.02)); s.timer(c,t,372)
        for q,w,T0,x in(("A","strong steel",s.oa,275),("B","a little curve",s.ob,752)): s.opt(c,q,w,x,1392,pop(t,T0,.25),0,off(C2-.05,.05))
        g=pop(t,s.a_,.25)*off(CB-.06,.05); s.title(c,["*B:* the curve!"],240,132,min(1,g),.8+.2*g)
        if C2<=t<CB or C3<=t<s.cant-.05:
            k=e(t,s.a_+.25,.25)*off(CB-.1,.08) if t<CB else e(t,s.crv+.12,.25)*off(s.cant-.14,.1)
            if k>0: p=[np.array(A("c%d"%i)) for i in range(7)]; s.bow(c,[v+np.array([-44-10*math.sin(t*7),34+6*math.sin(t*7)]) for v in p],PK,k,18,True)
        s.title(c,["Press it *flat* …"],236,120,e(t,s.prs,.2)*off(s.flo-.34)); g=pop(t,s.flo-.12,.25)*off(C3-.05); s.title(c,["… and it *flops!*"],236,120,min(1,g),.8+.2*g)
        s.title(c,["Curved *this* way …"],236,106,e(t,s.crv,.2)*off(s.cant-.22)); s.title(c,["… it can't bend","*that* way"],190,116,e(t,s.cant,.2)*off(s.unl-.14)); s.title(c,["… unless the","steel *stretches*"],190,118,e(t,s.unl,.2)*off(s.hat-.14)); s.title(c,["Steel *hates*","to stretch!"],190,126,e(t,s.hat,.2)*off(C4-.05))
        if C3<=t<s.hat:
            k=e(t,s.cant+.05,.2)*off(s.unl-.2,.12)
            if k>0:
                x,y=A("n3"); x1,y1=A("n6"); q=8*math.sin(t*9); s.bow(c,[(x-10,y+74),(x+150,y+52+q),(x+255,y+120+q),(x+290,y+215+q)],RD,k); g=pop(t,s.cant+.45,.25)*k; s.markp(c,False,x+150,y+195,min(1,g),19,46)
            k=e(t,s.unl+.25,.25)*off(s.hat-.2,.12)
            if k>0: u=14*math.sin(t*8); n=[np.array(A("n%d"%i)) for i in range(7)]; o=np.array([0,62]); s.bow(c,[n[3]+o+[-26,0],n[2]+o+[-6,0],n[1]+o+[-u-8,0]],RD,k); s.bow(c,[n[3]+o+[26,0],n[4]+o+[6,0],n[5]+o+[u+8,0]],RD,k)
        s.title(c,["It works with","*pizza*, too!"],190,122,e(t,s.piz,.2)*off(s.cur2-.14)); s.title(c,["*Curve* the slice …"],236,110,e(t,s.cur2,.2)*off(s.stp-.16)); g=pop(t,s.stp,.25); s.title(c,["… and it","*stops drooping!*"],190,112,min(1,g),.8+.2*g)
    def sounds(s):
        o=[(.02+.46*(1-(1-i/13)**2)**.5*.98,"tick",900+60*i,.22,-.3+.5*i/13) for i in range(14)]+[(.49,"clack",300.,.6,.3),(.50,"thud",120.,.5,.3),(.72,"wood",170.,.35,.3)]+[(s.pul-.06+.62*i/16,"tick",700+50*(i%4),.24,.3-.6*i/16) for i in range(17)]
        o+=[(s.stay+.02,"bell",note(9),.30,-.2),(s.stay+.16,"bell",note(13),.26,0),(s.oa,"mar",note(7),.38,-.3),(s.ob,"mar",note(9),.38,.2),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2),(s.a_+.3,"mar",note(12),.3,0)]
        F=s.flo-.28; o+=[(s.prs+.30,"wood",160.,.5,.1)]+[(F+.05+.07*i,"mar",note(12-2*i),.34,-.1) for i in range(6)]+[(F+.52,"clack",260.,.5,0),(F+.53,"thud",110.,.6,0),(F+.80,"tick",600.,.25,0)]
        o+=[(s.crv,"mar",note(8),.34,-.1),(s.crv+.14,"mar",note(11),.34,.1),(s.cant+.30,"wood",190.,.45,-.2),(s.cant+.56,"soft",note(10),.34,0),(s.cant+.80,"wood",170.,.45,-.2),(s.unl,"mar",note(5),.34,0),(s.unl+.16,"mar",note(7),.34,0),(s.unl+.32,"mar",note(9),.34,0),(s.hat-.1,"clack",330.,.5,0),(s.hat+.02,"bell",note(4),.3,0)]+[(s.hat+.25+.16*i,"tick",480+40*(i%3),.25,(-1)**i*.3) for i in range(7)]
        return o+[(s.piz,"bell",note(8),.30,0),(s.piz+.14,"bell",note(12),.26,0),(s.piz+1.28,"soft",note(3),.4,-.2),(s.cur2+.1,"wood",160.,.4,.3)]+[(s.cur2+.28+.06*i,"mar",note(5+2*i),.34,-.1) for i in range(5)]+[(s.stp,"bell",note(11),.34,0),(s.stp+.14,"bell",note(14),.28,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.pul-.12,"whoosh"),(s.a_-.12,"whoosh"),(s.prs-.14,"whoosh"),(s.flo-.22,"whoosh"),(s.crv-.14,"whoosh"),(s.piz-.14,"whoosh")]
if __name__=="__main__": S266(D).cli()
